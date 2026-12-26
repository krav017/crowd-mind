#!/usr/bin/env python3
"""Carry-back checker: held studies that a file's own sources point at but the file omits.

Red-team round 1 failed on one defect class: a study the library holds is not
carried into the file that needs it. A card says "untested" or "only a same-lab
replication" while another library note records a replication, a critique, a
reply or a follow-up. This tool lists, for every unit, the held items that the
link graph ties to it. It reports; it never edits a note.

Units: model cards (map/), ledger claims (ledger/claims/), cases (cases/),
frontier files, the synthesis, mind files and library source notes. README
files, generated indexes and work/ are skipped.

`cited(U)` is every library slug the unit links: frontmatter `sources`,
`supporting`, `opposing`, and `[[...]]` in the body.

Routes (the `route` field of a candidate B):
  a-sec    a note A in cited(U) links B inside its "Replication and critique"
           section, and U does not link B
  a-back   B links a note A in cited(U), U does not link B, and either B is a
           replication, meta-analysis, large preregistered study or critique,
           or the sentence that carries the link holds a cue word (replicat,
           fail, critiqu, reply, conflict, against, did not, extend, ...)
  b        sibling drift between a card and a ledger claim. The two are siblings
           when they share at least two cited library slugs or one links the
           other. B sits in the sibling's `supporting`, `opposing` or `sources`
           and U does not link it. A full `b` needs a close sibling: three
           shared slugs, or two shared slugs and a link
  b-body   a close sibling links B in its body only
  b-weak   the sibling is not close: a link with fewer than two shared slugs,
           or exactly two shared slugs and no link
  c        the same drift between two cards, or two claims, that link each
           other (body or `related`) and share at least two cited slugs;
           frontmatter lists only
  back     for a library note A: B links A (same type-or-cue filter) and A does
           not link B: the missing back-link. An older B needs a cue word
  hop      for a library note A: a note that A links in its own "Replication
           and critique" section links B in its own, B is a replication,
           critique, meta-analysis or large preregistered study, B is not older
           than A, and A does not link B. `answers` names the note in between

Inline items, listed apart from the candidates: a study with no note of its
own, named by DOI, arXiv, SSRN, PubMed or registry id, or by author and year,
inside the "Replication and critique" section of a note in cited(U), and not
named in U by that id or by that author and year. For a library note the item
sits one step away, so only an item dated later than the note is kept.

Score, so the worst sort first:
  +3  B is a replication, critique, meta-analysis or large preregistered study
  +2  B's year is later than the year of the A it answers (hop: than the unit)
  +1  per distinct cue word in the sentence that carries the link, at most 3
  +2  found by a link route (a-sec, a-back, back, hop) and by route b;
      +1 when the second route is only b-body, b-weak or c
  +1  a close sibling lists B in frontmatter; +2 when the list is `opposing`
  A candidate found only by b-body, b-weak or c scores at most 2.
  An inline item starts at 2 with an identifier and at 1 with author and year
  only, then takes the year and cue terms above. Its year is known only when
  the sentence gives author and year.
The first four lines are the phase 8 brief. The sibling terms and the cap were
tuned on the round 1 findings so that a topic neighbour does not outrank a
study that answers one of the unit's own sources.

Thinness lines: sentences of the unit that say "only one", "a single study",
"same-lab", "not replicated", "untested", "no source note", "preprint only",
"no direct test" and the like, with the file line. A carried-in study most
often contradicts one of these. The absence phrases are the regular
expressions of tools/absence_check.py; the counting phrases are added here.

A note with `verified: false` stays a candidate and is flagged `unverified`:
a unit may name it and may not cite it as support.

Limits. The tool reads links, not meaning. A candidate is a lead: a human or an
agent must open B and judge whether it bears on the unit's claim. A held study
that no library note ties to the unit's sources, and no sibling cites, cannot
be found here; tools/absence_check.py pairs by wording and may find it. A
candidate may already be told in the unit in prose without a link.

Standard library plus PyYAML (through tools/validate.py). No network. The output
carries no date and is sorted, so two runs on the same tree are byte-identical.

Usage:
  python3 tools/carryback.py --report work/carryback       # work/carryback.md and .json
  python3 tools/carryback.py --paths map ledger/claims     # restrict units
  python3 tools/carryback.py --unit <slug>                 # one unit, printed
  python3 tools/carryback.py --min-score 3                 # the default; 0 lists every lead
  python3 -m pytest tools/tests/test_carryback.py -q
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import absence_check as AC  # noqa: E402
import validate as V  # noqa: E402
from validate import CODE_RE, LINK_RE, as_list  # noqa: E402

# ----------------------------------------------------------------------------
# Scope and constants
# ----------------------------------------------------------------------------

DEFAULT_PATHS = ("map", "ledger/claims", "cases", "frontier", "synthesis", "mind", "library")
STRONG_TYPES = {"replication", "critique", "meta-analysis", "large-preregistered"}
CRITIQUE_SECTION = "replication and critique"
FM_CITE_KEYS = ("sources", "supporting", "opposing")
SHARED_MIN = 2            # cited slugs two siblings must share
CUE_CAP = 3               # most points the cue words of one sentence can add
SENT_CLIP = 200
DEFAULT_MIN_SCORE = 3     # below this a lead has one weak signal or none
TIERS = (0, 3, 5, 7)      # score floors shown in the summary
WEAK_CAP = 2              # most a candidate found only by a weak route can score
HOP_STRONG_ONLY = True    # route hop keeps replications, critiques, meta-analyses, preregistered
UNIT_ORDER = ["card", "claim", "case", "frontier", "synthesis", "mind", "note", "library"]
ROUTE_ORDER = ["a-sec", "a-back", "b", "b-body", "b-weak", "c", "back", "hop"]
WEAK_ROUTES = {"b-body", "b-weak", "c"}
A_ROUTES = {"a-sec", "a-back", "back", "hop"}

# Cue words. The first block is the list in the phase 8 brief. The second block was
# added while tuning against the round 1 red-team findings (work/redteam-r1-*.md).
_CUES = [
    ("replicat", r"replicat"), ("fail", r"fail"), ("critiqu", r"critiqu|critici"),
    ("reply", r"repl(?:y|ies)\b"), ("rejoinder", r"rejoinder"), ("comment", r"comment"),
    ("correct", r"correct(?!ly\b)"), ("erratum", r"errat(?:um|a)\b|corrigend"),
    ("retract", r"retract"), ("reanalys", r"re-?analy[sz]"), ("contradict", r"contradict"),
    ("conflict", r"conflict"), ("against", r"against\b"), ("null", r"null\b"),
    ("did-not", r"(?:did|could) not\b"), ("withdr", r"withdr[ae]w"),
    ("extend", r"extend|extension"), ("follow-up", r"follow(?:-| )up|followed up"),
    ("meta-analy", r"meta-?analy"),
    # tuned additions
    ("oppos", r"oppos"), ("disagree", r"disagree"), ("refut", r"refut|rebut"),
    ("dispute", r"disput|challeng"),
    ("reuse", r"reus(?:e|es|ed|ing)\b|re-?r[au]n\b|re-?test|reproduc"),
    ("another-team", r"(?:another|different|second|separate|outside) (?:team|lab|group)\b"),
]
CUE_RES = [(name, re.compile(r"\b(?:" + rx + r")", re.I)) for name, rx in _CUES]

# Thinness phrases. The absence phrases are reused from absence_check.TRIGGERS; the
# rest are the counting phrases that tool does not look for.
_AC_THIN_TAGS = ("untested", "not-tested", "no-test", "no-replication", "no-note")
_AC_TRIGGERS = {tag: rx for tag, rx in AC.TRIGGERS}
THIN_RES: list[tuple[str, re.Pattern]] = [(t, _AC_TRIGGERS[t]) for t in _AC_THIN_TAGS] + [
    (tag, re.compile(rx, re.I)) for tag, rx in [
        ("only-one", r"\bonly (?:one|a single)\b|\bthe only (?:study|test|experiment|replication|trial|source|team|lab)\b"),
        ("single-study", r"\b(?:a|one) single (?:study|test|experiment|paper|team|lab|source|trial)\b|\bsingle[- ]study\b"),
        ("one-clear", r"\bone clear\b"),
        ("no-independent", r"\bno independent\b|\bnot (?:been )?independently\b"),
        ("same-lab", r"\bsame[- ](?:lab|team|group)\b"),
        ("only-a", r"\bonly an? (?:[\w-]+ ){0,2}(?:replication|study|test|experiment|critique|preprint|abstract)\b"),
        ("without-notes", r"\bwithout (?:source |library )?notes?\b"),
        ("no-journal-version", r"\bno journal version\b|\bnot (?:yet )?(?:peer[- ]reviewed|published in a journal)\b"),
        ("preprint-only", r"\bpreprint only\b|\bonly (?:as )?a preprint\b|\bstill a preprint\b"),
        ("no-direct-test", r"\bno direct (?:test|evidence|replication)s?\b"),
    ]
]


# ----------------------------------------------------------------------------
# Records
# ----------------------------------------------------------------------------

@dataclass
class LinkSent:
    """One sentence of library note `src` that links library note `dst`."""
    src: str
    dst: str
    file: str
    line: int
    section: str        # the `## ` heading the sentence sits under
    text: str
    cues: tuple         # distinct cue names in the sentence

    @property
    def in_critique(self) -> bool:
        return self.section.lower().startswith(CRITIQUE_SECTION)


@dataclass
class Cand:
    slug: str
    routes: set = field(default_factory=set)
    answers: dict = field(default_factory=dict)    # (a, route, file, line) -> record
    siblings: dict = field(default_factory=dict)   # (sibling, role) -> record


def clip(s: str, n: int = SENT_CLIP, focus: str = "") -> str:
    """Trim a sentence to `n` characters. With `focus`, a slug, the window is moved so
    the link to that slug stays in view. A wikilink is never cut in half: the
    validator would read the half as a broken link."""
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n:
        return s
    start = 0
    pos = s.find(f"[[{focus}") if focus else -1
    if pos >= 0 and pos + len(focus) + 4 > n - 3:
        start = max(0, min(pos - n // 3, len(s) - (n - 3)))
    head = "..." if start else ""
    room = n - len(head)
    tail = start + room < len(s)
    cut = s[start: start + room - (3 if tail else 0)]
    if start:
        first_close, first_open = cut.find("]]"), cut.find("[[")
        if first_close >= 0 and (first_open < 0 or first_close < first_open):
            cut = cut[first_close + 2:]            # the window opened inside a link
    if tail:
        last_open = cut.rfind("[[")
        if last_open > cut.rfind("]]"):
            cut = cut[:last_open]                  # the window closed inside a link
    return head + cut.strip() + ("..." if tail else "")


def cue_hits(text: str) -> tuple:
    bare = LINK_RE.sub(" ", text)          # a slug such as x-2016-replication is not a cue
    return tuple(name for name, rx in CUE_RES if rx.search(bare))


def year_of(meta: dict) -> int | None:
    m = re.match(r"\s*((?:1[5-9]|20)\d\d)", str(meta.get("year") or ""))
    return int(m.group(1)) if m else None


def unit_kind(doc) -> str | None:
    """The unit type of a file, or None when the file is not a unit."""
    name = doc.rel.rsplit("/", 1)[-1]
    if name == "README.md" or doc.rel in AC.GENERATED or not doc.meta:
        return None
    if doc.etype == "model-card":
        return "card"
    if doc.etype == "claim":
        return "claim"
    if doc.etype == "case":
        return "case"
    if doc.etype == "source-note":
        return "library"
    if doc.rel.startswith("library/"):
        return None                        # open texts are not notes
    for prefix, kind in (("frontier/", "frontier"), ("synthesis/", "synthesis"), ("mind/", "mind")):
        if doc.rel.startswith(prefix):
            return kind
    return "note"


def in_paths(rel: str, paths) -> bool:
    for p in paths:
        p = str(p).strip("/")
        if p in ("", ".") or rel == p or rel.startswith(p + "/"):
            return True
    return False


# ----------------------------------------------------------------------------
# The graph
# ----------------------------------------------------------------------------

class Graph:
    """Library notes, the sentences that link them, and what each file cites."""

    def __init__(self, docs: list):
        self.docs = docs
        self.by_slug: dict = {}
        for d in docs:
            self.by_slug.setdefault(d.slug, d)
        self.lib = {d.slug: d for d in docs if d.is_library}
        self.lookup = AC.Library(docs)
        self.out: dict[str, list[LinkSent]] = defaultdict(list)    # src -> sentences
        self.inn: dict[str, list[LinkSent]] = defaultdict(list)    # dst -> sentences
        self.sents: dict[str, list] = {}                           # slug -> (line, section, text)
        for slug in sorted(self.lib):
            d = self.lib[slug]
            rows = []
            for p in d.paras:
                section = p.heading.split(" > ")[0]
                for a, b in AC.split_sentences(p.text):
                    text = p.text[a:b]
                    line = p.line_at(a)
                    rows.append((line, section, text))
                    if "[[" not in text:
                        continue
                    cues = None
                    seen = set()
                    for m in LINK_RE.finditer(CODE_RE.sub("", text)):
                        dst = m.group(1).strip()
                        if dst == slug or dst not in self.lib or dst in seen:
                            continue
                        seen.add(dst)
                        if cues is None:
                            cues = cue_hits(text)
                        ls = LinkSent(slug, dst, d.rel, line, section, text, cues)
                        self.out[slug].append(ls)
                        self.inn[dst].append(ls)
            self.sents[slug] = rows
        self._cited: dict[str, frozenset] = {}
        self._text: dict[str, str] = {}

    def cited(self, doc) -> frozenset:
        """Library slugs the file links, in frontmatter lists or in the body."""
        if doc.rel not in self._cited:
            s = set(doc.links)
            for k in FM_CITE_KEYS:
                s.update(str(x) for x in as_list(doc.meta.get(k)))
            self._cited[doc.rel] = frozenset(x for x in s if x in self.lib and x != doc.slug)
        return self._cited[doc.rel]

    def text(self, doc) -> str:
        """Lower-case body and frontmatter text, for 'is it named at all' checks."""
        if doc.rel not in self._text:
            parts = [doc.body] + [p.text for p in doc.fm_paras]
            self._text[doc.rel] = "\n".join(parts).lower()
        return self._text[doc.rel]

    def year(self, slug: str) -> int | None:
        return year_of(self.lib[slug].meta)

    def etype(self, slug: str) -> str:
        return str(self.lib[slug].meta.get("evidence_type") or "")

    def passes_filter(self, ls: LinkSent) -> bool:
        """The type-or-cue filter of routes a-back and back."""
        return self.etype(ls.src) in STRONG_TYPES or bool(ls.cues)


# ----------------------------------------------------------------------------
# Routes
# ----------------------------------------------------------------------------

def _answer(c: Cand, route: str, a: str, ls: LinkSent, g: Graph, b: str,
            later_than: str | None = None) -> None:
    ya, yb = g.year(later_than or a), g.year(b)
    key = (a, route, ls.file, ls.line)
    c.routes.add(route)
    c.answers.setdefault(key, {
        "a": a, "route": route, "file": ls.file, "line": ls.line, "cues": list(ls.cues),
        "year_later": bool(ya and yb and yb > ya), "a_year": ya,
        "sentence": clip(ls.text, focus=ls.dst),
    })


def route_a(doc, g: Graph, cands: dict) -> None:
    """Routes a-sec and a-back for a unit that is not a library note."""
    cu = g.cited(doc)
    for a in sorted(cu):
        for ls in g.out.get(a, ()):                # A's critique section names B
            b = ls.dst
            if ls.in_critique and b not in cu and b != doc.slug:
                _answer(cands.setdefault(b, Cand(b)), "a-sec", a, ls, g, b)
        for ls in g.inn.get(a, ()):                # B names A
            b = ls.src
            if b not in cu and b != doc.slug and g.passes_filter(ls):
                _answer(cands.setdefault(b, Cand(b)), "a-back", a, ls, g, b)


def route_library(doc, g: Graph, cands: dict) -> None:
    """Routes back and hop for a library note."""
    a = doc.slug
    linked = g.cited(doc)
    ya = g.year(a)
    for ls in g.inn.get(a, ()):
        b = ls.src
        if b in linked or not g.passes_filter(ls):
            continue
        yb = g.year(b)
        if not ls.cues and ya and yb and yb < ya:
            continue                               # an older note that only points at A
        _answer(cands.setdefault(b, Cand(b)), "back", a, ls, g, b)
    mids = sorted({ls.dst for ls in g.out.get(a, ()) if ls.in_critique})
    for mid in mids:
        for ls in g.out.get(mid, ()):
            b = ls.dst
            if not ls.in_critique or b == a or b in linked:
                continue
            yb = g.year(b)
            if HOP_STRONG_ONLY and g.etype(b) not in STRONG_TYPES:
                continue
            if ya and yb and yb < ya:
                continue                           # an older item is background, not a follow-up
            _answer(cands.setdefault(b, Cand(b)), "hop", mid, ls, g, b, later_than=a)


def _fm_roles(doc) -> dict:
    roles: dict[str, list] = defaultdict(list)
    for k in FM_CITE_KEYS:
        for x in as_list(doc.meta.get(k)):
            roles[str(x)].append(k)
    return roles


def _links_doc(doc, other) -> bool:
    return other.slug in doc.links or other.slug in {str(x) for x in as_list(doc.meta.get("related"))}


def sibling_pairs(units: list, g: Graph) -> dict:
    """rel -> list of (sibling doc, route, shared count, linked) for cards and claims."""
    cc = [d for d in g.docs if unit_kind(d) in ("card", "claim")]
    want = {d.rel for d in units if unit_kind(d) in ("card", "claim")}
    out: dict[str, list] = defaultdict(list)
    for i, u in enumerate(cc):
        for k in cc[i + 1:]:
            shared = len(g.cited(u) & g.cited(k))
            linked = _links_doc(u, k) or _links_doc(k, u)
            cross = unit_kind(u) != unit_kind(k)
            if cross and (shared >= SHARED_MIN or linked):
                strong = shared >= SHARED_MIN + 1 or (linked and shared >= SHARED_MIN)
                route = "b" if strong else "b-weak"
            elif not cross and linked and shared >= SHARED_MIN:
                route = "c"
            else:
                continue
            if u.rel in want:
                out[u.rel].append((k, route, shared, linked))
            if k.rel in want:
                out[k.rel].append((u, route, shared, linked))
    return out


def route_siblings(doc, g: Graph, cands: dict, sibs: list) -> None:
    cu = g.cited(doc)
    for k, route, shared, linked in sorted(sibs, key=lambda t: t[0].rel):
        roles = _fm_roles(k)
        for b in sorted(g.cited(k) - cu):
            if b == doc.slug:
                continue
            fm = roles.get(b, [])
            if route == "c" and not fm:
                continue                           # same-type siblings: frontmatter lists only
            r = "b-body" if (route == "b" and not fm) else route
            c = cands.setdefault(b, Cand(b))
            c.routes.add(r)
            sent, line = "", None
            for p in k.paras:                      # the sibling's own sentence on B
                if f"[[{b}" in p.text:
                    for s0, s1 in AC.split_sentences(p.text):
                        if f"[[{b}" in p.text[s0:s1]:
                            sent, line = clip(p.text[s0:s1], focus=b), p.line_at(s0)
                            break
                    break
            c.siblings.setdefault((k.slug, r), {
                "sibling": k.slug, "sibling_type": unit_kind(k), "file": k.rel, "route": r,
                "roles": fm or ["body"], "shared": shared, "linked": linked,
                "line": line, "sentence": sent,
            })


# ----------------------------------------------------------------------------
# Inline items: studies named inside a cited note that have no note of their own
# ----------------------------------------------------------------------------

_URL_NOISE_RE = re.compile(r"https?://\S+")
_PRIMARY_IDS = ("doi:", "arxiv:", "ssrn:")


def _named_in(text: str, key: str, surname: str, year: str) -> bool:
    """True when the unit's text names the study by identifier or by author and year."""
    kind, _, ident = key.partition(":")
    if kind != "ay" and ident and ident.lower() in text:
        return True
    if surname and year:
        name = surname.replace("-", " ")
        for m in re.finditer(r"\b" + re.escape(name) + r"\b", text):
            if year in text[max(0, m.start() - 200): m.end() + 200]:
                return True
    return False


