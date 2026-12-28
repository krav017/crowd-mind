#!/usr/bin/env python3
"""Absence-claim checker (HANDOFF defect classes W48, W50, W51 and W52).

A line says "no study has tested X", "untested", "unknown" or "no note", while a
study that answers it is recorded somewhere else in the repository. This tool
pairs every absence statement with the studies the repository already records,
so a skeptic can triage the pairs. It reports; it never edits a note.

What it does
  1. Absence statements. It reads the body of every `.md` file outside `work/`,
     the generated indexes and the two prompt files, and keeps each sentence
     that states an absence, plus every bullet filed in an `Unknown` bin. Each
     statement is `live` (a claim the file makes now) or `record` (a Searched
     list, a `(searched: ...)` bracket, a quoted line, a bin legend, a log or
     rule file). Frontmatter is read only for `claim:` and `unverified_reason`
     (`--include-frontmatter` adds the review blocks, as records).
     Each statement has a kind:
       unknown-bin       a bullet filed under an Unknown heading or label
       substantive       says no study, test, evidence or replication exists
       critique-absence  a source note says no critique or replication was found
       source-scope      says what one source holds or what was read of it
       no-note           says a study has no library note
       bibliographic     "no retraction", "no erratum"
     Only the first two are paired by similarity. `critique-absence` and
     `no-note` go to the exact checks. The other two are counted, not paired.
  2. Evidence index. Every library note (title, authors, year, Thesis, Method,
     Key findings, Replication and critique); every sentence anywhere, body or
     frontmatter, that names a study with no library note (DOI, arXiv, SSRN,
     PMC, PubMed, OpenAlex, NBER or registry id, or an author-and-year pattern);
     the open librarian requests in HANDOFF.md section 5 and the outside studies
     in W40 and W57.
  3. Pairing. TF-IDF cosine between each statement (with its heading and
     context) and each evidence passage; the top candidates above a threshold.
     A candidate that the statement's own paragraph already cites is not a hit.
     A candidate is `fresh` when the statement's file does not name it anywhere.
  4. Exact checks, no similarity needed:
       no-note-but-note-exists          a "no note" line names a study that has one
       no-critique-but-critique-linked  note X says none was found; a later note Y
                                        links X on a critique line
       untested-but-tested-section      a hypothesis whose own text, or a note that
                                        links or is cited by it, describes a test
  5. `--report PATH` writes PATH.md and PATH.json. The Markdown is ordered for
     triage: exact hits, Unknown-bin items, strong fresh pairs in the folders
     that hold the claims (frontier, map, ledger, cases, applications,
     synthesis), then the other folders, then one line per weaker pair.

Limits. Similarity finds shared words, not shared claims: a pair is a lead for a
reader, never a finding. `--calibrate` measures how often the method finds a
note that a statement already cites in its own context. A study that no file in
the repository names cannot be found here at all.

No network call, no cache, standard library plus PyYAML.

Usage:
  python3 tools/absence_check.py --report work/absence-report
  python3 tools/absence_check.py --calibrate        # how the threshold was tuned
  python3 -m pytest tools/tests/test_absence_check.py -q
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as V  # noqa: E402
from validate import FM_RE, LINK_RE, as_list, first_author, iter_md, parse  # noqa: E402,F401

# ----------------------------------------------------------------------------
# Scope
# ----------------------------------------------------------------------------

GENERATED = {"INDEX.md", "GLOSSARY.md", "ledger/LEDGER.md", "library/BIBLIOGRAPHY.md",
             "cases/CASES.md"}
PROMPT_FILES = {"CROWD_MIND_PROMPT.md", "Crowd psychology mastery plan.md"}
SKIP_PREFIXES = ("work/",)
# Files whose absence lines are records of past work, not claims made now.
LOG_FILES = {"DECISIONS.md", "PROGRESS.md", "HANDOFF.md", "ledger/changelog.md", "FINAL.md"}
# Files that state rules and templates.
RULE_PREFIXES = (".claude/", "tools/")
RULE_FILES = {"CLAUDE.md"}
LIBRARY_PREFIXES = ("library/core-50/", "library/bench/", "library/frontier-2020s/")

DEFAULT_THRESHOLD = 0.16   # tuned with --calibrate; see the report header
STRONG_THRESHOLD = 0.24    # a pair at or above this goes on the triage list
DEFAULT_TOP = 5
DESIGN_THRESHOLD = 0.14    # exact check 3, part (c): cited note against the claim


@contextmanager
def repo_root(root: Path | None):
    """Point the shared validate helpers at another repository root (tests)."""
    old = V.ROOT
    if root is not None:
        V.ROOT = Path(root).resolve()
    try:
        yield V.ROOT
    finally:
        V.ROOT = old


# ----------------------------------------------------------------------------
# Documents, paragraphs, sentences
# ----------------------------------------------------------------------------

@dataclass
class Para:
    line: int                 # file line of the first line
    text: str                 # joined text, list marker removed
    heading: str              # "H2 > H3" trail, or "" before the first heading
    label: str                # last stand-alone bold label, for example "Unknown"
    is_item: bool             # a list item
    offsets: list = field(default_factory=list)   # (char offset, file line)
    where: str = "body"       # body | frontmatter
    fm_key: str = ""          # top-level frontmatter key, when where == frontmatter
    indent: int = 0           # leading spaces of a list item

    def line_at(self, pos: int) -> int:
        ln = self.line
        for off, l in self.offsets:
            if off <= pos:
                ln = l
            else:
                break
        return ln


@dataclass
class Doc:
    rel: str
    slug: str
    meta: dict
    etype: str | None
    paras: list            # body paragraphs
    fm_paras: list         # frontmatter lines as paragraphs
    body: str
    links: set
    title: str

    @property
    def folder(self) -> str:
        return self.rel.split("/")[0] if "/" in self.rel else "(root)"

    @property
    def is_library(self) -> bool:
        return self.etype == "source-note"


HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d{1,3}[.)])\s+")
LABEL_RE = re.compile(r"^\*\*([^*]{2,60})\*\*\s*[:.]?\s*$")
FENCE_LINE_RE = re.compile(r"^\s*(```|~~~)")


def body_paragraphs(lines: list[tuple[int, str]]) -> list[Para]:
    """Split body lines into paragraphs. A list item, a table row, a heading or a
    blank line starts a new paragraph; wrapped lines are joined with a space."""
    paras: list[Para] = []
    trail: list[tuple[int, str]] = []     # heading stack (level, text)
    label = ""
    cur: Para | None = None
    in_fence = False

    def close():
        nonlocal cur
        if cur is not None and cur.text.strip():
            paras.append(cur)
        cur = None

    for no, raw in lines:
        if FENCE_LINE_RE.match(raw):
            in_fence = not in_fence
            close()
            continue
        if in_fence:
            continue
        s = raw.rstrip()
        if not s.strip():
            close()
            continue
        h = HEADING_RE.match(s)
        if h:
            close()
            level = len(h.group(1))
            trail = [t for t in trail if t[0] < level] + [(level, h.group(2).strip())]
            label = ""
            continue
        m = LABEL_RE.match(s.strip())
        if m:
            close()
            label = m.group(1).strip()
            continue
        heading = " > ".join(t[1] for t in trail if t[0] >= 2) or " > ".join(t[1] for t in trail)
        item = ITEM_RE.match(s)
        if item or s.lstrip().startswith("|") or s.lstrip().startswith(">"):
            close()
            text = s[item.end():] if item else s.strip()
            cur = Para(line=no, text=text, heading=heading, label=label, is_item=bool(item),
                       offsets=[(0, no)], indent=len(s) - len(s.lstrip()) if item else 0)
            if not item:
                close()
            continue
        if cur is None:
            cur = Para(line=no, text=s.strip(), heading=heading, label=label, is_item=False,
                       offsets=[(0, no)])
        else:
            cur.offsets.append((len(cur.text) + 1, no))
            cur.text += " " + s.strip()
    close()
    return paras


FM_KEY_RE = re.compile(r"^([A-Za-z_][\w-]*):")


def frontmatter_paragraphs(lines: list[tuple[int, str]]) -> list[Para]:
    out = []
    key = ""
    for no, raw in lines:
        m = FM_KEY_RE.match(raw)
        if m:
            key = m.group(1)
        s = raw.strip()
        if not s:
            continue
        out.append(Para(line=no, text=s, heading=f"frontmatter: {key}", label="", is_item=False,
                        offsets=[(0, no)], where="frontmatter", fm_key=key))
    return out


# The first line of "## Cards that depend on it" in a source note is written by
# tools/dependents.py and names every file that cites the note. It is navigation, not
# a statement of the note. Read as text, it would make every citer look "already
# linked" or "already named" by the note, and the no-critique check here and the
# back-link routes of tools/carryback.py would go blind. Measured on 2026-12-28 on a
# copy of the repo: no-critique hits 131 -> 4, carryback `back` leads 587 -> 9.
DEPENDENTS_LINE_START = "Cited by (generated by tools/dependents.py"


def blank_dependents_lines(text: str) -> str:
    """The text with each generated `Cited by` line emptied. The line break stays, so
    every other line keeps its number."""
    if DEPENDENTS_LINE_START not in text:
        return text
    return "\n".join("" if l.lstrip().startswith(DEPENDENTS_LINE_START) else l for l in text.split("\n"))


def load_docs() -> list[Doc]:
    """Every markdown file in scope, with body and frontmatter split into paragraphs.
    The generated `Cited by` line of a source note is left out (see above)."""
    docs = []
    for path in iter_md():
        rel = path.relative_to(V.ROOT).as_posix()
        if rel in GENERATED or rel in PROMPT_FILES or rel.startswith(SKIP_PREFIXES):
            continue
        note = parse(path)
        text = path.read_text(encoding="utf-8")
        if V.expected_type(rel) == "source-note":
            text = blank_dependents_lines(text)
            note.body = blank_dependents_lines(note.body)
        m = FM_RE.match(text)
        all_lines = text.split("\n")
        if m:
            body_start = text[:m.start(2)].count("\n")           # 0-based index of first body line
            fm_end = text[:m.end(1)].count("\n")
            fm_lines = [(i + 1, all_lines[i]) for i in range(1, fm_end + 1)]
            body_lines = [(i + 1, all_lines[i]) for i in range(body_start, len(all_lines))]
        else:
            fm_lines = []
            body_lines = [(i + 1, l) for i, l in enumerate(all_lines)]
        docs.append(Doc(
            rel=rel, slug=note.slug, meta=note.meta if isinstance(note.meta, dict) else {},
            etype=V.expected_type(rel), paras=body_paragraphs(body_lines),
            fm_paras=frontmatter_paragraphs(fm_lines), body=note.body,
            links=set(note.links()), title=str((note.meta or {}).get("title") or ""),
        ))
    return docs


ABBREV = {
    "p", "pp", "e.g", "i.e", "al", "vs", "cf", "fig", "figs", "sec", "secs", "ch", "no", "nos",
    "approx", "ca", "s.d", "sd", "st", "dr", "prof", "eq", "vol", "ed", "eds", "n", "para",
    "paras", "app", "suppl", "jr", "inc", "u.s", "u.k", "etc", "esp", "resp", "ref", "refs",
    "tab", "art", "par", "col", "viz", "est", "mr", "mrs", "ms", "sr", "ltd", "co", "s", "sq",
}
_SPLIT_RE = re.compile(r"([.!?])([\"'”’)\]*_]*)\s+(?=[\[(\"“‘*_`]*[A-Z0-9])")
_LAST_TOKEN_RE = re.compile(r"([A-Za-z][A-Za-z.]*)$")


def split_sentences(text: str) -> list[tuple[int, int]]:
    """Sentence spans (start, end) in `text`. Conservative: it does not split
    after page and figure abbreviations, initials, or a list number."""
    spans = []
    start = 0
    for m in _SPLIT_RE.finditer(text):
        end = m.end(2)
        if m.group(1) == ".":
            before = text[start:m.start(1)]
            tok = _LAST_TOKEN_RE.search(before)
            if tok:
                t = tok.group(1).lower().rstrip(".")
                if t in ABBREV or (len(t) == 1 and tok.group(1).isupper()):
                    continue
            if re.fullmatch(r"\s*\(?\d{1,3}", before):      # "1. Lockdowns"
                continue
        if text[start:end].strip():
            spans.append((start, end))
        start = m.end()
    if text[start:].strip():
        spans.append((start, len(text)))
    return spans


# ----------------------------------------------------------------------------
# Absence triggers
# ----------------------------------------------------------------------------

_GAP = r"(?:[\w'-]+ ){0,3}?"
TRIGGERS: list[tuple[str, re.Pattern]] = [(tag, re.compile(rx, re.I)) for tag, rx in [
    ("untested", r"\buntested\b|\bunstudied\b|\bunexamined\b"),
    ("not-tested", r"\b(?:not|never)(?: yet)?(?: been)?(?: directly| formally| independently| causally)? tested\b"),
    ("no-test", rf"\bno {_GAP}tests?\b"),
    ("no-study", rf"\bno {_GAP}(?:study|studies|experiments?|trials?|papers?|research|surveys?|panels?|meta-analys[ie]s|random assignment)\b"),
    ("no-evidence", rf"\bno {_GAP}(?:evidence|data|datasets?|estimates?|measurements?|measures?|figures?)\b"),
    ("no-replication", rf"\bno {_GAP}replications?\b|\b(?:not|never)(?: been| yet| independently| directly)* replicated\b|\bunreplicated\b"),
    ("none-found", r"\bnone (?:was |were |has been |have been |is |are )?found\b|\bnot found\b|\bnothing (?:was |is )?found\b|\bno (?:[\w'-]+ ){1,8}?(?:was|were|has been|have been|is|are) found\b"),
    ("no-critique", rf"\bno {_GAP}(?:critiques?|criticisms?|repl(?:y|ies)|rebuttals?|comments?|commentary|re-?analys[ie]s)\b"),
    ("no-correction", rf"\bno {_GAP}(?:corrections?|errat(?:um|a)|corrigend(?:um|a)|expressions? of concern)\b"),
    ("no-retraction", rf"\bno {_GAP}retractions?\b|\bnot (?:been )?retracted\b"),
    ("unknown", r"\bunknown\b|\bnot (?:yet )?known\b|\b(?:nobody|no one) knows\b"),
    ("not-measured", r"\bnot (?:been |yet |directly )*(?:measured|reported|studied|examined|assessed|estimated|documented|established)\b|\bunmeasured\b|\bunreported\b"),
    ("has-not-been", r"\b(?:has|have|had) (?:not|never)(?: yet)? been\b|\bnever been\b"),
    ("remains-open", r"\b(?:remains?|stays?|still|left|leaves?) (?:it |them |this )?open\b|\bopen question\b"),
    ("no-record", rf"\bno {_GAP}(?:records?|reports?|documents?|sources?)\b|\bnone of the (?:sources|notes)\b|\bnothing in the (?:library|sources)\b"),
    ("library-holds-no", r"\bthe library (?:holds|has|contains|carries) (?:no|only|nothing)\b(?! (?:source |library )?notes? (?:for|on|of)\b)|\bno (?:source |library )?notes? (?:tests?|measures?|reports?|follows?|compares?|covers?|records?|links?|gives?)\b|\bnone (?:of them )?(?:tests?|measures?|reports?|follows?|compares?)\b"),
    ("no-note", r"\b(?:no|without(?: a| any)?) (?:source |library )?notes?\b(?! (?:tests?|measures?|reports?|follows?|compares?|covers?|records?|links?|gives?)\b)|\b(?:neither|none|nor)(?: of them)? (?:has|have) (?:a |any )?(?:source |library )?notes?\b|\b(?:has|have) no (?:source |library )?notes?\b|\brecord only\b|\boutside finds?\b|\bnot (?:yet )?in the library\b"),
    ("cannot-cite", r"\bcannot be cited\b|\bnot cited as support\b"),
]]
# The validator's narrower list stays a subset of the above; this keeps the two in step.
TRIGGERS.append(("validator", V.ABSENCE_RE))

BIBLIO_TAGS = {"no-retraction", "no-correction"}            # no similarity pairing
CRITIQUE_TAGS = {"no-replication", "no-critique", "no-correction", "no-retraction"}
NO_NOTE_TAGS = {"no-note", "cannot-cite"}
GENERIC_TAGS = {"none-found", "validator"}


# When two phrases overlap ("No retraction on the record", "has no source note"), the
# more specific tag wins.
_TAG_PRIORITY = ["no-retraction", "no-correction", "no-critique", "no-replication", "no-note",
                 "library-holds-no", "cannot-cite", "no-test", "no-study", "no-evidence",
                 "no-record", "untested", "not-tested", "not-measured", "has-not-been",
                 "unknown", "remains-open", "none-found", "validator"]


def find_triggers(text: str) -> list[tuple[str, int, int, str]]:
    """(tag, start, end, matched text) for every absence phrase in `text`."""
    out = []
    for tag, rx in TRIGGERS:
        for m in rx.finditer(text):
            if tag == "unknown" and m.group(0) == "Unknown":
                # The bin name ("see Unknown, Behaviour"), not a statement, unless it
                # opens the sentence as a label ("Unknown: how many buyers").
                head = text[:m.start()].rstrip("*_ ")
                opens = not head or head[-1] in ".:;!?"
                if not (opens and text[m.end():].lstrip("*_ ")[:1] == ":"):
                    continue
            out.append((tag, m.start(), m.end(), m.group(0)))
    kept: list[tuple] = []
    for t in sorted(out, key=lambda t: (_TAG_PRIORITY.index(t[0]), t[1])):
        if not any(t[1] < k[2] and k[1] < t[2] for k in kept):
            kept.append(t)
    return sorted(kept, key=lambda t: t[1])


# "The abstract gives no figure", "the study found no evidence that ...", "no return
# figures were read": the sentence reports what one source holds, or what was read of
# it. It is not a claim that no study exists, so it is not paired by similarity.
_SCOPE_VERBS = (r"gives?|gave|reports?|reported|has|have|had|contains?|holds?|offers?|offered|"
                r"provides?|provided|states?|names?|lists?|carr(?:y|ies)|cites?|includes?|shows?|"
                r"showed|records?|uses?|makes?|made|found|finds?|finding|sees?|saw|detects?|"
                r"detected|with|yields?|yielded|presents?|describes?|leaves?|left|draws?")
SOURCE_SCOPE_RE = re.compile(rf"\b(?:{_SCOPE_VERBS}) (?:almost |nearly |virtually |little or )?no\b", re.I)
SOURCE_OBJECT_RE = re.compile(
    r"\bno (?:(?!stud|source|note|test|experiment|trial|paper|survey|one\b|author)[\w'-]+ ){0,2}?"
    r"(?:figures?|numbers?|coefficients?|effect sizes?|sample sizes?|"
    r"percentages?|estimates?|dois?|journal version|published version|peer-reviewed version|"
    r"page numbers?|counts?|abstract|full text|text layer|new data|original data|"
    r"data of (?:its|their) own|significance tests?|p-values?|confidence intervals?|"
    r"standard errors?|dates?|sources? (?:is|are|was|were) (?:given|named|cited))\b", re.I)
READING_RE = re.compile(
    r"\b(?:was|were|been) read\b|\bon an opened page\b|\bnot (?:in|part of) the abstract\b|"
    r"\bthe abstract (?:gives|reports|states|has|names|does|lists)\b|\babstract only\b|"
    r"\bpages? read\b", re.I)
WIDE_SCOPE_RE = re.compile(
    r"\b(?:librar(?:y|ies)|literature|ledger|repositor(?:y|ies)|the field|the map|anywhere|"
    r"any (?:study|source|note)|sources? (?:read|here|opened|searched)|notes? (?:read|here)|"
    r"\bno (?:[\w'-]+ ){0,2}?stud(?:y|ies) (?:found|exists?|tests?|has|have)|replicat\w*)\b", re.I)
SCOPE_TAGS = {"no-evidence", "no-record", "no-test", "no-study"}
UNPAIRED_KINDS = ("bibliographic", "no-note", "source-scope", "critique-absence")


_KIND_ORDER = ["substantive", "critique-absence", "source-scope", "no-note", "bibliographic"]
_SOURCE_SECTIONS = ("Thesis", "Method", "Key findings")
_SOURCE_SECTION_TAGS = SCOPE_TAGS | {"not-measured", "unknown", "not-tested", "untested"}


def statement_kind(tags: set, unknown_bin: bool, sentence: str = "", trig: list | None = None,
                   in_library: bool = False, section: str = "") -> str:
    """unknown-bin | substantive | critique-absence | source-scope | no-note | bibliographic.
    `trig` holds (tag, start) pairs with starts relative to `sentence`. Each phrase is
    classed on its own and the statement takes the most substantive class found."""
    if unknown_bin:
        return "unknown-bin"
    wide = bool(WIDE_SCOPE_RE.search(sentence))
    in_source_section = in_library and section.split(" > ")[0] in _SOURCE_SECTIONS
    found, generic = set(), False
    for tag, pos in (trig or [(t, 0) for t in tags]):
        if tag in BIBLIO_TAGS:
            found.add("bibliographic")
        elif tag in CRITIQUE_TAGS:
            found.add("critique-absence" if in_library else "substantive")
        elif tag in NO_NOTE_TAGS:
            found.add("no-note")
        elif tag in GENERIC_TAGS:
            generic = True
        elif not wide and tag in SCOPE_TAGS and (
                SOURCE_SCOPE_RE.search(sentence[max(0, pos - 24): pos + 2])
                or SOURCE_OBJECT_RE.match(sentence, pos) or READING_RE.search(sentence)):
            found.add("source-scope")
        elif not wide and in_source_section and tag in _SOURCE_SECTION_TAGS:
            found.add("source-scope")     # a note's own Method or findings: about that source
        else:
            found.add("substantive")
    if not found and generic:
        scoped = not wide and (SOURCE_OBJECT_RE.search(sentence) or READING_RE.search(sentence)
                               or in_source_section)
        found.add("source-scope" if scoped else "substantive")
    return min(found, key=_KIND_ORDER.index) if found else "substantive"


def sentence_kind(sentence: str, in_library: bool = False, section: str = "") -> str:
    """Kind of one sentence taken alone, or "" when it states no absence."""
    trig = find_triggers(sentence)
    if not trig:
        return ""
    return statement_kind({t[0] for t in trig}, False, sentence, [(t[0], t[1]) for t in trig],
                          in_library, section)


SEARCHED_HEAD_RE = re.compile(
    r"^(?:searched|searches|search (?:log|record|records|notes)|what was searched|"
    r"sources searched|change ?log|review log|audit (?:log|trail)|revision history)\b", re.I)
SEARCHED_LINE_RE = re.compile(r"^(?:\*\*)?(?:searched|searches|search(?: log| record)?)\b", re.I)
LOG_LINE_RE = re.compile(
    r"^(?:\d{4}-\d\d-\d\d\b|(?:skeptic|theorist|librarian|analyst|modeler|orchestrator)\b[^.]{0,60}\b\d{4}-\d\d-\d\d\b)",
    re.I)
UNKNOWN_HEAD_RE = re.compile(r"(?:^|> )unknowns?\b[^>]*$", re.I)
UNKNOWN_LEAD_RE = re.compile(r"^\*\*unknowns?\b[^*]*\*\*", re.I)
BIN_LEGEND_RE = re.compile(r"^\*\*(?:shown|suspected|unknown)\*\*\s*:", re.I)


def _paren_spans(text: str, opener: re.Pattern) -> list[tuple[int, int]]:
    """Spans of balanced parentheses that start with `opener`."""
    spans = []
    for m in opener.finditer(text):
        depth = 0
        for i in range(m.start(), len(text)):
            c = text[i]
            if c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    spans.append((m.start(), i + 1))
                    break
        else:
            spans.append((m.start(), len(text)))
    return spans


_SEARCHED_OPEN_RE = re.compile(r"\(\s*searched\b", re.I)
_QUOTE_RES = [
    re.compile(r'"[^"\n]{2,400}?"'),
    re.compile(r"“[^”\n]{2,400}?”"),
    re.compile(r"(?<![\w])'[^'\n]{6,300}?'(?![\w])"),
    re.compile(r"`[^`\n]+`"),
]


def record_spans(text: str) -> list[tuple[int, int, str]]:
    spans = [(a, b, "searched-paren") for a, b in _paren_spans(text, _SEARCHED_OPEN_RE)]
    for rx in _QUOTE_RES:
        spans += [(m.start(), m.end(), "quoted") for m in rx.finditer(text)]
    return spans


def file_record_kind(rel: str) -> str:
    name = rel.rsplit("/", 1)[-1]
    if rel in LOG_FILES:
        return "log-file"
    if rel in RULE_FILES or rel.startswith(RULE_PREFIXES) or name == "README.md" \
            or name.endswith(".LICENSE.md"):
        return "rule-text"
    return ""


@dataclass
class Statement:
    id: str = ""
    file: str = ""
    folder: str = ""
    line: int = 0
    heading: str = ""
    sentence: str = ""
    before: str = ""
    after: str = ""
    triggers: list = field(default_factory=list)
    tags: list = field(default_factory=list)
    kind: str = "substantive"       # substantive | unknown-bin | bibliographic | no-note
    cls: str = "live"               # live | record
    record_kind: str = ""
    paragraph: str = ""             # not written to the report
    query_extra: str = ""           # not written to the report
    query_par: str = ""             # not written to the report
    trigger_spans: list = field(default_factory=list)   # not written to the report
    where: str = "body"
    candidates: list = field(default_factory=list)
    n_paragraph_cited: int = 0
    paired: bool = False
    exact: list = field(default_factory=list)
    key: str = ""

    def public(self) -> dict:
        """The record written to the JSON report. In a candidate, a key that is false,
        empty or null is left out."""
        d = {k: getattr(self, k) for k in (
            "id", "key", "file", "folder", "line", "heading", "sentence", "before", "after",
            "triggers", "tags", "kind", "cls", "record_kind", "where", "paired",
            "n_paragraph_cited", "exact")}
        d["candidates"] = [{k: v for k, v in c.items() if v not in (None, "", [], False)}
                           for c in self.candidates]
        if not self.paired:                 # context is only needed where a pair is judged
            d.pop("before"), d.pop("after")
        return d


def _clip(s: str, n: int = 420) -> str:
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def extract_statements(docs: list[Doc], include_frontmatter: bool = False) -> list[Statement]:
    out: list[Statement] = []
    for d in docs:
        if d.rel.startswith("library/open-texts/") and not d.rel.endswith("README.md"):
            continue
        file_kind = file_record_kind(d.rel)
        # Frontmatter: the claim field and unverified_reason are live statements.
        for p in d.fm_paras:
            live_field = p.fm_key in ("claim", "unverified_reason") and p.text.startswith(p.fm_key + ":")
            if not live_field and not include_frontmatter:
                continue
            if not live_field and p.fm_key in ("id", "type", "title", "authors", "venue", "doi_or_url",
                                               "verified_via", "status", "sources", "related"):
                continue
            text = p.text.split(":", 1)[1].strip() if live_field else p.text
            trig = find_triggers(text)
            if not trig:
                continue
            for a, b in split_sentences(text):
                st = [t for t in trig if a <= t[1] < b]
                if not st:
                    continue
                tags = {t[0] for t in st}
                s = Statement(file=d.rel, folder=d.folder, line=p.line, heading=p.heading,
                              sentence=_clip(text[a:b]), triggers=sorted({t[3].lower() for t in st}),
                              tags=sorted(tags),
                              kind=statement_kind(tags, False, text[a:b],
                                                  [(t[0], t[1] - a) for t in st], d.is_library,
                                                  "frontmatter"),
                              paragraph=text, where="frontmatter")
                if not live_field:
                    s.cls, s.record_kind = "record", "frontmatter-review"
                elif file_kind:
                    s.cls, s.record_kind = "record", file_kind
                out.append(s)
        # Body.
        skip_until = -1
        for pi, p in enumerate(d.paras):
            if pi <= skip_until:
                continue            # a sub-bullet already folded into its Unknown bullet
            text = p.text
            sents = split_sentences(text)
            if not sents:
                continue
            trig = find_triggers(text)
            spans = record_spans(text)
            lead = text.lstrip("> ").lstrip()
            para_kind = ""
            if file_kind:
                para_kind = file_kind
            elif any(SEARCHED_HEAD_RE.match(h.strip()) for h in p.heading.split(" > ") if h):
                para_kind = "searched-section"
            elif SEARCHED_LINE_RE.match(lead) or SEARCHED_HEAD_RE.match(p.label):
                para_kind = "searched-line"
            elif LOG_LINE_RE.match(lead):
                para_kind = "log-line"
            elif text.lstrip().startswith(">"):
                para_kind = "quoted"
            elif BIN_LEGEND_RE.match(lead) and p.is_item:
                para_kind = "legend"
            in_bin = bool((p.is_item and (UNKNOWN_HEAD_RE.search(p.heading)
                                          or re.match(r"unknowns?\b", p.label, re.I)))
                          or (UNKNOWN_LEAD_RE.match(lead) and not p.is_item))
            in_bin = in_bin and para_kind in ("", "log-file", "rule-text") and not text.lstrip().startswith("|")

            def span_kind(pos: int) -> str:
                for a, b, k in spans:
                    if a <= pos < b:
                        return k
                return ""

            if in_bin and not file_kind:
                # One statement for the whole bullet: the lead plus its absence sentences.
                # Sub-bullets belong to the bullet: they are its evidence and its citations.
                if p.is_item:
                    j = pi + 1
                    while j < len(d.paras) and d.paras[j].is_item and d.paras[j].indent > p.indent \
                            and d.paras[j].heading == p.heading and d.paras[j].label == p.label:
                        j += 1
                    if j > pi + 1:
                        text = " ".join([text] + [q.text for q in d.paras[pi + 1:j]])
                        sents = split_sentences(text)
                        trig = find_triggers(text)
                        spans = record_spans(text)
                        skip_until = j - 1
                live_trig = [t for t in trig if not span_kind(t[1])]
                a0, b0 = sents[0]
                extra = " ".join(text[a:b] for a, b in sents[1:]
                                 if any(a <= t[1] < b for t in live_trig))
                tags = {t[0] for t in live_trig}
                nxt = text[sents[1][0]:sents[1][1]] if len(sents) > 1 else ""
                out.append(Statement(
                    file=d.rel, folder=d.folder, line=p.line, heading=p.heading or p.label,
                    sentence=_clip(text[a0:b0]), after=_clip(nxt, 300),
                    triggers=sorted({t[3].lower() for t in live_trig}), tags=sorted(tags),
                    kind="unknown-bin", paragraph=text,
                    query_extra=extra, query_par=_clip(text, 2400)))
                continue
            if not trig:
                continue
            for i, (a, b) in enumerate(sents):
                st = [t for t in trig if a <= t[1] < b]
                if not st:
                    continue
                kinds = [para_kind or span_kind(t[1]) for t in st]
                live = [t for t, k in zip(st, kinds) if not k]
                use = live or st
                tags = {t[0] for t in use}
                s = Statement(
                    file=d.rel, folder=d.folder, line=p.line_at(a),
                    heading=p.heading or p.label, sentence=_clip(text[a:b]),
                    before=_clip(text[sents[i - 1][0]:sents[i - 1][1]], 300) if i else "",
                    after=_clip(text[sents[i + 1][0]:sents[i + 1][1]], 300) if i + 1 < len(sents) else "",
                    triggers=sorted({t[3].lower() for t in use}), tags=sorted(tags),
                    kind=statement_kind(tags, False, text[a:b],
                                        [(t[0], t[1] - a) for t in use], d.is_library, p.heading),
                    paragraph=text, trigger_spans=[(t[1] - a, t[2] - a) for t in use])
                if not live:
                    s.cls, s.record_kind = "record", kinds[0]
                out.append(s)
    out.sort(key=lambda s: (s.file, s.line))      # stable: text order within a line
    seen: Counter = Counter()
    for i, s in enumerate(out, 1):
        s.id = f"A{i:04d}"
        h = hashlib.sha1(f"{s.file}|{s.sentence}".encode("utf-8")).hexdigest()[:8]
        seen[h] += 1
        s.key = h if seen[h] == 1 else f"{h}-{seen[h]}"
    return out


# ----------------------------------------------------------------------------
# Study identifiers
# ----------------------------------------------------------------------------

DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s\"'<>\]\[}{,;|`*]+", re.I)
ARXIV_RE = re.compile(r"\barxiv(?:\.org)?[\s:/]*(?:abs/|pdf/|id\s)?(\d{4}\.\d{4,5})(?:v\d+)?|id_list=(\d{4}\.\d{4,5})", re.I)
SSRN_RE = re.compile(r"\bssrn(?:\.com)?\b[^\d\n]{0,40}?(\d{6,8})\b|abstract(?:_id)?=(\d{6,8})\b", re.I)
PMC_RE = re.compile(r"\bPMC\s?(\d{5,9})\b")
PMID_RE = re.compile(r"\bPMID:?\s?(\d{5,9})\b|\bpubmed(?:\.ncbi\.nlm\.nih\.gov/|&id=|/)(\d{5,9})\b", re.I)
OPENALEX_RE = re.compile(r"\bW\d{8,11}\b")
NBER_RE = re.compile(r"\bNBER\b[^\d\n]{0,30}?\bw?(\d{4,5})\b")
REGISTRY_RE = re.compile(r"\bAEARCTR-\d{7}\b|\bosf\.io/([a-z0-9]{5})\b", re.I)


def _clean_doi(raw: str) -> str:
    d = raw.lower().rstrip(".:)('\"")
    while d.count(")") > d.count("("):
        d = d[: d.rindex(")")] + d[d.rindex(")") + 1:] if d.endswith(")") else d.rstrip(")")
        d = d.rstrip(".")
    for suffix in (".json", "/pdf", ".pdf", "/full", "/abstract"):
        if d.endswith(suffix):
            d = d[: -len(suffix)]
    return d.rstrip(".")


def doi_key(doi: str) -> str:
    """Canonical study key for a DOI; preprint-server DOIs fold into their own id kinds."""
    m = re.fullmatch(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})(?:v\d+)?", doi)
    if m:
        return f"arxiv:{m.group(1)}"
    m = re.fullmatch(r"10\.2139/ssrn\.(\d+)", doi)
    if m:
        return f"ssrn:{m.group(1)}"
    return f"doi:{doi}"


def find_ids(text: str) -> list[tuple[str, int, int]]:
    """(study key, start, end) for every study identifier in `text`."""
    out = []
    for m in DOI_RE.finditer(text):
        out.append((doi_key(_clean_doi(m.group(0))), m.start(), m.end()))
    for m in ARXIV_RE.finditer(text):
        out.append((f"arxiv:{m.group(1) or m.group(2)}", m.start(), m.end()))
    for m in SSRN_RE.finditer(text):
        out.append((f"ssrn:{m.group(1) or m.group(2)}", m.start(), m.end()))
    for m in PMC_RE.finditer(text):
        out.append((f"pmc:{m.group(1)}", m.start(), m.end()))
    for m in PMID_RE.finditer(text):
        out.append((f"pmid:{m.group(1) or m.group(2)}", m.start(), m.end()))
    for m in OPENALEX_RE.finditer(text):
        out.append((f"openalex:{m.group(0).lower()}", m.start(), m.end()))
    for m in NBER_RE.finditer(text):
        out.append((f"doi:10.3386/w{m.group(1)}", m.start(), m.end()))
    for m in REGISTRY_RE.finditer(text):
        out.append((f"registry:{m.group(0).lower()}", m.start(), m.end()))
    # One key per place: a DOI that holds an arXiv or SSRN id is found twice.
    seen, uniq = set(), []
    for k, a, b in sorted(out, key=lambda t: (t[1], t[0])):
        if (k, a // 8) in seen or any(k == u[0] and abs(a - u[1]) < 40 for u in uniq):
            continue
        seen.add((k, a // 8))
        uniq.append((k, a, b))
    return uniq


_NAME = r"(?:(?:van der|van den|van|von|de la|de|del|della|di|da|dos|le|la|ter|ten) )?[A-Z\u00C0-\u00DE][^\W\d_]+(?:['’-][^\W\d_]+)*"
AUTHOR_YEAR_RE = re.compile(
    rf"(?<![\w-])({_NAME})((?:, {_NAME}){{0,6}})((?:,? (?:and|&) {_NAME})?)"
    r"((?: et al\.?,?| and colleagues| and co-?authors| and others)?)"
    r"(?:'s|’s)?,? \(?((?:18|19|20)\d\d)[a-z]?\b(?![-/]\d)")
AY_STOP = {
    "january", "february", "march", "april", "may", "june", "july", "august", "september",
    "october", "november", "december", "spring", "summer", "autumn", "fall", "winter", "in",
    "since", "by", "from", "until", "during", "after", "before", "between", "early", "late",
    "mid", "on", "at", "of", "the", "and", "to", "for", "with", "through", "around", "about",
    "round", "phase", "gate", "section", "table", "figure", "study", "wave", "version", "year",
    "years", "edition", "volume", "updated", "revised", "published", "preprint", "report",
    "nature", "science", "cell", "lancet", "review", "journal", "proceedings", "act", "law",
    "election", "elections", "olympics", "census", "survey", "data", "covid", "sars", "world",
    "cup", "expo", "brexit", "google", "twitter", "facebook", "reddit", "telegram", "tiktok",
    "youtube", "instagram", "meta", "gab", "parler", "openalex", "crossref", "ssrn", "arxiv",
    "pubmed", "see", "also", "only", "both", "one", "two", "into", "than", "over", "under",
    "checked", "searched", "opened", "read", "fetched", "dated", "issue", "number", "pages",
    "no", "not", "all", "its", "their", "this", "that", "those", "these", "which", "while",
    "when", "where", "till", "up", "as", "pre", "post", "circa", "ca", "c", "issued", "dates",
    "skeptic", "theorist", "librarian", "analyst", "modeler", "orchestrator", "december.",
}
_TIME_PREP = {"in", "since", "during", "until", "from", "between", "after", "before", "early",
              "late", "mid", "on", "at", "of", "by", "through", "to", "and", "or", "till",
              "around", "for", "the", "a"}


def _surname(name: str) -> str:
    n = name.strip().lower().replace("’", "'")
    n = re.sub(r"\s+", "-", n)
    return n


def find_author_years(text: str) -> list[dict]:
    """Author-and-year mentions. `strong` is True when a second author, 'et al.',
    'and colleagues' or a bracketed year marks the phrase as a citation."""
    out = []
    for m in AUTHOR_YEAR_RE.finditer(text):
        first, more, last, tail, year = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        names = [first] + [x.strip() for x in more.split(",") if x.strip()]
        if last:
            names.append(re.sub(r"^,? ?(?:and|&) ", "", last))
        low = [n.lower() for n in names]
        if any(n in AY_STOP for n in low):
            # Trim leading stop words ("In March 2020", "See Bail 2020"): keep the last name only.
            names = [n for n in names if n.lower() not in AY_STOP]
            if not names or names[-1].lower() != low[-1]:
                continue
            names = names[-1:]
            tail = tail if tail else ""
        bracket = text[m.end(5) - 5: m.end(5) - 4] == "("
        strong = bool(tail) or len(names) > 1 or bracket
        if not strong:
            prev = text[:m.start(1)].rstrip().rsplit(" ", 1)[-1].lower().strip("(,;:")
            if prev in _TIME_PREP and prev not in ("and", "or", "a", "the", "by"):
                continue
        out.append({"surname": _surname(names[0]), "year": year, "start": m.start(1),
                    "end": m.end(5), "strong": strong, "text": m.group(0),
                    "names": [_surname(n) for n in names]})
    return out


# ----------------------------------------------------------------------------
# Evidence index
# ----------------------------------------------------------------------------

NOTE_SECTIONS = ("Thesis", "Method", "Key findings", "Replication and critique")
OWN_VERSION_RE = re.compile(
    r"\b(?:versions?|preprints?|working papers?|same-title|cop(?:y|ies)|published as|"
    r"journal version|accepted manuscript|postprint|supplement\w*|data and code|dataverse|"
    r"osf|preregistration|registered|registry|erratum|correction)\b", re.I)


@dataclass
class Chunk:
    item: str            # evidence item key: note:<slug> | study:<key> | request:<n>
    file: str
    line: int
    section: str
    text: str
    where: str = "body"
    extra: str = ""      # context counted at half weight (a note's title)


@dataclass
class Item:
    key: str
    kind: str            # note | mention | request
    label: str
    slug: str = ""
    ids: set = field(default_factory=set)
    strong: bool = True
    chunks: list = field(default_factory=list)
    in_handoff: bool = False
    meta: dict = field(default_factory=dict)


class Library:
    """Lookup tables from identifiers and author-year pairs to library notes."""

    def __init__(self, docs: list[Doc]):
        self.notes = {d.slug: d for d in docs if d.is_library}
        self.by_id: dict[str, set] = defaultdict(set)
        self.by_ay: dict[tuple, set] = defaultdict(set)
        for slug, d in self.notes.items():
            for fld in ("doi_or_url", "verified_via"):
                for k, _, _ in find_ids(str(d.meta.get(fld) or "")):
                    self.by_id[k].add(slug)
            year = str(d.meta.get("year") or "")[:4]
            fa = first_author(d.meta).replace(" ", "-")
            if fa and year:
                self.by_ay[(fa, year)].add(slug)
            m = re.match(r"([a-z'-]+?)-(\d{4})(?:-|$)", slug)
            if m:
                self.by_ay[(m.group(1), m.group(2))].add(slug)

    def own_ids(self, slug: str) -> set:
        return {k for k, slugs in self.by_id.items() if slug in slugs}


def _iter_sentences(p: Para):
    spans = split_sentences(p.text)
    for i, (a, b) in enumerate(spans):
        nxt = p.text[spans[i + 1][0]:spans[i + 1][1]] if i + 1 < len(spans) else ""
        yield a, b, p.text[a:b], nxt


PROCESS_RE = re.compile(
    r"\bnot verified\b|\b(?:abstract|record|full text|pdf|page)s? (?:was |were )?(?:read|opened|"
    r"confirmed|re-?fetched|checked)\b|\b(?:read|opened|checked|confirmed|searched) (?:on|at|in|"
    r"through|via) (?:openalex|crossref|pubmed|arxiv|ssrn|the publisher)\b|\bis_retracted\b|"
    r"\bciting works?\b", re.I)


def sentence_windows(p: Para, size: int = 3, stride: int = 2,
                     drop_boilerplate: bool = False) -> list[tuple[int, str]]:
    """Overlapping windows of `size` sentences: a chunk short enough for cosine to mean
    something, long enough to keep a finding with its qualifier. With `drop_boilerplate`,
    sentences that only record what was read, or that no retraction, critique or figure
    was found, are left out: they state an absence and are not evidence of a study."""
    spans = split_sentences(p.text)
    if drop_boilerplate:
        spans = [(a, b) for a, b in spans
                 if sentence_kind(p.text[a:b], True, "Replication and critique") not in UNPAIRED_KINDS
                 and not PROCESS_RE.search(p.text[a:b])]
        if not spans:
            return []
    if len(spans) <= size:
        return [(p.line_at(spans[0][0]), " ".join(p.text[a:b] for a, b in spans))]
    out = []
    for i in range(0, len(spans), stride):
        grp = spans[i:i + size]
        out.append((p.line_at(grp[0][0]), " ".join(p.text[a:b] for a, b in grp)))
        if i + size >= len(spans):
            break
    return out


def handoff_request_lines(docs: list[Doc]) -> dict[int, tuple[str, str]]:
    """File line -> (kind, target file slug), for HANDOFF.md section 5 bullets and the W40
    and W57 items. In section 5a a bullet opens with `[slug]`; in 5b the bullets sit under
    a `**slug** (n)` bullet."""
    out: dict[int, tuple[str, str]] = {}
    hd = next((d for d in docs if d.rel == "HANDOFF.md"), None)
    if hd is None:
        return out
    w, target = "", ""
    for p in hd.paras:
        if re.search(r"(?:^|> )5\. Open librarian requests", p.heading) and p.is_item:
            m = re.match(r"\*\*([a-z0-9-]+)\*\*\s*\(\d+\)\s*$", p.text)
            if m:
                target = m.group(1)
                continue
            m = re.match(r"\[([a-z0-9-]+)\]", p.text)
            out[p.line] = ("librarian-request", m.group(1) if m else target)
            continue
        m = re.match(r"W(\d+)\.", p.text)
        if m:
            w = m.group(1)
        if w in ("40", "57") and re.search(r"4\. Known weak spots", p.heading):
            out[p.line] = (f"outside-study-W{w}", "")
    return out


def build_evidence(docs: list[Doc], lib: Library) -> tuple[dict[str, Item], dict]:
    """Evidence items keyed by item key, and the mention records the exact checks use."""
    items: dict[str, Item] = {}
    # Library notes.
    for slug, d in sorted(lib.notes.items()):
        authors = "; ".join(str(a) for a in as_list(d.meta.get("authors"))[:4])
        year = str(d.meta.get("year") or "")
        it = Item(key=f"note:{slug}", kind="note", slug=slug,
                  label=f"{slug} ({year}) {d.title}", ids=lib.own_ids(slug),
                  meta={"evidence_type": d.meta.get("evidence_type"), "year": year,
                        "verified": d.meta.get("verified")})
        it.chunks.append(Chunk(item=it.key, file=d.rel, line=1, section="title",
                               text=f"{d.title}. {authors}"))
        for p in d.paras:
            sec = p.heading.split(" > ")[0]
            if sec in NOTE_SECTIONS and p.text.strip():
                for line, text in sentence_windows(p, drop_boilerplate=True):
                    it.chunks.append(Chunk(item=it.key, file=d.rel, line=line, section=sec,
                                           text=text, extra=d.title))
        items[it.key] = it

    # Unlinked mentions, pass 1: collect.
    req_lines = handoff_request_lines(docs)
    raw = []            # dicts: keys, ay, file, line, section, text, where, own_slug
    resolved = []       # mentions that resolve to a library note (for exact check 1)
    alias: dict[str, set] = defaultdict(set)     # ay key -> id keys seen next to it
    stats: Counter = Counter()
    for d in docs:
        own = lib.own_ids(d.slug) if d.is_library else set()
        own_ay = set()
        if d.is_library:
            own_ay = {k for k, v in lib.by_ay.items() if d.slug in v}
        for p in list(d.paras) + list(d.fm_paras):
            if p.where == "frontmatter" and p.fm_key in (
                    "id", "type", "title", "authors", "year", "venue", "doi_or_url", "verified_via"):
                continue
            hand = req_lines.get(p.line) if d.rel == "HANDOFF.md" and p.where == "body" else None
            if hand and len(set(tokens(p.text))) >= 5:
                raw.append({"file": d.rel, "line": p.line, "section": p.heading,
                            "text": _clip(p.text, 900), "sentence": p.text, "where": p.where,
                            "handoff": hand, "key": f"request:{d.rel}:{p.line}", "strong": True,
                            "ay": ""})
            if not re.search(r"\d", p.text):
                continue
            for a, b, sent, nxt in _iter_sentences(p):
                ids = [(k, s, e) for k, s, e in find_ids(sent)]
                ays = find_author_years(sent)
                if not ids and not ays:
                    continue
                line = p.line_at(a)
                text = _clip(sent + (" " + nxt if nxt and len(sent) < 500 else ""), 900)
                base = {"file": d.rel, "line": line, "section": p.heading, "text": text,
                        "sentence": sent, "where": p.where, "handoff": hand}
                used_ay = set()
                if d.is_library and not ays:
                    # A bare record id in a note is the note's own record or another
                    # version of the same paper, not a second study.
                    own_like = [k for k, _, _ in ids if k not in own and k not in lib.by_id and (
                        k.startswith(("openalex:", "pmid:", "pmc:"))
                        or OWN_VERSION_RE.search(sent))]
                    stats["own_record_ids_skipped"] += len(own_like)
                    ids = [t for t in ids if t[0] not in own_like]
                for k, s, e in ids:
                    if k in own:
                        continue
                    near = [y for y in ays if 0 <= s - y["end"] <= 160]
                    y = near[-1] if near else None
                    if y:
                        used_ay.add(y["start"])
                        alias[f"ay:{y['surname']}-{y['year']}"].add(k)
                    if k in lib.by_id:
                        resolved.append({**base, "key": k, "slugs": sorted(lib.by_id[k]), "match": "id"})
                    else:
                        raw.append({**base, "key": k, "strong": True,
                                    "ay": f"{y['surname']}-{y['year']}" if y else ""})
                for y in ays:
                    if y["start"] in used_ay:
                        continue
                    pair = (y["surname"], y["year"])
                    if pair in own_ay:
                        continue
                    slugs = set()
                    for nm in y["names"][:1]:
                        slugs |= lib.by_ay.get((nm, y["year"]), set())
                    if slugs:
                        resolved.append({**base, "key": f"ay:{y['surname']}-{y['year']}",
                                         "slugs": sorted(slugs), "match": "author-year",
                                         "strong": y["strong"], "span": (y["start"], y["end"])})
                    else:
                        raw.append({**base, "key": f"ay:{y['surname']}-{y['year']}",
                                    "strong": y["strong"], "ay": ""})

    # Bare "Surname Year" phrases are kept only when the surname behaves like an
    # author: it is marked as a citation somewhere, or it shares a line with an id.
    strong_surnames = {r["key"] for r in raw if r["key"].startswith("ay:") and r["strong"]}
    strong_surnames |= set(alias)
    n_weak_dropped = 0
    kept = []
    for r in raw:
        if r["key"].startswith("ay:") and not r["strong"] and r["key"] not in strong_surnames:
            n_weak_dropped += 1
            continue
        kept.append(r)

    # Pass 2: fold author-year mentions into the id they were seen beside.
    def canon(key: str) -> str:
        if key.startswith("ay:") and len(alias.get(key, ())) == 1:
            return next(iter(alias[key]))
        return key

    for r in kept:
        key = canon(r["key"])
        if key.startswith("request:"):
            ikey, kind = key, "request"
        else:
            ikey, kind = f"study:{key}", "mention"
        it = items.get(ikey)
        if it is None:
            it = Item(key=ikey, kind=kind, label=key, strong=False)
            items[ikey] = it
        it.ids.add(key)
        if r["key"] != key:
            it.ids.add(r["key"])
        if r.get("ay"):
            it.ids.add(f"ay:{r['ay']}")
        it.strong = it.strong or bool(r["strong"])
        if r.get("handoff"):
            it.in_handoff = True
            it.meta["handoff"] = r["handoff"][0]
            if kind == "request":
                it.meta["target"] = r["handoff"][1]
        it.chunks.append(Chunk(item=ikey, file=r["file"], line=r["line"], section=r["section"],
                               text=r["text"], where=r["where"]))
    for it in items.values():
        if it.kind == "mention":
            names = sorted(k[3:] for k in it.ids if k.startswith("ay:"))
            idk = sorted(k for k in it.ids if not k.startswith("ay:"))
            it.label = ", ".join(idk + names) or it.label
    info = {"resolved": resolved, "weak_author_year_dropped": n_weak_dropped,
            "request_lines": len(req_lines),
            "own_record_ids_skipped": stats["own_record_ids_skipped"]}
    return items, info


# ----------------------------------------------------------------------------
# TF-IDF
# ----------------------------------------------------------------------------

STOPWORDS = set("""
a an the and or but if then than that this these those it its is are was were be been being has
have had do does did not no nor of in on at to from by for with without within into onto over
under between among across per as so such can could may might must shall should will would there
here what which who whom whose when where why how all any both each few more most other some only
own same too very one two three four five six also about after before during above below up down
out off again further once now however whether while because until against through their they them
he she his her we our you your us either neither yet still just even much many s t e g i
note notes library source sources search searched searches opened open openalex crossref doi arxiv
ssrn pubmed pmc abstract abstracts section sections cited cite cites skeptic theorist librarian
analyst modeler orchestrator recheck round unknown shown suspected key findings finding method
methods thesis critique replication found find finds test tests tested untested study studies paper
papers evidence support hold holds held record records recorded see file files claim claims card
cards ledger theme hypothesis frontier review nearest outside result results report reports reported
full text page pages table figure fig et al colleagues authors author year years data nothing none
measure measures measured http https www org com api works
meta analysis analyses preregistered preregistration replications replicated replicate independent
grade graded grades solid contested dead direct directly exists exist
""".split())

_TOKEN_RE = re.compile(r"[a-z][a-z'’]*[a-z]|[a-z]")
_STRIP_RES = [
    re.compile(r"https?://\S+"),
    DOI_RE,
    re.compile(r"\[\[[^\]]*\]\]"),
    re.compile(r"\(\s*searched\b[^)]*\)", re.I),
]
_SUFFIXES = ("izations", "isations", "ization", "isation", "ational", "iveness", "ousness",
             "fulness", "ations", "ements", "ating", "ation", "ement", "ments", "ities", "izing",
             "ising", "ated", "ates", "ized", "ised", "izes", "ises", "ment", "ings", "ness",
             "able", "ible", "ally", "ate", "ity", "ing", "ism", "ist", "ize", "ise", "ed", "er",
             "ly", "al")


def stem(w: str) -> str:
    """A small suffix stripper: plural first, then one derivational suffix."""
    w = w.replace("’", "").replace("'", "")
    if len(w) <= 3:
        return w
    if w.endswith("ies") and len(w) > 4:
        w = w[:-3] + "y"
    elif w.endswith("sses"):
        w = w[:-2]
    elif w.endswith("s") and not w.endswith(("ss", "us", "is")):
        w = w[:-1]
    for suf in _SUFFIXES:
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            w = w[: -len(suf)]
            break
    if len(w) > 3 and w[-1] == w[-2] and w[-1] not in "aeiouls":
        w = w[:-1]
    if len(w) > 4 and w.endswith("e"):
        w = w[:-1]
    return w


def tokens(text: str, keep_links: bool = False) -> list[str]:
    """Stemmed content words plus bigrams of neighbouring content words."""
    t = text
    for rx in (_STRIP_RES if not keep_links else _STRIP_RES[:2] + _STRIP_RES[3:]):
        t = rx.sub(" ", t)
    out, prev = [], None
    for part in re.split(r"[.;:!?()\[\]|]", t.lower()):
        prev = None
        for w in _TOKEN_RE.findall(part):
            if w in STOPWORDS or len(w) < 2:
                prev = None if w in STOPWORDS and len(w) > 3 else prev
                continue
            s = stem(w)
            if s in STOPWORDS or len(s) < 2:
                continue
            out.append(s)
            if prev:
                out.append(prev + "_" + s)
            prev = s
    return out


class Index:
    """Sparse TF-IDF index over evidence chunks, with cosine scoring."""

    def __init__(self, chunks: list[Chunk], max_df_share: float = 0.2):
        self.chunks = chunks
        n = len(chunks)
        tfs = []
        for c in chunks:
            tf: Counter = Counter(tokens(c.text))
            for t in set(tokens(c.extra)) if c.extra else ():
                tf[t] += 0.5
            tfs.append(tf)
        df: Counter = Counter()
        for tf in tfs:
            df.update(tf.keys())
        self.n = n
        cap = max(5, int(n * max_df_share))
        self.idf = {t: math.log((n + 1) / (f + 1)) + 1.0 for t, f in df.items() if f <= cap}
        self.common = {t for t, f in df.items() if f > cap}
        self.max_idf = math.log(n + 1) + 1.0
        self.postings: dict[str, list] = defaultdict(list)
        for i, tf in enumerate(tfs):
            vec = {t: (1.0 + math.log(c) if c >= 1 else c) * self.idf[t]
                   for t, c in tf.items() if t in self.idf}
            norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
            for t, v in vec.items():
                self.postings[t].append((i, v / norm))

    def query_vector(self, weighted: list[tuple[str, float]]) -> dict:
        tf: Counter = Counter()
        for text, w in weighted:
            for t in tokens(text):
                tf[t] += w
        vec = {}
        for t, c in tf.items():
            if t in self.common or ("_" in t and t not in self.idf):
                continue          # a word pair the evidence never uses cannot match anything
            vec[t] = (1.0 + math.log(max(c, 1.0))) * self.idf.get(t, self.max_idf)
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        return {t: v / norm for t, v in vec.items()}

    def scores(self, qvec: dict, min_words: int = 2) -> dict[int, float]:
        """Cosine per chunk. A chunk must share at least `min_words` different single
        words with the query, so one common word cannot make a pair."""
        acc: dict[int, float] = defaultdict(float)
        words: dict[int, int] = defaultdict(int)
        for t, qv in qvec.items():
            single = "_" not in t
            for i, v in self.postings.get(t, ()):
                acc[i] += qv * v
                if single:
                    words[i] += 1
        if min_words > 1:
            return {i: sc for i, sc in acc.items() if words[i] >= min_words}
        return acc

    def shared_terms(self, qvec: dict, chunk_i: int, k: int = 6) -> list[str]:
        c = self.chunks[chunk_i]
        ctoks = set(tokens(c.text)) | set(tokens(c.extra))
        got = [(qvec[t] * self.idf.get(t, 0.0), t) for t in qvec if t in ctoks and t in self.idf]
        return [t for _, t in sorted(got, reverse=True)[:k]]


# ----------------------------------------------------------------------------
# Pairing
# ----------------------------------------------------------------------------

def _slug_prefix(slug: str) -> str:
    m = re.match(r"([a-z'-]+?-\d{4})(?:-|$)", slug)
    return m.group(1) if m else slug


def paragraph_cites(par: str, par_links: set, item: Item) -> bool:
    """True when the statement's own paragraph already names this evidence item."""
    low = par.lower()
    if item.kind == "note":
        if item.slug in par_links or item.slug in low:
            return True
        pre = _slug_prefix(item.slug)
        if pre != item.slug and re.search(rf"(?<![\w-]){re.escape(pre)}(?![\w])", low):
            return True
        par_ids = {k for k, _, _ in find_ids(par)}
        return bool(par_ids & item.ids)
    par_ids = {k for k, _, _ in find_ids(par)}
    if par_ids & item.ids:
        return True
    for k in item.ids:
        if k.startswith("ay:"):
            sur, year = k[3:].rsplit("-", 1)
            if re.search(rf"\b{re.escape(sur.replace('-', ' '))}\b", low) and year in low:
                return True
    return False


