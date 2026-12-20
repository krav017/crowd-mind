#!/usr/bin/env python3
"""Twin finder: list every copy of a fact, and sweep for copies that disagree.

The same fact is told in a source note, a theme file, a card, a ledger claim,
a case and an exam answer. A fix made in one copy often does not reach the
others (HANDOFF weak spots W27, W49, W55). This tool indexes every statement
(sentence, list item, table row, frontmatter record line) in the repository
with the source slugs it cites and the figures it carries.

Modes:
  --slug S          every statement that cites S or sits inside note S,
                    grouped by file, figures shown: the list a fixer works through
  --figure 13.3     every statement carrying that figure
  --like "text"     the top-k statements most similar to a sentence (TF-IDF cosine)
  --line FILE:N     the same, for the statement(s) on line N of FILE
  --sweep           whole-repo report: `conflict` pairs and `orphan-figure` hits
  --report PATH     write the sweep to PATH.md and PATH.json

A twin fix must start from the opened page, not from another note's wording
(W55). This tool finds the copies; it does not say which copy is right.

Standard library plus PyYAML (through tools/validate.py). No network.
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as _dt
import json
import math
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from decimal import ROUND_HALF_EVEN, ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as _validate  # noqa: E402
from validate import FM_RE, LINK_RE, Note, as_list, first_author, iter_md, parse  # noqa: E402

ROOT = _validate.ROOT

# ----------------------------------------------------------------------------
# Scope
# ----------------------------------------------------------------------------

GENERATED = {"INDEX.md", "GLOSSARY.md", "LEDGER.md", "BIBLIOGRAPHY.md", "CASES.md"}
PROMPT_FILES = {"CROWD_MIND_PROMPT.md", "Crowd psychology mastery plan.md"}
SKIP_TOP = {"work", ".claude"}
# Folders the sweep reports on. Root logs (DECISIONS, HANDOFF, PROGRESS), READMEs
# and ledger/changelog.md are indexed for lookups but are dated records, not twins.
SWEEP_FOLDERS = ("library", "map", "ledger", "cases", "frontier", "mind",
                 "applications", "exams", "methods", "synthesis")
SWEEP_SKIP_NAMES = {"README.md", "changelog.md"}
SOURCE_DIRS = ("library/core-50/", "library/bench/", "library/frontier-2020s/")

# Default thresholds, tuned on the repository (see the sweep report for counts).
SIM_FIGURE = 0.30     # cosine floor for any figure conflict (tiers 1, 2, 4, 5)
SIM_CLOSE = 0.60      # cosine floor that ties two close values when no word or figure does
SIM_DIRECTION = 0.50  # cosine floor for a direction conflict (tier 3)
SIM_NEGATION = 0.70   # cosine floor for a negation conflict (tier 6)
MAX_EXTRA = 3         # most figures either side may hold that the other side lacks
DEFAULT_TOP = 10


def in_index(rel: str) -> bool:
    parts = rel.split("/")
    if parts[0] in SKIP_TOP:
        return False
    name = parts[-1]
    return name not in GENERATED and name not in PROMPT_FILES


def in_sweep(rel: str) -> bool:
    parts = rel.split("/")
    return parts[0] in SWEEP_FOLDERS and parts[-1] not in SWEEP_SKIP_NAMES


def folder_of(rel: str) -> str:
    top = rel.split("/")[0]
    return top if "/" in rel else "(root)"


@contextlib.contextmanager
def _root(root: Path | None):
    """Point the shared helpers in validate.py at another tree (used by tests)."""
    old = _validate.ROOT
    if root is not None:
        _validate.ROOT = Path(root).resolve()
    try:
        yield _validate.ROOT
    finally:
        _validate.ROOT = old


# ----------------------------------------------------------------------------
# Figures
# ----------------------------------------------------------------------------

MONTHS = (r"jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|"
          r"sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?")
LOCATOR = (r"pp?\.|pages?|paras?\.?|paragraphs?|sections?|sec\.|§+|tables?|figs?\.?|figures?|"
           r"chapters?|ch\.|appendix|appendices|annex|footnotes?|fn\.|endnotes?|notes?|lines?|rows?|"
           r"items?|stud(?:y|ies)|experiments?|exp\.|waves?|rounds?|phases?|steps?|volumes?|vol\.|"
           r"parts?|versions?|procedure|rules?|gates?|no\.|nos\.|numbers?|articles?|issues?|"
           r"findings?|exhibits?|box(?:es)?|slides?|columns?|entry|entries|rivals?|lessons?|"
           r"hypothes[ie]s|models?|types?|class(?:es)?|seeds?|options?|questions?|panels?|"
           r"equations?|eq\.|propositions?|theorems?|specifications?|books?|tiers?|branch(?:es)?|"
           r"points?|ranks?|category|categories|grades?|scenarios?|cases?|days?|weeks?|"
           r"stages?|levels?|sessions?|tasks?|games?|treatments?|conditions?|groups?|samples?|"
           r"cohorts?|sets?|bins?|arms?|waves?|blocks?|trials?|periods?|quarters?|"
           r"recommendations?|conclusions?|clauses?|chapters|title|act|scenes?|tracks?|"
           r"supplementary|supplement|si|file|pdf|cols?\.?|methods|results|floors?|printed|"
           r"ages?|aged|wards?|districts?|zones?|gates?|exits?|doors?|rooms?|lanes?|flights?|"
           r"routes?|highways?|channels?|units?|scales?|grades?|forms?|schedules?|codes?|"
           r"amendments?|resolutions?|regulations?|orders?|directives?|titles?|acts?|bills?|"
           r"wtc|tower|building|world war|apollo|study|studies|sample|waves?|"
           r"hypothesis|prediction|conditions?|precondition|preconditions|criterion|criteria")
# A locator word followed by a number is a locator only when the number comes
# right after it. Words that are also common units (days, weeks, groups ...) are
# units when the number comes first ("3 days") and locators when it comes after
# ("day 3"), which is what this pattern encodes.
_GUARD = r"(?![\d]|,\d{3}|\s?%|\s?per\s?cent|\s(?:thousand|million|billion)\b)"
_NUM = r"(?:\d{1,6}(?:\.\d+)*[a-z]?" + _GUARD + r"|[ivxlc]{1,7}\b)"
LOCATOR_RE = re.compile(
    r"(?<![A-Za-z])(?:" + LOCATOR + r")\s*(?:[A-Z]\b\.?\s*)?" + _NUM +
    r"(?:\s*(?:-|–|—|to|and|or|,)\s*(?:(?:" + LOCATOR + r")\s*)?" + _NUM + r")*",
    re.I,
)
ROMAN_LOC_RE = re.compile(r"(?<![A-Za-z])(?:" + LOCATOR + r")\s+[IVXLC]+\b")
CLEAN_RES = [
    re.compile(r"```.*?```", re.S),
    re.compile(r"`[^`\n]*`"),
    re.compile(r"https?://\S+"),
    re.compile(r"\[\[[^\]]*\]\]"),
    re.compile(r"\b(?:doi:?\s*)?10\.\d{4,9}/\S+", re.I),
    re.compile(r"\barxiv:?\s*\d{4}\.\d{4,5}(?:v\d+)?", re.I),
    re.compile(r"\b\d{4}\.\d{4,5}(?:v\d+)?\b"),                      # arXiv ids
    re.compile(r"\b\d{4}-\d{2}-\d{2}\b"),                           # ISO dates
    re.compile(r"\b\d{4}-\d{2}\b(?!\s*%)"),                         # year-month, year spans 2014-16
    re.compile(r"\b\d{1,2}(?:st|nd|rd|th)?\s+(?:" + MONTHS + r")\b\.?(?:,?\s+\d{4})?", re.I),
    re.compile(r"\b(?:" + MONTHS + r")\.?\s+\d{1,2}(?:st|nd|rd|th)?(?:\s*,\s*\d{4}|(?=[\s.,;)]|$))(?!\s*%)", re.I),
    re.compile(r"\b(?:" + MONTHS + r")\.?\s+\d{4}\b", re.I),
    re.compile(r"[\w./-]+\.(?:md|py|csv|json|pdf|png|txt):\d+(?:-\d+)?"),  # file:line
    re.compile(r"[\w/-]+\.(?:md|py|csv|json|pdf|png|txt)\b"),
    re.compile(r"(?<![\w\d)]):\d+\b"),                               # bare :86 line refs
    re.compile(r"\bHTTP\s+\d{3}\b", re.I),
    re.compile(r"\(\s*(?:200|30[1278]|40[0134]|429|50[0234])\s*[;,):]"),  # (200) fetch status
    re.compile(r"\b\d+\(\w+\)(?:\s*[,:]?\s*\d+\s*[-–]\s*\d+)?"),      # 117(1), 243-250
    re.compile(r"\b[a-z][a-z0-9]*(?:-[a-z0-9]+)+\b"),                # slugs and hyphen ids
    re.compile(r"\b[A-Za-z]+\d[\w]*\b"),                             # W3047455070, PMC7333631, r7, Q99
    re.compile(r"\b\d+(?:st|nd|rd|th)\b"),                           # ordinals
    re.compile(r"\b\d{4}s\b"),                                       # decades
    re.compile(r"\b\d{8,}\b"),                                       # seeds, long ids
    re.compile(r"(?<![\w.])\(\s*\d{1,2}\s*\)"),                      # (1) enumerators
    re.compile(r"\[\d{1,3}\]"),                                      # [12] reference marks
    re.compile(r"\bISBN[\s:]*[\d-]+", re.I),
]
LIST_NUM_RE = re.compile(r"^\s*(?:[-*+]\s+)?\(?\d{1,3}[.)]\s+")

NUMBER_RE = re.compile(
    r"(?<![\w.])(?P<cur>[$€£])?\s?(?P<num>\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+)"
    r"(?P<suf>\s?(?:%|percentage[- ]points?|per\s?cent(?:age)?|pp\b|bn\b|k\b)|"
    r"\s(?:thousand|million|billion|trillion)\b)?"
    r"(?P<suf2>\s?(?:%|percentage[- ]points?|per\s?cent(?:age)?))?",
    re.I,
)
TIME_RE = re.compile(
    r"(?<![\d:.])(?:([01]?\d|2[0-3]):([0-5]\d)(?::([0-5]\d))?(?![\d:])"
    r"|(1[0-2]|0?\d)\.([0-5]\d)(?=\s?(?:am|pm|a\.m|p\.m)\b))", re.I)


def _time_value(m: re.Match) -> str:
    h, mi, sec = (m.group(1), m.group(2), m.group(3)) if m.group(1) is not None \
        else (m.group(4), m.group(5), None)
    return f"{int(h):02d}:{mi}" + (f":{sec}" if sec else "")
MULT = {"thousand": 3, "k": 3, "million": 6, "billion": 9, "bn": 9, "trillion": 12}
NUM_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
    "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
    "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
    "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
    "seventy": 70, "eighty": 80, "ninety": 90, "hundred": 100,
}
WORD_NUM_RE = re.compile(
    r"\b(" + "|".join(NUM_WORDS) + r")(?:[- ](one|two|three|four|five|six|seven|eight|nine))?"
    r"\s+(?P<u>per\s?cent(?:age[- ]points?)?|percentage[- ]points?|thousand|million|billion)\b",
    re.I,
)
ANY_WORD_NUM_RE = re.compile(
    r"\b(" + "|".join(NUM_WORDS) + r")(?:[- ](one|two|three|four|five|six|seven|eight|nine))?\b", re.I)
YEAR_COUNT_NOUNS = {
    "people", "person", "participant", "user", "respondent", "subject", "adult", "student",
    "incident", "death", "account", "tweet", "post", "voter", "household", "worker",
    "patient", "trader", "investor", "member", "observation", "resident", "citizen",
    "employee", "child", "woman", "men", "man", "women", "protester", "individual",
    "comment", "message", "victim", "customer", "consumer", "depositor", "passenger",
    "pilgrim", "spectator", "officer", "soldier", "forecaster",
}
UNIT_STOP = {
    "of", "in", "to", "and", "or", "the", "a", "an", "on", "at", "for", "by", "from", "with",
    "against", "per", "were", "was", "are", "is", "had", "have", "has", "that", "which", "who",
    "as", "than", "but", "not", "it", "its", "their", "this", "these", "those", "each", "all",
    "other", "more", "less", "fewer", "about", "over", "under", "into", "out", "between",
    "after", "before", "when", "while", "then", "so", "if", "no", "did", "do", "does", "be",
    "been", "would", "could", "can", "will", "also", "only", "among", "across", "within",
    "versus", "vs", "since", "until", "up", "down", "such", "some", "any", "both", "either",
    "they", "he", "she", "we", "there", "here", "through", "during", "said", "say", "says",
}


def _canon(num: str) -> str:
    s = num.replace(",", "")
    if s.startswith("."):
        s = "0" + s
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    s = s.lstrip("0") or "0"
    if s.startswith("."):
        s = "0" + s
    return s


def _scale(canon: str, power: int) -> str:
    """Multiply a canonical decimal string by 10**power without float error."""
    if "." in canon:
        whole, frac = canon.split(".")
    else:
        whole, frac = canon, ""
    frac = frac.ljust(power, "0")
    out = whole + frac[:power] + ("." + frac[power:] if frac[power:] else "")
    return _canon(out)


def _singular(w: str) -> str:
    w = w.lower()
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


@dataclass(frozen=True)
class Figure:
    value: str            # canonical number: no thousands commas, no trailing zeros
    unit: str             # percent | point | usd | eur | gbp | time | <next word> | ""
    ctx: tuple = ()       # up to three content words after the number
    pre: str = ""         # the label word before the number: "ratio" in "odds ratio 0.33"
    raw: str = ""         # the text as written
    searched: bool = False  # sits inside a "(searched: ...)" record

    @property
    def label(self) -> str:
        return f"{self.value} {self.unit}".strip()

    @property
    def trivial(self) -> bool:
        """An integer below 10 with no percent or money unit."""
        return ("." not in self.value and ":" not in self.value and int(self.value) < 10
                and self.unit not in ("percent", "point", "usd", "eur", "gbp"))

    @property
    def words(self) -> set:
        """Words that say what the figure counts: up to three content words on each
        side of the number, in the same clause."""
        return (set(self.ctx) | set(self.pre.split())) - GENERIC_CTX


CLASS_UNITS = {"percent", "point", "usd", "eur", "gbp", "time", "times"}
TIME_UNITS = {"hour", "minute", "second", "day", "week", "month", "year", "decade"}
GENERIC_CTX = {"percent", "point", "ci", "interval", "confidenc", "about", "roughly", "nearly",
               "around", "almost", "total", "number", "figur", "least", "most", "against",
               "first", "second", "third", "same", "other", "new", "per", "cent", "percentag",
               "abstract", "key", "method", "section", "tabl", "page", "pp", "result", "note"}


def _blank(m: re.Match) -> str:
    return " " * (m.end() - m.start())


def clean_for_figures(text: str) -> str:
    """Blank out everything that looks like a number but is not a figure:
    code, URLs, links, slugs, DOIs, ids, dates, locators, list numbers."""
    t = LIST_NUM_RE.sub(_blank, text, count=1)
    for rx in CLEAN_RES[:4]:          # code, URLs, links
        t = rx.sub(_blank, t)
    t = LOCATOR_RE.sub(_blank, t)     # before the slug rule, which would eat "xvii-xxvii"
    t = ROMAN_LOC_RE.sub(_blank, t)
    for rx in CLEAN_RES[4:]:
        t = rx.sub(_blank, t)
    return t


SEARCHED_RE = re.compile(r"\(\s*searched\b", re.I)


def searched_spans(text: str) -> list[tuple[int, int]]:
    """Character spans of `(searched: ...)` records, with balanced parentheses."""
    spans = []
    for m in SEARCHED_RE.finditer(text):
        depth, i = 0, m.start()
        while i < len(text):
            c = text[i]
            if c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        spans.append((m.start(), i + 1))
    return spans


def _unit_after(t: str, pos: int) -> tuple[str, tuple]:
    """The unit word and up to three content words that follow a number at t[pos:]."""
    tail = t[pos:pos + 90]
    stop = re.search(r"[.;:!?](?=\s|$)|[()\[\]|]|\s[-–—]\s", tail)
    if stop:
        tail = tail[:stop.start()]
    first = re.match(r"[\s-]*([A-Za-z][A-Za-z'-]*)", tail)
    unit = ""
    if first and first.group(1).lower() not in UNIT_STOP:
        unit = _singular(first.group(1))
        unit = {"hr": "hour", "h": "hour", "min": "minute", "sec": "second",
                "time": "times", "fold": "times", "x": "times"}.get(unit, unit)
    ctx = [w for w in tokens(tail) if w not in GENERIC_CTX][:3]
    return unit, tuple(ctx)


def _label_before(t: str, pos: int) -> str:
    """Up to three content words before a number, in the same clause, space-joined."""
    head = t[max(0, pos - 70):pos]
    cuts = [m.end() for m in re.finditer(r"[.;:!?](?=\s)|[()\[\]|]", head)]
    if cuts:
        head = head[cuts[-1]:]
    return " ".join([w for w in tokens(head) if w not in GENERIC_CTX][-3:])


def extract_figures(text: str) -> list[Figure]:
    """Figures in a statement, normalised. Dates, locators, list numbers, DOIs and
    ids are not figures. `13.3%` and `13.3 percent` give the same figure."""
    spans = searched_spans(text)
    t = clean_for_figures(text)
    found: list[tuple[int, int, Figure]] = []

    def in_searched(pos: int) -> bool:
        return any(a <= pos < b for a, b in spans)

    taken: list[tuple[int, int]] = []
    for m in TIME_RE.finditer(t):
        found.append((m.start(), m.end(),
                      Figure(_time_value(m), "time", (), "", m.group(0), in_searched(m.start()))))
        taken.append((m.start(), m.end()))
    for m in WORD_NUM_RE.finditer(t):
        n = NUM_WORDS[m.group(1).lower()]
        if m.group(2):
            n += NUM_WORDS[m.group(2).lower()]
        u = re.sub(r"[\s-]", "", m.group("u").lower())
        val = str(n)
        after_unit, ctx = _unit_after(t, m.end())
        if u in MULT:
            val = _scale(val, MULT[u])
            unit = after_unit
        elif "point" in u:
            unit = "point"
        else:
            unit = "percent"
        found.append((m.start(), m.end(), Figure(val, unit, ctx, _label_before(t, m.start()),
                                                 m.group(0), in_searched(m.start()))))
        taken.append((m.start(), m.end()))
    for m in NUMBER_RE.finditer(t):
        if any(a <= m.start("num") < b for a, b in taken):
            continue
        raw_num = m.group("num")
        val = _canon(raw_num)
        suf = re.sub(r"[\s-]", "", ((m.group("suf") or "") + (m.group("suf2") or "")).lower())
        end = m.end()
        mult = next((k for k in ("thousand", "million", "billion", "trillion", "bn", "k")
                     if suf.startswith(k)), None)
        if mult:
            val = _scale(val, MULT[mult])
            suf = suf[len(mult):]
        unit, ctx = _unit_after(t, end)
        if suf.startswith("%") or (suf.startswith("percent") and "point" not in suf):
            unit = "percent"
        elif "point" in suf or suf == "pp":
            unit = "point"
        elif m.group("cur"):
            unit = {"$": "usd", "€": "eur", "£": "gbp"}[m.group("cur")]
        # Years used as dates are not figures.
        if (re.fullmatch(r"\d{4}", raw_num) and 1500 <= int(raw_num) <= 2100
                and not m.group("cur") and unit != "percent" and not mult
                and unit not in YEAR_COUNT_NOUNS
                and not re.search(r"\b[nN]\s*=\s*$", t[max(0, m.start() - 6):m.start()])):
            continue
        found.append((m.start(), end, Figure(val, unit, ctx, _label_before(t, m.start("num")),
                                             text[m.start():end].strip(), in_searched(m.start()))))
    found.sort(key=lambda x: x[0])
    # "6 to 11%": the first number takes the unit of the second.
    out = [f for _, _, f in found]
    for i in range(len(found) - 2, -1, -1):
        a_end, b_start = found[i][1], found[i + 1][0]
        gap = t[a_end:b_start]
        if out[i].unit == "" and out[i + 1].unit and out[i + 1].unit != "time" and \
                re.fullmatch(r"\s*(?:to|and|or|-|–|—|against|versus|vs\.?|through)\s*", gap):
            f = out[i]
            out[i] = Figure(f.value, out[i + 1].unit, out[i + 1].ctx, f.pre, f.raw, f.searched)
    return out


def numbers_in(text: str) -> set[str]:
    """Every number that occurs in a text, canonical, with no exemptions.
    Used as the reference set for the orphan check: number words count
    ("six measures" matches 6), and "32 million" gives 32 and 32000000."""
    nums: set[str] = set()
    for m in NUMBER_RE.finditer(text):
        val = _canon(m.group("num"))
        nums.add(val)
        suf = re.sub(r"[\s-]", "", (m.group("suf") or "").lower())
        for k, p in MULT.items():
            if suf.startswith(k):
                nums.add(_scale(val, p))
    for m in TIME_RE.finditer(text):
        val = _time_value(m)
        nums.add(val)
        nums.add(val[:5])
        h = int(val[:2])
        nums.add(f"{(h + 12) % 24:02d}{val[2:]}")   # 2:45 p.m. also matches 14:45
        nums.add(f"{(h + 12) % 24:02d}{val[2:5]}")
    for m in ANY_WORD_NUM_RE.finditer(text):
        n = NUM_WORDS[m.group(1).lower()]
        if m.group(2):
            n += NUM_WORDS[m.group(2).lower()]
        nums.add(str(n))
        tail = text[m.end():m.end() + 10].lower()
        for k, p in (("thousand", 3), ("million", 6), ("billion", 9)):
            if tail.lstrip().startswith(k):
                nums.add(_scale(str(n), p))
    low = text.lower()
    if re.search(r"\b(?:a|one)[- ]half\b|\bhalf\b", low):
        nums.add("50")
    if re.search(r"\b(?:a|one)[- ](?:third)\b", low):
        nums.add("33")
    if re.search(r"\b(?:a|one)[- ]quarter\b", low):
        nums.add("25")
    return nums


def near_number(value: str, pool: set[str]) -> str:
    """A number in the pool that the value may be a rounding or a slip of.
    Returns 'rounds <n>' or 'transposed <n>' or ''."""
    if ":" in value:
        return ""
    try:
        v = float(value)
    except ValueError:
        return ""
    best = ""
    for p in pool:
        if ":" in p or p == value:
            continue
        try:
            q = float(p)
        except ValueError:
            continue
        if q == 0 or v == 0:
            continue
        # rounding: the pool number, rounded to the value's precision, equals the value
        dec = len(value.split(".")[1]) if "." in value else 0
        pdec = len(p.split(".")[1]) if "." in p else 0
        if pdec > dec and round(q, dec) == v:
            return f"rounds {p}"
        if dec == 0 and pdec == 0 and len(value) == len(p) and len(p) >= 4:
            # 25,000 against 25,123: rounded to leading digits
            stripped = value.rstrip("0")
            if len(stripped) >= 2 and len(stripped) < len(value):
                if round(q, -(len(value) - len(stripped))) == v:
                    return f"rounds {p}"
        if len(value) == len(p) and len(value.replace(".", "")) >= 3 and not best:
            diff = [i for i, (a, b) in enumerate(zip(value, p)) if a != b]
            if (len(diff) == 2 and diff[1] == diff[0] + 1
                    and value[diff[0]] == p[diff[1]] and value[diff[1]] == p[diff[0]]):
                best = f"transposed {p}"
    return best


# ----------------------------------------------------------------------------
# Statements
# ----------------------------------------------------------------------------

ABBREV = {
    "p", "pp", "e.g", "i.e", "vs", "cf", "al", "fig", "figs", "no", "nos", "vol", "ch", "sec",
    "para", "paras", "approx", "ca", "c", "st", "dr", "mr", "mrs", "ms", "prof", "inc", "ltd",
    "jr", "sr", "u.s", "u.k", "ed", "eds", "n", "app", "eq", "est", "dept", "univ", "proc",
    "hum", "comput", "interact", "exp", "fn", "resp", "ibid", "viz", "incl", "etc",
}
SLUG_TOKEN_RE = re.compile(r"\b[a-z][a-z0-9]*(?:-[a-z0-9]+)+\b")


@dataclass
class Statement:
    sid: int
    file: str
    line: int
    section: str
    kind: str             # body | frontmatter
    form: str             # sentence | item | row | record
    text: str
    block: int = 0
    slugs: dict = field(default_factory=dict)   # slug -> own | direct | searched | name | carried | bare
    carry: int = 0        # sentences since the one that held the link (carried only)
    block_sources: int = 0  # distinct source slugs linked in the same paragraph or item
    figures: list = field(default_factory=list)
    vec: dict = field(default_factory=dict)

    @property
    def folder(self) -> str:
        return folder_of(self.file)

    def cites(self, slug: str) -> bool:
        return slug in self.slugs

    def fig_labels(self, with_searched: bool = True) -> list[str]:
        return [f.label for f in self.figures if with_searched or not f.searched]

    def as_dict(self, width: int = 0) -> dict:
        text = self.text if not width or len(self.text) <= width else self.text[:width - 1] + "…"
        return {"file": self.file, "line": self.line, "section": self.section, "kind": self.kind,
                "form": self.form, "text": text, "slugs": dict(self.slugs),
                "figures": self.fig_labels()}


def split_sentences(text: str) -> list[tuple[int, str]]:
    """Split a block into sentences. Returns (offset, sentence) pairs.
    Does not split inside parentheses, after abbreviations (p., et al., e.g.),
    after initials, or inside decimals."""
    out: list[tuple[int, str]] = []
    start, depth, open_at = 0, 0, 0
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "[" and text.startswith("[[", i):
            j = text.find("]]", i)
            if j != -1:
                i = j + 2
                continue
        if c == "(":
            if depth == 0:
                open_at = i
            depth += 1
        elif c == ")":
            depth = max(0, depth - 1)
        elif depth and i - open_at > 1500:
            depth = 0
        if c in ".!?" and depth == 0:
            j = i + 1
            while j < n and text[j] in "\"')]*_”’":
                j += 1
            if j < n and text[j] in " \n\t":
                k = j
                while k < n and text[k] in " \n\t":
                    k += 1
                if k < n and (text[k].isupper() or text[k].isdigit() or text[k] in "[\"'(*_`“‘$€£"):
                    prev = re.search(r"([A-Za-z.]+)$", text[start:i])
                    word = prev.group(1).lower().strip(".") if prev else ""
                    is_abbrev = c == "." and (word in ABBREV or (prev and len(prev.group(1)) == 1
                                                                and prev.group(1).isupper()))
                    if not is_abbrev:
                        seg = text[start:j]
                        if seg.strip():
                            out.append((start + len(seg) - len(seg.lstrip()), seg.strip()))
                        start = k
                        i = k
                        continue
        i += 1
    seg = text[start:]
    if seg.strip():
        out.append((start + len(seg) - len(seg.lstrip()), seg.strip()))
    return out


ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d{1,3}[.)])\s+")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")


def body_blocks(body: str, first_line: int):
    """Yield (form, line, text, section) blocks: paragraphs, list items, table rows."""
    section = ""
    buf: list[str] = []
    buf_line = 0
    form = "sentence"
    fenced = False

    def flush():
        nonlocal buf
        if buf:
            yield_text = "\n".join(buf)
            buf = []
            return (form, buf_line, yield_text, section)
        return None

    lines = body.split("\n")
    for idx, raw in enumerate(lines):
        ln = first_line + idx
        stripped = raw.strip()
        if stripped.startswith("```"):
            b = flush()
            if b:
                yield b
            fenced = not fenced
            continue
        if fenced:
            continue
        if not stripped:
            b = flush()
            if b:
                yield b
            continue
        h = HEADING_RE.match(raw)
        if h:
            b = flush()
            if b:
                yield b
            section = h.group(2).strip()
            continue
        if stripped.startswith("|"):
            b = flush()
            if b:
                yield b
            if not TABLE_SEP_RE.match(stripped):
                yield ("row", ln, stripped, section)
            continue
        if ITEM_RE.match(raw):
            b = flush()
            if b:
                yield b
            form, buf_line, buf = "item", ln, [stripped]
            continue
        if buf:
            buf.append(stripped)
        else:
            form, buf_line, buf = "sentence", ln, [stripped]
    b = flush()
    if b:
        yield b


FM_KEY_RE = re.compile(r"^([A-Za-z_][\w-]*):(?:\s|$)")
FM_STRIP_RE = re.compile(r"^\s*(?:-\s+)*(?:([A-Za-z_][\w-]*):\s+)?(.*)$")


def frontmatter_records(fm: str, first_line: int):
    """Yield (line, section, text) for each frontmatter line that holds prose or slugs."""
    top = ""
    for idx, raw in enumerate(fm.split("\n")):
        m = FM_KEY_RE.match(raw)
        if m:
            top = m.group(1)
        s = FM_STRIP_RE.match(raw)
        if not s:
            continue
        key, val = s.group(1), s.group(2).strip()
        val = val.strip("'\"")
        if not val or val in ("|", ">", "[]", "{}"):
            continue
        sec = top if not key or key == top else f"{top}.{key}"
        yield (first_line + idx, sec, val)


STOP = set("""a an the and or but if then than that this these those of in on at to for from by with
without into onto over under about as is are was were be been being it its their his her they them
he she we our you your i not no nor so such which who whom whose what when where while how why can
could would should may might must will shall do does did done has have had having there here also
only more most less least very much many few some any each every all both either neither other
another own same per via vs than too just even still yet again once one two three four five six
seven eight nine ten between among across within during after before above below up down out off
against because until since through however thus hence e g i e et al etc see say says said new
note notes study studies paper papers author authors find finds found finding findings report
reports reported show shows showed shown""".split())


def tokens(text: str) -> list[str]:
    t = re.sub(r"\[\[[^\]]*\]\]", " ", text.lower())
    t = re.sub(r"https?://\S+", " ", t)
    out = []
    for w in re.findall(r"[a-z]+(?:'[a-z]+)?", t):
        w = w.split("'")[0]
        if len(w) < 2 or w in STOP:
            continue
        if len(w) > 4 and w.endswith("ies"):
            w = w[:-3] + "y"
        elif len(w) > 4 and w.endswith("sses"):
            w = w[:-2]
        elif len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
            w = w[:-1]
        if len(w) > 6 and w.endswith("ing"):
            w = w[:-3]
        elif len(w) > 5 and w.endswith("ed"):
            w = w[:-2]
        if len(w) > 4 and w.endswith("e"):
            w = w[:-1]
        out.append(w)
    return out


class Index:
    """Every statement in the repository, with slugs, figures and TF-IDF vectors."""

    def __init__(self, root: Path | None = None):
        self.statements: list[Statement] = []
        self.sources: dict[str, Note] = {}        # source-note slug -> Note
        self.source_rel: dict[str, str] = {}
        self.notes: dict[str, str] = {}           # any slug -> rel path
        self.source_numbers: dict[str, set] = {}
        self.source_text: dict[str, str] = {}
        self.by_slug: dict[str, list[int]] = defaultdict(list)
        self.by_file: dict[str, list[int]] = defaultdict(list)
        self.idf: dict[str, float] = {}
        self.postings: dict[str, list[tuple[int, float]]] | None = None
        self.files = 0
        with _root(root) as r:
            self.root = r
            self._build()

    # -- building -------------------------------------------------------------
    def _build(self) -> None:
        notes: list[Note] = []
        for p in iter_md():
            rel = p.relative_to(self.root).as_posix()
            if not in_index(rel):
                continue
            n = parse(p)
            notes.append(n)
            if p.name != "README.md":
                self.notes.setdefault(n.slug, rel)
            if rel.startswith(SOURCE_DIRS) and p.name != "README.md":
                self.sources[n.slug] = n
                self.source_rel[n.slug] = rel
        for slug, n in self.sources.items():
            raw = n.path.read_text(encoding="utf-8")
            self.source_text[slug] = raw
            self.source_numbers[slug] = numbers_in(raw)
        surname = {}
        for slug, n in self.sources.items():
            s = first_author(n.meta) if isinstance(n.meta, dict) else ""
            s = re.sub(r"[^a-zà-ÿ' -]", "", s).strip()
            if len(s) >= 3:
                surname[slug] = s
        for n in notes:
            self._index_note(n, surname)
        self.files = len(notes)
        self._vectorise()
        for st in self.statements:
            for s in st.slugs:
                self.by_slug[s].append(st.sid)
            self.by_file[st.file].append(st.sid)

    def _add(self, **kw) -> Statement:
        st = Statement(sid=len(self.statements), **kw)
        self.statements.append(st)
        return st

    def _links(self, text: str) -> tuple[list[str], list[str], list[str]]:
        """(direct links, links inside searched records, bare known slugs)."""
        spans = searched_spans(text)
        direct, searched = [], []
        for m in LINK_RE.finditer(text):
            s = m.group(1).strip()
            (searched if any(a <= m.start() < b for a, b in spans) else direct).append(s)
        stripped = LINK_RE.sub(" ", text)
        bare = [s for s in SLUG_TOKEN_RE.findall(stripped) if s in self.notes]
        return direct, searched, bare

    def _index_note(self, n: Note, surname: dict) -> None:
        rel = n.path.relative_to(self.root).as_posix()
        raw = n.path.read_text(encoding="utf-8")
        own = n.slug if (n.path.name != "README.md" and self.notes.get(n.slug) == rel
                         and "/" in rel) else None
        is_source = own in self.sources if own else False
        m = FM_RE.match(raw)
        body_first = 1
        if m:
            fm = m.group(1)
            body_first = raw[:m.start(2)].count("\n") + 1
            for ln, sec, val in frontmatter_records(fm, 2):
                direct, searched, bare = self._links(val)
                slugs = {s: "bare" for s in bare}
                slugs.update({s: "direct" for s in direct + searched})
                if len(re.findall(r"[A-Za-z]{2,}", val)) < 3 and not slugs:
                    continue
                if own:
                    slugs[own] = "own"
                self._add(file=rel, line=ln, section=sec, kind="frontmatter", form="record",
                          text=val, slugs=slugs, figures=extract_figures(val))
        body = m.group(2) if m else raw
        # Source slugs linked anywhere in this file, for attribution by author name.
        name_rx = None
        name_map: dict[str, str] = {}
        if not is_source:
            linked = {s.strip() for s in LINK_RE.findall(body)} & set(surname)
            by_name: dict[str, list[str]] = defaultdict(list)
            for s in linked:
                by_name[surname[s]].append(s)
            name_map = {nm: ss[0] for nm, ss in by_name.items() if len(ss) == 1}
            if name_map:
                alt = "|".join(sorted((re.escape(nm.title()) for nm in name_map), key=len, reverse=True))
                name_rx = re.compile(r"(?<![A-Za-z-])(" + alt + r")(?:'s)?(?![A-Za-z-])")
        block_id = 0
        for form, ln, text, section in body_blocks(body, body_first):
            block_id += 1
            if form == "row":
                parts = [(0, text)]
            else:
                parts = split_sentences(text)
            block_sts: list[Statement] = []
            for off, sent in parts:
                line = ln + text[:off].count("\n")
                sent1 = re.sub(r"\s*\n\s*", " ", sent)
                direct, searched, bare = self._links(sent1)
                slugs: dict[str, str] = {}
                if own:
                    slugs[own] = "own"
                for s in bare:
                    slugs.setdefault(s, "bare")
                for s in searched:
                    slugs[s] = "searched"
                for s in direct:
                    slugs[s] = "direct"
                st = self._add(file=rel, line=line, section=section, kind="body",
                               form=form,
                               text=sent1, block=block_id, slugs=slugs,
                               figures=extract_figures(sent1))
                block_sts.append(st)
            if is_source:
                continue
            # Attribution for sentences that carry no link of their own.
            def src(st: Statement) -> list[str]:
                return [s for s, via in st.slugs.items()
                        if via in ("direct", "searched") and s in self.sources]
            block_sources = {s for st in block_sts for s in src(st)}
            last: list[str] = []
            dist = 0
            for st in block_sts:
                st.block_sources = len(block_sources)
                own_src = src(st)
                if own_src:
                    last, dist = own_src, 0
                    continue
                named = []
                if name_rx:
                    named = [name_map[x.lower()] for x in name_rx.findall(st.text)
                             if x.lower() in name_map]
                if named:
                    for s in named:
                        st.slugs.setdefault(s, "name")
                    last, dist = list(dict.fromkeys(named)), 0
                elif last:
                    dist += 1
                    st.carry = dist
                    for s in last:
                        st.slugs.setdefault(s, "carried")
                elif len(block_sources) == 1:
                    st.carry = 99      # the link comes later in the block
                    st.slugs.setdefault(next(iter(block_sources)), "carried")

    def _vectorise(self) -> None:
        df: Counter = Counter()
        toks = []
        for st in self.statements:
            tk = Counter(tokens(st.text))
            toks.append(tk)
            df.update(tk.keys())
        n = len(self.statements)
        self.idf = {t: math.log((n + 1) / (c + 1)) + 1.0 for t, c in df.items()}
        for st, tk in zip(self.statements, toks):
            st.vec = self._vec(tk)

    def _vec(self, tk: Counter) -> dict:
        default = math.log(len(self.statements) + 1) + 1.0
        v = {t: (1 + math.log(c)) * self.idf.get(t, default) for t, c in tk.items()}
        norm = math.sqrt(sum(x * x for x in v.values()))
        return {t: x / norm for t, x in v.items()} if norm else {}

    # -- queries --------------------------------------------------------------
    def for_slug(self, slug: str) -> list[Statement]:
        return [self.statements[i] for i in self.by_slug.get(slug, [])]

    def for_figure(self, value: str) -> list[Statement]:
        m = NUMBER_RE.search(value)
        want = _canon(m.group("num")) if m else value
        tm = TIME_RE.fullmatch(value.strip())
        if tm:
            want = _time_value(tm)
        return [st for st in self.statements if any(f.value == want for f in st.figures)]

    def at_line(self, rel: str, line: int) -> list[Statement]:
        rel = rel.lstrip("./")
        return [self.statements[i] for i in self.by_file.get(rel, [])
                if self.statements[i].line == line]

    def like(self, text: str, top: int = DEFAULT_TOP, body_only: bool = False,
             exclude: set | None = None) -> list[tuple[float, Statement]]:
        if self.postings is None:
            self.postings = defaultdict(list)
            for st in self.statements:
                for t, w in st.vec.items():
                    self.postings[t].append((st.sid, w))
        q = self._vec(Counter(tokens(text)))
        acc: dict[int, float] = defaultdict(float)
        for t, w in q.items():
            for sid, w2 in self.postings.get(t, ()):
                acc[sid] += w * w2
        ranked = sorted(acc.items(), key=lambda kv: (-kv[1], kv[0]))
        out = []
        for sid, score in ranked:
            st = self.statements[sid]
            if body_only and st.kind != "body":
                continue
            if exclude and sid in exclude:
                continue
            out.append((score, st))
            if len(out) >= top:
                break
        return out


def cosine(a: dict, b: dict) -> float:
    if len(a) > len(b):
        a, b = b, a
    return sum(w * b[t] for t, w in a.items() if t in b)


# ----------------------------------------------------------------------------
# Disagreement
# ----------------------------------------------------------------------------

# Opposite pairs checked one by one: a pair conflicts when each side has only one pole.
ANTONYMS = [
    ({"raise", "raises", "raised", "rise", "rises", "rose", "risen", "increase", "increases",
      "increased", "grew", "grows", "gain", "gains", "gained", "boost", "boosts", "boosted",
      "strengthen", "strengthens", "strengthened", "amplify", "amplifies", "amplified"},
     {"lower", "lowers", "lowered", "fall", "falls", "fell", "fallen", "decrease", "decreases",
      "decreased", "decline", "declines", "declined", "drop", "drops", "dropped", "shrink",
      "shrank", "reduce", "reduces", "reduced", "cut", "cuts", "weaken", "weakens", "weakened",
      "dampen", "dampens", "dampened"}),
    ({"more", "greater", "larger", "higher", "stronger", "above", "faster", "longer", "better",
      "exceed", "exceeds", "exceeded", "outperform", "outperforms", "outperformed"},
     {"fewer", "less", "smaller", "lower", "weaker", "below", "slower", "shorter", "worse",
      "underperform", "underperforms", "underperformed"}),
    ({"overestimate", "overestimates", "overestimated", "overstate", "overstates", "overstated"},
     {"underestimate", "underestimates", "underestimated", "understate", "understates",
      "understated"}),
    ({"positive", "positively"}, {"negative", "negatively"}),
    ({"majority", "most"}, {"minority", "few"}),
    ({"before", "preceded", "precedes", "led", "leads"}, {"after", "followed", "follows", "lagged", "lags"}),
    ({"significant", "significantly", "effect", "effects", "changed", "change", "shift",
      "shifted", "moved"}, {"null", "nulls", "insignificant", "nonsignificant", "unchanged"}),
    ({"replicated", "replicates", "confirmed", "confirms", "holds", "held"},
     {"failed", "fails", "refuted", "refutes", "retracted"}),
]
DIRECTION_WORDS = set().union(*[x | y for x, y in ANTONYMS])
COMMON_ANCHORS = {"95", "99", "90", "0.05", "0.01", "0.001", "100", "50"}


def figure_conflicts(a: Statement, b: Statement) -> dict:
    """Figures one statement carries where the other carries a different figure of
    the same unit. Returns
      pairs:   [(fa, fb, overlap)] where overlap counts the words the two figures
               share within three content words on either side (what they count);
      anchors: figure values present in both statements;
      extra:   (figures only in a, figures only in b)."""
    fa_all = [f for f in a.figures if not f.searched and not f.trivial]
    fb_all = [f for f in b.figures if not f.searched and not f.trivial]
    va = {f.value for f in a.figures}
    vb = {f.value for f in b.figures}
    anchors = sorted({f.value for f in fa_all if f.value in vb} - COMMON_ANCHORS)
    only_a = [f for f in fa_all if f.value not in vb]
    only_b = [f for f in fb_all if f.value not in va]
    pairs, seen = [], set()
    for fa in only_a:
        for fb in only_b:
            if fa.value == fb.value or not unit_compatible(fa, fb):
                continue
            key = (fa.value, fb.value)
            if key in seen:
                continue
            seen.add(key)
            overlap = len(fa.words & fb.words)
            if fa.unit == fb.unit and fa.unit in TIME_UNITS and fa.unit not in fa.words:
                overlap += 1
            pairs.append((fa, fb, overlap))
    pairs.sort(key=lambda p: -p[2])
    return {"pairs": pairs, "anchors": anchors,
            "extra": (len({f.value for f in only_a}), len({f.value for f in only_b}))}


def close_values(fa: Figure, fb: Figure, ratio: float = 1.25) -> bool:
    """Two different figures that could be one quantity told twice: within 25% of
    each other, or clock times within 15 minutes. A typo, a rounding or a second
    version of a paper gives close values; two facts from one paper mostly do not."""
    if fa.unit == "time" or fb.unit == "time":
        if fa.unit != fb.unit:
            return False
        ha, ma = int(fa.value[:2]), int(fa.value[3:5])
        hb, mb = int(fb.value[:2]), int(fb.value[3:5])
        return abs((ha * 60 + ma) - (hb * 60 + mb)) <= 15
    try:
        x, y = float(fa.value), float(fb.value)
    except ValueError:
        return False
    if x <= 0 or y <= 0:
        return False
    return max(x, y) / min(x, y) <= ratio


def is_rounding(x: str, y: str) -> bool:
    """True when one value is the other rounded to fewer digits: 0.8 against 0.766,
    0.07 against 0.065, 13 against 13.3, 25000 against 25123. A rounding is a looser
    statement of the same figure, not a disagreement."""
    if ":" in x or ":" in y:
        return False
    try:
        dx, dy = Decimal(x), Decimal(y)
    except InvalidOperation:
        return False
    if dx == dy or dx <= 0 or dy <= 0:
        return False
    for coarse, fine in ((dx, dy), (dy, dx)):
        exp = coarse.normalize().as_tuple().exponent      # 0.8 -> -1, 25000 -> 3
        if exp <= fine.normalize().as_tuple().exponent:
            continue
        if exp > 0 and len(coarse.normalize().as_tuple().digits) < 2:
            continue                                      # 3000 against 2,871: too coarse to call
        q = Decimal(1).scaleb(exp)
        if any(fine.quantize(q, rounding=mode) == coarse
               for mode in (ROUND_HALF_UP, ROUND_HALF_EVEN)):
            return True
    return False


def unit_compatible(fa: Figure, fb: Figure) -> bool:
    """percent with percent, money with the same money, time with time, a named
    time unit with itself; plain counts with plain counts."""
    special = CLASS_UNITS | TIME_UNITS
    if fa.unit in special or fb.unit in special:
        return fa.unit == fb.unit
    return True


def _content(text: str) -> list[str]:
    """Lower-case word stream with links removed; negators and direction words kept."""
    return re.findall(r"[a-z]+(?:n't)?", re.sub(r"\[\[[^\]]*\]\]", " ", text.lower()))


def _stem(w: str) -> str:
    out = tokens(w)
    return out[0] if out else ""


def _neighbours(words: list[str], i: int, span: int = 2) -> set[str]:
    """Stems of the content words within `span` content words on each side of words[i]."""
    out: set[str] = set()
    for step in (-1, 1):
        j, got = i + step, 0
        while 0 <= j < len(words) and got < span:
            st = _stem(words[j])
            if st and words[j] not in DIRECTION_WORDS:
                out.add(st)
                got += 1
            j += step
    return out


def direction_conflict(a: Statement, b: Statement) -> str:
    """'longer~shorter (shock)' when the two statements use opposite direction words
    about the same neighbouring word, else ''."""
    wa, wb = _content(a.text), _content(b.text)
    sa, sb = set(wa), set(wb)
    for up, down in ANTONYMS:
        for x, y in ((up, down), (down, up)):
            if not (sa & x and sb & y) or sa & y or sb & x:
                continue
            for i, w in enumerate(wa):
                if w not in x:
                    continue
                na = _neighbours(wa, i)
                for j, v in enumerate(wb):
                    if v in y:
                        shared = na & _neighbours(wb, j)
                        if shared:
                            return f"{w}~{v} ({sorted(shared)[0]})"
    return ""


NEGATORS = {"no", "not", "never", "neither", "nor", "none", "without", "cannot", "failed",
            "fails", "fail", "lacks", "lacked", "lack", "absent"}


def _negated_terms(text: str) -> set[str]:
    """Stems of the two content words that follow a negator, inside the same clause
    (a comma, semicolon, colon, bracket or full stop ends the reach)."""
    neg: set[str] = set()
    for clause in re.split(r"[,;:()\[\]]|\.\s", re.sub(r"\[\[[^\]]*\]\]", " ", text.lower())):
        reach = 0
        for w in re.findall(r"[a-z]+(?:n't)?", clause):
            if w in NEGATORS or w.endswith("n't"):
                reach = 2
                continue
            st = _stem(w)
            if st and reach:
                neg.add(st)
                reach -= 1
    return neg


def negation_conflict(a: Statement, b: Statement) -> str:
    """'negated: news' when one statement negates a word and the other, which holds
    no negator at all, states the same word plainly; else ''."""
    ta = re.sub(r"\(\s*searched.*", "", a.text)
    tb = re.sub(r"\(\s*searched.*", "", b.text)
    wa, wb = _content(ta), _content(tb)
    neg_a = any(w in NEGATORS or w.endswith("n't") for w in wa)
    neg_b = any(w in NEGATORS or w.endswith("n't") for w in wb)
    if neg_a == neg_b:
        return ""
    negated = _negated_terms(ta if neg_a else tb)
    plain = {_stem(w) for w in (wb if neg_a else wa)} - {""}
    hit = negated & plain
    if hit:
        return "negated: " + ", ".join(sorted(hit)[:3])
    return ""


# ----------------------------------------------------------------------------
# Sweep
# ----------------------------------------------------------------------------

SIM_BINS = (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)
ATTRIB_FOR_SWEEP = {"own", "direct", "searched", "name", "carried"}
MIN_TOKENS = 4          # shorter statements ("Both are history.") are not compared
MAX_GROUP = 4000


OUTSIDE_RE = re.compile(
    r"\bdoi[:\s]+10\.|\bno note\b|outside (?:the|this) library|\boutside (?:find|study|work)|"
    r"not (?:in|held in) the library|not cited as support|reference list|works citing|"
    r"\barxiv[:\s]+\d{4}\.", re.I)
ARITHMETIC_RE = re.compile(
    r"\barithmetic\b|\bassum(?:ed|es|ption|ptions|ing)\b|judg(?:e)?ment calls?|\bcomputed\b|"
    r"\bcalculated\b|design values?|\bpower (?:is|of|0|at)\b|\bsimulat(?:ed|ion|ions)\b|"
    r"\bby (?:this|my) (?:file|note|count)", re.I)


def _derived(value: str, pool: set[str]) -> str:
    """'4+16' when the value is a sum or difference of two numbers in the pool, or
    '57/135' when it is their ratio in percent. A hint for triage, not a verdict."""
    if ":" in value or len(pool) > 120:
        return ""
    try:
        v = float(value)
    except ValueError:
        return ""
    nums = []
    for p in pool:
        if ":" in p:
            continue
        try:
            q = float(p)
        except ValueError:
            continue
        if q > 0 and not (1500 <= q <= 2100 and "." not in p):
            nums.append((q, p))
    dec = len(value.split(".")[1]) if "." in value else 0
    for i, (x, xs) in enumerate(nums):
        for y, ys in nums[i + 1:]:
            if dec == 0 and v >= 10:
                if x + y == v:
                    return f"{xs}+{ys}"
                if abs(x - y) == v:
                    return f"{max(xs, ys, key=float)}-{min(xs, ys, key=float)}"
            lo, hi = (x, y) if x < y else (y, x)
            if hi >= 10 and lo != hi and v < 100 and round(100 * lo / hi, dec) == v \
                    and (dec > 0 or v >= 10):
                los, his = (xs, ys) if x < y else (ys, xs)
                return f"{los}/{his}"
    return ""


def sweep(ix: Index, sim_figure: float = SIM_FIGURE, sim_close: float = SIM_CLOSE,
          sim_direction: float = SIM_DIRECTION, sim_negation: float = SIM_NEGATION) -> dict:
    """Whole-repo sweep. Returns a dict ready for JSON."""
    noise = Counter()
    kinds_hist = ("all", "figure", "figure-tied", "direction", "negation")
    pair_hist = {k: Counter() for k in kinds_hist}
    conflicts: dict[tuple[int, int], dict] = {}
    file_values: dict[str, set[str]] = defaultdict(set)
    for st in ix.statements:
        if st.kind == "body":
            file_values[st.file].update(f.value for f in st.figures)

    def eligible(st: Statement) -> bool:
        return st.kind == "body" and in_sweep(st.file)

    def traced(st: Statement, f: Figure) -> bool:
        """The figure occurs in the note of some source the statement is tied to."""
        return any(f.value in ix.source_numbers.get(s, ()) for s in st.slugs if s in ix.sources)

    for slug in sorted(ix.sources):
        group = [st for st in ix.for_slug(slug)
                 if eligible(st) and st.slugs[slug] in ATTRIB_FOR_SWEEP and len(st.vec) >= MIN_TOKENS]
        if len(group) < 2:
            continue
        if len(group) > MAX_GROUP:
            noise["groups truncated at %d statements" % MAX_GROUP] += 1
            group = group[:MAX_GROUP]
        for i, a in enumerate(group):
            for b in group[i + 1:]:
                if a.file == b.file:
                    continue
                key = (a.sid, b.sid) if a.sid < b.sid else (b.sid, a.sid)
                if key in conflicts:
                    if slug not in conflicts[key]["slugs"]:
                        conflicts[key]["slugs"].append(slug)
                    continue
                sim = cosine(a.vec, b.vec)
                if sim < SIM_BINS[0]:
                    continue
                fc = figure_conflicts(a, b)
                pairs = fc["pairs"]
                tied = [p for p in pairs if p[2] >= 1]
                direction = direction_conflict(a, b)
                negation = negation_conflict(a, b)
                for t in SIM_BINS:
                    if sim >= t:
                        pair_hist["all"][t] += 1
                        if pairs:
                            pair_hist["figure"][t] += 1
                        if tied:
                            pair_hist["figure-tied"][t] += 1
                        if direction:
                            pair_hist["direction"][t] += 1
                        if negation:
                            pair_hist["negation"][t] += 1
                # Figure conflict: what ties the two figures to one quantity?
                figure_tier = 0
                shown = pairs
                if pairs and sim >= sim_figure:
                    few = max(fc["extra"]) <= MAX_EXTRA
                    near = [p for p in pairs if close_values(p[0], p[1])
                            and (p[2] >= 2 or (p[2] == 1 and (fc["anchors"] or sim >= sim_close)))]
                    untraced_tied = [p for p in tied
                                     if not traced(a, p[0]) or not traced(b, p[1])]
                    restated = [p for p in pairs if p[2] >= 2]
                    near_strong = [p for p in near if p[2] >= 2]
                    if near_strong or (near and few):
                        shown = near_strong or near
                        loose = [p for p in shown
                                 if not traced(a, p[0]) or not traced(b, p[1])]
                        figure_tier, shown = (1, loose) if loose else (4, shown)
                    elif untraced_tied and few:
                        figure_tier, shown = 2, untraced_tied
                    elif restated and few and (fc["anchors"] or sim >= 0.5):
                        figure_tier, shown = 5, restated
                    elif not few:
                        noise["conflict: figures differ, but one side holds more than %d "
                              "figures the other lacks (lists of different facts)" % MAX_EXTRA] += 1
                    elif not tied:
                        noise["conflict: figures differ but count different things (values far "
                              "apart, no shared word within three words of the two figures)"] += 1
                    else:
                        noise["conflict: figures differ, values far apart, one shared word, "
                              "both figures in the source note"] += 1
                if figure_tier:
                    exact = [p for p in shown if not is_rounding(p[0].value, p[1].value)]
                    if not exact:
                        figure_tier = 0
                        noise["conflict: one figure is the other rounded to fewer digits"] += 1
                    else:
                        shown = exact
                if figure_tier in (4, 5):
                    # Both figures are in the source note. When each file also holds the
                    # other side's figure, the two statements tell two facts that both
                    # files carry: a cross-match, not a disagreement.
                    apart = [p for p in shown if not (p[0].value in file_values[b.file]
                                                      and p[1].value in file_values[a.file])]
                    if not apart:
                        figure_tier = 0
                        noise["conflict: both figures are in the source note and in both "
                              "files (two facts told in both places)"] += 1
                    else:
                        shown = apart
                kinds = []
                if figure_tier:
                    kinds.append("figure")
                if direction and sim >= sim_direction:
                    kinds.append("direction")
                if negation and sim >= sim_negation:
                    kinds.append("negation")
                if not kinds:
                    continue
                untraced, derived = [], []
                if figure_tier:
                    for fa, fb, _ in shown:
                        for f, side, st, other in ((fa, "a", a, b), (fb, "b", b, a)):
                            if not traced(st, f):
                                untraced.append(f"{side}:{f.label}")
                            d = _derived(f.value, {x.value for x in other.figures})
                            if d:
                                derived.append(f"{f.label} = {d}")
                conflicts[key] = {
                    "class": "conflict", "slug": slug, "slugs": [slug], "kinds": kinds,
                    "tier": min([figure_tier] * bool(figure_tier) + [3] * ("direction" in kinds)
                                + [6] * ("negation" in kinds)),
                    "similarity": round(sim, 3),
                    "figures": [[fa.label, fb.label] for fa, fb, _ in shown][:6] if figure_tier else [],
                    "anchors": fc["anchors"][:6],
                    "not_in_source_note": sorted(set(untraced)),
                    "derived": sorted(set(derived)),
                    "direction": direction if "direction" in kinds else "",
                    "negation": negation if "negation" in kinds else "",
                    "via": [a.slugs[slug], b.slugs[slug]],
                    "a": a.as_dict(), "b": b.as_dict(),
                }

    # Noise cuts for conflicts, each counted.
    kept: list[dict] = []
    for c in conflicts.values():
        a, b = c["a"], c["b"]
        only_figure = c["kinds"] == ["figure"]
        if a["text"] == b["text"]:
            noise["conflict: identical text"] += 1
            continue
        if only_figure and a["form"] == "row" and b["form"] == "row" and c["similarity"] < 0.8:
            # two table rows about different items share a column layout, not a fact
            noise["conflict: two table rows, similarity below 0.8"] += 1
            continue
        if only_figure and c["derived"] and len(c["derived"]) >= len(c["figures"]):
            noise["conflict: the differing figure is a sum, difference or ratio of the "
                  "other side's figures"] += 1
            continue
        kept.append(c)
    kept.sort(key=lambda c: (c["tier"], -c["similarity"], c["a"]["file"], c["a"]["line"]))

    # Orphan figures.
    orphans: list[dict] = []
    own_plain: dict[str, set] = {}

    def own_numbers(slug: str) -> set:
        """Numbers a source note states in sentences that link no other source."""
        if slug not in own_plain:
            nums: set = set()
            for st in ix.for_slug(slug):
                if st.file != ix.source_rel.get(slug):
                    continue
                if st.kind == "frontmatter" or not any(
                        v == "direct" and s in ix.sources for s, v in st.slugs.items()):
                    nums |= numbers_in(st.text)
            own_plain[slug] = nums
        return own_plain[slug]

    for st in ix.statements:
        if not eligible(st):
            continue
        stem = Path(st.file).stem
        own = stem if ix.source_rel.get(stem) == st.file else None
        cited = [s for s, via in st.slugs.items()
                 if s in ix.sources and via in ("direct", "name", "carried")]
        if len(cited) != 1 or not st.figures:
            continue
        slug = cited[0]
        via = st.slugs[slug]
        if any(v == "searched" and s in ix.sources and s != slug for s, v in st.slugs.items()):
            noise["orphan: statement also lists other sources in a searched record"] += 1
            continue
        pool = ix.source_numbers.get(slug, set())
        if own:
            pool = pool | own_numbers(own)
        if via == "carried" and not (st.carry == 1 and st.block_sources == 1):
            n = sum(1 for f in st.figures
                    if not f.searched and not f.trivial and f.value not in pool)
            if n:
                noise["orphan: figure in a sentence with no link of its own, more than one "
                      "sentence from the link or in a paragraph that links several sources"] += n
            continue
        outside = bool(OUTSIDE_RE.search(st.text))
        own_sum = bool(ARITHMETIC_RE.search(st.text))
        in_statement = {x.value for x in st.figures}
        for f in st.figures:
            if f.searched:
                noise["orphan: figure inside a (searched: ...) record"] += 1
                continue
            if f.trivial:
                noise["orphan: trivial integer below 10"] += 1
                continue
            if f.value in pool or (f.unit == "time" and f.value[:5] in pool):
                continue
            near = near_number(f.value, pool)
            if near.startswith("rounds"):
                noise["orphan: rounding of a figure in the source note"] += 1
                continue
            if outside:
                noise["orphan: the statement describes an outside work (a DOI, 'no note', "
                      "'outside the library', a reference or citing-works list)"] += 1
                continue
            if own_sum:
                noise["orphan: the statement marks the figure as the file's own arithmetic, "
                      "assumption or design value"] += 1
                continue
            derived = _derived(f.value, in_statement - {f.value})
            orphans.append({
                "class": "orphan-figure", "slug": slug, "figure": f.label, "raw": f.raw,
                "via": via, "near": near, "derived": derived,
                "located": bool(_validate.LOCATED_CITE_RE.search(st.text)),
                "in_source_note": bool(own),
                "statement": st.as_dict(),
            })
    for o in orphans:
        o["tier"] = orphan_tier(o)
    orphans.sort(key=lambda o: (o["tier"], o["slug"], o["statement"]["file"], o["statement"]["line"]))

    by_slug: dict[str, dict] = defaultdict(lambda: {"conflicts": [], "orphans": []})
    for c in kept:
        by_slug[c["slug"]]["conflicts"].append(c)
    for o in orphans:
        by_slug[o["slug"]]["orphans"].append(o)

    folders = list(SWEEP_FOLDERS)
    conf_folder = Counter()
    for c in kept:
        for f in {folder_of(c["a"]["file"]), folder_of(c["b"]["file"])}:
            conf_folder[f] += 1
    orph_folder = Counter(folder_of(o["statement"]["file"]) for o in orphans)
    body = [st for st in ix.statements if st.kind == "body"]
    return {
        "counts": {
            "files_indexed": ix.files,
            "statements_indexed": len(ix.statements),
            "statements_body": len(body),
            "statements_frontmatter": len(ix.statements) - len(body),
            "statements_in_sweep": sum(1 for st in ix.statements if eligible(st)),
            "source_notes": len(ix.sources),
            "conflict_pairs": len(kept),
            "conflict_by_tier": {str(k): v for k, v in sorted(Counter(c["tier"] for c in kept).items())},
            "conflict_groups": len({_group_key(c) for c in kept}),
            "conflict_by_kind": dict(sorted(Counter(k for c in kept for k in c["kinds"]).items())),
            "orphan_figures": len(orphans),
            "orphan_by_tier": {str(k): v for k, v in sorted(Counter(o["tier"] for o in orphans).items())},
            "slugs_with_hits": len(by_slug),
            "conflict_by_folder": {f: conf_folder.get(f, 0) for f in folders},
            "orphan_by_folder": {f: orph_folder.get(f, 0) for f in folders},
        },
        "thresholds": {
            "figure_min_similarity": sim_figure,
            "figure_weak_tie_min_similarity": sim_close,
            "direction_min_similarity": sim_direction,
            "negation_min_similarity": sim_negation,
            "max_extra_figures": MAX_EXTRA,
            "pairs_at_or_above": {
                k: {str(t): v.get(t, 0) for t in SIM_BINS} for k, v in pair_hist.items()
            },
        },
        "noise_cut": dict(sorted(noise.items())),
        "by_slug": {s: by_slug[s] for s in sorted(by_slug)},
    }


def _group_key(c: dict) -> tuple:
    """Conflicts under one slug with the same differing figures are one question."""
    if c["figures"]:
        return (c["slug"], c["tier"], tuple(sorted(c["figures"][0])))
    return (c["slug"], c["tier"], c["a"]["file"], c["a"]["line"], c["b"]["file"], c["b"]["line"])


def orphan_tier(o: dict) -> int:
    """1: linked in the same sentence, no page locator, not derivable.
    2: linked in the same sentence with a page locator (the figure may sit on the
       cited page of the report and not in the note).
    3: attributed by author name, or in the sentence right after the link.
    4: a sum, difference or ratio of other figures in the same statement (the
       writer's arithmetic)."""
    if o["derived"]:
        return 4
    if o["via"] == "direct":
        return 2 if o["located"] else 1
    return 3


# ----------------------------------------------------------------------------
# Output
# ----------------------------------------------------------------------------

def _short(text: str, width: int) -> str:
    text = text.replace("|", "\\|") if width < 0 else text
    width = abs(width)
    if len(text) <= width:
        return text
    cut = text[:width - 1]
    i = cut.rfind("[[")
    if i > cut.rfind("]]"):          # never cut inside a wikilink: a half link reads as broken
        cut = cut[:i].rstrip()
    return cut + "…"


def print_slug(ix: Index, slug: str, width: int, body_only: bool, out=None) -> int:
    out = out or sys.stdout
    sts = [st for st in ix.for_slug(slug) if not body_only or st.kind == "body"]
    if slug not in ix.notes:
        print(f"note: `{slug}` is not a note slug in this repository", file=out)
    files: dict[str, list[Statement]] = defaultdict(list)
    for st in sts:
        files[st.file].append(st)
    home = ix.notes.get(slug)
    order = sorted(files, key=lambda f: (f != home, f))
    nbody = sum(1 for st in sts if st.kind == "body")
    print(f"# {slug}: {len(sts)} statements in {len(files)} files "
          f"({nbody} body, {len(sts) - nbody} frontmatter records)", file=out)
    for f in order:
        group = files[f]
        tag = " (the note itself)" if f == home else ""
        print(f"\n## {f}{tag}: {len(group)}", file=out)
        for st in group:
            via = st.slugs.get(slug, "")
            figs = ", ".join(st.fig_labels())
            kind = "fm" if st.kind == "frontmatter" else via
            print(f"  L{st.line} [{st.section}] ({kind}) {_short(st.text, width)}"
                  + (f"  {{{figs}}}" if figs else ""), file=out)
    return len(sts)


def print_statements(sts, width: int, out=None, scores=None) -> None:
    out = out or sys.stdout
    for i, st in enumerate(sts):
        figs = ", ".join(st.fig_labels())
        score = f"{scores[i]:.3f} " if scores else ""
        slugs = ", ".join(s for s in st.slugs if st.slugs[s] != "own")
        print(f"  {score}{st.file}:{st.line} [{st.section}] {_short(st.text, width)}"
              + (f"  {{{figs}}}" if figs else "") + (f"  <{slugs}>" if slugs else ""), file=out)


TIER_CONFLICT = {
    1: "figures of the same unit within 25% of each other (times within 15 minutes), tied by shared words next to them, and one of them is in no source note the statement cites",
    2: "figures differ, share a word next to them, and one of them is in no source note the statement cites (values not close)",
    3: "opposite direction words about the same neighbouring word",
    4: "close values tied as in tier 1, but both figures are in the source note: check that each copy attaches its figure to the right thing",
    5: "figures differ, values not close, two or more shared words next to them; both are in the source note",
    6: "one side negates a word that the other side, with no negator, states plainly",
}
TIER_ORPHAN = {
    1: "linked in the same sentence, no page locator",
    2: "linked in the same sentence with a page locator (the figure may sit on the cited page, not in the note)",
    3: "attributed by author name, or in the sentence right after the link",
    4: "a sum, difference or ratio of other figures in the same statement (the writer's arithmetic)",
}
CONFLICT_WEIGHT = {1: 8, 2: 4, 3: 3, 4: 2, 5: 1, 6: 1}
ORPHAN_WEIGHT = {1: 3, 2: 1, 3: 1, 4: 0}


def slug_weight(hits: dict) -> int:
    groups = {_group_key(x) for x in hits["conflicts"]}
    return (sum(CONFLICT_WEIGHT[g[1]] for g in groups)
            + sum(ORPHAN_WEIGHT[x["tier"]] for x in hits["orphans"]))


def render_markdown(res: dict, command: str, date: str, width: int = 300) -> str:
    c = res["counts"]
    th = res["thresholds"]
    L: list[str] = []
    A = L.append
    A("# Twin finder sweep")
    A("")
    A(f"- Date: {date}")
    A(f"- Command: `{command}`")
    A(f"- Counts: {c['files_indexed']} files and {c['statements_indexed']} statements indexed "
      f"({c['statements_body']} body, {c['statements_frontmatter']} frontmatter records); "
      f"{c['statements_in_sweep']} body statements swept; {c['source_notes']} source notes; "
      f"**{c['conflict_pairs']} conflict pairs** (in {c['conflict_groups']} groups) and "
      f"**{c['orphan_figures']} orphan figures** under {c['slugs_with_hits']} source slugs.")
    A("")
    A("This report quotes repository statements only. It holds no source text. "
      "A hit is a candidate, not a defect: the tool finds copies that may disagree and does "
      "not say which copy is right. Every fix starts from the opened page, not from another "
      "note's wording (W55).")
    A("")
    A("What the sweep cannot see: two copies that disagree in meaning with no differing "
      "figure, direction word or negator. For those, run `python3 tools/twins.py --slug "
      "<slug>` before every fix and read the whole list.")
    A("")
    A("## How to triage")
    A("")
    A("Work tier by tier, then slug by slug (the slug table is ranked by weight). "
      "Conflict pairs under one slug with the same two figures are one group: decide it once.")
    A("")
    A("Expect a low hit rate. In the modeler's hand reads while tuning (samples, not a "
      "measurement), most figure pairs were two different facts from one paper, most "
      "tier 2 orphans sat on the cited page of a primary report, and tier 6 was almost "
      "always a false alarm. Tiers 1 to 3 and orphan tiers 1 and 3 are the ones to read in full.")
    A("")
    A("| class | tier | meaning | hits |")
    A("|---|---|---|---|")
    for t, label in TIER_CONFLICT.items():
        A(f"| conflict | {t} | {label} | {c['conflict_by_tier'].get(str(t), 0)} |")
    for t, label in TIER_ORPHAN.items():
        A(f"| orphan-figure | {t} | {label} | {c['orphan_by_tier'].get(str(t), 0)} |")
    A("")
    A("A conflict is two body statements in different files that are tied to the same source "
      "slug and are similar. `via` says how a statement is tied to the slug: `own` (it sits "
      "in the source note), `direct` (it links the slug), `searched` (the link is inside a "
      "searched record), `name` (it names the first author of a source linked in the same "
      "file), `carried` (it follows a sentence that links the slug). An orphan figure is a "
      "figure in a statement that cites exactly one source slug and that occurs nowhere in "
      "that source note, body or frontmatter.")
    A("")
    A("## Counts by folder")
    A("")
    A("A conflict pair counts once in each folder it touches, so the conflict column sums "
      "to more than the number of pairs.")
    A("")
    A("| folder | conflict pairs | orphan figures |")
    A("|---|---|---|")
    for f in SWEEP_FOLDERS:
        A(f"| {f} | {c['conflict_by_folder'].get(f, 0)} | {c['orphan_by_folder'].get(f, 0)} |")
    A("")
    A("## Thresholds")
    A("")
    A("Similarity is TF-IDF cosine over statements (idf over all statements; numbers and "
      f"links left out of the vectors). Floors: {th['figure_min_similarity']} for figure "
      f"conflicts (tiers 1, 2, 4, 5); {th['direction_min_similarity']} for direction; "
      f"{th['negation_min_similarity']} for negation. In a figure conflict neither side "
      f"may hold more than {th['max_extra_figures']} figures the other lacks, unless the two "
      "figures are close in value and share two words next to them. "
      "Pairs of body statements in different files under the same source slug that each "
      "floor yields, before the tier rules and the noise cuts:")
    A("")
    bins = [str(t) for t in SIM_BINS]
    A("| cosine at or above | " + " | ".join(bins) + " |")
    A("|---|" + "---|" * len(bins))
    names = {"all": "all same-slug pairs", "figure": "a figure differs (same unit)",
             "figure-tied": "a figure differs, a word next to both figures is shared",
             "direction": "opposite direction words, same neighbour",
             "negation": "a word negated on one side, plain on the other"}
    for k in ("all", "figure", "figure-tied", "direction", "negation"):
        A(f"| {names[k]} | " + " | ".join(str(th["pairs_at_or_above"][k][b]) for b in bins) + " |")
    A("")
    A("## Noise classes cut by machine")
    A("")
    if res["noise_cut"]:
        A("| class | cut |")
        A("|---|---|")
        for k, v in res["noise_cut"].items():
            A(f"| {k} | {v} |")
    else:
        A("None.")
    A("")
    A("Never read as figures (not counted): years 1500 to 2100 used as dates, ISO and written "
      "dates, page, paragraph, section, table, figure and study locators, list numbers, DOIs, "
      "arXiv and OpenAlex ids, slugs, URLs, file and line references. Not swept, but indexed "
      "for `--slug`: frontmatter records, READMEs, root logs and `ledger/changelog.md` "
      f"(dated history). Statements with fewer than {MIN_TOKENS} content words are not compared.")
    A("")
    A("## Slugs ranked by weight")
    A("")
    A("Weight: conflict groups " + ", ".join(f"tier {t} = {w}" for t, w in CONFLICT_WEIGHT.items())
      + "; orphans " + ", ".join(f"tier {t} = {w}" for t, w in ORPHAN_WEIGHT.items()) + ".")
    A("")
    ranked = sorted(res["by_slug"].items(), key=lambda kv: (-slug_weight(kv[1]), kv[0]))
    ct_n, ot_n = len(TIER_CONFLICT), len(TIER_ORPHAN)
    A("| slug | weight | conflict pairs (" + "/".join(f"t{i}" for i in range(1, ct_n + 1))
      + ") | orphans (" + "/".join(f"t{i}" for i in range(1, ot_n + 1)) + ") | files |")
    A("|---|---|---|---|---|")
    for slug, hits in ranked:
        ct = Counter(x["tier"] for x in hits["conflicts"])
        ot = Counter(x["tier"] for x in hits["orphans"])
        files = {x["a"]["file"] for x in hits["conflicts"]} | {x["b"]["file"] for x in hits["conflicts"]} \
            | {x["statement"]["file"] for x in hits["orphans"]}
        A(f"| {slug} | {slug_weight(hits)} | " + "/".join(str(ct[i]) for i in range(1, ct_n + 1))
          + " | " + "/".join(str(ot[i]) for i in range(1, ot_n + 1)) + f" | {len(files)} |")
    A("")
    A("## Hits by source slug")
    for slug, hits in ranked:
        A("")
        A(f"### {slug}")
        if hits["conflicts"]:
            groups: dict[tuple, list] = defaultdict(list)
            for x in hits["conflicts"]:
                groups[_group_key(x)].append(x)
            A("")
            A(f"Conflicts ({len(hits['conflicts'])} pairs, {len(groups)} groups):")
            for xs in groups.values():
                x = xs[0]
                why = []
                if x["figures"]:
                    why.append("figures " + "; ".join(f"{a} / {b}" for a, b in x["figures"][:3]))
                if x["anchors"]:
                    why.append("shared " + ", ".join(x["anchors"]))
                if x["not_in_source_note"]:
                    why.append("not in source note: " + ", ".join(x["not_in_source_note"][:4]))
                if x["derived"]:
                    why.append("derivable: " + "; ".join(x["derived"][:2]))
                if x["direction"]:
                    why.append("direction " + x["direction"])
                if x["negation"]:
                    why.append(x["negation"])
                A(f"- **T{x['tier']}** sim {x['similarity']:.2f}; " + "; ".join(why))
                for side, via in zip(("a", "b"), x["via"]):
                    st = x[side]
                    A(f"  - {side.upper()} `{st['file']}:{st['line']}` [{st['section']}] ({via}) "
                      f"{_short(st['text'], width)}")
                if len(xs) > 1:
                    more = sorted({f"{y[k]['file']}:{y[k]['line']}" for y in xs[1:] for k in ("a", "b")}
                                  - {f"{x[k]['file']}:{x[k]['line']}" for k in ("a", "b")})
                    A(f"  - same figures in {len(xs) - 1} more pair(s)"
                      + (": " + ", ".join(f"`{m}`" for m in more) if more else ""))
        if hits["orphans"]:
            A("")
            A(f"Orphan figures ({len(hits['orphans'])}):")
            # one line per statement, figures of that statement together
            grouped: dict[tuple, list] = defaultdict(list)
            for x in hits["orphans"]:
                grouped[(x["statement"]["file"], x["statement"]["line"], x["statement"]["text"])].append(x)
            for (f, ln, text), xs in grouped.items():
                figs = []
                for x in xs:
                    extra = x["near"] or (f"= {x['derived']}" if x["derived"] else "")
                    figs.append(f"`{x['figure']}`" + (f" ({extra})" if extra else ""))
                tier = min(x["tier"] for x in xs)
                A(f"- **T{tier}** {', '.join(figs)}, via {xs[0]['via']}: `{f}:{ln}` "
                  f"[{xs[0]['statement']['section']}] {_short(text, width)}")
    A("")
    return "\n".join(L)


def write_report(res: dict, path: Path, command: str, date: str) -> tuple[Path, Path]:
    base = path.with_suffix("") if path.suffix in (".md", ".json") else path
    md, js = base.with_suffix(".md"), base.with_suffix(".json")
    payload = {"date": date, "command": command, **res}
    js.write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    md.write_text(render_markdown(res, command, date), encoding="utf-8")
    return md, js


# ----------------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--slug", help="every statement that cites this slug or sits inside its note")
    ap.add_argument("--figure", help="every statement carrying this figure, e.g. 13.3")
    ap.add_argument("--like", help="statements most similar to this text")
    ap.add_argument("--line", help="FILE:N, statements most similar to the one on that line")
    ap.add_argument("--sweep", action="store_true", help="whole-repo conflict and orphan-figure report")
    ap.add_argument("--report", help="write the sweep to PATH.md and PATH.json")
    ap.add_argument("--top", type=int, default=DEFAULT_TOP, help="results for --like and --line")
    ap.add_argument("--body-only", action="store_true", help="leave out frontmatter records")
    ap.add_argument("--full", action="store_true", help="do not shorten statement text")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    ap.add_argument("--sim-figure", type=float, default=SIM_FIGURE)
    ap.add_argument("--sim-close", type=float, default=SIM_CLOSE)
    ap.add_argument("--sim-direction", type=float, default=SIM_DIRECTION)
    ap.add_argument("--sim-negation", type=float, default=SIM_NEGATION)
    ap.add_argument("--root", help="repository root (default: this repository)")
    args = ap.parse_args(argv)
    if not (args.slug or args.figure or args.like or args.line or args.sweep or args.report):
        ap.print_help()
        return 2
    width = 100000 if args.full else 240
    ix = Index(Path(args.root) if args.root else None)
    command = "python3 tools/twins.py " + " ".join(argv if argv is not None else sys.argv[1:])
    date = _dt.date.today().isoformat()

    if args.slug:
        if args.json:
            sts = [st for st in ix.for_slug(args.slug) if not args.body_only or st.kind == "body"]
            print(json.dumps([st.as_dict() for st in sts], indent=1, ensure_ascii=False))
        else:
            print_slug(ix, args.slug, width, args.body_only)
    if args.figure:
        sts = [st for st in ix.for_figure(args.figure) if not args.body_only or st.kind == "body"]
        if args.json:
            print(json.dumps([st.as_dict() for st in sts], indent=1, ensure_ascii=False))
        else:
            print(f"# figure {args.figure}: {len(sts)} statements in {len({s.file for s in sts})} files")
            print_statements(sts, width)
    if args.like:
        hits = ix.like(args.like, args.top, args.body_only)
        print(f"# like: {_short(args.like, 100)}")
        print_statements([s for _, s in hits], width, scores=[x for x, _ in hits])
    if args.line:
        rel, _, num = args.line.rpartition(":")
        if not rel or not num.isdigit():
            print("--line needs FILE:N", file=sys.stderr)
            return 2
        p = Path(rel)
        if p.is_absolute():
            rel = p.resolve().relative_to(ix.root).as_posix()
        sts = ix.at_line(rel, int(num))
        if not sts:
            print(f"no statement at {rel}:{num}", file=sys.stderr)
            return 1
        same = {s.sid for s in sts}
        for st in sts:
            print(f"# {st.file}:{st.line} {_short(st.text, 160)}")
            hits = ix.like(st.text, args.top, args.body_only, exclude=same)
            print_statements([s for _, s in hits], width, scores=[x for x, _ in hits])
    if args.sweep or args.report:
        res = sweep(ix, args.sim_figure, args.sim_close, args.sim_direction, args.sim_negation)
        if args.report:
            path = Path(args.report)
            if not path.is_absolute():
                path = Path.cwd() / path
            md, js = write_report(res, path, command, date)
            print(f"wrote {md} and {js}")
        c = res["counts"]
        if args.json and not args.report:
            print(json.dumps({"date": date, "command": command, **res}, indent=1, ensure_ascii=False))
        else:
            print(f"twins: {c['statements_indexed']} statements indexed in {c['files_indexed']} files; "
                  f"{c['conflict_pairs']} conflict pairs, {c['orphan_figures']} orphan figures "
                  f"under {c['slugs_with_hits']} slugs")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:              # output piped into `head`
        sys.stderr.close()
        sys.exit(0)