def inline_items(doc, g: Graph) -> list[dict]:
    """Outside studies named in the critique sections of the notes the unit cites."""
    cu = g.cited(doc)
    text = g.text(doc)
    found: dict[str, dict] = {}
    is_lib = unit_kind(doc) == "library"
    for a in sorted(cu):
        note = g.lib[a]
        own = g.lookup.own_ids(a)
        ya = g.year(a)
        own_author = V.first_author(note.meta).replace(" ", "-")
        base_year = g.year(doc.slug) if is_lib else ya
        for line, section, sent in g.sents.get(a, ()):
            if not section.lower().startswith(CRITIQUE_SECTION):
                continue
            ays = [x for x in AC.find_author_years(_URL_NOISE_RE.sub(" ", sent)) if x["strong"]]
            ays = [x for x in ays
                   if not (x["surname"] == own_author and ya and x["year"] == str(ya))
                   and not g.lookup.by_ay.get((x["surname"], x["year"]))]
            ids = [k for k, _, _ in AC.find_ids(sent)
                   if k not in own and not g.lookup.by_id.get(k) and not k.startswith("openalex:")]
            if any(k.startswith(_PRIMARY_IDS) for k in ids):
                ids = [k for k in ids if k.startswith(_PRIMARY_IDS)]   # PMC and PubMed ids are copies
            items = []
            if ids:
                ay = ays[0] if ays else None
                for k in sorted(set(ids)):
                    items.append((k, ay))
            else:
                for ay in ays:
                    items.append((f"ay:{ay['surname']}-{ay['year']}", ay))
            cues = cue_hits(sent)
            for key, ay in items:
                surname = ay["surname"] if ay else ""
                year = ay["year"] if ay else ""
                if _named_in(text, key, surname, year):
                    continue
                later = bool(base_year and year and int(year) > base_year)
                if is_lib and not later:
                    continue        # one step away from a note: keep later studies only
                score = (1 if key.startswith("ay:") else 2) + (2 if later else 0) + min(len(cues), CUE_CAP)
                rec = {"key": key, "label": ay["text"].strip() if ay else key,
                       "year": int(year) if year else None, "score": score, "a": a,
                       "also_in": [], "file": note.rel, "line": line, "cues": list(cues),
                       "year_later": later, "sentence": clip(sent)}
                old = found.get(key)
                if old is None:
                    found[key] = rec
                elif rec["score"] > old["score"]:          # keep the stronger sentence
                    rec["also_in"] = sorted(set(old["also_in"]) | {old["a"]} - {a})
                    found[key] = rec
                elif a != old["a"]:
                    old["also_in"] = sorted(set(old["also_in"]) | {a})
    return sorted(found.values(), key=lambda r: (-r["score"], r["key"]))