DISPOSITION_RE = re.compile(
    r"\bnot (?:a |an )?(?:direct |causal )?tests?\b|\bnot cited as support\b|\bnearest finds?\b|"
    r"\bnear finds?\b|\boutside finds?\b|\bnot assessed\b|\bdoes not test\b|\bno notes?\b|"
    r"\bnot relevant\b|\bunrelated\b", re.I)


def statement_query(index: "Index", s: Statement, title: str) -> dict:
    heading = re.sub(r"\b(?:unknowns?|searched|replication and critique|frontmatter)\b", " ",
                     s.heading, flags=re.I)
    sent = s.sentence
    for a, b in sorted(s.trigger_spans, reverse=True):
        if b <= len(sent):
            sent = sent[:a] + " " + sent[b:]      # the absence phrase itself is not a topic
    return index.query_vector([(sent, 2.0), (s.query_extra, 2.0), (s.query_par, 1.0),
                               (s.before, 1.0), (s.after, 1.0), (heading, 1.0), (title, 1.0)])


def pair_statements(statements: list[Statement], items: dict[str, Item], docs: list[Doc],
                    threshold: float = DEFAULT_THRESHOLD, top: int = DEFAULT_TOP,
                    index: Index | None = None) -> Index:
    chunks = [c for it in items.values() for c in it.chunks]
    index = index or Index(chunks)
    by_rel = {d.rel: d for d in docs}
    file_ids_cache: dict[str, set] = {}
    for s in statements:
        if s.kind in UNPAIRED_KINDS:
            continue
        s.paired = True
        d = by_rel.get(s.file)
        title = d.title if d else ""
        q = statement_query(index, s, title)
        acc = index.scores(q)
        best: dict[str, tuple[float, int]] = {}
        for i, sc in acc.items():
            if sc < threshold:
                continue
            key = index.chunks[i].item
            if key not in best or sc > best[key][0]:
                best[key] = (sc, i)
        par_links = set(m.strip() for m in LINK_RE.findall(s.paragraph))
        cands = []
        for key, (sc, i) in sorted(best.items(), key=lambda kv: -kv[1][0]):
            it = items[key]
            ch = index.chunks[i]
            if it.kind == "note" and d is not None and it.slug == d.slug:
                continue                                    # a note is not evidence against itself
            if it.kind != "note" and all(c.file == s.file and c.line == s.line for c in it.chunks):
                s.n_paragraph_cited += 1
                continue
            if paragraph_cites(s.paragraph, par_links, it):
                s.n_paragraph_cited += 1
                continue
            if it.kind == "note":
                file_cites = bool(d and (it.slug in d.links or it.slug in
                                         [str(x) for f in ("sources", "supporting", "opposing")
                                          for x in as_list(d.meta.get(f))]))
                other_file = True
            else:
                if s.file not in file_ids_cache:
                    file_ids_cache[s.file] = {c.item for c in chunks if c.file == s.file}
                file_cites = key in file_ids_cache[s.file]
                other_file = any(c.file != s.file for c in it.chunks)
            src = by_rel.get(ch.file)
            links_file = bool(src and it.kind != "note" and src.slug in par_links)
            if it.kind == "request" and d is not None and it.meta.get("target") == d.slug:
                links_file = True                    # an open request on this very file
            cue = DISPOSITION_RE.search(ch.text) if it.kind != "note" else None
            twin = next((c for c in cands if c["kind"] != "note" and it.kind != "note"
                         and c["file"] == ch.file and c["line"] == ch.line), None)
            if twin is not None:
                twin["also"].append(it.label)          # several studies named on one line
                twin["file_cites"] = twin["file_cites"] and file_cites
                twin["other_file"] = twin["other_file"] or other_file
                continue
            cands.append({
                "item": key, "kind": it.kind, "label": it.label, "also": [], "score": round(sc, 3),
                "file": ch.file, "line": ch.line, "section": ch.section, "where": ch.where,
                "text": _clip(ch.text, 280), "shared": index.shared_terms(q, i),
                "other_file": other_file, "file_cites": file_cites,
                "paragraph_links_file": links_file,
                "recorded_as": cue.group(0).lower() if cue else "",
                "design_words": bool(DESIGN_RE.search(ch.text)),
                "strong_id": it.strong, "in_handoff": it.in_handoff,
                "n_mentions": len(it.chunks) if it.kind != "note" else None,
                "mention_files": sorted({c.file for c in it.chunks} - {ch.file})[:4]
                if it.kind != "note" else None,
                "evidence_type": it.meta.get("evidence_type"),
            })
            if len(cands) >= top:
                break
        s.candidates = cands
    return index


