#!/usr/bin/env python3
"""Copied-run checker: wording in a source note that is close to its source.

For every source note the tool fetches the source's abstract and, where an open
copy exists, its full text. It then reports every maximal run of `--min-run`
(default 7) or more consecutive tokens that the note shares with either text.
The rule it serves is CLAUDE.md rule 3: notes are written in the note-taker's own
words, with at most one quote per source, under 15 words.

Method (DECISIONS.md 2026-12-19 and 2026-12-20, HANDOFF.md W45, W54, W56, W33):

1. Ids. The DOI comes from `doi_or_url` (else from `verified_via`); arXiv ids,
   PMC ids and plain URLs come from both fields.
2. Abstract. OpenAlex by DOI, 50 per call, rebuilt from `abstract_inverted_index`.
   Europe PMC (batched search by DOI) and Crossref (`abstract`, JATS tags
   stripped) fill the gaps. arXiv notes also use the arXiv API summary.
3. Open full text, best effort: Europe PMC `fullTextXML` for an open-access PMCID
   (the NCBI E-utilities `efetch` API for the same PMCID when Europe PMC fails),
   the arXiv PDF, the OpenAlex `best_oa_location.pdf_url`, then `oa_url`. A note
   with no DOI tries the pages named in `doi_or_url` and `verified_via`. PDFs go
   through `pdftotext`; HTML has its tags stripped. Cap 40 MB, timeout 60 s.
   Every failure is recorded with its HTTP status. A 401, a 403, a 429 or a bot
   check is never worked around: after two in a row (one 429) the host is not
   called again, in this run or the next. Three server or network errors in a row
   drop a host for the rest of the run.
4. PDF text. Lines are joined and end-of-line hyphenation is undone. Matching runs
   on a second copy with every space and hyphen removed, so a run broken across
   lines or by a hyphen is still found. A page with almost no text layer is
   listed as unread, never as clean.
5. Tokens: lower-case runs of letters and digits (accents and ligatures folded).
6. Note text: the whole file, frontmatter change records included, except the
   `title`, `authors`, `venue`, `doi_or_url` and `verified_via` fields. Quoted
   spans (straight and curly, double and single) are taken out first and judged
   by the quote rule. URLs, bare DOIs and [[wikilinks]] are identifiers, not
   wording; each one breaks a run.
7. Each run is classed `prose`, `title`, `numbers`, `names` or `reference`. Only
   `prose` is a hit. The others are listed as exempt.
8. Quote rule: more than one distinct quoted span of 5 or more words that matches
   the source, or one matched quote of 15 or more words, is a `quote-rule` hit.

Fetched abstracts and full texts are cached under
`${CROWD_MIND_CACHE:-~/.cache/crowd-mind}/wording/`. The tool refuses a cache path
inside the repository: source texts never enter the repo. Reports quote only the
shared run, cut to 14 tokens.

Cross-source mode (`--cross`, DECISIONS.md 2026-12-20). The plain mode compares a
note with its own source only. A note about paper A can still describe paper B in
B's words, and a card, claim or case can restate any source. `--cross` reports the
prose runs a file shares with a library source other than its own, and names the
note that source is filed under.

1. Index. One index of 7-token shingles (`--min-run`) over every cached abstract
   and every cached open full text or page. Full texts are in by default: only the
   shingles that some scanned file also holds are stored, so about 7 million source
   shingles cost about 10 s and little memory, and most restated passages sit in a
   full text, not an abstract. `--cross-texts abstract` leaves them out.
2. Match. A source that shares a shingle with a file is a candidate. Each candidate
   is compared with the matcher of the plain mode: same tokeniser, same quote
   removal, same breaks, same classes. Every library title counts for the `title`
   class. A run that lies only in another text's reference list is `reference`.
3. Own source. Texts filed under the note's own slug or DOI, and identical texts
   filed under another slug, are its own source. A run they cover is not repeated.
4. `--paths map ledger cases ...` scans every Markdown file under those folders or
   files (it implies `--cross`). Generated indexes and `library/open-texts/` are
   left out. The report counts hits by top-level folder.
5. `linked` says whether the file links the note matched. `sources` counts the
   library notes whose text holds the run: 3 or more suggests a common phrase.
6. A quoted span with 15 or more words shared with one other source is listed as a
   long quote. The one-quote-per-source count is not applied across sources.

Usage:
  python3 tools/wording_check.py --report work/wording-report
  python3 tools/wording_check.py --notes kim-2025-correlated-llm-errors
  python3 tools/wording_check.py --folder library/bench --min-run 6 --offline
  python3 tools/wording_check.py --offline --cross --report work/wording-cross-report
  python3 tools/wording_check.py --offline --cross --notes baker-2007-investor-sentiment-stock-market
  python3 tools/wording_check.py --offline --paths map ledger cases --report work/wording-cross-report

Options: --notes SLUG ..., --folder PATH, --min-run N, --count-also N, --offline,
--refresh, --retry-failed, --report PATH, --strict, --workers N, --cache DIR, --quiet,
--cross, --paths PATH ..., --cross-texts all|abstract, --library PATH.
Exit code 0, or 1 with --strict when prose hits exist (in cross mode: prose hits or
long quotes). A bad cache path exits 2.

Limits. A note with no abstract and no open full text is unchecked, not clean. A
fetched text whose title cannot be confirmed is still compared and is flagged. The
`reference` class needs a `References` heading the tool can find. Class rules are
heuristics: read the exempt list as well as the hits. Cross mode finds candidates by
whole tokens, so it misses a run that the other source splits inside a word or
prints with no spaces; it compares only sources that have a cached text; and a
shared run there is a lead to read, not proof of copying: short common phrases match.
"""
from __future__ import annotations

import argparse
import bisect
import datetime as _dt
import hashlib
import html as _html
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import CITE_FIELDS, FM_RE, LINK_RE, ROOT, SKIP_DIR_NAMES, parse  # noqa: E402

# Files that tools/build_index.py writes: lists of titles and claims, not prose to check.
GENERATED = {"INDEX.md", "GLOSSARY.md", "ledger/LEDGER.md", "library/BIBLIOGRAPHY.md",
             "cases/CASES.md"}

USER_AGENT = "crowd-mind-tools/1.0"
MAX_BYTES = 40 * 1024 * 1024
TIMEOUT = 60
DEFAULT_MIN_RUN = 7
EXCLUDED_FIELDS = {"title", "authors", "venue", "doi_or_url", "verified_via"}
# Statistic labels that count as "numbers" in a run (brief: n, p, ci, sd, se, or, d, r, m).
STAT_LABELS = {"n", "p", "ci", "sd", "se", "or", "d", "r", "m",
               "df", "t", "f", "z", "b", "k", "hr", "rr", "iqr", "aor"}
NAME_CONNECTORS = {"and", "of", "the", "for", "at", "in", "on", "to", "from", "de", "la",
                   "le", "van", "von", "der", "den", "del", "di", "da", "du", "et", "al"}
MONTHS = {"january", "february", "march", "april", "may", "june", "july", "august",
          "september", "october", "november", "december", "jan", "feb", "mar", "apr", "jun",
          "jul", "aug", "sep", "sept", "oct", "nov", "dec"}
GRAM = 10                    # length of the character grams used as a first filter
FULLTEXT_HTML_TOKENS = 2500  # an HTML page shorter than this is a `page`, not a full text
UNREAD_PAGE_CHARS = 80       # a PDF page with fewer non-space characters is unread
QUOTE_MIN = 5
QUOTE_MAX = 15
DISPLAY_TOKENS = 14          # a reported run is cut to this many tokens

# Hosts that return catalogue records, not the source's own text.
API_HOSTS = {
    "api.openalex.org", "openalex.org", "api.crossref.org", "openlibrary.org",
    "export.arxiv.org", "api.figshare.com", "doi.org", "dx.doi.org",
    "api.semanticscholar.org", "www.ebi.ac.uk", "eutils.ncbi.nlm.nih.gov",
    "catalog.loc.gov", "lccn.loc.gov", "www.worldcat.org", "search.worldcat.org",
    "books.google.com", "www.googleapis.com", "pubmed.ncbi.nlm.nih.gov",
}
RESOLVERS = {"doi.org", "dx.doi.org", "hdl.handle.net", "n2t.net", "arks.org", "ezid.cdlib.org"}
HOST_DELAY = {"api.openalex.org": 0.2, "arxiv.org": 3.0, "export.arxiv.org": 3.0}
DEFAULT_DELAY = 0.7

BREAK = None  # a token slot that no run may cross


class CachePathError(ValueError):
    """The cache path lies inside the repository."""


# --------------------------------------------------------------------------- text

TOKEN_RE = re.compile(r"[^\W_]+")


def fold(text: str) -> str:
    """Unicode-fold a text: ligatures split, accents dropped. Case is kept."""
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


def tokenize(text: str) -> list[str]:
    """Lower-case runs of letters and digits."""
    return [t.lower() for t in TOKEN_RE.findall(fold(text))]


def surface_tokens(text: str) -> list[str]:
    """The same tokens with their case kept (used to spot lists of proper names)."""
    return TOKEN_RE.findall(fold(text))


def rebuild_abstract(inverted_index: dict | None) -> str:
    """OpenAlex stores an abstract as {word: [positions]}. Put each word back."""
    if not inverted_index:
        return ""
    slots: dict[int, str] = {}
    for word, places in inverted_index.items():
        for p in places:
            slots[int(p)] = word
    return " ".join(slots[i] for i in sorted(slots))


def strip_tags(text: str) -> str:
    """Drop XML or HTML tags (JATS abstracts from Crossref and Europe PMC)."""
    return re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", " ", text or ""))).strip()


def join_pdf_lines(text: str) -> str:
    """Join lines and undo end-of-line hyphenation: `exam-\\nple` becomes `example`."""
    text = text.replace("\f", "\n")
    text = re.sub(r"(?<=[^\W\d_])[-\u00ad\u2010\u2011]\s*\n\s*(?=[^\W\d_])", "", text)
    return re.sub(r"\s*\n\s*", " ", text)


def pdf_page_report(raw: str) -> tuple[int, list[int]]:
    """(page count, pages with almost no text layer) for `pdftotext` output."""
    pages = raw.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    unread = [i + 1 for i, p in enumerate(pages)
              if len(re.sub(r"\s+", "", p)) < UNREAD_PAGE_CHARS]
    return len(pages), unread


REF_HEAD_RE = re.compile(
    r"^[ \t]*(?:\d+\.?[ \t]+)?(?:references(?: and notes| cited)?|bibliography|works cited|"
    r"literature cited|reference list|notes and references)[ \t]*:?[ \t]*$", re.I | re.M)
APPENDIX_RE = re.compile(
    r"^[ \t]*(?:online )?(?:appendix|appendices|supplementary (?:materials?|information)|"
    r"supplemental materials?|supporting information)\b", re.I | re.M)


def find_reference_zone(text: str) -> tuple[int, int] | None:
    """Character span of the reference list: from the last `References` heading that
    sits past 30% of the text to the next appendix heading or the end."""
    start = None
    for m in REF_HEAD_RE.finditer(text):
        if m.start() > 0.3 * len(text):
            start = m.end()
    if start is None:
        return None
    m = APPENDIX_RE.search(text, start + 500)
    return (start, m.start() if m else len(text))