# ----------------------------------------------------------------------------
# Thinness lines
# ----------------------------------------------------------------------------

def thin_lines(doc) -> list[dict]:
    """Body lines that say the evidence is thin, with file line numbers."""
    out = []
    for p in doc.paras:
        for a, b in AC.split_sentences(p.text):
            sent = p.text[a:b]
            tags = [tag for tag, rx in THIN_RES if rx.search(sent)]
            if tags:
                out.append({"line": p.line_at(a), "tags": sorted(set(tags)), "text": clip(sent)})
    return out


# ----------------------------------------------------------------------------
# Scoring and assembly
# ----------------------------------------------------------------------------

def score_candidate(c: Cand, g: Graph) -> tuple[int, dict]:
    parts: dict[str, int] = {}
    if g.etype(c.slug) in STRONG_TYPES:
        parts["type"] = 3
    best_year, best_cue, best = 0, 0, -1
    for r in c.answers.values():
        y = 2 if r["year_later"] else 0
        q = min(len(r["cues"]), CUE_CAP)
        if y + q > best:
            best, best_year, best_cue = y + q, y, q
    if best_year:
        parts["later"] = best_year
    if best_cue:
        parts["cues"] = best_cue
    has_a = bool(c.routes & A_ROUTES)
    if has_a and "b" in c.routes:
        parts["both"] = 2
    elif has_a and c.routes & WEAK_ROUTES:
        parts["both"] = 1
    roles = {role for s in c.siblings.values() if s["route"] == "b" for role in s["roles"]}
    if roles:
        parts["listed"] = 2 if "opposing" in roles else 1
    total = sum(parts.values())
    if not has_a and "b" not in c.routes and total > WEAK_CAP:
        parts["weak_cap"] = WEAK_CAP - total
    return sum(parts.values()), parts