def calibrate(statements: list[Statement], items: dict[str, Item], docs: list[Doc],
              index: Index) -> dict:
    """Score the notes that live statements already link in the text the query is built
    from (the sentence and its two neighbours, or the whole bullet for an Unknown item).
    These are known true pairs: the file itself says the note bears on the statement.
    A threshold below most of their scores keeps the recall of the pairing high."""
    by_rel = {d.rel: d for d in docs}
    cited, tops = [], []
    for s in statements:
        if s.cls != "live" or s.kind not in ("substantive", "unknown-bin"):
            continue
        d = by_rel.get(s.file)
        near = s.paragraph if s.kind == "unknown-bin" else " ".join((s.before, s.sentence, s.after))
        targets = {f"note:{m.strip()}" for m in LINK_RE.findall(near)}
        targets = {t for t in targets if t in items}
        acc = index.scores(statement_query(index, s, d.title if d else ""))
        best: dict[str, float] = defaultdict(float)
        for i, sc in acc.items():
            k = index.chunks[i].item
            if sc > best[k]:
                best[k] = sc
        if d is not None:
            best.pop(f"note:{d.slug}", None)
        ranked = sorted(best.items(), key=lambda kv: -kv[1])
        rank = {k: r for r, (k, _) in enumerate(ranked, 1)}
        for t in targets:
            cited.append((best.get(t, 0.0), rank.get(t, 10 ** 6)))
        others = [sc for k, sc in ranked if k not in targets]
        tops.append(others[0] if others else 0.0)
    out = {"cited_pairs": len(cited), "statements": len(tops), "thresholds": []}
    for th in (0.08, 0.10, 0.12, 0.14, 0.16, 0.18, 0.20, 0.24, 0.28, 0.32, 0.40):
        n = max(1, len(cited))
        out["thresholds"].append({
            "threshold": th,
            "cited_recall": round(sum(1 for sc, _ in cited if sc >= th) / n, 3),
            "cited_recall_top10": round(sum(1 for sc, r in cited if sc >= th and r <= 10) / n, 3),
            "statements_with_other_candidate": round(
                sum(1 for sc in tops if sc >= th) / max(1, len(tops)), 3)})
    return out