class _TextExtractor(HTMLParser):
    SKIP = {"script", "style", "noscript", "template", "svg", "head"}
    BLOCK = {"p", "div", "br", "li", "ul", "ol", "tr", "td", "th", "table", "section",
             "article", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "figure",
             "figcaption", "header", "footer", "nav", "aside", "dd", "dt", "pre"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def html_to_text(markup: str) -> str:
    p = _TextExtractor()
    try:
        p.feed(markup)
        p.close()
    except Exception:  # broken markup: fall back to a plain tag strip
        return strip_tags(markup)
    text = "".join(p.parts)
    text = re.sub(r"[ \t\r\xa0]+", " ", text)
    return re.sub(r"\n\s*\n+", "\n", text).strip()


BOT_CHECK_RE = re.compile(
    r"just a moment|captcha|are you a robot|verify (?:that )?you are (?:a )?human|"
    r"unusual traffic|enable javascript and cookies|checking your browser|"
    r"access denied|request blocked|bot detection|security check", re.I)


def looks_like_bot_check(text: str) -> bool:
    return len(tokenize(text)) < 400 and bool(BOT_CHECK_RE.search(text))


def jats_to_text(xml_text: str) -> tuple[str, tuple[int, int] | None]:
    """Plain text of a JATS article with its reference list moved to the end.
    Returns (text, reference zone)."""
    refs = re.findall(r"<ref-list\b.*?</ref-list>", xml_text, flags=re.S)
    main = re.sub(r"<ref-list\b.*?</ref-list>", " ", xml_text, flags=re.S)
    main = re.sub(r"<(?:journal-meta|permissions|contrib-group|aff)\b.*?</(?:journal-meta|"
                  r"permissions|contrib-group|aff)>", " ", main, flags=re.S)
    main_text = strip_tags(main)
    ref_text = strip_tags(" ".join(refs))
    if not ref_text:
        return main_text, None
    text = main_text + "\n" + ref_text
    return text, (len(main_text) + 1, len(text))


# ------------------------------------------------------------------- note reading

URL_RE = re.compile(r"https?://[^\s<>\"']+|\bdoi:\s*10\.\d{4,9}/[^\s<>\"']+|"
                    r"\b10\.\d{4,9}/[^\s<>\"']+", re.I)
WIKILINK_RE = re.compile(r"\[\[[^\]]*\]\]")
QUOTE_RE = re.compile(
    r'"([^"\n]{1,2000}?)"'
    r"|\u201c([^\u201d\n]{1,2000}?)\u201d"
    r"|\u2018((?:[^\u2019\n]|\u2019(?=[^\W_])){1,2000}?)\u2019(?![^\W_])"
    r"|(?<![^\W_])'((?:[^'\n]|'(?=[^\W_])){1,600}?)'(?![^\W_])"
)


@dataclass
class Quote:
    line: int
    section: str
    tokens: list[str]
    surface: list[str]


@dataclass
class NoteText:
    """A note as a token stream. `tokens[i]` is a lower-case token or BREAK."""
    tokens: list = field(default_factory=list)
    surface: list = field(default_factory=list)
    lines: list = field(default_factory=list)
    sections: list = field(default_factory=list)
    quotes: list = field(default_factory=list)

    def _break(self) -> None:
        if self.tokens and self.tokens[-1] is not BREAK:
            self.tokens.append(BREAK)
            self.surface.append("")
            self.lines.append(self.lines[-1])
            self.sections.append(self.sections[-1])

    def add(self, text: str, section: str, line: int, line_tokens: list | None = None) -> None:
        """Add one piece of text. `line_tokens` is [(token, line)] for a value that
        spans several lines; without it every token gets `line`."""
        cursor = 0

        def locate(tok: str) -> int:
            nonlocal cursor
            if not line_tokens:
                return line
            for k in range(cursor, len(line_tokens)):
                if line_tokens[k][0] == tok:
                    cursor = k + 1
                    return line_tokens[k][1]
            return line_tokens[min(cursor, len(line_tokens) - 1)][1]

        def put(piece: str) -> None:
            for n_part, part in enumerate(piece.split("\x00")):
                if n_part:
                    self._break()
                for s in surface_tokens(part):
                    self.tokens.append(s.lower())
                    self.surface.append(s)
                    self.lines.append(locate(s.lower()))
                    self.sections.append(section)

        text = WIKILINK_RE.sub("\x00", URL_RE.sub("\x00", text))
        pos = 0
        for m in QUOTE_RE.finditer(text):
            put(text[pos:m.start()])
            inner = next(g for g in m.groups() if g is not None)
            surf = surface_tokens(inner.replace("\x00", " "))
            if surf:
                q_line = locate(surf[0].lower())
                for s in surf[1:]:
                    locate(s.lower())
                self.quotes.append(Quote(q_line, section, [s.lower() for s in surf], surf))
            self._break()  # the words on either side of a quote are not consecutive
            pos = m.end()
        put(text[pos:])


def read_note_text(file_text: str) -> NoteText:
    """Tokenise a note file: frontmatter values (minus the exempt fields) and body."""
    nt = NoteText()
    m = FM_RE.match(file_text)
    body, body_line = file_text, 1
    if m:
        fm = m.group(1)
        body = m.group(2)
        body_line = fm.count("\n") + 4  # `---`, the frontmatter lines, `---`
        raw_lines = fm.split("\n")

        def scalar(node, section: str) -> None:
            first = node.start_mark.line
            last = max(first, node.end_mark.line if node.end_mark.column else node.end_mark.line - 1)
            last = min(last, len(raw_lines) - 1)
            line_tokens = None
            if last > first:
                line_tokens = [(t, ln + 2) for ln in range(first, last + 1)
                               for t in tokenize(raw_lines[ln])]
            nt.add(str(node.value), section, first + 2, line_tokens)
            nt._break()  # one frontmatter value never runs into the next

        def walk(node, section: str) -> None:
            # The section label is the key path: `frontmatter: review > checks`.
            if isinstance(node, yaml.ScalarNode):
                scalar(node, section)
            elif isinstance(node, yaml.MappingNode):
                for k, v in node.value:
                    walk(v, f"{section} > {getattr(k, 'value', '')}")
            elif isinstance(node, yaml.SequenceNode):
                for v in node.value:
                    walk(v, section)

        try:
            root = yaml.compose(fm, Loader=yaml.SafeLoader)
        except yaml.YAMLError:
            root = None
        if isinstance(root, yaml.MappingNode):
            for k, v in root.value:
                key = str(getattr(k, "value", ""))
                if key in EXCLUDED_FIELDS:
                    continue
                walk(v, f"frontmatter: {key}")
        else:  # frontmatter that does not parse: read it line by line
            key, skip = "", False
            for i, line in enumerate(raw_lines):
                top = re.match(r"^([A-Za-z_][\w-]*):", line)
                if top:
                    key, skip = top.group(1), top.group(1) in EXCLUDED_FIELDS
                    line = line[top.end():]
                if not skip:
                    nt.add(line, f"frontmatter: {key}", i + 2)
                    nt._break()
    section = "body"
    for i, line in enumerate(body.split("\n")):
        head = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if head:
            section = f"body: {head.group(1)}"
            nt._break()
            continue
        nt.add(line, section, body_line + i)  # no break: a paragraph may wrap over lines
    return nt


# ---------------------------------------------------------------------- matching

@dataclass
class SourceText:
    kind: str            # abstract | fulltext | page
    via: str             # openalex | europepmc | crossref | arxiv | pdf | html | xml
    url: str
    text: str
    ref_zone: tuple | None = None
    title_confirmed: bool | None = None
    pages: int | None = None
    unread_pages: list = field(default_factory=list)
    slug: str = ""       # cross mode: the library note this text is filed under


class SourceIndex:
    """A source text with every space and hyphen removed, plus the offsets where its
    tokens start and end. A note run matches when its tokens, glued together, sit in
    that string between a token start and a token end. Glueing is what finds a run
    that the source breaks across lines or with a hyphen."""

    def __init__(self, text: str, ref_zone: tuple | None = None):
        folded = fold(text)
        parts, starts, ends = [], set(), set()
        off = 0
        ref_lo = ref_hi = None
        # fold() can change string length, so the zone is mapped through token counts.
        zone_tokens = None
        if ref_zone:
            zone_tokens = (len(tokenize(text[:ref_zone[0]])), len(tokenize(text[:ref_zone[1]])))
        n = 0
        for m in TOKEN_RE.finditer(folded):
            if zone_tokens and n == zone_tokens[0]:
                ref_lo = off
            t = m.group(0).lower()
            starts.add(off)
            parts.append(t)
            off += len(t)
            ends.add(off)
            n += 1
            if zone_tokens and n == zone_tokens[1]:
                ref_hi = off
        self.compact = "".join(parts)
        self.starts, self.ends = starts, ends
        self.n_tokens = n
        if ref_lo is not None and ref_hi is None:
            ref_hi = off
        self.ref = (ref_lo, ref_hi) if ref_lo is not None else None
        # Token boundaries after end-of-line hyphenation is undone (for the `via` label).
        joined = fold(join_pdf_lines(text))
        b, off2 = [], 0
        for m in TOKEN_RE.finditer(joined):
            b.append(off2)
            off2 += len(m.group(0))
        b.append(off2)
        self.joined_bounds = b if off2 == off else None
        # Text with no spaces between words (a broken PDF text layer): boundaries mean
        # nothing there, so any offset may start or end a run.
        self.loose = n > 50 and off / n > 12
        c = self.compact
        where = range(len(c)) if self.loose else starts
        self.grams = {c[i:i + GRAM] for i in where}

    def occurrences(self, s: str, limit: int = 200):
        pos = self.compact.find(s)
        while pos != -1 and limit:
            yield pos
            limit -= 1
            pos = self.compact.find(s, pos + 1)

    def in_reference_zone(self, s: str) -> bool:
        """True when every occurrence of `s` lies in the reference list."""
        if not self.ref:
            return False
        found = False
        for pos in self.occurrences(s):
            found = True
            if not (self.ref[0] <= pos and pos + len(s) <= self.ref[1]):
                return False
        return found

    def token_exact(self, pos: int, tokens: list[str]) -> bool:
        """True when the source, read as words, holds exactly these tokens at `pos`."""
        if self.joined_bounds is None:
            return True
        want, off = [], pos
        for t in tokens:
            want.append(off)
            off += len(t)
        lo = bisect.bisect_left(self.joined_bounds, pos)
        hi = bisect.bisect_left(self.joined_bounds, off)
        return self.joined_bounds[lo:hi] == want and \
            hi < len(self.joined_bounds) and self.joined_bounds[hi] == off


def find_runs(tokens: list, src: SourceIndex, min_run: int) -> list[tuple[int, int, int]]:
    """Every maximal run of `min_run` or more consecutive note tokens found in the
    source. Returns (first index, last index, offset in the compact source)."""
    n = len(tokens)
    runs: list[tuple[int, int, int]] = []
    if n < min_run or not src.compact:
        return runs
    next_break = [n] * (n + 1)
    for i in range(n - 1, -1, -1):
        next_break[i] = i if tokens[i] is BREAK else next_break[i + 1]
    compact, starts, ends, loose = src.compact, src.starts, src.ends, src.loose
    last_end = -1
    for i in range(n - min_run + 1):
        if next_break[i] < i + min_run:
            continue
        s = "".join(tokens[i:i + min_run])
        if len(s) >= GRAM and s[:GRAM] not in src.grams:
            continue
        best, best_pos = -1, -1
        for pos in src.occurrences(s):
            if not (loose or pos in starts):
                continue
            cur = pos + len(s)
            end_j = i + min_run - 1 if (loose or cur in ends) else -1
            k = i + min_run
            while k < n and tokens[k] is not BREAK and compact.startswith(tokens[k], cur):
                cur += len(tokens[k])
                if loose or cur in ends:
                    end_j = k
                k += 1
            if end_j > best:
                best, best_pos = end_j, pos
        if best > last_end:
            runs.append((i, best, best_pos))
            last_end = best
    return runs


def _longest_common(a: list[str], b: list[str]) -> int:
    """Length of the longest contiguous token run that `a` and `b` share."""
    best = 0
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0] * (len(b) + 1)
        for j, y in enumerate(b, 1):
            if x == y:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best = cur[j]
        prev = cur
    return best


def classify(tokens: list[str], surface: list[str], titles: list[list[str]],
             matched: list[tuple[str, SourceIndex]]) -> str:
    """Class of a shared run: title, numbers, names, reference or prose.

    title      the run sits inside the source title (at most 2 tokens outside it)
    numbers    half or more of the tokens are numbers or statistic labels
    names      a list of proper names, institutions or product names: three or more
               capitalised tokens, the rest numbers and connectors (`and`, `of`,
               `the`, ...), with at most one ordinary word; or a place-and-date
               string (a month name with a day or year)
    reference  every place the run occurs is in the full text's reference list
    prose      anything else: this is the hit
    """
    n = len(tokens)
    for title in titles:
        if not title:
            continue
        common = _longest_common(tokens, title)
        if common == n or (common >= 4 and n - common <= 2):
            return "title"
    numeric = sum(1 for t in tokens if t.isdigit() or t in STAT_LABELS)
    if 2 * numeric >= n:
        return "numbers"
    digits = sum(1 for t in tokens if t.isdigit())
    caps = sum(1 for s in surface if s[:1].isupper())
    conn = sum(1 for s, t in zip(surface, tokens) if t in NAME_CONNECTORS and not s[:1].isupper())
    digitlike = sum(1 for t in tokens if t[:1].isdigit())
    other = n - caps - conn - sum(1 for s, t in zip(surface, tokens)
                                  if t[:1].isdigit() and not s[:1].isupper())
    dated = digits and any(t in MONTHS for t in tokens)
    if other <= 1 and ((caps >= 3 and caps >= digitlike + other + (1 if other else 0))
                       or (dated and 2 * (caps + digitlike) >= n)):
        return "names"
    glued = "".join(tokens)
    if matched and all(kind != "abstract" and idx.in_reference_zone(glued)
                       for kind, idx in matched):
        return "reference"
    return "prose"


def display(tokens: list[str]) -> str:
    """A run as text, cut to DISPLAY_TOKENS so a report never carries a long passage."""
    if len(tokens) <= DISPLAY_TOKENS:
        return " ".join(tokens)
    return " ".join(tokens[:DISPLAY_TOKENS]) + f" ... [+{len(tokens) - DISPLAY_TOKENS} tokens]"