def build_unit(doc, g: Graph, sibs: list, min_score: int) -> dict:
    kind = unit_kind(doc)
    cands: dict[str, Cand] = {}
    if kind == "library":
        route_library(doc, g, cands)
    else:
        route_a(doc, g, cands)
    if kind in ("card", "claim"):
        route_siblings(doc, g, cands, sibs)
    text = g.text(doc)
    rows = []
    for b in sorted(cands):
        c = cands[b]
        score, parts = score_candidate(c, g)
        if score < min_score:
            continue
        note = g.lib[b]
        answers = sorted(c.answers.values(),
                         key=lambda r: (-(2 * r["year_later"] + min(len(r["cues"]), CUE_CAP)),
                                        r["a"], r["route"], r["file"], r["line"]))
        siblings = sorted(c.siblings.values(), key=lambda s: (ROUTE_ORDER.index(s["route"]), s["sibling"]))
        if answers:
            ev = answers[0]
            sentence, where = ev["sentence"], f"{ev['file']}:{ev['line']}"
        else:
            ev = next((s for s in siblings if s["sentence"]), siblings[0])
            sentence = ev["sentence"] or f"listed under {', '.join(ev['roles'])} in {ev['sibling']}"
            where = f"{ev['file']}:{ev['line']}" if ev["line"] else ev["file"]
        verified = note.meta.get("verified") is True
        rows.append({
            "slug": b, "path": note.rel, "evidence_type": g.etype(b), "year": g.year(b),
            "unverified": not verified, "named_in_unit": b in text,
            "score": score, "score_parts": parts,
            "routes": [r for r in ROUTE_ORDER if r in c.routes],
            "answers": sorted({r["a"] for r in answers}),
            "siblings": sorted({s["sibling"] for s in siblings}),
            "sentence": sentence, "sentence_at": where,
            "links": [{"a": r["a"], "route": r["route"], "at": f"{r['file']}:{r['line']}",
                       "cues": r["cues"], "year_later": r["year_later"]} for r in answers],
            "sibling_links": [{"sibling": s["sibling"], "route": s["route"], "roles": s["roles"],
                               "shared": s["shared"], "linked": s["linked"]} for s in siblings],
        })
    rows.sort(key=lambda r: (-r["score"], r["slug"]))
    inline = [r for r in inline_items(doc, g) if r["score"] >= min_score]
    top = max([r["score"] for r in rows] + [r["score"] for r in inline] + [0])
    return {
        "path": doc.rel, "slug": doc.slug, "type": kind,
        "grade": str(doc.meta.get("grade") or ""), "status": str(doc.meta.get("status") or ""),
        "cited": len(g.cited(doc)), "top_score": top,
        "thin": thin_lines(doc), "candidates": rows, "inline": inline,
    }