# ----------------------------------------------------------------------------
# Exact checks
# ----------------------------------------------------------------------------

NO_NOTE_RE = next(rx for tag, rx in TRIGGERS if tag == "no-note")
NOTE_ACK_RE = re.compile(r"\b(?:now (?:has|in|a)|since received|has since|note now|now a note|"
                         r"now holds|added (?:as|to)|is now)\b", re.I)


def check_no_note(docs: list[Doc], lib: Library, resolved: list[dict]) -> tuple[list[dict], dict]:
    """A line says a study has no note, and names an id or author-year that a library note has."""
    by_place: dict[tuple, list] = defaultdict(list)
    for r in resolved:
        by_place[(r["file"], r["line"])].append(r)
    hits, cut = [], Counter()
    seen = set()
    for d in docs:
        file_kind = file_record_kind(d.rel)
        for p in list(d.paras) + list(d.fm_paras):
            if not NO_NOTE_RE.search(p.text):
                continue
            sents = split_sentences(p.text)
            rec_spans = record_spans(p.text) if p.where == "body" else []
            for i, (a, b) in enumerate(sents):
                m = NO_NOTE_RE.search(p.text, a, b)
                if not m:
                    continue
                lo = sents[i - 1][0] if i else a
                hi = sents[i + 1][1] if i + 1 < len(sents) else b
                window = p.text[lo:hi]
                links = {x.strip() for x in LINK_RE.findall(window)}
                found: dict[str, dict] = {}
                win_ids = find_ids(window)
                for k, s0, e0 in win_ids:
                    for slug in lib.by_id.get(k, ()):
                        found.setdefault(slug, {"match": "id", "key": k})
                wstems = {t for t in tokens(window) if "_" not in t}
                for y in find_author_years(window):
                    if any(0 <= s0 - y["end"] <= 160 for _, s0, _ in win_ids):
                        continue          # the id beside the name says which paper is meant
                    for slug in lib.by_ay.get((y["surname"], y["year"]), ()):
                        tstems = {t for t in tokens(lib.notes[slug].title) if "_" not in t}
                        found.setdefault(slug, {"match": "author-year",
                                                "key": f"{y['surname']} {y['year']}",
                                                "strong": y["strong"],
                                                "title_overlap": len(tstems & wstems)})
                for slug, f in sorted(found.items()):
                    if d.is_library and slug == d.slug:
                        cut["self"] += 1
                        continue
                    if slug in links or slug in window:
                        cut["note-linked-in-window"] += 1
                        continue
                    if (d.rel, p.line, slug) in seen:
                        continue
                    seen.add((d.rel, p.line, slug))
                    if f["match"] == "author-year" and f["title_overlap"] < 2:
                        cut["author-year-title-mismatch"] += 1
                        continue
                    if p.where == "frontmatter":
                        cls, rk = "record", "frontmatter-review"
                    elif file_kind:
                        cls, rk = "record", file_kind
                    elif any(SEARCHED_HEAD_RE.match(h.strip()) for h in p.heading.split(" > ") if h):
                        cls, rk = "record", "searched-section"
                    elif any(x <= m.start() < y2 for x, y2, _ in rec_spans):
                        cls, rk = "record", "searched-paren"
                    else:
                        cls, rk = "live", ""
                    note = lib.notes[slug]
                    hits.append({
                        "check": "no-note-but-note-exists", "cls": cls, "record_kind": rk,
                        "file": d.rel, "line": p.line_at(a), "heading": p.heading,
                        "sentence": _clip(p.text[a:b]), "phrase": m.group(0), "match": f["match"],
                        "title_overlap": f.get("title_overlap"),
                        "matched": f["key"], "note": slug, "note_file": note.rel,
                        "note_title": _clip(note.title, 140),
                        "note_status": note.meta.get("status"),
                        "acknowledged": bool(NOTE_ACK_RE.search(window)),
                    })
    return hits, dict(cut)