def title_confirmed(title: str, authors: list, compact: str) -> bool:
    """Does the fetched text look like the note's source? True when the title sits in
    it as one string, or 70% of the long title words and the first author's surname do."""
    glued = "".join(tokenize(title))
    if glued and glued in compact:
        return True
    words = {t for t in tokenize(title) if len(t) >= 4}
    if not words:
        return False
    hit = sum(1 for w in words if w in compact)
    surname = ""
    if authors:
        surname = "".join(tokenize(str(authors[0]).split(",")[0]))
    return hit >= 0.7 * len(words) and bool(surname) and surname in compact


def merge_runs(found: list[dict]) -> list[dict]:
    """Keep the maximal runs. A run that lies inside a kept run adds its source to it.
    Each item is {"i", "j", "matched": [(source, index, offset)]}."""
    found.sort(key=lambda r: (r["i"], -r["j"]))
    kept: list[dict] = []
    for r in found:
        for k in kept:
            if k["i"] <= r["i"] and r["j"] <= k["j"]:
                if all(m[0] is not r["matched"][0][0] for m in k["matched"]):
                    k["matched"].append(r["matched"][0])
                break
        else:
            kept.append(r)
    return kept


def run_entry(note: NoteText, r: dict, title_tokens: list[list[str]]) -> dict:
    """The report entry for one kept run: place, length, class and what it matched."""
    toks = note.tokens[r["i"]:r["j"] + 1]
    surf = note.surface[r["i"]:r["j"] + 1]
    cls = classify(toks, surf, title_tokens, [(s.kind, idx) for s, idx, _ in r["matched"]])
    s0, idx0, pos0 = r["matched"][0]
    matched = []
    for s, _, _ in r["matched"]:
        m = {"text": s.kind, "via": s.via, "url": s.url, "title_confirmed": s.title_confirmed}
        if s.slug:
            m["source"] = s.slug
        matched.append(m)
    return {
        "line": note.lines[r["i"]],
        "section": note.sections[r["i"]],
        "tokens": len(toks),
        "run": display(toks),
        "class": cls,
        "matched": matched,
        "found_by": "tokens" if idx0.token_exact(pos0, toks) else "compact",
    }


def check_text(note: NoteText, sources: list[SourceText], titles: list[str],
               min_run: int = DEFAULT_MIN_RUN, indexes: list | None = None) -> dict:
    """Compare one note with its source texts. Returns {"hits", "exempt", "quotes",
    "quote_rule"}; every entry carries only the shared run, never source context.
    `indexes` reuses [(source, SourceIndex)] built by an earlier call."""
    if indexes is None:
        indexes = [(s, SourceIndex(s.text, s.ref_zone)) for s in sources]
    title_tokens = [tokenize(t) for t in titles if t]
    found = []
    for s, idx in indexes:
        for i, j, pos in find_runs(note.tokens, idx, min_run):
            found.append({"i": i, "j": j, "matched": [(s, idx, pos)]})
    hits, exempt = [], []
    for r in merge_runs(found):
        entry = run_entry(note, r, title_tokens)
        (hits if entry["class"] == "prose" else exempt).append(entry)
    # Quote rule.
    quotes = []
    for q in note.quotes:
        if len(q.tokens) < QUOTE_MIN:
            continue
        best = None
        for s, idx in indexes:
            runs = find_runs(q.tokens, idx, QUOTE_MIN)
            if not runs:
                continue
            covered = set()
            for i, j, _ in runs:
                covered.update(range(i, j + 1))
            i, j, _ = max(runs, key=lambda r: r[1] - r[0])
            cls = classify(q.tokens[i:j + 1], q.surface[i:j + 1], title_tokens, [(s.kind, idx)])
            cand = {"covered": len(covered), "i": i, "j": j, "class": cls, "src": s}
            if best is None or (cand["class"] == "prose", cand["covered"]) > \
                    (best["class"] == "prose", best["covered"]):
                best = cand
        if not best or best["class"] != "prose" or 2 * best["covered"] < len(q.tokens):
            continue
        quotes.append({
            "line": q.line, "section": q.section, "words": len(q.tokens),
            "shared_words": best["covered"],
            "run": display(q.tokens[best["i"]:best["j"] + 1]),
            "matched": {"text": best["src"].kind, "via": best["src"].via, "url": best["src"].url},
            "_key": " " + " ".join(q.tokens[best["i"]:best["j"] + 1]) + " ",
        })
    reasons, n_distinct = quote_rule(quotes)
    body_reasons, _ = quote_rule([q for q in quotes if q["section"].startswith("body")])
    for q in quotes:
        q.pop("_key", None)
    return {"hits": hits, "exempt": exempt, "quotes": sorted(quotes, key=lambda q: q["line"]),
            "distinct_quotes": n_distinct, "quote_rule": reasons, "quote_rule_body": body_reasons}


def quote_rule(quotes: list[dict]) -> tuple[list[str], int]:
    """Rule 3 on the matched quotes of one note: at most one quote, under 15 words.
    Two quotes that hold the same source passage (one shared run inside the other)
    count once. A quote is long when 15 or more of its words come from the source."""
    distinct: list[dict] = []
    for q in sorted(quotes, key=lambda q: -len(q["_key"])):
        if not any(q["_key"] in d["_key"] for d in distinct):
            distinct.append(q)
    reasons = []
    if len(distinct) > 1:
        reasons.append(f"{len(distinct)} distinct quoted spans of {QUOTE_MIN} or more words match the source")
    long_q = [q for q in quotes if q["shared_words"] >= QUOTE_MAX]
    if long_q:
        reasons.append(f"a matched quote of {QUOTE_MAX} or more words "
                       f"(longest: {max(q['shared_words'] for q in long_q)})")
    return reasons, len(distinct)


# ------------------------------------------------------------------------- cache

def cache_root(explicit: str | None = None) -> Path:
    """The cache folder. Refuses any path inside the repository (copyright rule 3)."""
    raw = explicit or os.environ.get("CROWD_MIND_CACHE") or "~/.cache/crowd-mind"
    path = Path(raw).expanduser().resolve()
    root = ROOT.resolve()
    if path == root or root in path.parents:
        raise CachePathError(
            f"cache path {path} is inside the repository {root}; "
            "fetched source text must stay outside the repo (set CROWD_MIND_CACHE)")
    return path / "wording"


def _key(s: str) -> str:
    return hashlib.sha1(s.encode("utf-8")).hexdigest()


class Cache:
    def __init__(self, root: Path):
        self.root = root

    def path(self, kind: str, key: str) -> Path:
        return self.root / kind / (_key(key) + ".json")

    def get(self, kind: str, key: str):
        p = self.path(kind, key)
        if not p.exists():
            return None
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    def put(self, kind: str, key: str, value) -> None:
        p = self.path(kind, key)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(f".{os.getpid()}.{threading.get_ident()}.tmp")
        tmp.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
        tmp.replace(p)


# ----------------------------------------------------------------------- network

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):  # every hop goes through Fetcher.get
        return None


@dataclass
class Resp:
    url: str
    status: int | None = None
    ctype: str = ""
    body: bytes = b""
    final_url: str = ""
    error: str = ""
    not_called: bool = False
    location: str = ""


def host_of(url: str) -> str:
    return (urllib.parse.urlsplit(url).hostname or "").lower()


class Fetcher:
    """Polite HTTP client: one request at a time per host, a fixed delay per host,
    redirects followed by hand, and a host dropped for the run once it refuses."""

    def __init__(self, cache: Cache, offline: bool = False, refresh: bool = False,
                 retry_failed: bool = False):
        self.cache = cache
        self.offline = offline
        self.refresh = refresh
        self.retry_failed = retry_failed
        self.opener = urllib.request.build_opener(_NoRedirect())
        self.guard = threading.Lock()
        self.locks: dict[str, threading.Lock] = defaultdict(threading.Lock)
        self.last: dict[str, float] = {}
        self.strikes: Counter = Counter()
        self.errors: Counter = Counter()
        self.blocked: dict[str, str] = {}
        self.calls: Counter = Counter()
        self.dead_redirects: Counter = Counter()
        self.live_redirects: Counter = Counter()
        if not refresh:
            saved = cache.get("state", "blocked-hosts") or {}
            self.blocked.update(saved)

    # -- blocking -----------------------------------------------------------
    def _block(self, host: str, reason: str) -> None:
        with self.guard:
            if host not in self.blocked:
                self.blocked[host] = reason
                print(f"  host dropped: {host} ({reason})", file=sys.stderr)

    def save_state(self) -> None:
        if not self.offline:
            self.cache.put("state", "blocked-hosts",
                           {h: why for h, why in self.blocked.items() if not why.startswith("errors:")})

    def refused(self, host: str, what: str) -> None:
        """Count a 403, 401, 429 or bot check. Two in a row drop the host."""
        with self.guard:
            self.strikes[host] += 1
            n = self.strikes[host]
        if what.startswith("429") or n >= 2:
            self._block(host, f"{what}, {n} in a row")

    # -- one request ----------------------------------------------------------
    def _once(self, url: str) -> Resp:
        host = host_of(url)
        if host in self.blocked:
            return Resp(url, error=f"host not called: dropped earlier ({self.blocked[host]})",
                        not_called=True)
        with self.locks[host]:
            if host in self.blocked:
                return Resp(url, error=f"host not called: dropped earlier ({self.blocked[host]})",
                            not_called=True)
            wait = self.last.get(host, 0) + HOST_DELAY.get(host, DEFAULT_DELAY) - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
            resp = Resp(url, final_url=url)
            try:
                with self.opener.open(req, timeout=TIMEOUT) as r:
                    resp.status = r.status
                    resp.ctype = r.headers.get("Content-Type", "") or ""
                    chunks, size = [], 0
                    deadline = time.monotonic() + 4 * TIMEOUT
                    while True:
                        chunk = r.read(1 << 16)
                        if not chunk:
                            break
                        size += len(chunk)
                        if size > MAX_BYTES:
                            resp.status, resp.error = None, "over the 40 MB cap"
                            chunks = []
                            break
                        if time.monotonic() > deadline:
                            resp.status, resp.error = None, "download too slow (over 240 s)"
                            chunks = []
                            break
                        chunks.append(chunk)
                    resp.body = b"".join(chunks)
            except urllib.error.HTTPError as e:
                resp.status = e.code
                if e.code in (301, 302, 303, 307, 308) and e.headers is not None:
                    resp.location = e.headers.get("Location", "") or ""
                resp.error = "" if resp.location else f"HTTP {e.code}"
            except Exception as e:  # URLError, timeout, reset, bad TLS
                resp.error = re.sub(r"\s+", " ", f"{type(e).__name__}: {e}")[:160]
            finally:
                self.last[host] = time.monotonic()
                self.calls[host] += 1
        if resp.status == 202:  # held for a browser check: not the document
            resp.body, resp.error = b"", "HTTP 202 (request held, likely a browser check)"
        if resp.status in (202, 401, 403, 429):
            self.refused(host, f"{resp.status}")
        elif resp.status is None and re.search(r"Tunnel connection failed: 40[37]", resp.error):
            # The egress proxy does not allow this host. Policy: do not retry.
            self._block(host, "the egress proxy refused the host (" +
                        re.search(r"40[37][^>]*", resp.error).group(0).strip() + ")")
        elif resp.status is None or resp.status >= 500:
            with self.guard:
                self.errors[host] += 1
                n = self.errors[host]
            if n >= 3:  # for this run only: a server fault is not a refusal
                self._block(host, f"errors: {n} in a row, last: {resp.error[:60]}")
        else:
            with self.guard:
                self.errors[host] = 0
                if resp.status != 200:  # a 200 may still be a bot page: the caller judges it
                    self.strikes[host] = 0
        return resp

    def accepted(self, host: str) -> None:
        """The host served real content: its run of refusals is over."""
        with self.guard:
            self.strikes[host] = 0

    def get(self, url: str, judge: bool = False) -> Resp:
        """GET with redirects followed by hand (each hop is throttled and may be refused).
        With `judge` the caller decides whether a 200 is real content (accepted/refused)."""
        if url.startswith("http://"):
            url = "https://" + url[len("http://"):]  # only HTTPS leaves this container
        first, prev = url, ""
        for _ in range(8):
            host = host_of(url)
            resp = self._once(url)
            if prev and prev != host:
                self._redirect_outcome(prev, host, resp.not_called)
            if resp.status in (301, 302, 303, 307, 308) and resp.location:
                prev = host
                url = urllib.parse.urljoin(url, resp.location)
                if url.startswith("http://"):
                    url = "https://" + url[len("http://"):]
                continue
            resp.url, resp.final_url = first, url
            if resp.status == 200 and not judge:
                self.accepted(host)
            return resp
        return Resp(first, final_url=url, error="too many redirects")

    def _redirect_outcome(self, source: str, target: str, dead: bool) -> None:
        """A host that only ever redirects to a dropped host is the same wall: after three
        such hops it is dropped for the run. DOI and handle resolvers are never dropped."""
        if source in RESOLVERS:
            return
        with self.guard:
            if not dead:
                self.live_redirects[source] += 1
                return
            self.dead_redirects[source] += 1
            drop = self.dead_redirects[source] >= 3 and not self.live_redirects[source]
        if drop:
            self._block(source, f"errors: redirects only to the dropped host {target}")

    # -- cached JSON and cached text ---------------------------------------------
    def json(self, kind: str, key: str, url: str, slim=None):
        """(status, parsed JSON or None, error) for an API call, cached by `key`.
        `slim` cuts the reply down to what is kept."""
        if not self.refresh:
            hit = self.cache.get(kind, key)
            if hit is not None and not (self.retry_failed and not self.offline
                                        and hit.get("status") not in (200, 404)):
                return hit.get("status"), hit.get("data"), hit.get("error", "")
        if self.offline:
            return None, None, "offline: not in cache"
        resp = self.get(url)
        data = None
        if resp.status == 200:
            try:
                data = json.loads(resp.body.decode("utf-8", "replace"))
                if slim:
                    data = slim(data)
            except (ValueError, AttributeError, TypeError):
                data, resp.error = None, "response is not the expected JSON"
        if not resp.not_called:
            self.cache.put(kind, key, {"status": resp.status, "data": data, "error": resp.error})
        return resp.status, data, resp.error

    def text(self, url: str) -> dict:
        """Fetch a page or PDF and return its text record (cached, failures too)."""
        if not self.refresh:
            hit = self.cache.get("text", url)
            if hit is not None and not (self.retry_failed and not self.offline
                                        and hit.get("status") not in (200, 401, 403, 404, 410)):
                return hit
        if self.offline:
            return {"url": url, "status": None, "error": "offline: not in cache", "text": ""}
        resp = self.get(url, judge=True)
        rec = {"url": url, "final_url": resp.final_url, "status": resp.status,
               "error": resp.error, "format": None, "text": "", "pages": None,
               "unread_pages": [], "ref_zone": None}
        if resp.not_called:
            return rec
        if resp.status == 200 and resp.body:
            head = resp.body[:2048]
            if b"%PDF" in head[:1024]:
                rec["format"] = "pdf"
                raw, err = pdf_to_text(resp.body, self.cache.root)
                if err:
                    rec["error"] = err
                else:
                    rec["pages"], rec["unread_pages"] = pdf_page_report(raw)
                    zone = find_reference_zone(raw)
                    rec["text"], rec["ref_zone"] = raw, list(zone) if zone else None
                    if (rec["pages"] and len(rec["unread_pages"]) == rec["pages"]) \
                            or len(tokenize(raw)) < 200:
                        rec["error"] = f"PDF has almost no text layer ({rec['pages']} pages): unread"
                        rec["text"] = ""
            else:
                charset = "utf-8"
                m = re.search(r"charset=([\w-]+)", resp.ctype, re.I)
                if m:
                    charset = m.group(1)
                try:
                    markup = resp.body.decode(charset, "replace")
                except LookupError:
                    markup = resp.body.decode("utf-8", "replace")
                if "fullTextXML" in url or "efetch.fcgi" in url or (
                        b"<article" in head and b"<html" not in head.lower()):
                    rec["format"] = "xml"
                    text, zone = jats_to_text(markup)
                    if "<body" not in markup:
                        rec["error"], text, zone = "XML holds no body (full text not released)", "", None
                else:
                    rec["format"] = "html" if b"<" in head else "text"
                    text = html_to_text(markup) if rec["format"] == "html" else markup
                    zone = find_reference_zone(text)
                    if looks_like_bot_check(text):
                        self.refused(host_of(resp.final_url), "bot check")
                        rec["error"], text, zone = "bot check or access page instead of the text", "", None
                    elif len(tokenize(text)) < 50:
                        # A script-only page where a document was expected is a browser check.
                        self.refused(host_of(resp.final_url), "script-only page")
                        rec["error"], text, zone = "page has almost no text (script-only page)", "", None
                rec["text"], rec["ref_zone"] = text, list(zone) if zone else None
        elif resp.status == 200:
            rec["error"] = rec["error"] or "empty response"
        if rec["text"]:
            self.accepted(host_of(resp.final_url))
        self.cache.put("text", url, rec)
        return rec