def run(root: Path | None = None, paths=None, min_score: int = DEFAULT_MIN_SCORE,
        unit: str | None = None) -> dict:
    """Scan the repository at `root` (default: this one) and return the result dict."""
    with AC.repo_root(root) as base:
        docs = AC.load_docs()
    norm = []
    for p in (paths or DEFAULT_PATHS):
        q = Path(p)
        if q.is_absolute():
            try:
                q = q.resolve().relative_to(base)
            except ValueError:
                pass
        norm.append(q.as_posix().strip("/"))
    g = Graph(docs)
    if unit:
        units = [d for d in docs if unit_kind(d) and d.slug == unit]
    else:
        units = [d for d in docs if unit_kind(d) and in_paths(d.rel, norm)]
    sibs = sibling_pairs(units, g)
    built = [build_unit(d, g, sibs.get(d.rel, []), min_score) for d in units]
    built.sort(key=lambda u: (-u["top_score"], u["path"]))

    order = [t for t in UNIT_ORDER if any(u["type"] == t for u in built)]
    zero = {t: 0 for t in order}
    scanned, with_c, with_i = dict(zero), dict(zero), dict(zero)
    cand_n, inline_n, thin_n = dict(zero), dict(zero), dict(zero)
    tiers = [t for t in TIERS if t > min_score]
    tiers = [min_score] + tiers
    by_tier = {str(t): dict(zero) for t in tiers}
    by_route, by_set = Counter(), Counter()
    unverified = 0
    for u in built:
        t = u["type"]
        scanned[t] += 1
        with_c[t] += bool(u["candidates"])
        with_i[t] += bool(u["inline"])
        cand_n[t] += len(u["candidates"])
        inline_n[t] += len(u["inline"])
        thin_n[t] += len(u["thin"])
        for c in u["candidates"]:
            unverified += c["unverified"]
            by_set["+".join(c["routes"])] += 1
            for r in c["routes"]:
                by_route[r] += 1
            for tier in tiers:
                if c["score"] >= tier:
                    by_tier[str(tier)][t] += 1
    summary = {
        "unit_types": order,
        "units_scanned": scanned,
        "units_with_candidates": with_c,
        "units_with_inline": with_i,
        "candidates_by_unit_type": cand_n,
        "inline_by_unit_type": inline_n,
        "thin_lines_by_unit_type": thin_n,
        "candidates_by_score_floor": by_tier,
        "candidates_by_route": {r: by_route[r] for r in ROUTE_ORDER if by_route[r]},
        "candidates_by_route_set": dict(sorted(by_set.items())),
        "candidates": sum(cand_n.values()),
        "inline": sum(inline_n.values()),
        "unverified_candidates": unverified,
        "library_notes": len(g.lib),
    }
    return {"tool": "carryback", "paths": [] if unit else norm, "unit": unit or "",
            "min_score": min_score, "summary": summary, "units": built}