CRITIQUE_WORD_RE = re.compile(
    r"replicat|critique|critici[sz]|repl(?:y|ies)\b|comment|correction|errat|corrigend|retract|"
    r"re-?analys|\bfail|rebut|refut|challeng|contradict", re.I)
_KIND_MAP = {
    "no-replication": re.compile(r"replicat|\bfail|re-?analys", re.I),
    "no-critique": re.compile(r"critique|critici[sz]|repl(?:y|ies)\b|comment|re-?analys|rebut|refut|challeng|contradict", re.I),
    "no-correction": re.compile(r"correction|errat|corrigend", re.I),
    "no-retraction": re.compile(r"retract", re.I),
}


_DIRECTED_RE = re.compile(r"critique|critici|repl(?:y|ies)|comment|correction|errat|corrigend|"
                          r"retract|re-?analys|fail|rebut|refut|challeng|contradict", re.I)


def _critique_strength(words: list[str]) -> str:
    """directed: the linking sentence has a critique, reply, failure or correction word;
    replication-word: only a replication word; typed-only: no word, Y is typed so."""
    if any(_DIRECTED_RE.search(w) for w in words):
        return "directed"
    return "replication-word" if words else "typed-only"


def check_no_critique(statements: list[Statement], docs: list[Doc], lib: Library,
                      resolved: list[dict] | None = None) -> tuple[list[dict], dict]:
    """Note X says no replication, critique, reply, correction or retraction was found, and
    library note Y links X (or names X by id or by author and year) on a critique line, or
    Y is typed replication or critique and links X."""
    by_rel = {d.rel: d for d in docs}
    claims: dict[str, list[Statement]] = defaultdict(list)
    for s in statements:
        d = by_rel.get(s.file)
        if d is None or not d.is_library or s.where != "body" or s.cls != "live":
            continue
        if set(s.tags) & CRITIQUE_TAGS:
            claims[d.slug].append(s)
    hits, cut = [], Counter()
    if not claims:
        return hits, dict(cut)
    # (y slug, x slug) -> list of (line, section, sentence, words, via)
    found: dict[tuple, list] = defaultdict(list)
    for y in lib.notes.values():
        for x in sorted({x for x in y.links if x in claims and x != y.slug}):
            for p in y.paras:
                if f"[[{x}" not in p.text:
                    continue
                for a, b, sent, _ in _iter_sentences(p):
                    if f"[[{x}" in sent:
                        words = sorted({w.lower() for w in CRITIQUE_WORD_RE.findall(sent)})
                        found[(y.slug, x)].append((p.line_at(a), p.heading, sent, words, "wikilink"))
    for r in resolved or ():
        y = by_rel.get(r["file"])
        if y is None or not y.is_library or r["where"] != "body":
            continue
        words = sorted({w.lower() for w in CRITIQUE_WORD_RE.findall(r["sentence"])})
        if not words:
            continue
        for x in r["slugs"]:
            if x in claims and x != y.slug and not any(
                    l[0] == r["line"] for l in found.get((y.slug, x), ())):
                via = r["match"] + (" (ambiguous)" if len(r["slugs"]) > 1 else "")
                found[(y.slug, x)].append((r["line"], r["section"], r["sentence"], words, via))
    for (yslug, x), lines in sorted(found.items()):
        y, xd = lib.notes[yslug], lib.notes[x]
        ytype = str(y.meta.get("evidence_type") or "")
        word_lines = [l for l in lines if l[3]]
        typed = ytype in ("replication", "critique") and any(l[4] == "wikilink" for l in lines)
        if not word_lines and not typed:
            continue
        try:
            older = int(str(y.meta.get("year"))[:4]) < int(str(xd.meta.get("year"))[:4])
        except ValueError:
            older = False
        if older:
            cut["y-older-than-x"] += 1
            continue
        if yslug in xd.links or yslug in xd.body:
            cut["x-already-links-y"] += 1
            continue
        ysur = first_author(y.meta).split("-")[-1]
        yyear = str(y.meta.get("year") or "")[:4]
        if ysur and yyear and re.search(
                rf"\b{re.escape(ysur)}\b[^.\n]{{0,80}}\b{yyear}\b", xd.body, re.I):
            cut["x-names-y-by-author-and-year"] += 1
            continue
        use = word_lines or lines
        use = sorted(use, key=lambda l: l[4] != "wikilink")
        line, heading, sent, words, via = use[0]
        x_tags = sorted({t for s in claims[x] for t in s.tags if t in CRITIQUE_TAGS})
        all_words = " ".join(w for l in use for w in l[3]) + (" " + ytype if typed else "")
        kind_match = any(_KIND_MAP[t].search(all_words) for t in x_tags)
        first = next((s for s in claims[x] if set(s.tags) & {"no-replication", "no-critique"}),
                     claims[x][0])
        hits.append({
            "check": "no-critique-but-critique-linked", "cls": "live", "record_kind": "",
            "file": xd.rel, "line": first.line, "heading": first.heading,
            "sentence": first.sentence, "statement_ids": [s.id for s in claims[x]],
            "x": x, "x_says_none_of": x_tags, "y": yslug, "y_file": y.rel,
            "y_evidence_type": ytype, "y_year": str(y.meta.get("year") or ""),
            "y_line": line, "y_section": heading, "y_sentence": _clip(sent, 360), "via": via,
            "y_words": sorted({w for l in use for w in l[3]}), "kind_match": kind_match,
            "tier": "contradicted" if kind_match else "later-item-not-recorded",
            "strength": _critique_strength(sorted({w for l in use for w in l[3]})),
        })
    order = {"directed": 0, "replication-word": 1, "typed-only": 2}
    hits.sort(key=lambda h: (not h["kind_match"], order[h["strength"]], h["via"] != "wikilink",
                             h["file"], h["y"]))
    return hits, dict(cut)