def pdf_to_text(data: bytes, cache_dir: Path) -> tuple[str, str]:
    """Run `pdftotext` on PDF bytes. Returns (text with form feeds between pages, error)."""
    tmp_dir = cache_dir / "tmp"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(suffix=".pdf", dir=tmp_dir)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        out = subprocess.run(["pdftotext", "-enc", "UTF-8", name, "-"],
                             capture_output=True, timeout=240)
        if out.returncode != 0:
            return "", "pdftotext failed: " + out.stderr.decode("utf-8", "replace")[:120].strip()
        return out.stdout.decode("utf-8", "replace"), ""
    except FileNotFoundError:
        return "", "pdftotext is not installed"
    except subprocess.TimeoutExpired:
        return "", "pdftotext timed out"
    finally:
        try:
            os.unlink(name)
        except OSError:
            pass


# ------------------------------------------------------------- ids and metadata

DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"'<>]+", re.I)
ARXIV_RE = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/|id_list=|10\.48550/arxiv\.)"
                      r"(\d{4}\.\d{4,5}|[a-z-]+(?:\.[a-z]{2})?/\d{7})", re.I)
PMC_RE = re.compile(r"\bPMC\d{4,9}\b", re.I)
HTTP_RE = re.compile(r"https?://[^\s\"'<>]+")


def clean_doi(raw: str) -> str:
    return raw.rstrip(".,;)]").lower()


def extract_ids(meta: dict) -> dict:
    """DOI, arXiv id, PMC ids and page URLs named in `doi_or_url` and `verified_via`."""
    d = urllib.parse.unquote(str(meta.get("doi_or_url") or ""))
    v = urllib.parse.unquote(str(meta.get("verified_via") or ""))
    doi = ""
    m = DOI_RE.search(d)
    if re.fullmatch(r"10\.\d{4,9}/\S+", d.strip()):
        doi = d.strip().lower()  # the field is the DOI itself, odd characters and all
    elif m:
        doi = clean_doi(m.group(0))
    else:
        m = DOI_RE.search(v)
        if m:
            doi = clean_doi(re.split(r"[?&]", m.group(0))[0])
    arxiv = ""
    for field_text in (d, v):
        m = ARXIV_RE.search(field_text)
        if m:
            arxiv = m.group(1).lower()
            break
    pmc = sorted({x.upper() for x in PMC_RE.findall(d + " " + v)})
    urls = []
    for raw in (str(meta.get("doi_or_url") or ""), str(meta.get("verified_via") or "")):
        for u in HTTP_RE.findall(raw):
            u = u.rstrip(".,;)")
            if u not in urls:
                urls.append(u)
    return {"doi": doi, "arxiv": arxiv, "pmc": pmc, "urls": urls}


OPENALEX_SELECT = "doi,title,abstract_inverted_index,open_access,best_oa_location,ids"


def _oa_doi(rec: dict) -> str:
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", str(rec.get("doi") or ""), flags=re.I).lower()


def load_openalex(fetcher: Fetcher, dois: list[str], log=None) -> dict[str, dict]:
    """OpenAlex records by DOI: 50 per call, then one call for each DOI the batch
    did not return. Result: {doi: {"status", "data", "error"}}."""
    out: dict[str, dict] = {}
    need = []
    for doi in dois:
        hit = None if fetcher.refresh else fetcher.cache.get("openalex", doi)
        if hit is not None:
            out[doi] = hit
        else:
            need.append(doi)
    if fetcher.offline:
        for doi in need:
            out[doi] = {"status": None, "data": None, "error": "offline: not in cache"}
        return out
    batchable = [d for d in need if not re.search(r"[,|\s]", d)]
    for i in range(0, len(batchable), 50):
        chunk = batchable[i:i + 50]
        url = ("https://api.openalex.org/works?filter=doi:"
               + "|".join(urllib.parse.quote(d, safe="/:") for d in chunk)
               + f"&per-page=50&select={OPENALEX_SELECT}")
        resp = fetcher.get(url)
        if log:
            log(f"  openalex batch {i // 50 + 1}: {resp.status} {resp.error}")
        if resp.status != 200:
            continue
        try:
            results = json.loads(resp.body.decode("utf-8", "replace")).get("results", [])
        except ValueError:
            continue
        for rec in results:
            doi = _oa_doi(rec)
            if doi in chunk and doi not in out:
                out[doi] = {"status": 200, "data": rec, "error": ""}
                fetcher.cache.put("openalex", doi, out[doi])
    for doi in need:
        if doi in out:
            continue
        url = ("https://api.openalex.org/works/doi:" + urllib.parse.quote(doi, safe="/:")
               + f"?select={OPENALEX_SELECT}")
        resp = fetcher.get(url)
        data = None
        if resp.status == 200:
            try:
                data = json.loads(resp.body.decode("utf-8", "replace"))
            except ValueError:
                resp.error = "response is not JSON"
        out[doi] = {"status": resp.status, "data": data,
                    "error": resp.error or ("" if data else f"HTTP {resp.status}")}
        if not resp.not_called:
            fetcher.cache.put("openalex", doi, out[doi])
    return out


EPMC_FIELDS = ("doi", "pmcid", "pmid", "isOpenAccess", "inEPMC", "title", "abstractText", "source")


def load_europepmc(fetcher: Fetcher, dois: list[str], log=None) -> dict[str, dict]:
    """Europe PMC core records by DOI, 20 per search call."""
    out: dict[str, dict] = {}
    need = []
    for doi in dois:
        hit = None if fetcher.refresh else fetcher.cache.get("europepmc", doi)
        if hit is not None:
            out[doi] = hit
        else:
            need.append(doi)
    if fetcher.offline:
        for doi in need:
            out[doi] = {"status": None, "data": None, "error": "offline: not in cache"}
        return out
    need = [d for d in need if '"' not in d]
    for i in range(0, len(need), 20):
        chunk = need[i:i + 20]
        query = " OR ".join(f'DOI:"{d}"' for d in chunk)
        url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="
               + urllib.parse.quote(query, safe="") + "&resultType=core&format=json&pageSize=100")
        resp = fetcher.get(url)
        if log:
            log(f"  europepmc batch {i // 20 + 1}: {resp.status} {resp.error}")
        if resp.status != 200:
            for d in chunk:
                out[d] = {"status": resp.status, "data": None, "error": resp.error or f"HTTP {resp.status}"}
            continue
        try:
            results = json.loads(resp.body.decode("utf-8", "replace"))["resultList"]["result"]
        except (ValueError, KeyError):
            results = []
        found: dict[str, dict] = {}
        for rec in results:
            doi = str(rec.get("doi") or "").lower()
            slim = {k: rec.get(k) for k in EPMC_FIELDS}
            if doi in chunk and (doi not in found or (slim.get("pmcid") and not found[doi].get("pmcid"))):
                found[doi] = slim
        for d in chunk:
            out[d] = {"status": 200, "data": found.get(d), "error": ""}
            fetcher.cache.put("europepmc", d, out[d])
    return out


def load_arxiv(fetcher: Fetcher, ids: list[str], log=None) -> dict[str, dict]:
    """arXiv API records (title and summary) by id, 20 per call."""
    out: dict[str, dict] = {}
    need = []
    for a in ids:
        hit = None if fetcher.refresh else fetcher.cache.get("arxiv", a)
        if hit is not None:
            out[a] = hit
        else:
            need.append(a)
    if fetcher.offline:
        for a in need:
            out[a] = {"status": None, "data": None, "error": "offline: not in cache"}
        return out
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for i in range(0, len(need), 20):
        chunk = need[i:i + 20]
        url = ("https://export.arxiv.org/api/query?id_list=" + ",".join(chunk)
               + f"&max_results={len(chunk)}")
        resp = fetcher.get(url)
        if log:
            log(f"  arxiv batch {i // 20 + 1}: {resp.status} {resp.error}")
        found: dict[str, dict] = {}
        if resp.status == 200:
            try:
                feed = ET.fromstring(resp.body)
                for e in feed.findall("a:entry", ns):
                    eid = re.sub(r"^.*/abs/", "", e.findtext("a:id", "", ns))
                    eid = re.sub(r"v\d+$", "", eid).lower()
                    found[eid] = {"title": " ".join((e.findtext("a:title", "", ns) or "").split()),
                                  "summary": " ".join((e.findtext("a:summary", "", ns) or "").split())}
            except ET.ParseError:
                resp.error = "arXiv feed did not parse"
        for a in chunk:
            out[a] = {"status": resp.status, "data": found.get(a),
                      "error": resp.error or ("" if a in found else "not in the arXiv reply")}
            if not resp.not_called:
                fetcher.cache.put("arxiv", a, out[a])
    return out