# ----------------------------------------------------------------------------
# Report
# ----------------------------------------------------------------------------

def _cand_line(c: dict) -> str:
    bits = [f"score={c['score']}", f"slug={c['slug']}", f"type={c['evidence_type'] or '-'}",
            f"year={c['year'] or '-'}", f"route={','.join(c['routes'])}"]
    if c["answers"]:
        bits.append(f"answers={','.join(c['answers'])}")
    if c["siblings"]:
        bits.append(f"sibling={','.join(c['siblings'])}")
    flags = (["unverified"] if c["unverified"] else []) + (["named-unlinked"] if c["named_in_unit"] else [])
    if flags:
        bits.append(f"flags={','.join(flags)}")
    return f"- CAND {' '.join(bits)} :: {c['sentence']} ({c['sentence_at']})"


def _inline_line(r: dict) -> str:
    bits = [f"score={r['score']}", f"key={r['key']}", f"in={','.join([r['a']] + r['also_in'])}"]
    if r["year"]:
        bits.append(f"year={r['year']}")
    return f"- INLINE {' '.join(bits)} :: {r['sentence']} ({r['file']}:{r['line']})"


def unit_block(u: dict) -> list[str]:
    """The greppable block of one unit: META, THIN, CAND and INLINE lines."""
    out = [f"### UNIT {u['path']}", "",
           f"- META type={u['type']} grade={u['grade'] or '-'} status={u['status'] or '-'} "
           f"cited={u['cited']} top_score={u['top_score']} candidates={len(u['candidates'])} "
           f"inline={len(u['inline'])} thin={len(u['thin'])}"]
    for t in u["thin"]:
        out.append(f"- THIN L{t['line']} [{','.join(t['tags'])}] {t['text']}")
    for c in u["candidates"]:
        out.append(_cand_line(c))
    for r in u["inline"]:
        out.append(_inline_line(r))
    out.append("")
    return out