DIRECT_TEST_RE = re.compile(
    r"\b(?:direct(?:ly)? tests?\b|tested directly|near-direct test|tests? (?:of )?(?:this|the) "
    r"(?:claim|hypothesis|prediction)|(?:claim|hypothesis|prediction) (?:has been|was|is|is now) "
    r"(?:tested|confirmed|refuted|supported|settled|answered)|already (?:been )?tested|"
    r"(?:has|have) (?:now |since )?been tested|was tested|(?:settles?|answers?|confirms?|refutes?|"
    r"contradicts?) (?:it|this|the (?:claim|hypothesis|prediction))|no longer untested|"
    r"preregistered test of)", re.I)
NEGATION_RE = re.compile(
    r"\b(?:no|not|never|none|neither|nor|without|cannot|can't|would|could|should|if|until|"
    r"unless|yet to|proposed?|proposes|stays?|remains?|untested|whether|lacks?|missing|"
    r"must|needs?|to be|does not|do not|did not)\b", re.I)
TEST_LINK_RE = re.compile(r"\btest|refut|confirm|contradict|answer|settl|support|bears? on|against", re.I)
DESIGN_RE = re.compile(
    r"randomi[sz]|experiment|preregist|pre-regist|\btrial|natural experiment|"
    r"difference-in-difference|instrumental|regression discontinuity|meta-analy|replicat|"
    r"field study|panel", re.I)
TESTED_HEAD_RE = re.compile(r"already tested|tested so far|existing tests?|direct tests?", re.I)


def hypothesis_units(docs: list[Doc]) -> list[tuple[Doc, str, str]]:
    """(doc, unit kind, claim text) for frontier hypothesis files and hypothesis-graded
    cards and ledger claims."""
    units = []
    for d in docs:
        sec = lambda name: " ".join(p.text for p in d.paras if p.heading.split(" > ")[0] == name)  # noqa: E731
        if d.rel.startswith("frontier/") and d.slug.startswith("hypothesis-"):
            units.append((d, "frontier-hypothesis", sec("Hypothesis") or d.title))
        elif d.etype == "model-card" and d.meta.get("grade") == "hypothesis":
            units.append((d, "hypothesis-card", sec("Claim") or d.title))
        elif d.etype == "claim" and d.meta.get("grade") == "hypothesis":
            units.append((d, "hypothesis-claim", str(d.meta.get("claim") or d.title)))
    return units


def check_untested(docs: list[Doc], lib: Library, items: dict[str, Item], index: Index,
                   design_threshold: float = DESIGN_THRESHOLD) -> tuple[list[dict], dict]:
    """A hypothesis whose own text, a note that links it, or a note it cites describes a test."""
    hits = []
    units = hypothesis_units(docs)
    chunk_ids_by_item: dict[str, list[int]] = defaultdict(list)
    for i, c in enumerate(index.chunks):
        chunk_ids_by_item[c.item].append(i)
    info = {"units": len(units), "units_with_tested_section": 0}
    for d, ukind, claim in units:
        has_tested = any(TESTED_HEAD_RE.search(p.heading) for p in d.paras)
        info["units_with_tested_section"] += has_tested
        base = {"check": "untested-but-tested-section", "cls": "live", "record_kind": "",
                "file": d.rel, "unit": d.slug, "unit_kind": ukind,
                "claim": _clip(claim, 300), "has_tested_section": has_tested}
        # (a) the unit's own text states a direct test, without a negation in the sentence.
        for p in d.paras:
            if any(SEARCHED_HEAD_RE.match(h.strip()) for h in p.heading.split(" > ") if h):
                continue
            if re.match(r"(?:Proposed test|What would count against it|What would change the grade)",
                        p.heading.split(" > ")[0]):
                continue
            spans = record_spans(p.text)
            for a, b, sent, _ in _iter_sentences(p):
                m = DIRECT_TEST_RE.search(sent)
                if not m or NEGATION_RE.search(sent):
                    continue
                if any(x <= a + m.start() < y for x, y, _ in spans):
                    continue
                hits.append({**base, "signal": "own-text", "line": p.line_at(a),
                             "heading": p.heading, "sentence": _clip(sent), "phrase": m.group(0)})
        # (b) a library note links the unit on a line with a test word.
        for y in lib.notes.values():
            if d.slug not in y.links:
                continue
            for p in y.paras:
                if f"[[{d.slug}" not in p.text:
                    continue
                for a, b, sent, _ in _iter_sentences(p):
                    if f"[[{d.slug}" in sent and TEST_LINK_RE.search(sent):
                        hits.append({**base, "signal": "note-links-unit", "line": 0,
                                     "unit_cites_note": y.slug in d.links,
                                     "heading": "", "sentence": _clip(sent), "note": y.slug,
                                     "note_file": y.rel, "note_line": p.line_at(a),
                                     "note_section": p.heading,
                                     "phrase": TEST_LINK_RE.search(sent).group(0)})
        # (c) a cited note's Method or findings describe a design close to the claim.
        cited = {l for l in d.links if l in lib.notes}
        for f in ("sources", "supporting", "opposing"):
            cited |= {str(x) for x in as_list(d.meta.get(f)) if str(x) in lib.notes}
        if not cited or not claim.strip():
            continue
        q = index.query_vector([(claim, 2.0), (d.title, 1.0)])
        acc = index.scores(q)
        scored = []
        for slug in cited:
            best = (0.0, -1)
            for i in chunk_ids_by_item.get(f"note:{slug}", ()):
                c = index.chunks[i]
                if c.section not in ("Method", "Key findings", "Thesis"):
                    continue
                if not DESIGN_RE.search(c.text):
                    continue
                sc = acc.get(i, 0.0)
                if sc > best[0]:
                    best = (sc, i)
            if best[0] >= design_threshold:
                scored.append((best[0], slug, best[1]))
        for sc, slug, i in sorted(scored, reverse=True)[:3]:
            c = index.chunks[i]
            hits.append({**base, "signal": "cited-note-design", "line": 0, "heading": "",
                         "sentence": "", "note": slug, "note_file": c.file, "note_line": c.line,
                         "note_section": c.section, "note_text": _clip(c.text, 360),
                         "score": round(sc, 3), "shared": index.shared_terms(q, i),
                         "evidence_type": lib.notes[slug].meta.get("evidence_type"),
                         "phrase": DESIGN_RE.search(c.text).group(0)})
    order = {"note-links-unit": 0, "own-text": 1, "cited-note-design": 2}
    hits.sort(key=lambda h: (h["file"], order[h["signal"]], h.get("unit_cites_note", False),
                             -h.get("score", 0)))
    return hits, info


# ----------------------------------------------------------------------------
# Run and report
# ----------------------------------------------------------------------------

# Folders whose statements are claims of the knowledge base itself. The rest (exam
# answers, reasoning files, methods guides, source notes) restate them.
CORE_FOLDERS = ("frontier", "map", "ledger", "cases", "applications", "synthesis")


def is_fresh(c: dict) -> bool:
    """A candidate the statement's file does not already name or point to."""
    return not c["file_cites"] and not c["paragraph_links_file"]


def best_fresh(s: Statement) -> float:
    return max((c["score"] for c in s.candidates if is_fresh(c)), default=0.0)


def triage_rank(s: Statement) -> tuple:
    """Order of a similarity list: best fresh candidate first, then best candidate."""
    return (-best_fresh(s), -s.candidates[0]["score"], s.file, s.line)


def exact_on_triage(h: dict) -> bool:
    """Exact hits that belong on the triage list."""
    if h["check"] == "no-note-but-note-exists":
        return h["cls"] == "live" or (h["file"] == "HANDOFF.md" and h["match"] == "id")
    if h["check"] == "no-critique-but-critique-linked":
        return h["kind_match"] or h["strength"] == "directed"
    return True