def crossref_abstract(fetcher: Fetcher, doi: str) -> tuple[str, str, int | None, str]:
    """(abstract, url, status, error) from Crossref."""
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/:")
    status, data, error = fetcher.json(
        "crossref", doi, url,
        slim=lambda d: {"title": (d.get("message") or {}).get("title"),
                        "abstract": (d.get("message") or {}).get("abstract")})
    text = strip_tags(str((data or {}).get("abstract") or ""))
    return text, url, status, error


# ------------------------------------------------------------------ note pipeline

@dataclass
class Job:
    slug: str
    path: Path
    rel: str
    title: str
    authors: list
    ids: dict
    sources: list = field(default_factory=list)       # SourceText
    failures: list = field(default_factory=list)      # {"url", "status", "error", "what"}
    openalex_title: str = ""
    candidates: list = field(default_factory=list)    # [(url, what)]


def rel_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return str(path)


def collect_jobs(folder: Path, slugs: list[str] | None) -> list[Job]:
    jobs = []
    for p in sorted(folder.rglob("*.md")):
        note = parse(p)
        if note.meta.get("type") != "source-note":
            continue
        if slugs and note.slug not in slugs:
            continue
        authors = note.meta.get("authors") or []
        jobs.append(Job(slug=note.slug, path=p, rel=rel_path(p),
                        title=str(note.meta.get("title") or ""),
                        authors=authors if isinstance(authors, list) else [authors],
                        ids=extract_ids(note.meta)))
    return jobs


def _fail(job: Job, what: str, url: str, status, error: str) -> None:
    job.failures.append({"what": what, "url": url, "status": status, "error": error})


def gather_abstracts(jobs: list[Job], fetcher: Fetcher, log) -> None:
    """Fill job.sources with abstracts and job.candidates with open full-text URLs."""
    dois = sorted({j.ids["doi"] for j in jobs if j.ids["doi"]})
    arxiv_ids = sorted({j.ids["arxiv"] for j in jobs if j.ids["arxiv"]})
    log(f"OpenAlex: {len(dois)} DOIs")
    oa = load_openalex(fetcher, dois, log)
    log(f"Europe PMC: {len(dois)} DOIs")
    epmc = load_europepmc(fetcher, dois, log)
    log(f"arXiv API: {len(arxiv_ids)} ids")
    ax = load_arxiv(fetcher, arxiv_ids, log)
    n_crossref = 0
    for job in jobs:
        doi, arxiv = job.ids["doi"], job.ids["arxiv"]
        cands: list[tuple[str, str]] = []
        pmc = list(job.ids["pmc"])
        if doi:
            rec = oa.get(doi) or {}
            data = rec.get("data")
            oa_url = "https://api.openalex.org/works/doi:" + doi
            if data:
                job.openalex_title = str(data.get("title") or "")
                text = rebuild_abstract(data.get("abstract_inverted_index"))
                if len(tokenize(text)) >= 20:
                    job.sources.append(SourceText("abstract", "openalex", oa_url, text))
                else:
                    _fail(job, "abstract", oa_url, 200, "OpenAlex record has no abstract")
                pmcid = str((data.get("ids") or {}).get("pmcid") or "")
                m = re.search(r"(\d{4,9})/?$", pmcid)
                if m:
                    pmc.append("PMC" + m.group(1))
            else:
                _fail(job, "abstract", oa_url, rec.get("status"), rec.get("error") or "no OpenAlex record")
            erec = epmc.get(doi) or {}
            edata = erec.get("data")
            e_url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="
                     + urllib.parse.quote(f'DOI:"{doi}"', safe="") + "&resultType=core&format=json")
            if edata:
                text = strip_tags(str(edata.get("abstractText") or ""))
                glued = "".join(tokenize(text))
                same = any(glued in "".join(tokenize(s.text)) for s in job.sources)
                if len(tokenize(text)) >= 20 and not same:  # skip a copy of the OpenAlex abstract
                    job.sources.append(SourceText("abstract", "europepmc", e_url, text))
                if edata.get("pmcid") and edata.get("isOpenAccess") == "Y":
                    cands.append((f"https://www.ebi.ac.uk/europepmc/webservices/rest/"
                                  f"{edata['pmcid']}/fullTextXML", "Europe PMC full text"))
                # Europe PMC has ruled on this PMC id (open or not): do not try it again below.
                pmc = [x for x in pmc if x != edata.get("pmcid")]
            elif erec.get("status") != 200:
                _fail(job, "abstract", e_url, erec.get("status"), erec.get("error") or "no Europe PMC reply")
            if not any(s.kind == "abstract" for s in job.sources):
                text, c_url, status, error = crossref_abstract(fetcher, doi)
                n_crossref += 1
                if len(tokenize(text)) >= 20:
                    job.sources.append(SourceText("abstract", "crossref", c_url, text))
                else:
                    _fail(job, "abstract", c_url, status, error or "Crossref record has no abstract")
        for pid in pmc:  # a PMC id named in the note or by OpenAlex: open only if Europe PMC serves it
            url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pid}/fullTextXML"
            if all(url != c[0] for c in cands):
                cands.append((url, "Europe PMC full text"))
        if arxiv:
            arec = ax.get(arxiv) or {}
            a_url = "https://export.arxiv.org/api/query?id_list=" + arxiv
            if arec.get("data") and len(tokenize(arec["data"].get("summary", ""))) >= 20:
                job.sources.append(SourceText("abstract", "arxiv", a_url, arec["data"]["summary"]))
            else:
                _fail(job, "abstract", a_url, arec.get("status"), arec.get("error") or "no arXiv summary")
            cands.append((f"https://arxiv.org/pdf/{arxiv}", "arXiv PDF"))
        if doi:
            data = (oa.get(doi) or {}).get("data") or {}
            best = data.get("best_oa_location") or {}
            for url, what in ((best.get("pdf_url"), "OpenAlex pdf_url"),
                              ((data.get("open_access") or {}).get("oa_url"), "OpenAlex oa_url")):
                if url and all(url != c[0] for c in cands):
                    cands.append((url, what))
        else:
            for url in job.ids["urls"]:
                if host_of(url) in API_HOSTS or "arxiv.org/abs/" in url:
                    continue
                if all(url != c[0] for c in cands):
                    cands.append((url, "note URL"))
        job.candidates = cands
    log(f"Crossref fallback calls: {n_crossref}")