def render_markdown(result: dict, argv: list[str] | None = None) -> str:
    s = result["summary"]
    types = s["unit_types"]
    cmd = "python3 tools/carryback.py" + (" " + " ".join(argv) if argv else "")
    A: list[str] = ["# Carry-back report", ""]
    A.append(f"Generated by `{cmd}`. Do not edit by hand.")
    A.append("")
    A.append("A candidate is a held library note that the link graph ties to a unit and that the "
             "unit does not link. An inline item is a study with no note of its own, named in the "
             "critique section of a note the unit cites and not named in the unit. Both are leads, "
             "not findings: open the note and judge whether it bears on the unit's claim. Routes "
             "and scores are explained in the docstring of `tools/carryback.py`.")
    A.append("")
    A.append(f"Minimum score: {result['min_score']}. Library notes: {s['library_notes']}. "
             f"Candidates: {s['candidates']} ({s['unverified_candidates']} unverified). "
             f"Inline items: {s['inline']}.")
    A.append("")
    A.append("## Summary")
    A.append("")
    A.append("| unit type | scanned | with a candidate | candidates | with an inline item | inline items | thinness lines |")
    A.append("|---|---|---|---|---|---|---|")
    cols = ("units_scanned", "units_with_candidates", "candidates_by_unit_type", "units_with_inline",
            "inline_by_unit_type", "thin_lines_by_unit_type")
    for t in types:
        A.append(f"| {t} | " + " | ".join(str(s[c][t]) for c in cols) + " |")
    A.append("| total | " + " | ".join(str(sum(s[c].values())) for c in cols) + " |")
    A.append("")
    tiers = list(s["candidates_by_score_floor"])
    A.append("| unit type | " + " | ".join(f"score >= {t}" for t in tiers) + " |")
    A.append("|---|" + "---|" * len(tiers))
    for t in types:
        A.append(f"| {t} | " + " | ".join(str(s["candidates_by_score_floor"][f][t]) for f in tiers) + " |")
    A.append("| total | " + " | ".join(str(sum(s["candidates_by_score_floor"][f].values())) for f in tiers) + " |")
    A.append("")
    A.append("| route | candidates |")
    A.append("|---|---|")
    for r, n in s["candidates_by_route"].items():
        A.append(f"| {r} | {n} |")
    A.append("")
    A.append("A candidate found by two routes is counted under each route.")
    A.append("")
    A.append("How to grep: `grep -n '^### UNIT' FILE` lists the units. `grep -n 'slug=<slug> ' FILE` "
             "finds every unit a note is a candidate for. `grep -n '^- CAND score=[5-9]' FILE` lists "
             "the strongest leads. `grep -n '^- THIN' FILE` lists the thinness lines. "
             "`python3 tools/carryback.py --unit <slug> --min-score 0` prints every lead for one unit.")
    A.append("")
    A.append("## Units")
    A.append("")
    shown = [u for u in result["units"] if u["candidates"] or u["inline"]]
    A.append(f"{len(shown)} units have at least one candidate or inline item. "
             "Sorted by top score, then path.")
    A.append("")
    for u in shown:
        A.extend(unit_block(u))
    return "\n".join(A).rstrip() + "\n"