def run(root: Path | None = None, threshold: float = DEFAULT_THRESHOLD, top: int = DEFAULT_TOP,
        strong: float = STRONG_THRESHOLD, include_frontmatter: bool = False,
        do_calibrate: bool = False) -> dict:
    with repo_root(root):
        docs = load_docs()
        lib = Library(docs)
        statements = extract_statements(docs, include_frontmatter=include_frontmatter)
        items, info = build_evidence(docs, lib)
        index = pair_statements(statements, items, docs, threshold=threshold, top=top)
        cal = calibrate(statements, items, docs, index) if do_calibrate else None
        h1, cut1 = check_no_note(docs, lib, info["resolved"])
        h2, cut2 = check_no_critique(statements, docs, lib, info["resolved"])
        h3, info3 = check_untested(docs, lib, items, index)
    exact = h1 + h2 + h3
    for n, h in enumerate(exact, 1):
        h["id"] = f"X{n:04d}"
    by_place = defaultdict(list)
    for s in statements:
        by_place[(s.file, s.line)].append(s)
    for h in exact:
        for s in by_place.get((h["file"], h.get("line", -1)), []):
            s.exact.append(h["id"])

    kinds = Counter(i.kind for i in items.values())
    live = [s for s in statements if s.cls == "live"]
    paired_live = [s for s in live if s.paired]
    with_cand = [s for s in paired_live if s.candidates]
    bins = sorted([s for s in with_cand if s.kind == "unknown-bin"], key=lambda s: (s.file, s.line))
    strong_live = sorted([s for s in with_cand if s.kind == "substantive" and best_fresh(s) >= strong],
                         key=triage_rank)
    core = [s for s in strong_live if s.folder in CORE_FOLDERS]
    other = [s for s in strong_live if s.folder not in CORE_FOLDERS]
    listed = {s.id for s in bins} | {s.id for s in strong_live}
    weak = [s for s in with_cand if s.id not in listed]
    none = [s for s in paired_live if not s.candidates]
    by_folder: dict[str, Counter] = defaultdict(Counter)
    for s in statements:
        by_folder[s.folder][s.cls] += 1
    n_exact_triage = Counter(h["check"] for h in exact if exact_on_triage(h))
    counts = {
        "files_scanned": len(docs),
        "statements": len(statements),
        "live": len(live),
        "record": len(statements) - len(live),
        "by_folder": {f: dict(c) for f, c in sorted(by_folder.items())},
        "by_kind_live": dict(Counter(s.kind for s in live)),
        "by_record_kind": dict(Counter(s.record_kind for s in statements if s.cls == "record")),
        "evidence_items": {
            "library_notes": kinds["note"], "unlinked_studies": kinds["mention"],
            "handoff_request_lines": kinds["request"],
            "unlinked_studies_with_id": sum(
                1 for i in items.values()
                if i.kind == "mention" and any(not k.startswith("ay:") for k in i.ids)),
            "chunks": len(index.chunks)},
        "cut": {
            "bibliographic_not_paired": sum(1 for s in statements if s.kind == "bibliographic"),
            "critique_absence_not_paired": sum(1 for s in statements if s.kind == "critique-absence"),
            "source_scope_not_paired": sum(1 for s in statements if s.kind == "source-scope"),
            "no_note_not_paired": sum(1 for s in statements if s.kind == "no-note"),
            "candidates_cited_in_own_paragraph": sum(s.n_paragraph_cited for s in statements),
            "bare_author_year_phrases_dropped": info["weak_author_year_dropped"],
            "own_record_ids_skipped": info["own_record_ids_skipped"],
            "no_note_check": cut1, "no_critique_check": cut2,
        },
        "similarity": {
            "threshold": threshold, "strong_threshold": strong, "top": top,
            "statements_paired": sum(1 for s in statements if s.paired),
            "live_paired": len(paired_live),
            "live_with_candidate": len(with_cand),
            "live_without_candidate": len(none),
            "pairs_above_threshold_live": sum(len(s.candidates) for s in paired_live),
            "pairs_above_threshold_record": sum(len(s.candidates) for s in statements
                                                if s.cls == "record"),
            "pairs_above_strong_live": sum(1 for s in paired_live for c in s.candidates
                                           if c["score"] >= strong),
            "fresh_pairs_above_strong_live": sum(1 for s in paired_live for c in s.candidates
                                                 if c["score"] >= strong and is_fresh(c)),
            "record_with_candidate": sum(1 for s in statements if s.cls == "record" and s.candidates),
            "record_without_candidate": sum(1 for s in statements
                                            if s.cls == "record" and s.paired and not s.candidates),
        },
        "exact": {
            "no-note-but-note-exists": {
                "live": sum(1 for h in h1 if h["cls"] == "live"),
                "record": sum(1 for h in h1 if h["cls"] == "record"),
                "live_by_id": sum(1 for h in h1 if h["cls"] == "live" and h["match"] == "id"),
                "live_by_author_year": sum(1 for h in h1 if h["cls"] == "live" and h["match"] != "id"),
            },
            "no-critique-but-critique-linked": {
                "total": len(h2), "contradicted": sum(1 for h in h2 if h["kind_match"]),
                "later_item_not_recorded": sum(1 for h in h2 if not h["kind_match"]),
                "later_item_directed": sum(1 for h in h2 if not h["kind_match"]
                                           and h["strength"] == "directed"),
            },
            "untested-but-tested-section": {
                "units": info3["units"],
                "units_with_tested_section": info3["units_with_tested_section"],
                "total": len(h3), **dict(Counter(h["signal"] for h in h3)),
            },
        },
        "triage": {
            "exact_no_note": n_exact_triage["no-note-but-note-exists"],
            "exact_no_critique": n_exact_triage["no-critique-but-critique-linked"],
            "exact_untested": n_exact_triage["untested-but-tested-section"],
            "unknown_bin_with_candidate": len(bins),
            "strong_fresh_core_folders": len(core),
            "strong_fresh_other_folders": len(other),
        },
    }
    counts["triage"]["recommended"] = sum(
        counts["triage"][k] for k in ("exact_no_note", "exact_no_critique", "exact_untested",
                                      "unknown_bin_with_candidate", "strong_fresh_core_folders"))
    return {"counts": counts, "statements": statements, "exact": exact, "bins": bins,
            "core": core, "other": other, "weak": weak, "none": none,
            "calibration": cal, "items": items}


def _fmt_cand(c: dict) -> str:
    marks = ["library note" if c["kind"] == "note" else
             ("librarian request" if c["kind"] == "request" else "unlinked mention")]
    marks.append("other file" if c["other_file"] else "same file")
    if c["file_cites"]:
        marks.append("file names it elsewhere")
    if c["paragraph_links_file"]:
        marks.append("paragraph points to that file")
    if c["kind"] == "mention" and not c["strong_id"]:
        marks.append("author-year only")
    if c["in_handoff"] and c["kind"] != "request":
        marks.append("in HANDOFF")
    if c.get("evidence_type"):
        marks.append(str(c["evidence_type"]))
    if c["design_words"]:
        marks.append("design words")
    if c["recorded_as"]:
        marks.append(f"recorded as: {c['recorded_as']}")
    if c.get("n_mentions") and c["n_mentions"] > 1:
        marks.append(f"{c['n_mentions']} mentions")
    label = c["label"][:90] + (f" (+{len(c['also'])} more on the line)" if c["also"] else "")
    where = f"{c['file']}:{c['line']}" + (f" ({c['section']})" if c["section"] else "")
    return (f"  - {c['score']:.2f} `{label}` [{'; '.join(marks)}] at {where}; "
            f"shared: {', '.join(c['shared'])}\n    > {_clip(c['text'], 260)}")


def _statement_block(A, s: Statement, max_cands: int) -> None:
    ex = f"; exact: {', '.join(s.exact)}" if s.exact else ""
    trig = f"; triggers: {', '.join(s.triggers[:4])}" if s.triggers else ""
    A(f"- **{s.id}** line {s.line}, under `{s.heading or '-'}`{trig}{ex}")
    A(f"  > {s.sentence}")
    ordered = sorted(s.candidates, key=lambda c: (not is_fresh(c), -c["score"]))
    for cnd in ordered[:max_cands]:
        A(_fmt_cand(cnd))
    if len(s.candidates) > max_cands:
        A(f"  - ({len(s.candidates) - max_cands} more in the JSON)")


def _by_file(A, group: list[Statement], max_cands: int, ordered: bool) -> None:
    by_file: dict[str, list[Statement]] = defaultdict(list)
    for s in group:
        by_file[s.file].append(s)
    files = sorted(by_file.items(), key=(lambda kv: min(triage_rank(x) for x in kv[1])) if ordered
                   else (lambda kv: kv[0]))
    for f, ss in files:
        A(f"### `{f}` ({len(ss)})")
        A("")
        for s in sorted(ss, key=lambda s: s.line):
            _statement_block(A, s, max_cands)
        A("")