def with_pmc_fallback(cands: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """After each Europe PMC full-text URL, add the same open-access article on the
    NCBI E-utilities API. It is tried only when Europe PMC does not return the text."""
    out = []
    for url, what in cands:
        out.append((url, what))
        m = re.search(r"/rest/PMC(\d+)/fullTextXML$", url)
        if m:
            out.append(("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id="
                        + m.group(1) + "&retmode=xml", "NCBI PMC efetch"))
    return out


def gather_fulltext(job: Job, fetcher: Fetcher) -> None:
    """Try each open copy until one full text is read. When the cache already holds a
    confirmed full text for a later copy, the earlier ones are read from the cache only."""
    cands = with_pmc_fallback(job.candidates)
    known = None
    if not (fetcher.refresh or fetcher.retry_failed):
        for k, (url, _) in enumerate(cands):
            rec = fetcher.cache.get("text", url)
            if rec and rec.get("text") and _as_source(job, rec, url)[1]:
                known = k
                break
    for k, (url, what) in enumerate(cands):
        if known is not None and k != known:
            rec = fetcher.cache.get("text", url)
            if rec is None:
                continue
        else:
            rec = fetcher.text(url)
        text = rec.get("text") or ""
        if not text:
            _fail(job, what, url, rec.get("status"),
                  rec.get("error") or (f"HTTP {rec.get('status')}" if rec.get("status") != 200 else "no text"))
            continue
        src, done = _as_source(job, rec, url)
        job.sources.append(src)
        if done:
            break


def _as_source(job: Job, rec: dict, url: str) -> tuple[SourceText, bool]:
    """A cached text record as a SourceText, and whether it is a confirmed full text."""
    text = rec.get("text") or ""
    fmt = rec.get("format") or "html"
    n = len(tokenize(text))
    kind = "fulltext" if fmt in ("pdf", "xml") or n >= FULLTEXT_HTML_TOKENS else "page"
    zone = tuple(rec["ref_zone"]) if rec.get("ref_zone") else None
    src = SourceText(kind, fmt, rec.get("final_url") or url, text, zone,
                     pages=rec.get("pages"), unread_pages=rec.get("unread_pages") or [])
    compact = "".join(tokenize(text))
    src.title_confirmed = title_confirmed(job.title, job.authors, compact) or (
        bool(job.openalex_title) and title_confirmed(job.openalex_title, job.authors, compact))
    return src, kind == "fulltext" and bool(src.title_confirmed)


def titles_differ(a: str, b: str) -> bool:
    """True when two titles share less than half of their long words."""
    ta = {t for t in tokenize(a) if len(t) >= 4}
    tb = {t for t in tokenize(b) if len(t) >= 4}
    if not ta or not tb:
        return False
    return len(ta & tb) < 0.5 * min(len(ta), len(tb))


def check_job(job: Job, min_run: int, count_also: int | None) -> dict:
    note = read_note_text(job.path.read_text(encoding="utf-8"))
    titles = [job.title, job.openalex_title]
    indexes = [(s, SourceIndex(s.text, s.ref_zone)) for s in job.sources]
    res = check_text(note, job.sources, titles, min_run, indexes)
    out = {
        "path": job.rel,
        "doi": job.ids["doi"], "arxiv": job.ids["arxiv"],
        "texts": [{"text": s.kind, "via": s.via, "url": s.url, "tokens": len(tokenize(s.text)),
                   "title_confirmed": s.title_confirmed, "pages": s.pages,
                   "unread_pages": s.unread_pages} for s in job.sources],
        "has_abstract": any(s.kind == "abstract" for s in job.sources),
        "has_fulltext": any(s.kind == "fulltext" for s in job.sources),
        "has_page": any(s.kind == "page" for s in job.sources),
        "failures": job.failures,
        "hits": res["hits"], "exempt": res["exempt"], "quotes": res["quotes"],
        "distinct_quotes": res["distinct_quotes"], "quote_rule": res["quote_rule"],
        "quote_rule_body": res["quote_rule_body"],
    }
    if job.ids["doi"] and job.openalex_title and titles_differ(job.title, job.openalex_title):
        out["openalex_title_differs"] = True
    if count_also:
        alt = check_text(note, job.sources, titles, count_also, indexes)
        out["alt_hits"] = len(alt["hits"])
    return out


# ------------------------------------------------------------------------ report

def summarise(results: dict[str, dict], fetcher: Fetcher | None, min_run: int,
              count_also: int | None) -> dict:
    vals = list(results.values())
    hits = [h for r in vals for h in r["hits"]]
    exempt = Counter(e["class"] for r in vals for e in r["exempt"])
    fail_hosts: Counter = Counter()
    for r in vals:
        for f in r["failures"]:
            fail_hosts[f"{host_of(f['url'])} | {f['status']} | {f['error'][:60]}"] += 1
    counts = {
        "notes_scanned": len(vals),
        "notes_with_abstract": sum(r["has_abstract"] for r in vals),
        "notes_with_fulltext": sum(r["has_fulltext"] for r in vals),
        "notes_with_fulltext_title_unconfirmed": sum(
            1 for r in vals if r["has_fulltext"] and not any(
                t["text"] == "fulltext" and t["title_confirmed"] for t in r["texts"])),
        "notes_with_neither": sum(
            1 for r in vals if not r["has_abstract"] and not r["has_fulltext"]),
        "notes_with_neither_but_short_page": sum(
            1 for r in vals if r["has_page"] and not r["has_fulltext"] and not r["has_abstract"]),
        "notes_with_prose_hits": sum(1 for r in vals if r["hits"]),
        "prose_hits": len(hits),
        "prose_hits_in_body": sum(1 for h in hits if h["section"].startswith("body")),
        "prose_hits_in_frontmatter": sum(1 for h in hits if h["section"].startswith("frontmatter")),
        "prose_hits_abstract": sum(1 for h in hits if any(m["text"] == "abstract" for m in h["matched"])),
        "prose_hits_fulltext_only": sum(
            1 for h in hits if all(m["text"] != "abstract" for m in h["matched"])),
        "exempt_runs": dict(sorted(exempt.items())),
        "quote_rule_hits": sum(1 for r in vals if r["quote_rule"]),
        "quote_rule_hits_from_body_quotes_alone": sum(1 for r in vals if r["quote_rule_body"]),
        "notes_with_unread_pdf_pages": sum(
            1 for r in vals if any(t["unread_pages"] for t in r["texts"])),
        "openalex_title_differs": sum(1 for r in vals if r.get("openalex_title_differs")),
        "min_run": min_run,
    }
    if count_also:
        counts[f"notes_with_prose_hits_at_{count_also}"] = sum(1 for r in vals if r.get("alt_hits"))
        counts[f"prose_hits_at_{count_also}"] = sum(r.get("alt_hits", 0) for r in vals)
    fields = Counter(h["section"].split(": ", 1)[1].rsplit(" > ", 1)[-1]
                     for h in hits if h["section"].startswith("frontmatter"))
    counts["frontmatter_hits_by_field"] = dict(fields.most_common())
    return {"counts": counts, "failures_by_host": dict(fail_hosts.most_common()),
            "hosts_blocked": dict(sorted(fetcher.blocked.items())) if fetcher else {},
            "requests_by_host": dict(fetcher.calls.most_common()) if fetcher else {}}


def _cell(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def _matched(entry_matched) -> str:
    names = {"abstract": "abstract", "fulltext": "full text", "page": "open page"}
    parts = []
    for m in entry_matched if isinstance(entry_matched, list) else [entry_matched]:
        flag = "" if m.get("title_confirmed", True) is not False else " (title not confirmed)"
        parts.append(f"{names.get(m['text'], m['text'])}{flag}: {m['url']}")
    return "; ".join(parts)


def render_markdown(results: dict[str, dict], summary: dict, date: str, command: str) -> str:
    c = summary["counts"]
    n = c["min_run"]
    L = ["# Wording check: token runs a source note shares with its source", ""]
    L += [f"- Date: {date}", f"- Command: `{command}`",
          f"- Minimum run: {n} tokens",
          f"- Notes scanned: {c['notes_scanned']}",
          f"- Notes with an abstract: {c['notes_with_abstract']}",
          f"- Notes with a full text: {c['notes_with_fulltext']} "
          f"(title not confirmed in the text: {c['notes_with_fulltext_title_unconfirmed']})",
          f"- Notes with neither abstract nor full text: {c['notes_with_neither']} "
          f"(a short open page was compared for {c['notes_with_neither_but_short_page']} of them)",
          f"- Notes with prose hits: {c['notes_with_prose_hits']}",
          f"- Prose hits: {c['prose_hits']} (body {c['prose_hits_in_body']}, frontmatter "
          f"{c['prose_hits_in_frontmatter']}; shared with an abstract {c['prose_hits_abstract']}, "
          f"with a full text or page only {c['prose_hits_fulltext_only']})",
          "- Frontmatter hits by field: " + (", ".join(
              f"`{k}` {v}" for k, v in c["frontmatter_hits_by_field"].items()) or "none"),
          "- Exempt runs: " + (", ".join(f"{k} {v}" for k, v in c["exempt_runs"].items()) or "none"),
          f"- Quote-rule hits (notes): {c['quote_rule_hits']} "
          f"({c['quote_rule_hits_from_body_quotes_alone']} of them from body quotes alone; the rest "
          "need the quotes in frontmatter change records to break the rule)",
          f"- Notes whose PDF has unread pages (no text layer): {c['notes_with_unread_pdf_pages']}",
          f"- Notes whose OpenAlex title differs from the note title: {c['openalex_title_differs']}"]
    for k, v in c.items():
        if k.startswith("notes_with_prose_hits_at_"):
            m = k.rsplit("_", 1)[1]
            L.append(f"- At {m} tokens: {v} notes with prose hits, {c[f'prose_hits_at_{m}']} prose hits")
    blocked = summary["hosts_blocked"]
    L.append(f"- Hosts dropped after a refusal: {len(blocked)}")
    L += ["", "## How to read this",
          "A hit is a maximal run of consecutive tokens (lower-case letters and digits) that the "
          "note shares with its source's abstract or open full text. Quoted spans, URLs and "
          "wikilinks are taken out of the note first. A frontmatter section is the key path of "
          "the value, for example `frontmatter: review > checks`; the quote marks YAML puts "
          "around a whole value are syntax, not a quotation. `found by: compact` means the run shows "
          "only when spaces and hyphens are ignored (a line break or a hyphen splits it in the "
          f"source). Runs are cut to {DISPLAY_TOKENS} tokens. No source text is stored here.",
          "Only `prose` runs are hits. `title`, `numbers`, `names` and `reference` runs are "
          "listed as exempt further down. A note with no text is unchecked, not clean.", ""]
    L += ["## Prose hits", ""]
    any_hit = False
    for slug in sorted(results):
        r = results[slug]
        if not r["hits"]:
            continue
        any_hit = True
        L += [f"### {r['path']} ({len(r['hits'])})", "",
              "| line | section | tokens | shared run | found by | matched |",
              "|---|---|---|---|---|---|"]
        for h in r["hits"]:
            L.append(f"| {h['line']} | {_cell(h['section'])} | {h['tokens']} | {_cell(h['run'])} | "
                     f"{h['found_by']} | {_cell(_matched(h['matched']))} |")
        L.append("")
    if not any_hit:
        L += ["None.", ""]
    L += ["## Quote-rule hits", "",
          f"Rule 3: at most one quote per source, under {QUOTE_MAX} words. Listed: notes with more "
          f"than one distinct matched quote of {QUOTE_MIN} or more words, or a quote with "
          f"{QUOTE_MAX} or more words from the source. A quote matches when half or more of its "
          "words sit in runs shared with the source. Two quotes of the same passage count once.", ""]
    any_q = False
    for slug in sorted(results):
        r = results[slug]
        if not r["quote_rule"]:
            continue
        any_q = True
        where = "body quotes alone break the rule" if r["quote_rule_body"] else \
            "the rule breaks only when frontmatter quotes are counted"
        L += [f"### {r['path']}", "", "Why: " + "; ".join(r["quote_rule"]) + f" ({where}).", "",
              "| line | section | quote words | shared words | longest shared run | matched |",
              "|---|---|---|---|---|---|"]
        for q in r["quotes"]:
            L.append(f"| {q['line']} | {_cell(q['section'])} | {q['words']} | {q['shared_words']} | "
                     f"{_cell(q['run'])} | {_cell(_matched(q['matched']))} |")
        L.append("")
    if not any_q:
        L += ["None.", ""]
    L += ["## Exempt runs", "",
          "| note | line | section | class | tokens | shared run | matched |", "|---|---|---|---|---|---|---|"]
    for slug in sorted(results):
        r = results[slug]
        for e in r["exempt"]:
            texts = ", ".join(sorted({m["text"] for m in e["matched"]}))
            L.append(f"| {r['path']} | {e['line']} | {_cell(e['section'])} | {e['class']} | "
                     f"{e['tokens']} | {_cell(e['run'])} | {texts} |")
    L += ["", "## Notes with neither abstract nor full text (unchecked)", ""]
    none = [results[s]["path"] + (" (short open page compared)" if results[s]["has_page"] else "")
            for s in sorted(results)
            if not results[s]["has_abstract"] and not results[s]["has_fulltext"]]
    L += [f"- {p}" for p in none] or ["None."]
    L += ["", "## Notes with a full text but no abstract", ""]
    fo = [results[s]["path"] for s in sorted(results)
          if results[s]["has_fulltext"] and not results[s]["has_abstract"]]
    L += [f"- {p}" for p in fo] or ["None."]
    L += ["", "## PDFs with unread pages", "",
          "Pages with almost no text layer. They were not compared; read them by eye.", ""]
    rows = []
    for slug in sorted(results):
        for t in results[slug]["texts"]:
            if t["unread_pages"]:
                pages = ", ".join(str(p) for p in t["unread_pages"][:30])
                more = "" if len(t["unread_pages"]) <= 30 else f" and {len(t['unread_pages']) - 30} more"
                rows.append(f"- {results[slug]['path']}: pages {pages}{more} of {t['pages']} ({t['url']})")
    L += rows or ["None."]
    L += ["", "## Full texts whose title was not confirmed", "",
          "The fetched text does not carry the note's title. It was still compared.", ""]
    rows = [f"- {results[s]['path']}: {t['url']}" for s in sorted(results)
            for t in results[s]["texts"] if t["text"] != "abstract" and t["title_confirmed"] is False]
    L += rows or ["None."]
    L += ["", "## OpenAlex title differs from the note title", "",
          "The DOI resolves on OpenAlex to a title that shares under half of its long words with "
          "the note's title. Check the DOI before trusting the abstract comparison.", ""]
    rows = [f"- {results[s]['path']} ({results[s]['doi']})" for s in sorted(results)
            if results[s].get("openalex_title_differs")]
    L += rows or ["None."]
    L += ["", "## Hosts dropped after a refusal", "",
          "Two refusals in a row (401, 403 or a bot check), one 429, a proxy refusal or three "
          "network errors. The host was not called again.", ""]
    L += [f"- {h}: {why}" for h, why in blocked.items()] or ["None."]
    L += ["", "## Fetch failures (host | status | error: count)", ""]
    L += [f"- {k}: {v}" for k, v in summary["failures_by_host"].items()] or ["None."]
    L.append("")
    return "\n".join(L)


# -------------------------------------------------------------------- cross mode

CROSS_SKIP_PREFIXES = ("library/open-texts/",)  # openly licensed full texts, kept on purpose
TITLE_GRAM = 4        # a library title enters the title test when it shares 4 tokens with a run
MATCHED_SHOWN = 6     # a run found in many sources lists this many of them


@dataclass
class CrossSource:
    """One source text in the cross index, with the note it is filed under."""
    slug: str
    doi: str
    src: SourceText
    titles: list = field(default_factory=list)
    shingled: bool = True
    digest: str = ""


@dataclass
class Target:
    """One file to scan. `own` is true for a source note: texts filed under its slug or
    its DOI are its own source and belong to the plain mode, not to this one."""
    rel: str
    folder: str
    slug: str
    note: NoteText
    doi: str = ""
    own: bool = False
    links: set = field(default_factory=set)
    titles: list = field(default_factory=list)


class _Verdict:
    """What a SourceIndex said about one run, kept after the index is released. It
    answers the two questions classify() and run_entry() ask of an index."""
    __slots__ = ("glued", "in_ref", "exact")

    def __init__(self, glued: str, in_ref: bool, exact: bool):
        self.glued, self.in_ref, self.exact = glued, in_ref, exact

    def in_reference_zone(self, s: str) -> bool:
        return self.in_ref and s == self.glued

    def token_exact(self, pos: int, tokens: list[str]) -> bool:
        return self.exact


def _shingle(tokens: list[str]) -> int:
    return hash("\x00".join(tokens))


def note_shingles(tokens: list, n: int) -> set[int]:
    """Every `n`-token shingle of a token stream. No shingle crosses a BREAK."""
    out: set[int] = set()
    start = 0
    for i in range(len(tokens) + 1):
        if i == len(tokens) or tokens[i] is BREAK:
            for k in range(start, i - n + 1):
                out.add(_shingle(tokens[k:k + n]))
            start = i + 1
    return out


class CrossIndex:
    """One index of `n`-token shingles over many source texts: shingle -> the sources
    that hold it. With `wanted` (the shingles of the files to scan) only those are
    stored, so the index stays small however much full text is read. Source tokens are
    read after end-of-line hyphenation is undone."""

    def __init__(self, n: int = DEFAULT_MIN_RUN, wanted: set | None = None):
        self.n = n
        self.wanted = wanted
        self.sources: list[CrossSource] = []
        self.by_shingle: dict[int, list[int]] = {}
        self.by_slug: dict[str, list[int]] = defaultdict(list)
        self.by_doi: dict[str, list[int]] = defaultdict(list)
        self.titles: list[list[str]] = []
        self.title_grams: dict[int, set[int]] = defaultdict(set)
        self._seen_titles: set[str] = set()
        self.shingles_read = 0

    def add(self, cs: CrossSource) -> int:
        sid = len(self.sources)
        cs.src.slug = cs.slug
        toks = tokenize(join_pdf_lines(cs.src.text))
        cs.digest = hashlib.sha1(" ".join(toks).encode("utf-8")).hexdigest()
        self.sources.append(cs)
        self.by_slug[cs.slug].append(sid)
        if cs.doi:
            self.by_doi[cs.doi].append(sid)
        for t in cs.titles:
            self.add_title(t)
        if not cs.shingled:
            return sid
        n, wanted, table = self.n, self.wanted, self.by_shingle
        for k in range(len(toks) - n + 1):
            h = _shingle(toks[k:k + n])
            if wanted is not None and h not in wanted:
                continue
            ids = table.get(h)
            if ids is None:
                table[h] = [sid]
            elif ids[-1] != sid:
                ids.append(sid)
        self.shingles_read += max(0, len(toks) - n + 1)
        return sid

    def add_title(self, title: str) -> None:
        """A library title: a run that sits inside it is a `title` run, whoever holds it."""
        toks = tokenize(title or "")
        key = " ".join(toks)
        if len(toks) < TITLE_GRAM or key in self._seen_titles:
            return
        self._seen_titles.add(key)
        self.titles.append(toks)
        for k in range(len(toks) - TITLE_GRAM + 1):
            self.title_grams[_shingle(toks[k:k + TITLE_GRAM])].add(len(self.titles) - 1)

    def titles_near(self, tokens: list[str]) -> list[list[str]]:
        ids: set[int] = set()
        for k in range(len(tokens) - TITLE_GRAM + 1):
            ids |= self.title_grams.get(_shingle(tokens[k:k + TITLE_GRAM]), set())
        return [self.titles[i] for i in sorted(ids)]

    def candidates(self, tokens: list) -> set[int]:
        """The sources that share at least one shingle with this token stream."""
        out: set[int] = set()
        for h in note_shingles(tokens, self.n):
            out.update(self.by_shingle.get(h, ()))
        return out


def cross_scan(targets: list[Target], index: CrossIndex, min_run: int = DEFAULT_MIN_RUN,
               log=None) -> dict[str, dict]:
    """For each target, the runs it shares with a source other than its own.

    Candidates come from the shingle index. Each candidate source is then indexed once
    and compared with find_runs(), the matcher of the plain mode. A source note's own
    texts are compared too, and a run they already cover is dropped: the plain mode
    reports it. Returns {rel: {"hits", "exempt", "long_quotes"}}."""
    work: dict[int, dict[int, dict]] = defaultdict(dict)   # sid -> target number -> what to do
    for t_no, t in enumerate(targets):
        own: set[int] = set()
        if t.own:
            own.update(index.by_slug.get(t.slug, ()))
            if t.doi:
                own.update(index.by_doi.get(t.doi, ()))
        own_digests = {index.sources[sid].digest for sid in own}
        cands = index.candidates(t.note.tokens)
        # The same text filed under a second note is still the note's own source.
        own.update(sid for sid in cands if index.sources[sid].digest in own_digests)
        for sid in own:
            work[sid][t_no] = {"own": True, "prose": True, "quotes": []}
        for sid in cands - own:
            work[sid][t_no] = {"own": False, "prose": True, "quotes": []}
        for q_no, q in enumerate(t.note.quotes):
            if len(q.tokens) < QUOTE_MAX:
                continue
            for sid in index.candidates(q.tokens) - own:
                work[sid].setdefault(t_no, {"own": False, "prose": False, "quotes": []})[
                    "quotes"].append(q_no)
    found: dict[int, list] = defaultdict(list)
    own_spans: dict[int, list] = defaultdict(list)
    quote_found: dict[tuple[int, int], dict] = {}
    for n_done, sid in enumerate(sorted(work), 1):
        cs = index.sources[sid]
        idx = SourceIndex(cs.src.text, cs.src.ref_zone)
        for t_no, todo in work[sid].items():
            note = targets[t_no].note
            if todo["prose"]:
                for i, j, pos in find_runs(note.tokens, idx, min_run):
                    if todo["own"]:
                        own_spans[t_no].append((i, j))
                        continue
                    toks = note.tokens[i:j + 1]
                    glued = "".join(toks)
                    verdict = _Verdict(glued, cs.src.kind != "abstract" and idx.in_reference_zone(glued),
                                       idx.token_exact(pos, toks))
                    found[t_no].append({"i": i, "j": j, "matched": [(cs.src, verdict, pos)]})
            for q_no in todo["quotes"]:
                q = note.quotes[q_no]
                runs = find_runs(q.tokens, idx, QUOTE_MIN)
                covered = set()
                for i, j, _ in runs:
                    covered.update(range(i, j + 1))
                best = quote_found.get((t_no, q_no))
                if len(covered) < QUOTE_MAX or (best and len(covered) <= best["shared_words"]):
                    continue
                i, j, _ = max(runs, key=lambda r: r[1] - r[0])
                glued = "".join(q.tokens[i:j + 1])
                if cs.src.kind != "abstract" and idx.in_reference_zone(glued):
                    continue  # a quoted title that this source lists among its references
                quote_found[(t_no, q_no)] = {
                    "line": q.line, "section": q.section, "words": len(q.tokens),
                    "shared_words": len(covered), "run": display(q.tokens[i:j + 1]),
                    "matched": {"text": cs.src.kind, "via": cs.src.via, "url": cs.src.url,
                                "source": cs.slug},
                    "_span": (i, j)}
        if log and n_done % 300 == 0:
            log(f"  compared against {n_done}/{len(work)} source texts")
    out: dict[str, dict] = {}
    for t_no, t in enumerate(targets):
        spans = own_spans.get(t_no, [])
        own_titles = [tokenize(x) for x in t.titles if x]
        hits, exempt = [], []
        for r in merge_runs(found.get(t_no, [])):
            if any(a <= r["i"] and r["j"] <= b for a, b in spans):
                continue
            toks = t.note.tokens[r["i"]:r["j"] + 1]
            entry = run_entry(t.note, r, own_titles + index.titles_near(toks))
            seen, shown = set(), []
            for m in entry["matched"]:
                key = (m["source"], m["text"])
                if key not in seen:
                    seen.add(key)
                    shown.append(m)
            slugs = sorted({m["source"] for m in shown})
            entry["matched"] = shown[:MATCHED_SHOWN]
            entry["sources_matched"] = len(slugs)
            entry["linked"] = any(s in t.links for s in slugs)
            (hits if entry["class"] == "prose" else exempt).append(entry)
        long_quotes = []
        for (q_t, q_no), rec in sorted(quote_found.items()):
            if q_t != t_no:
                continue
            q = t.note.quotes[q_no]
            i, j = rec.pop("_span")
            cls = classify(q.tokens[i:j + 1], q.surface[i:j + 1],
                           own_titles + index.titles_near(q.tokens[i:j + 1]), [])
            if cls == "prose":
                long_quotes.append(rec)
        out[t.rel] = {"path": t.rel, "folder": t.folder, "hits": hits, "exempt": exempt,
                      "long_quotes": long_quotes}
    return out


def _note_links(text: str, meta: dict) -> set[str]:
    """Slugs a file names: [[wikilinks]] anywhere, and the slugs in its citation lists."""
    links = {m.strip() for m in LINK_RE.findall(text)}
    for key in CITE_FIELDS:
        v = meta.get(key)
        for item in (v if isinstance(v, list) else [v] if isinstance(v, str) else []):
            if isinstance(item, str):
                links.add(item.strip())
    return links


def collect_targets(paths: list[str] | None, folder: Path, slugs: list[str] | None,
                    oa_titles: dict[str, str] | None = None) -> tuple[list[Target], list[str]]:
    """The files to scan and the files left out. Without `paths`: the source notes
    under `folder`. With `paths`: every Markdown file under each path, except generated
    indexes and the open texts."""
    oa_titles = oa_titles or {}
    roots = [(folder, True)]
    if paths:
        roots = [(Path(p) if Path(p).is_absolute() else ROOT / p, False) for p in paths]
    targets, skipped, seen = [], [], set()
    for root, notes_only in roots:
        files = [root] if root.is_file() else sorted(root.rglob("*.md"))
        for p in files:
            rel = rel_path(p)
            inside = not Path(rel).is_absolute()
            below = p.relative_to(root).parts if root.is_dir() else ()
            if p in seen or any(x in SKIP_DIR_NAMES for x in below):
                continue
            seen.add(p)
            if slugs and p.stem not in slugs:
                continue
            if inside and (rel in GENERATED or rel.startswith(CROSS_SKIP_PREFIXES)):
                skipped.append(rel)
                continue
            text = p.read_text(encoding="utf-8")
            note = parse(p)
            is_source = note.meta.get("type") == "source-note"
            if notes_only and not is_source:
                continue
            label = rel.split("/")[0] if inside and "/" in rel else \
                ("(repository root)" if inside else (root.name if root.is_dir() else root.parent.name))
            t = Target(rel=rel, folder=label, slug=note.slug, note=read_note_text(text),
                       own=is_source, links=_note_links(text, note.meta))
            if is_source:
                t.doi = extract_ids(note.meta)["doi"]
                t.titles = [str(note.meta.get("title") or ""), oa_titles.get(note.slug, "")]
            targets.append(t)
    return targets, skipped


def summarise_cross(results: dict[str, dict], index: CrossIndex, fetcher: Fetcher | None,
                    min_run: int, cross_texts: str, n_library: int, skipped: list[str]) -> dict:
    vals = list(results.values())
    hits = [h for r in vals for h in r["hits"]]
    kinds = Counter(cs.src.kind for cs in index.sources if cs.shingled)
    counts = {
        "mode": "cross",
        "files_scanned": len(vals),
        "library_notes_in_index": n_library,
        "source_texts_in_index": sum(kinds.values()),
        "abstracts_in_index": kinds.get("abstract", 0),
        "fulltexts_in_index": kinds.get("fulltext", 0),
        "pages_in_index": kinds.get("page", 0),
        "notes_with_a_text_in_index": len({cs.slug for cs in index.sources if cs.shingled}),
        "source_shingles_read": index.shingles_read,
        "cross_texts": cross_texts,
        "files_with_prose_hits": sum(1 for r in vals if r["hits"]),
        "prose_hits": len(hits),
        "prose_hits_in_body": sum(1 for h in hits if h["section"].startswith("body")),
        "prose_hits_in_frontmatter": sum(1 for h in hits if h["section"].startswith("frontmatter")),
        "prose_hits_abstract": sum(1 for h in hits if any(m["text"] == "abstract" for m in h["matched"])),
        "prose_hits_fulltext_only": sum(
            1 for h in hits if all(m["text"] != "abstract" for m in h["matched"])),
        "prose_hits_source_linked": sum(1 for h in hits if h["linked"]),
        "prose_hits_source_not_linked": sum(1 for h in hits if not h["linked"]),
        "prose_hits_in_3_or_more_sources": sum(1 for h in hits if h["sources_matched"] >= 3),
        "exempt_runs": dict(sorted(Counter(e["class"] for r in vals for e in r["exempt"]).items())),
        "long_quotes": sum(len(r["long_quotes"]) for r in vals),
        "files_skipped": len(skipped),
        "min_run": min_run,
    }
    by_folder: dict[str, dict] = {}
    for r in vals:
        f = by_folder.setdefault(r["folder"], {
            "files": 0, "files_with_prose_hits": 0, "prose_hits": 0, "prose_hits_in_body": 0,
            "prose_hits_in_frontmatter": 0, "prose_hits_abstract": 0, "prose_hits_source_linked": 0,
            "exempt_runs": 0, "long_quotes": 0})
        f["files"] += 1
        f["files_with_prose_hits"] += bool(r["hits"])
        f["prose_hits"] += len(r["hits"])
        f["prose_hits_in_body"] += sum(1 for h in r["hits"] if h["section"].startswith("body"))
        f["prose_hits_in_frontmatter"] += sum(
            1 for h in r["hits"] if h["section"].startswith("frontmatter"))
        f["prose_hits_abstract"] += sum(
            1 for h in r["hits"] if any(m["text"] == "abstract" for m in h["matched"]))
        f["prose_hits_source_linked"] += sum(1 for h in r["hits"] if h["linked"])
        f["exempt_runs"] += len(r["exempt"])
        f["long_quotes"] += len(r["long_quotes"])
    return {"counts": counts, "by_folder": by_folder, "files_skipped": skipped,
            "hosts_blocked": dict(sorted(fetcher.blocked.items())) if fetcher else {},
            "requests_by_host": dict(fetcher.calls.most_common()) if fetcher else {}}


def _cross_matched(entry: dict) -> str:
    names = {"abstract": "abstract", "fulltext": "full text", "page": "open page"}
    matched = entry["matched"] if isinstance(entry["matched"], list) else [entry["matched"]]
    parts = []
    for m in matched:
        flag = "" if m.get("title_confirmed", True) is not False else " (title not confirmed)"
        parts.append(f"`{m['source']}` {names.get(m['text'], m['text'])}{flag}")
    more = entry.get("sources_matched", 0) - len({m["source"] for m in matched})
    if more > 0:
        parts.append(f"and {more} more sources")
    return "; ".join(parts)


def render_cross_markdown(results: dict[str, dict], summary: dict, date: str, command: str) -> str:
    c = summary["counts"]
    L = ["# Wording check, cross-source mode: token runs a file shares with another source", ""]
    L += [f"- Date: {date}", f"- Command: `{command}`",
          f"- Minimum run: {c['min_run']} tokens",
          f"- Files scanned: {c['files_scanned']}",
          f"- Source texts in the index: {c['source_texts_in_index']} from "
          f"{c['notes_with_a_text_in_index']} of {c['library_notes_in_index']} library notes "
          f"(abstracts {c['abstracts_in_index']}, full texts {c['fulltexts_in_index']}, short open "
          f"pages {c['pages_in_index']}; `--cross-texts {c['cross_texts']}`)",
          f"- Files with prose hits: {c['files_with_prose_hits']}",
          f"- Prose hits: {c['prose_hits']} (body {c['prose_hits_in_body']}, frontmatter "
          f"{c['prose_hits_in_frontmatter']}; shared with an abstract {c['prose_hits_abstract']}, "
          f"with a full text or page only {c['prose_hits_fulltext_only']})",
          f"- Prose hits whose matched source the file links: {c['prose_hits_source_linked']}; "
          f"not linked: {c['prose_hits_source_not_linked']}",
          f"- Prose hits found in 3 or more sources (likely a common phrase): "
          f"{c['prose_hits_in_3_or_more_sources']}",
          "- Exempt runs: " + (", ".join(f"{k} {v}" for k, v in c["exempt_runs"].items()) or "none"),
          f"- Quoted spans with {QUOTE_MAX} or more words from another source: {c['long_quotes']}",
          f"- Files left out (generated indexes, open texts): {c['files_skipped']}"]
    L += ["", "## Counts by folder", "",
          "| folder | files | files with prose hits | prose hits | in body | in frontmatter | "
          "shared with an abstract | matched source is linked | exempt runs | long quotes |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for name in sorted(summary["by_folder"]):
        f = summary["by_folder"][name]
        L.append(f"| {name} | {f['files']} | {f['files_with_prose_hits']} | {f['prose_hits']} | "
                 f"{f['prose_hits_in_body']} | {f['prose_hits_in_frontmatter']} | "
                 f"{f['prose_hits_abstract']} | {f['prose_hits_source_linked']} | "
                 f"{f['exempt_runs']} | {f['long_quotes']} |")
    L += ["", "## How to read this",
          "A hit is a maximal run of consecutive tokens (lower-case letters and digits) that a "
          "file shares with the abstract or open full text of a library source. For a source "
          "note, its own source is left out: the plain mode reports those runs, and a run the "
          "plain mode already finds is not repeated here. `matched` names the library note the "
          "text is filed under. `linked` says whether the file links that note. A run found in "
          "3 or more sources is likely a common phrase, not a copy.",
          "The tokeniser, quote removal, run classes and matcher are those of the plain mode. A "
          "library title counts as a `title` run in any file. Candidates are found through one "
          f"index of {c['min_run']}-token shingles, read after end-of-line hyphenation is undone, "
          "so a run that a source splits inside a word is missed here. Sources with no cached "
          f"text are not compared. Runs are cut to {DISPLAY_TOKENS} tokens. No source text is "
          "stored here.", ""]
    L += ["## Prose hits", ""]
    any_hit = False
    for rel in sorted(results):
        r = results[rel]
        if not r["hits"]:
            continue
        any_hit = True
        L += [f"### {r['path']} ({len(r['hits'])})", "",
              "| line | section | tokens | shared run | found by | sources | linked | matched |",
              "|---|---|---|---|---|---|---|---|"]
        for h in r["hits"]:
            L.append(f"| {h['line']} | {_cell(h['section'])} | {h['tokens']} | {_cell(h['run'])} | "
                     f"{h['found_by']} | {h['sources_matched']} | {'yes' if h['linked'] else 'no'} | "
                     f"{_cell(_cross_matched(h))} |")
        L.append("")
    if not any_hit:
        L += ["None.", ""]
    L += ["## Long quotes from another source", "",
          f"Quoted spans with {QUOTE_MAX} or more words in runs shared with one library source. "
          "Rule 3 allows one quote per source, under 15 words.", ""]
    rows = []
    for rel in sorted(results):
        for q in results[rel]["long_quotes"]:
            rows.append(f"| {rel} | {q['line']} | {_cell(q['section'])} | {q['words']} | "
                        f"{q['shared_words']} | {_cell(q['run'])} | {_cell(_cross_matched(q))} |")
    if rows:
        L += ["| file | line | section | quote words | shared words | longest shared run | matched |",
              "|---|---|---|---|---|---|---|"] + rows
    else:
        L.append("None.")
    L += ["", "## Exempt runs", "",
          "| file | line | section | class | tokens | shared run | matched |", "|---|---|---|---|---|---|---|"]
    for rel in sorted(results):
        for e in results[rel]["exempt"]:
            L.append(f"| {rel} | {e['line']} | {_cell(e['section'])} | {e['class']} | "
                     f"{e['tokens']} | {_cell(e['run'])} | {_cell(_cross_matched(e))} |")
    L += ["", "## Files left out", ""]
    L += [f"- {p}" for p in summary["files_skipped"]] or ["None."]
    L.append("")
    return "\n".join(L)


# -------------------------------------------------------------------------- main

def gather_sources(jobs: list[Job], fetcher: Fetcher, workers: int, log) -> None:
    """Abstracts and open full texts for every job, from the cache or the network."""
    gather_abstracts(jobs, fetcher, log)
    todo = [j for j in jobs if j.candidates]
    log(f"Full text: {len(todo)} notes have at least one open copy to try")
    done = 0

    def work(job: Job) -> None:
        nonlocal done
        try:
            gather_fulltext(job, fetcher)
        except Exception as e:  # one bad file must not stop the sweep
            _fail(job, "full text", "", None, f"{type(e).__name__}: {e}"[:160])
        done += 1
        if done % 50 == 0:
            log(f"  full text {done}/{len(todo)}")

    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        list(pool.map(work, todo))
    fetcher.save_state()


def run_cross(args) -> tuple[dict, dict, Fetcher]:
    """Cross-source mode: every scanned file against every library source text."""
    cache = Cache(cache_root(args.cache))
    fetcher = Fetcher(cache, offline=args.offline, refresh=args.refresh,
                      retry_failed=args.retry_failed)

    def absolute(raw: str) -> Path:
        return Path(raw) if Path(raw).is_absolute() else ROOT / raw

    def log(msg: str) -> None:
        if not args.quiet:
            print(msg, file=sys.stderr, flush=True)

    library = absolute(args.library)
    jobs = collect_jobs(library, None)
    log(f"{len(jobs)} source notes under {rel_path(library)} go into the index")
    gather_sources(jobs, fetcher, args.workers, log)
    targets, skipped = collect_targets(args.paths, absolute(args.folder), args.notes,
                                       {j.slug: j.openalex_title for j in jobs})
    log(f"{len(targets)} files to scan")
    wanted: set[int] = set()
    for t in targets:
        wanted |= note_shingles(t.note.tokens, args.min_run)
        for q in t.note.quotes:
            if len(q.tokens) >= QUOTE_MAX:
                wanted |= note_shingles(q.tokens, args.min_run)
    index = CrossIndex(args.min_run, wanted)
    for job in jobs:
        for t in (job.title, job.openalex_title):
            index.add_title(t)
        for s in job.sources:
            index.add(CrossSource(job.slug, job.ids["doi"], s,
                                  shingled=args.cross_texts == "all" or s.kind == "abstract"))
    log(f"index: {len(index.sources)} source texts, {index.shingles_read} shingles read, "
        f"{len(index.by_shingle)} kept")
    results = cross_scan(targets, index, args.min_run, log)
    summary = summarise_cross(results, index, fetcher, args.min_run, args.cross_texts,
                              len(jobs), skipped)
    return results, summary, fetcher


def run(args) -> tuple[dict, dict, Fetcher]:
    cache = Cache(cache_root(args.cache))
    fetcher = Fetcher(cache, offline=args.offline, refresh=args.refresh,
                      retry_failed=args.retry_failed)
    folder = Path(args.folder)
    if not folder.is_absolute():
        folder = ROOT / folder

    def log(msg: str) -> None:
        if not args.quiet:
            print(msg, file=sys.stderr, flush=True)

    jobs = collect_jobs(folder, args.notes)
    log(f"{len(jobs)} source notes under {rel_path(folder)}")
    gather_sources(jobs, fetcher, args.workers, log)
    results: dict[str, dict] = {}
    for k, job in enumerate(jobs, 1):
        results[job.slug] = check_job(job, args.min_run, args.count_also)
        if k % 200 == 0:
            log(f"  compared {k}/{len(jobs)}")
    summary = summarise(results, fetcher, args.min_run, args.count_also)
    return results, summary, fetcher


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Find token runs a source note shares with its source.")
    ap.add_argument("--notes", nargs="+", metavar="SLUG", help="check only these notes")
    ap.add_argument("--folder", default="library", help="folder to scan (default: library)")
    ap.add_argument("--cross", action="store_true",
                    help="cross-source mode: runs a file shares with a library source other "
                         "than its own")
    ap.add_argument("--paths", nargs="+", metavar="PATH",
                    help="cross-source mode over every Markdown file under these folders or "
                         "files (implies --cross)")
    ap.add_argument("--cross-texts", choices=("all", "abstract"), default="all",
                    help="texts in the cross index: abstracts and open full texts (default) "
                         "or abstracts only")
    ap.add_argument("--library", default="library", metavar="PATH",
                    help="cross-source mode: folder whose source notes fill the index "
                         "(default: library)")
    ap.add_argument("--min-run", type=int, default=DEFAULT_MIN_RUN, metavar="N",
                    help="shortest run reported (default 7)")
    ap.add_argument("--count-also", type=int, metavar="N",
                    help="also count prose hits at this run length (counts only)")
    ap.add_argument("--offline", action="store_true", help="use the cache only, no network")
    ap.add_argument("--refresh", action="store_true", help="ignore the cache and fetch again")
    ap.add_argument("--retry-failed", action="store_true",
                    help="fetch again what failed for a reason other than 401, 403, 404")
    ap.add_argument("--report", metavar="PATH", help="write PATH.md and PATH.json")
    ap.add_argument("--strict", action="store_true", help="exit 1 when prose hits exist")
    ap.add_argument("--workers", type=int, default=4, help="parallel full-text fetches (default 4)")
    ap.add_argument("--cache", metavar="DIR", help="cache folder (default: $CROWD_MIND_CACHE "
                    "or ~/.cache/crowd-mind); must be outside the repository")
    ap.add_argument("--quiet", action="store_true")
    return ap


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    args = build_parser().parse_args(argv)
    if args.min_run < 2:
        print("--min-run must be 2 or more", file=sys.stderr)
        return 2
    cross = args.cross or bool(args.paths)
    try:
        results, summary, _ = run_cross(args) if cross else run(args)
    except CachePathError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    date = _dt.date.today().isoformat()
    command = "python3 tools/wording_check.py " + " ".join(shlex.quote(a) for a in argv)
    c = summary["counts"]
    if cross:
        if args.report:
            base = Path(args.report)
            if base.suffix in (".md", ".json"):
                base = base.with_suffix("")
            if not base.is_absolute():
                base = ROOT / base
            base.parent.mkdir(parents=True, exist_ok=True)
            base.with_suffix(".md").write_text(
                render_cross_markdown(results, summary, date, command.strip()), encoding="utf-8")
            payload = {"date": date, "command": command.strip(), **summary, "files": results}
            base.with_suffix(".json").write_text(
                json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        else:
            for rel in sorted(results):
                r = results[rel]
                for h in r["hits"]:
                    print(f"{rel}:{h['line']}: [{h['section']}] {h['tokens']} tokens: {h['run']}"
                          f"  <- {_cross_matched(h)}")
                for q in r["long_quotes"]:
                    print(f"{rel}:{q['line']}: long quote, {q['shared_words']} shared words: "
                          f"{q['run']}  <- {_cross_matched(q)}")
        print(f"cross-source mode: files scanned {c['files_scanned']}; source texts in the index "
              f"{c['source_texts_in_index']}; files with prose hits {c['files_with_prose_hits']}; "
              f"prose hits {c['prose_hits']}; long quotes {c['long_quotes']}")
        return 1 if args.strict and (c["prose_hits"] or c["long_quotes"]) else 0
    if args.report:
        base = Path(args.report)
        if base.suffix in (".md", ".json"):
            base = base.with_suffix("")
        if not base.is_absolute():
            base = ROOT / base
        base.parent.mkdir(parents=True, exist_ok=True)
        base.with_suffix(".md").write_text(
            render_markdown(results, summary, date, command.strip()), encoding="utf-8")
        payload = {"date": date, "command": command.strip(), **summary, "notes": results}
        base.with_suffix(".json").write_text(
            json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    else:
        for slug in sorted(results):
            r = results[slug]
            for h in r["hits"]:
                print(f"{r['path']}:{h['line']}: [{h['section']}] {h['tokens']} tokens: {h['run']}"
                      f"  <- {_matched(h['matched'])}")
            if r["quote_rule"]:
                print(f"{r['path']}: quote rule: {'; '.join(r['quote_rule'])}")
    print(f"notes scanned {c['notes_scanned']}; with abstract {c['notes_with_abstract']}; "
          f"with full text {c['notes_with_fulltext']}; with neither {c['notes_with_neither']}; "
          f"notes with prose hits {c['notes_with_prose_hits']}; prose hits {c['prose_hits']}; "
          f"quote-rule hits {c['quote_rule_hits']}")
    return 1 if args.strict and c["prose_hits"] else 0


if __name__ == "__main__":
    sys.exit(main())