def write_report(result: dict, path: Path, argv: list[str] | None = None) -> tuple[Path, Path]:
    path = Path(path)
    base = path.with_suffix("") if path.suffix in (".md", ".json") else path
    md, js = Path(str(base) + ".md"), Path(str(base) + ".json")
    md.parent.mkdir(parents=True, exist_ok=True)
    md.write_text(render_markdown(result, argv), encoding="utf-8")
    js.write_text(json.dumps(result, indent=1, sort_keys=True, ensure_ascii=False) + "\n",
                  encoding="utf-8")
    return md, js


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--report", metavar="PATH", help="write PATH.md and PATH.json")
    ap.add_argument("--paths", nargs="+", metavar="DIR",
                    help=f"restrict units to these folders or files (default: {' '.join(DEFAULT_PATHS)})")
    ap.add_argument("--unit", metavar="SLUG", help="print the block of one unit")
    ap.add_argument("--min-score", type=int, default=DEFAULT_MIN_SCORE,
                    help=f"drop leads below this score (default {DEFAULT_MIN_SCORE}; 0 lists all)")
    ap.add_argument("--root", type=Path, default=None, help="repository root (default: this repo)")
    args = ap.parse_args(argv)

    result = run(root=args.root, paths=args.paths, min_score=args.min_score, unit=args.unit)
    s = result["summary"]
    if args.unit:
        if not result["units"]:
            print(f"carryback: no unit with slug `{args.unit}`", file=sys.stderr)
            return 1
        print("\n".join(unit_block(result["units"][0])).rstrip())
    else:
        print(f"carryback: {sum(s['units_scanned'].values())} units, {s['library_notes']} library notes, "
              f"min score {result['min_score']}")
        for t in s["unit_types"]:
            print(f"  {t:<9} scanned {s['units_scanned'][t]:>4}  with candidate "
                  f"{s['units_with_candidates'][t]:>4}  candidates {s['candidates_by_unit_type'][t]:>5}  "
                  f"inline {s['inline_by_unit_type'][t]:>4}")
        print("  routes: " + ", ".join(f"{r} {n}" for r, n in s["candidates_by_route"].items()))
    if args.report:
        root = (args.root or V.ROOT).resolve()
        rp = Path(args.report)
        rp = rp if rp.is_absolute() else root / rp
        shown, skip = [], False
        for a in argv:                      # the command line as the report header shows it
            if skip:
                skip = False
            elif a == "--root":
                skip = True
            elif not a.startswith("--root="):
                shown.append(a)
        md, js = write_report(result, rp, shown)
        print(f"  wrote {md} and {js}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