def write_report(result: dict, path: Path, argv: list[str]) -> tuple[Path, Path]:
    stem_path = path.with_suffix("") if path.suffix in (".md", ".json") else path
    md_path, json_path = Path(str(stem_path) + ".md"), Path(str(stem_path) + ".json")
    c = result["counts"]
    today = _dt.date.today().isoformat()
    cmd = "python3 tools/absence_check.py " + " ".join(argv)
    statements: list[Statement] = result["statements"]
    exact = result["exact"]
    sim, tri, x = c["similarity"], c["triage"], c["exact"]

    # JSON: one statement and one exact hit per line, so `grep A0123` finds a whole record.
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))  # noqa: E731
    head = {"date": today, "command": cmd, "counts": c, "calibration": result["calibration"],
            "triage": {
                "exact": [h["id"] for h in exact if exact_on_triage(h)],
                "unknown_bin": [s.id for s in result["bins"]],
                "strong_fresh_core_folders": [s.id for s in result["core"]],
                "strong_fresh_other_folders": [s.id for s in result["other"]]}}
    with json_path.open("w", encoding="utf-8") as fh:
        fh.write("{\n")
        for k, v in head.items():
            fh.write(f"{json.dumps(k)}:{dump(v)},\n")
        fh.write('"exact":[\n' + ",\n".join(dump(h) for h in exact) + "\n],\n")
        fh.write('"statements":[\n' + ",\n".join(dump(s.public()) for s in statements) + "\n]\n}\n")

    L: list[str] = []
    A = L.append
    n_live_exact = sum(1 for h in exact if h["cls"] == "live")
    A("# Absence-claim check")
    A("")
    A(f"- Date: {today}")
    A(f"- Command: `{cmd}`")
    A(f"- Counts: {c['statements']} absence statements in {c['files_scanned']} files "
      f"({c['live']} live, {c['record']} record); {len(exact)} exact-check hits "
      f"({n_live_exact} live); {sim['pairs_above_threshold_live']} live similarity pairs at or "
      f"above {sim['threshold']} ({sim['fresh_pairs_above_strong_live']} fresh pairs at or above "
      f"{sim['strong_threshold']}); {sim['live_without_candidate']} live paired statements with "
      f"no candidate.")
    A(f"- Recommended triage list: {tri['recommended']} items. Exact hits: "
      f"{tri['exact_no_note']} (section 1), {tri['exact_no_critique']} (sections 2a and 2b), "
      f"{tri['exact_untested']} (section 3). Similarity: {tri['unknown_bin_with_candidate']} "
      f"Unknown-bin items (section 4) and {tri['strong_fresh_core_folders']} other statements in "
      f"frontier, map, ledger, cases and applications with a fresh strong candidate (section 5a). "
      f"Section 5b ({tri['strong_fresh_other_folders']} statements in exams, mind, methods, "
      f"forecasts and library) is a second pass.")
    A("")
    A("Answer by id: `X....` for an exact-check hit, `A....` for a statement. The JSON file "
      "beside this one holds every statement, candidate and record, one per line.")
    A("")
    A("Quoted lines show wikilinks with single brackets (`[slug]`), so that this report adds no "
      "links to the repository. The JSON keeps the text as it stands in the file.")
    A("")
    A("How to read a candidate line: cosine score, the study, marks, where it is recorded, the "
      "words it shares with the statement, then the recorded text. `fresh` means the "
      "statement's file does not name the study anywhere and does not point to the file that "
      "records it. A pair is a lead, not a verdict: open the note before changing a line.")
    A("")
    A("## Summary")
    A("")
    A("### Absence statements by folder")
    A("")
    A("| folder | live | record | total |")
    A("|---|---|---|---|")
    for f, cc in c["by_folder"].items():
        A(f"| {f} | {cc.get('live', 0)} | {cc.get('record', 0)} | {cc.get('live', 0) + cc.get('record', 0)} |")
    A(f"| **all** | {c['live']} | {c['record']} | {c['statements']} |")
    A("")
    A("Live statements by kind: " + ", ".join(f"{k} {v}" for k, v in sorted(c["by_kind_live"].items())) + ".")
    A("")
    A("Records by kind: " + ", ".join(f"{k} {v}" for k, v in sorted(c["by_record_kind"].items())) + ".")
    A("")
    A("Kinds. `unknown-bin`: a bullet filed under an Unknown heading or label. `substantive`: "
      "says no study, test, replication, evidence or measurement exists, or that something is "
      "untested, unknown or open. `source-scope`: says what one source holds or what was read of "
      "it (\"the abstract gives no figure\"). `critique-absence`: a source note says no "
      "replication or critique was found. `bibliographic`: only no retraction or correction. "
      "`no-note`: a named study has no note or is not cited as support.")
    A("")
    A("### Evidence index")
    A("")
    e = c["evidence_items"]
    A(f"{e['library_notes']} library notes; {e['unlinked_studies']} studies named without a note "
      f"({e['unlinked_studies_with_id']} by DOI, arXiv, SSRN, PMC, PubMed, OpenAlex, NBER or "
      f"registry id, the rest by author and year only); {e['handoff_request_lines']} request and "
      f"outside-study lines from HANDOFF.md section 5, W40 and W57; {e['chunks']} text chunks.")
    A("")
    A("### Exact checks")
    A("")
    A("| check | hits | detail |")
    A("|---|---|---|")
    n1 = x["no-note-but-note-exists"]
    A(f"| no-note-but-note-exists | {n1['live']} live, {n1['record']} record | live: {n1['live_by_id']} "
      f"by id, {n1['live_by_author_year']} by author and year |")
    n2 = x["no-critique-but-critique-linked"]
    A(f"| no-critique-but-critique-linked | {n2['total']} | {n2['contradicted']} contradicted (Y's "
      f"line matches the kind X denies); {n2['later_item_not_recorded']} later item not recorded, "
      f"{n2['later_item_directed']} of them with a critique, reply, failure or correction word |")
    n3 = x["untested-but-tested-section"]
    A(f"| untested-but-tested-section | {n3['total']} in {n3['units']} hypothesis units | "
      f"{n3.get('note-links-unit', 0)} a note links the unit on a test line; {n3.get('own-text', 0)} "
      f"own-text sentences; {n3.get('cited-note-design', 0)} cited-note designs close to the claim |")
    A("")
    A("### Similarity pairs")
    A("")
    A(f"- Threshold {sim['threshold']} (TF-IDF cosine), top {sim['top']} per statement. Strong "
      f"pair: {sim['strong_threshold']} or more.")
    A(f"- Live statements paired: {sim['live_paired']}. With at least one candidate: "
      f"{sim['live_with_candidate']}. With none: {sim['live_without_candidate']}.")
    A(f"- Live pairs at or above the threshold: {sim['pairs_above_threshold_live']}; at or above "
      f"the strong threshold: {sim['pairs_above_strong_live']}, of which fresh: "
      f"{sim['fresh_pairs_above_strong_live']}.")
    A(f"- Record statements with a candidate: {sim['record_with_candidate']} "
      f"({sim['pairs_above_threshold_record']} pairs); without: {sim['record_without_candidate']}. "
      f"Records are in the JSON only.")
    if result["calibration"]:
        cal = result["calibration"]
        A(f"- Tuning. The index was asked to find the {cal['cited_pairs']} library notes that live "
          f"statements already link in the sentence, its two neighbours or the Unknown bullet. "
          f"These are known true pairs. Share found at each threshold:")
        A("")
        A("| threshold | linked notes scored at or above it | and ranked in the top 10 | live statements with some other candidate |")
        A("|---|---|---|---|")
        for t in cal["thresholds"]:
            A(f"| {t['threshold']:.2f} | {t['cited_recall']:.0%} | {t['cited_recall_top10']:.0%} | "
              f"{t['statements_with_other_candidate']:.0%} |")
        A("")
        A(f"  The threshold {sim['threshold']} keeps about half of the known pairs. A lower one adds "
          f"candidates for nearly every statement and no longer separates them. Similarity misses "
          f"a study that answers a statement in other words; the exact checks and the Unknown-bin "
          f"list (every bullet, fresh or not) are there for that reason.")
    A("")
    A("### Cut by machine")
    A("")
    cut = c["cut"]
    A(f"- {cut['bibliographic_not_paired']} statements that only say no retraction or correction was "
      f"found: not paired by similarity (a similar note is not a retraction). Exact check 2 reads them.")
    A(f"- {cut['critique_absence_not_paired']} statements in source notes that say no replication, "
      f"critique or reply was found: not paired by similarity (their neighbours are the same "
      f"boilerplate in other notes). Exact check 2 reads them.")
    A(f"- {cut['source_scope_not_paired']} source-scope statements (what one abstract, report or "
      f"book holds, or what was read of it): not paired.")
    A(f"- {cut['no_note_not_paired']} statements that only say a named study has no note or is not "
      f"cited as support: not paired. Exact check 1 reads them.")
    A(f"- {cut['candidates_cited_in_own_paragraph']} candidates dropped because the statement's own "
      f"paragraph already names the note or study.")
    A(f"- {cut['bare_author_year_phrases_dropped']} bare `Name 2020` phrases kept out of the evidence "
      f"index: the name is nowhere marked as an author (no second author, no `et al.`, no "
      f"bracketed year, no id beside it), so it is most likely a place or an event.")
    A(f"- {cut['own_record_ids_skipped']} record ids inside source notes (OpenAlex, PubMed, PMC, "
      f"or an id on a line about versions, supplements or data) kept out of the evidence index: "
      f"they are the note's own record, not a second study.")
    A(f"- Evidence text: sentences in source notes that only record what was read or that nothing "
      f"was found are left out of the chunks.")
    A(f"- Exact check 1 cuts: {json.dumps(cut['no_note_check'])}.")
    A(f"- Exact check 2 cuts: {json.dumps(cut['no_critique_check'])}.")
    A("- Frontmatter review blocks are not scanned for absence statements (only `claim:` and "
      "`unverified_reason`; `--include-frontmatter` adds them as records). They are scanned for "
      "study mentions.")
    A("")

    # Section 1
    live1 = [h for h in exact if h["check"] == "no-note-but-note-exists" and h["cls"] == "live"]
    A("## 1. Exact check: a line says no note, and a note exists")
    A("")
    A(f"{len(live1)} live hits. Id matches first, then author-and-year matches whose line shares "
      f"at least two title words with the note (still check that it is the same paper). "
      f"The fix is usually to link the note and reread the sentence against it.")
    A("")
    for h in sorted(live1, key=lambda h: (h["match"] != "id", h["note"], h["file"], h["line"])):
        ack = " (the line may already say a note was added)" if h["acknowledged"] else ""
        A(f"- **{h['id']}** `{h['file']}:{h['line']}` [{h['match']}: {h['matched']}] -> "
          f"`{h['note']}` (status {h['note_status']}){ack}")
        A(f"  > {_clip(h['sentence'], 300)}")
    A("")
    rec1 = [h for h in exact if h["check"] == "no-note-but-note-exists" and h["cls"] == "record"]
    hand = [h for h in rec1 if h["file"] == "HANDOFF.md" and h["match"] == "id"]
    A(f"Record hits: {len(rec1)} (frontmatter review blocks, Searched lists, logs), in the JSON. "
      f"Of these, HANDOFF.md request lines whose study now has a note, matched by id: {len(hand)}.")
    A("")
    for h in hand:
        A(f"- **{h['id']}** `HANDOFF.md:{h['line']}` [{h['matched']}] -> `{h['note']}`")
    if hand:
        A("")

    # Section 2
    hits2 = [h for h in exact if h["check"] == "no-critique-but-critique-linked"]
    A("## 2. Exact check: a note says none was found, and another note discusses it")
    A("")
    A(f"{len(hits2)} hits. X is the source note that states the absence. Y is another source "
      f"note, no older than X, that links X (or names it by id or author and year) and that X "
      f"never names.")
    A("")

    def block2(h):
        A(f"- **{h['id']}** X `{h['file']}:{h['line']}` says none of: "
          f"{', '.join(t[3:] for t in h['x_says_none_of'])}. Y `{h['y_file']}:{h['y_line']}` "
          f"({h['y_evidence_type']}, {h['y_year']}; via {h['via']}; words: "
          f"{', '.join(h['y_words']) or 'none, typed ' + h['y_evidence_type']})")
        A(f"  > X: {_clip(h['sentence'], 220)}")
        A(f"  > Y: {_clip(h['y_sentence'], 300)}")

    sub = [h for h in hits2 if h["kind_match"]]
    A(f"### 2a. Contradicted ({len(sub)})")
    A("")
    A("Y's sentence uses a word for the very kind X says was not found (X: no replication, Y: "
      "replication). Several Y lines say \"not a replication\": those pass.")
    A("")
    for h in sub:
        block2(h)
    A("")
    sub = [h for h in hits2 if not h["kind_match"] and h["strength"] == "directed"]
    A(f"### 2b. Later item not recorded, with a critique word ({len(sub)})")
    A("")
    A("X denies something else (most often a retraction) and never names Y, while Y's sentence "
      "about X carries a critique, reply, failure, challenge or correction word (HANDOFF W50).")
    A("")
    for h in sub:
        block2(h)
    A("")
    sub = [h for h in hits2 if not h["kind_match"] and h["strength"] != "directed"]
    A(f"### 2c. Later item not recorded, weaker ({len(sub)})")
    A("")
    A("Y's sentence has only a replication word, or Y is typed replication or critique and "
      "links X with no such word. One line each; details in the JSON.")
    A("")
    for h in sub:
        A(f"- {h['id']} X `{h['x']}` <- Y `{h['y']}`:{h['y_line']} ({h['strength']})")
    A("")

    # Section 3
    hits3 = [h for h in exact if h["check"] == "untested-but-tested-section"]
    A("## 3. Exact check: a hypothesis that may already be tested")
    A("")
    A(f"{n3['units']} hypothesis units (frontier hypothesis files, and cards and ledger claims "
      f"graded `hypothesis`); {n3['units_with_tested_section']} have a tested section. Signals: "
      f"`note-links-unit`, a source note links the unit in a sentence with a test word; "
      f"`own-text`, the unit states a direct test in a sentence with no negation; "
      f"`cited-note-design`, a note the unit cites describes a design close to the claim "
      f"(similarity-assisted: top 3 per unit at or above {DESIGN_THRESHOLD}).")
    A("")
    by_unit: dict[str, list] = defaultdict(list)
    for h in hits3:
        by_unit[h["file"]].append(h)
    for f, hs in sorted(by_unit.items()):
        A(f"### `{f}` ({hs[0]['unit_kind']})")
        A("")
        A(f"Claim: {_clip(hs[0]['claim'], 240)}")
        A("")
        for h in hs:
            if h["signal"] == "own-text":
                A(f"- **{h['id']}** own-text, line {h['line']} ({h['heading']}), phrase `{h['phrase']}`")
                A(f"  > {_clip(h['sentence'], 300)}")
            elif h["signal"] == "note-links-unit":
                cites = "the unit cites this note" if h["unit_cites_note"] else "THE UNIT DOES NOT CITE THIS NOTE"
                A(f"- **{h['id']}** note-links-unit: `{h['note_file']}:{h['note_line']}` "
                  f"({h['note_section']}); {cites}")
                A(f"  > {_clip(h['sentence'], 300)}")
            else:
                A(f"- **{h['id']}** cited-note-design {h['score']:.2f}: `{h['note_file']}:{h['note_line']}` "
                  f"({h['note_section']}; {h['evidence_type']}); shared: {', '.join(h['shared'])}")
                A(f"  > {_clip(h['note_text'], 300)}")
        A("")

    # Section 4
    bins = result["bins"]
    A("## 4. Unknown-bin items with a candidate")
    A("")
    n_bins = c["by_kind_live"].get("unknown-bin", 0)
    A(f"{len(bins)} of {n_bins} bullets filed under an Unknown heading or label have at least one "
      f"candidate at or above {sim['threshold']} outside their own paragraph. All are listed, "
      f"fresh or not: in the gate 5 triage this class failed most often, and the theme files "
      f"cite so many notes that a study cited in another section can still answer an Unknown.")
    A("")
    _by_file(A, bins, max_cands=4, ordered=False)

    # Section 5
    A("## 5. Other live statements with a fresh strong candidate")
    A("")
    A(f"Substantive statements with at least one candidate at or above {sim['strong_threshold']} "
      f"that the statement's file names nowhere. Files are ordered by their best fresh score. "
      f"Up to three candidates each; the rest are in the JSON.")
    A("")
    A(f"## 5a. Frontier, map, ledger, cases, applications ({len(result['core'])})")
    A("")
    _by_file(A, result["core"], max_cands=3, ordered=True)
    A(f"## 5b. Exams, mind, methods, forecasts, library ({len(result['other'])})")
    A("")
    A("Second pass. Most of these restate a card, claim or case: fix the twin first, then "
      "carry the fix here.")
    A("")
    _by_file(A, result["other"], max_cands=2, ordered=True)

    # Section 6
    weak = result["weak"]
    A("## 6. Other live statements with a weaker candidate")
    A("")
    A(f"{len(weak)} statements whose best fresh candidate is under {sim['strong_threshold']}, or "
      f"whose candidates are all named elsewhere in the same file. One entry each: id, line, "
      f"best candidate and its score. Candidates are in the JSON.")
    A("")
    by_file: dict[str, list[Statement]] = defaultdict(list)
    for s in weak:
        by_file[s.file].append(s)
    for f, ss in sorted(by_file.items()):
        parts = []
        for s in sorted(ss, key=lambda s: s.line):
            b = s.candidates[0]
            parts.append(f"{s.id} l.{s.line} -> {b['label'].split(' ')[0][:44].rstrip(',')} {b['score']:.2f}")
        A(f"- `{f}`: " + "; ".join(parts))
    A("")
    none = result["none"]
    A("## 7. Live statements with no candidate")
    A("")
    A(f"{len(none)} paired live statements have no candidate at or above {sim['threshold']} outside "
      f"their own paragraph. By folder: " + ", ".join(
          f"{k} {v}" for k, v in sorted(Counter(s.folder for s in none).items())) +
      ". In the JSON they carry `\"paired\":true` and `\"candidates\":[]`.")
    A("")
    # Quoted lines are clipped, and a clipped `[[slug` would read as a broken link to the
    # validator. The Markdown shows every wikilink with single brackets; the JSON keeps them.
    md = "\n".join(L) + "\n"
    md_path.write_text(md.replace("[[", "[").replace("]]", "]"), encoding="utf-8")
    return md_path, json_path


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--report", metavar="PATH", help="write PATH.md and PATH.json")
    ap.add_argument("--threshold", type=float, default=DEFAULT_THRESHOLD,
                    help=f"cosine floor for a similarity pair (default {DEFAULT_THRESHOLD})")
    ap.add_argument("--strong", type=float, default=STRONG_THRESHOLD,
                    help=f"cosine floor for the triage list (default {STRONG_THRESHOLD})")
    ap.add_argument("--top", type=int, default=DEFAULT_TOP, help="candidates kept per statement")
    ap.add_argument("--include-frontmatter", action="store_true",
                    help="also scan frontmatter review blocks, as records")
    ap.add_argument("--calibrate", action="store_true",
                    help="score the notes that statements already link, to tune the threshold")
    ap.add_argument("--root", type=Path, default=None, help="repository root (default: this repo)")
    args = ap.parse_args(argv)

    result = run(root=args.root, threshold=args.threshold, top=args.top, strong=args.strong,
                 include_frontmatter=args.include_frontmatter, do_calibrate=args.calibrate)
    c = result["counts"]
    sim, x, tri = c["similarity"], c["exact"], c["triage"]
    print(f"absence_check: {c['statements']} statements ({c['live']} live, {c['record']} record) "
          f"in {c['files_scanned']} files")
    print(f"  evidence: {c['evidence_items']['library_notes']} notes, "
          f"{c['evidence_items']['unlinked_studies']} unlinked studies, "
          f"{c['evidence_items']['handoff_request_lines']} HANDOFF lines")
    print(f"  exact: no-note {x['no-note-but-note-exists']['live']} live / "
          f"{x['no-note-but-note-exists']['record']} record; no-critique "
          f"{x['no-critique-but-critique-linked']['total']} "
          f"({x['no-critique-but-critique-linked']['contradicted']} contradicted); untested "
          f"{x['untested-but-tested-section']['total']}")
    print(f"  similarity: {sim['pairs_above_threshold_live']} live pairs >= {sim['threshold']}; "
          f"{sim['live_with_candidate']} live statements with a candidate, "
          f"{sim['live_without_candidate']} without")
    print(f"  triage: {tri['recommended']} recommended ({json.dumps(tri)})")
    if args.calibrate:
        for t in result["calibration"]["thresholds"]:
            print(f"  calibrate {t}")
    if args.report:
        root = (args.root or V.ROOT).resolve()
        rp = Path(args.report)
        rp = rp if rp.is_absolute() else root / rp
        md, js = write_report(result, rp, argv)
        print(f"  wrote {md} and {js}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
