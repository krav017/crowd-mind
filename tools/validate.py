#!/usr/bin/env python3
"""Validate the crowd-mind repository.

Fails (exit 1) on:
  - a missing folder or standing file from the required tree
  - a folder without README.md
  - a note without required frontmatter fields or required body sections
  - a broken [[wikilink]] or a duplicate slug
  - a cited source that does not exist or is not verified
  - a `solid` claim or card with fewer than two verified independent sources,
    or with no replication / meta-analysis / large preregistered study among them
  - a note marked `reviewed` or `verified` without a different reviewer
  - a duplicate YAML key in frontmatter, at any depth
  - a `shares_authors_with` entry that is not a source-note slug
  - a case mechanism that is not an existing model card
  - a `procedure: 2` case that breaks case procedure version 2 (cases/README.md):
    a Timeline bullet or who-moved-first citation without a locator, an absence
    claim without `(searched: ...)`, or no located `## Strongest counter-account`

Warns on:
  - a `status: verified` file that links or cites a source note, card, claim or
    case whose status is below verified (a librarian edit can drop a note to draft)
  - a grade written after a link that differs from the linked note's grade

Independence: source notes joined by the same `independence_group`, by the same
first author where no group is set, or by a `shares_authors_with` link (either
direction, transitive across the whole library) count as one independent unit.
The solid rule counts units, not labels.

Usage: python3 tools/validate.py [--quiet]
Other tools import the helpers below (load_notes, Note, ROOT).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

GRADES = {"solid", "contested", "dead", "hypothesis"}
STATUSES = {"draft", "reviewed", "verified"}
ACCESS = {"open", "paywalled", "book"}
STRONG_EVIDENCE = {"replication", "meta-analysis", "large-preregistered"}
EVIDENCE_TYPES = STRONG_EVIDENCE | {
    "primary-study", "review", "book", "theory", "critique", "dataset", "report",
}
AGENTS = {"librarian", "theorist", "analyst", "modeler", "skeptic", "orchestrator"}

BRANCHES = [
    "1-foundations-history", "2-social-influence", "3-emotion-identity",
    "4-collective-dynamics", "5-judgment-uncertainty", "6-markets",
    "7-media-digital-crowds", "8-movements-physical-crowds",
]
REQUIRED_DIRS = [
    ".claude/agents", ".claude/commands", "mind", "mind/playbooks", "map",
    *[f"map/{b}" for b in BRANCHES],
    "ledger", "ledger/claims", "library", "library/core-50", "library/bench",
    "library/frontier-2020s", "library/open-texts", "cases", "cases/physical",
    "cases/markets", "cases/digital", "cases/movements", "frontier", "methods",
    "simulations", "forecasts", "applications", "applications/trading",
    "applications/marketing", "applications/sales", "exams", "synthesis", "tools",
]
REQUIRED_FILES = [
    "README.md", "CLAUDE.md", "INDEX.md", "PROGRESS.md", "DECISIONS.md", "GLOSSARY.md",
    "mind/00-identity.md", "mind/01-reasoning-protocol.md",
    "mind/02-diagnostic-questions.md", "mind/03-mechanism-selector.md",
    "mind/04-rival-explanations.md", "mind/05-forecasting-protocol.md",
    "mind/06-intervention-design.md", "mind/07-failure-modes.md", "mind/08-ethics-line.md",
    "ledger/LEDGER.md", "ledger/changelog.md", "library/BIBLIOGRAPHY.md",
    "cases/CASES.md", "forecasts/log.csv", "forecasts/calibration.md",
    "tools/validate.py", "tools/build_index.py", "tools/stats.py",
    *[f".claude/agents/{a}.md" for a in ("librarian", "theorist", "analyst", "modeler", "skeptic")],
    *[f".claude/commands/{c}.md" for c in ("ask", "autopsy", "forecast", "verify", "update-ledger")],
]
FORECAST_HEADER = "id,date,statement,probability,resolve_by,outcome,brier"

# Folders that hold no notes and need no README.
SKIP_DIR_NAMES = {".git", "__pycache__", ".pytest_cache", ".claude", "node_modules", ".venv"}
# Files whose [[...]] text is illustrative, not a link.
NO_LINK_CHECK = {"CROWD_MIND_PROMPT.md", "Crowd psychology mastery plan.md"}

COMMON = ["id", "type", "status", "author_agent", "reviewer_agent", "last_checked"]
SCHEMAS = {
    "model-card": {
        "fields": COMMON + ["title", "branch", "grade", "sources", "related"],
        "sections": [
            "Claim", "Mechanism", "Boundary conditions", "Evidence",
            "Best counter-evidence", "Rival explanations", "Real example",
            "How to use it", "How it fails or backfires", "Diagnostic questions",
        ],
    },
    "source-note": {
        "fields": COMMON + [
            "title", "authors", "year", "venue", "doi_or_url", "verified",
            "verified_via", "access", "tier", "evidence_type",
        ],
        "sections": [
            "Thesis", "Method", "Key findings", "Replication and critique",
            "What it changes in the map", "Cards that depend on it",
        ],
    },
    "claim": {
        "fields": COMMON + ["claim", "grade", "supporting", "opposing", "grade_history"],
        "sections": ["Why this grade", "What would change the grade"],
    },
    "case": {
        "fields": COMMON + ["title", "domain", "event_date", "mechanisms", "sources"],
        "sections": [
            "Timeline", "Who moved first", "Mechanisms that fired", "Rival explanations",
            "What was foreseeable", "What stayed unpredictable", "Lessons", "Sources",
        ],
    },
    "playbook": {
        "fields": COMMON + ["title"],
        "sections": ["When to use", "Inputs needed", "Steps", "Checks", "Common errors", "Worked example"],
    },
}
# Fields that may be empty (lists, or reviewer before review).
MAY_BE_EMPTY = {"reviewer_agent", "related", "opposing", "supporting", "sources",
                "mechanisms", "verified_via", "grade_history", "venue"}

# Case procedure version 2. Until every case is audited under it, a verified case
# without `procedure: 2` is a warning; set True when gate 4 closes to make it an error.
CASE_V2_REQUIRED = True
LOCATOR_WORDS = (
    r"abstract|summary|executive summary|p\.|pp\.|page|pages|section|sections|sec\.|§|"
    r"paras?\.?|paragraphs?|chapters?|ch\.|tables?|figs?\.|figures?|appendix|annex|part|"
    r"exhibit|box|chart|footnotes?|notes?|n\.|items?|entry|entries|findings?|conclusions?|"
    r"recommendations?|results|discussion|methods|introduction|preface|opening section|"
    r"record|timeline|minutes?|transcript|press release|title|day|lines?|slide|row|column"
)
LOCATED_CITE_RE = re.compile(r"\[\[([a-z0-9-]+)\]\],\s*(?:" + LOCATOR_WORDS + r")(?![a-z])", re.I)
ABSENCE_RE = re.compile(
    r"\b(no evidence|no sources?\b|no record|no study|no studies|no report\b|no document|"
    r"not established|not documented|not found|none of the sources|nothing in the (library|sources))",
    re.I,
)


def case_v2_errors(n: "Note", sources: dict) -> list[str]:
    """Mechanical checks of case procedure version 2."""
    out: list[str] = []
    rel = n.rel

    def unlocated(text: str) -> list[str]:
        located = {m.start() for m in LOCATED_CITE_RE.finditer(text)}
        bad = []
        for m in re.finditer(r"\[\[([a-z0-9-]+)\]\]", text):
            if m.group(1) in sources and m.start() not in located:
                bad.append(m.group(1))
        return bad

    timeline = n.section("Timeline")
    for line in timeline.splitlines():
        s = line.strip()
        if not s.startswith(("- ", "* ")):
            continue
        cites = [c for c in re.findall(r"\[\[([a-z0-9-]+)\]\]", s) if c in sources]
        if not cites:
            out.append(f"{rel}: Timeline bullet cites no library source: {s[:70]!r}")
        for c in unlocated(s):
            out.append(f"{rel}: Timeline citation [[{c}]] has no locator (p., section, abstract...)")
    first = n.section("Who moved first")
    if not any(c in sources for c in re.findall(r"\[\[([a-z0-9-]+)\]\]", first)):
        out.append(f"{rel}: `## Who moved first` cites no library source")
    for c in unlocated(first):
        out.append(f"{rel}: Who-moved-first citation [[{c}]] has no locator")
    counter = n.section("Strongest counter-account")
    if not counter:
        out.append(f"{rel}: missing or empty `## Strongest counter-account`")
    elif not any(m.group(1) in sources for m in LOCATED_CITE_RE.finditer(counter)):
        out.append(f"{rel}: `## Strongest counter-account` has no located library citation")
    body = re.sub(r"^##\s+Sources\b.*\Z", "", n.body, flags=re.S | re.M)
    for line in body.splitlines():
        if ABSENCE_RE.search(line) and "searched:" not in line.lower():
            out.append(f"{rel}: absence claim without `(searched: ...)`: {line.strip()[:70]!r}")
    return out


FM_RE = re.compile(r"\A---\n(.*?)\n---\n?(.*)\Z", re.S)
LINK_RE = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
FENCE_RE = re.compile(r"```.*?```", re.S)
CODE_RE = re.compile(r"`[^`\n]*`")
HEAD_RE = re.compile(r"^##\s+(.+?)\s*$", re.M)


class DuplicateKeyError(yaml.YAMLError):
    """A mapping in the frontmatter repeats a key."""


class UniqueKeyLoader(yaml.SafeLoader):
    """SafeLoader that raises DuplicateKeyError on a repeated mapping key, at any depth.
    Plain YAML loaders keep the last value and say nothing."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            if key_node.tag == "tag:yaml.org,2002:merge":
                continue
            key = self.construct_object(key_node, deep=True)
            try:
                dup = key in seen
            except TypeError:  # unhashable key: the base loader reports it
                continue
            if dup:
                raise DuplicateKeyError(
                    f"duplicate key `{key}` at frontmatter line {key_node.start_mark.line + 1}")
            seen.add(key)
        return super().construct_mapping(node, deep=deep)


def duplicate_keys(fm_text: str) -> list[str]:
    """Every duplicate mapping key in a YAML text, as `key (frontmatter line N)`.
    Empty when the text has none or does not parse (bad YAML is reported elsewhere)."""
    try:
        root = yaml.compose(fm_text, Loader=yaml.SafeLoader)
    except yaml.YAMLError:
        return []
    out: list[str] = []
    done: set[int] = set()

    def walk(node) -> None:
        if node is None or id(node) in done:
            return
        done.add(id(node))
        if isinstance(node, yaml.MappingNode):
            seen = set()
            for k, v in node.value:
                if isinstance(k, yaml.ScalarNode) and k.tag != "tag:yaml.org,2002:merge":
                    key = (k.tag, k.value)
                    if key in seen:
                        out.append(f"{k.value} (frontmatter line {k.start_mark.line + 1})")
                    seen.add(key)
                walk(k)
                walk(v)
        elif isinstance(node, yaml.SequenceNode):
            for v in node.value:
                walk(v)

    walk(root)
    return out


@dataclass
class Note:
    path: Path
    slug: str
    meta: dict = field(default_factory=dict)
    body: str = ""
    has_fm: bool = False
    fm_error: str = ""
    dup_keys: list = field(default_factory=list)

    @property
    def rel(self) -> str:
        return self.path.relative_to(ROOT).as_posix()

    @property
    def expected_type(self) -> str | None:
        return expected_type(self.rel)

    @property
    def type(self) -> str | None:
        return self.meta.get("type") or self.expected_type

    def links(self) -> list[str]:
        text = CODE_RE.sub("", FENCE_RE.sub("", self.body))
        return [m.strip() for m in LINK_RE.findall(text)]

    def sections(self) -> list[str]:
        return [h.strip() for h in HEAD_RE.findall(FENCE_RE.sub("", self.body))]

    def section(self, name: str) -> str:
        """Text under `## name`, up to the next `## ` heading."""
        m = re.search(rf"^##\s+{re.escape(name)}[^\n]*\n(.*?)(?=^##\s|\Z)", self.body, re.S | re.M)
        return m.group(1).strip() if m else ""


def expected_type(rel: str) -> str | None:
    """The note type a path must hold, or None for free-form notes."""
    name = rel.rsplit("/", 1)[-1]
    if name == "README.md" or not rel.endswith(".md"):
        return None
    if rel.startswith("map/"):
        return "model-card"
    if rel.startswith(("library/core-50/", "library/bench/", "library/frontier-2020s/")):
        return "source-note"
    if rel.startswith("ledger/claims/"):
        return "claim"
    if re.match(r"cases/(physical|markets|digital|movements)/", rel):
        return "case"
    if rel.startswith("mind/playbooks/"):
        return "playbook"
    return None


def iter_dirs():
    for d in sorted(p for p in ROOT.rglob("*") if p.is_dir()):
        parts = d.relative_to(ROOT).parts
        if any(p in SKIP_DIR_NAMES for p in parts):
            continue
        yield d


def iter_md():
    for p in sorted(ROOT.rglob("*.md")):
        parts = p.relative_to(ROOT).parts
        if any(x in SKIP_DIR_NAMES - {".claude"} for x in parts):
            continue
        yield p


def parse(path: Path) -> Note:
    text = path.read_text(encoding="utf-8")
    note = Note(path=path, slug=path.stem, body=text)
    m = FM_RE.match(text)
    if m:
        note.has_fm = True
        note.body = m.group(2)
        try:
            try:
                meta = yaml.load(m.group(1), Loader=UniqueKeyLoader)
            except DuplicateKeyError:
                # Keep the plain loader's reading (last value wins) so other tools still
                # see the note; validate() reports every duplicate as an error.
                note.dup_keys = duplicate_keys(m.group(1))
                meta = yaml.safe_load(m.group(1))
            if isinstance(meta, dict):
                note.meta = meta
            else:
                note.fm_error = "frontmatter is not a mapping"
        except yaml.YAMLError as e:
            note.fm_error = f"bad YAML: {str(e).splitlines()[0]}"
    return note


def load_notes() -> list[Note]:
    return [parse(p) for p in iter_md()]


def as_list(v) -> list:
    if v is None or v == "":
        return []
    return v if isinstance(v, list) else [v]


def first_author(meta: dict) -> str:
    authors = as_list(meta.get("authors"))
    if not authors:
        return ""
    a = str(authors[0]).strip().lower()
    # "Surname, Given" or "Given Surname" -> surname
    return a.split(",")[0].strip() if "," in a else a.split()[-1]


def independence_units(metas: list[dict]) -> list[str]:
    """One unit label per source, in the order given. Two sources get the same label
    when they are joined by any chain of:
      - the same `independence_group`;
      - the same first author, for sources that set no group;
      - a `shares_authors_with: [<source slugs>]` entry, read in either direction.
    The join is transitive. A link between two notes therefore merges their whole
    groups: if A (group g1) lists B (group g2), every g1 and g2 note is one unit.
    That is the cautious reading; record a link only for a real shared author."""
    parent: dict[str, str] = {}

    def find(x: str) -> str:
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: str, b: str) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    nodes = []
    for i, s in enumerate(metas):
        me = f"s:{s['id']}" if s.get("id") else f"anon:{i}:{id(s)}"
        nodes.append(me)
        key = s.get("independence_group") or first_author(s)
        if key:
            union(me, f"k:{key}")
        else:
            find(me)
        for other in as_list(s.get("shares_authors_with")):
            union(me, f"s:{other}")
    return [find(n) for n in nodes]


def independent_groups(sources: list[dict], universe: list[dict] | None = None) -> int:
    """Number of independent evidence units among `sources` (see independence_units).
    Pass `universe` (the frontmatter of every source note) so that a chain of
    `shares_authors_with` links running through notes outside `sources` still joins them."""
    if universe is None:
        return len(set(independence_units(sources)))
    place = {id(u): i for i, u in enumerate(universe)}
    pool = list(universe)
    for s in sources:
        if id(s) not in place:
            place[id(s)] = len(pool)
            pool.append(s)
    units = independence_units(pool)
    return len({units[place[id(s)]] for s in sources})


def check_solid(label: str, src_slugs: list[str], sources: dict[str, Note]) -> list[str]:
    errs = []
    ok = [sources[s].meta for s in src_slugs if s in sources and sources[s].meta.get("verified") is True]
    units = independent_groups(ok, [n.meta for n in sources.values()])
    if units < 2:
        errs.append(f"{label}: grade solid needs >=2 verified independent sources, has {units}")
    if not any(m.get("evidence_type") in STRONG_EVIDENCE for m in ok):
        errs.append(f"{label}: grade solid needs one replication, meta-analysis or large-preregistered source")
    return errs


REVIEWED_TYPES = ("source-note", "model-card", "claim", "case")
CITE_FIELDS = ("sources", "supporting", "opposing", "mechanisms", "related", "shares_authors_with")


def below_verified_links(notes: list[Note], by_slug: dict[str, Note]) -> list[str]:
    """Warnings for every `status: verified` file that links (in its body) or cites
    (in a frontmatter list) a source note, card, claim or case below `verified`."""
    out: list[str] = []
    for n in notes:
        if n.fm_error or n.meta.get("status") != "verified":
            continue
        if n.rel.startswith(".claude/") or n.path.name in NO_LINK_CHECK:
            continue
        targets = list(n.links())
        for f in CITE_FIELDS:
            targets += [str(t) for t in as_list(n.meta.get(f))]
        seen: set[str] = set()
        for t in targets:
            if t in seen or t == n.slug or t not in by_slug:
                continue
            seen.add(t)
            other = by_slug[t]
            if other.expected_type not in REVIEWED_TYPES:
                continue
            st = other.meta.get("status") or "draft"
            if st != "verified":
                out.append(f"{n.rel}: verified file links [[{t}]] ({other.rel}), whose status is `{st}`")
    return out


def validate() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    E = errors.append

    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            E(f"missing folder: {d}/")
    for f in REQUIRED_FILES:
        if not (ROOT / f).is_file():
            E(f"missing file: {f}")
    for d in iter_dirs():
        if not (d / "README.md").is_file():
            E(f"folder without README.md: {d.relative_to(ROOT).as_posix()}/")

    log = ROOT / "forecasts/log.csv"
    if log.is_file():
        lines = log.read_text(encoding="utf-8").splitlines()
        if not lines or lines[0].strip() != FORECAST_HEADER:
            E(f"forecasts/log.csv: header must be `{FORECAST_HEADER}`")

    notes = load_notes()
    by_slug: dict[str, Note] = {}
    for n in notes:
        if n.rel.startswith(".claude/") or n.path.name == "README.md":
            continue
        if n.slug in by_slug:
            E(f"duplicate slug `{n.slug}`: {n.rel} and {by_slug[n.slug].rel}")
        by_slug[n.slug] = n
    sources = {s: n for s, n in by_slug.items() if n.expected_type == "source-note"}
    cards = {s: n for s, n in by_slug.items() if n.expected_type == "model-card"}

    for n in notes:
        rel = n.rel
        if n.fm_error:
            E(f"{rel}: {n.fm_error}")
            continue
        for d in n.dup_keys:
            E(f"{rel}: duplicate frontmatter key {d}")
        if n.path.name not in NO_LINK_CHECK and not rel.startswith(".claude/"):
            for link in n.links():
                if link not in by_slug:
                    E(f"{rel}: broken link [[{link}]]")
        meta = n.meta
        et = n.expected_type

        # Review rules apply to every note that carries a status.
        status = meta.get("status")
        if status is not None or et:
            if status not in STATUSES:
                E(f"{rel}: status must be one of {sorted(STATUSES)}, got {status!r}")
            author = str(meta.get("author_agent") or "")
            reviewer = str(meta.get("reviewer_agent") or "")
            if status in ("reviewed", "verified"):
                if not reviewer:
                    E(f"{rel}: status {status} without reviewer_agent")
                elif reviewer == author:
                    E(f"{rel}: reviewer_agent equals author_agent (two-key rule)")
            if status == "verified" and reviewer and not (
                reviewer.startswith("skeptic") or author.startswith("skeptic")
            ):
                E(f"{rel}: status verified must be signed by the skeptic")
            for who, val in (("author_agent", author), ("reviewer_agent", reviewer)):
                if val and val.split("-")[0] not in AGENTS:
                    E(f"{rel}: {who} `{val}` is not a known agent")
        if not et:
            continue

        if not n.has_fm:
            E(f"{rel}: missing frontmatter")
            continue
        schema = SCHEMAS[et]
        if meta.get("type") != et:
            E(f"{rel}: type must be `{et}`, got {meta.get('type')!r}")
        if meta.get("id") != n.slug:
            E(f"{rel}: id must equal the file slug `{n.slug}`")
        for f in schema["fields"]:
            if f not in meta:
                E(f"{rel}: missing field `{f}`")
            elif f not in MAY_BE_EMPTY and meta[f] in (None, "", []):
                E(f"{rel}: empty field `{f}`")
        have = n.sections()
        for s in schema["sections"]:
            if not any(h == s or h.startswith(s + " ") or h.startswith(s + ":") for h in have):
                E(f"{rel}: missing section `## {s}`")
            elif status in ("reviewed", "verified") and not n.section(s):
                E(f"{rel}: empty section `## {s}` in a {status} note")

        if "grade" in schema["fields"] and meta.get("grade") not in GRADES:
            E(f"{rel}: grade must be one of {sorted(GRADES)}, got {meta.get('grade')!r}")

        if et == "source-note":
            if not isinstance(meta.get("verified"), bool):
                E(f"{rel}: `verified` must be true or false")
            if meta.get("verified") is True and not meta.get("verified_via"):
                E(f"{rel}: verified source needs `verified_via` (the URL actually opened)")
            if meta.get("verified") is False and not meta.get("unverified_reason"):
                E(f"{rel}: unverified source needs `unverified_reason`")
            if meta.get("access") not in ACCESS:
                E(f"{rel}: access must be one of {sorted(ACCESS)}")
            if meta.get("evidence_type") not in EVIDENCE_TYPES:
                E(f"{rel}: evidence_type must be one of {sorted(EVIDENCE_TYPES)}")
            shared = meta.get("shares_authors_with")
            if shared is not None and not isinstance(shared, list):
                E(f"{rel}: `shares_authors_with` must be a list of source-note slugs")
            for s in as_list(shared):
                if s not in sources:
                    E(f"{rel}: `shares_authors_with` names `{s}`, which is not a source note in library/")
                elif s == n.slug:
                    E(f"{rel}: `shares_authors_with` names the note itself")
            continue

        cite_fields = {"model-card": ["sources"], "claim": ["supporting", "opposing"], "case": ["sources"]}.get(et, [])
        cited: list[str] = []
        for f in cite_fields:
            for s in as_list(meta.get(f)):
                cited.append(s)
                if s not in sources:
                    E(f"{rel}: `{f}` cites `{s}`, which is not a source note in library/")
                elif sources[s].meta.get("verified") is not True:
                    E(f"{rel}: `{f}` cites unverified source `{s}`")

        if et == "model-card":
            folder_branch = rel.split("/")[1].split("-")[0]
            if str(meta.get("branch")) != folder_branch:
                E(f"{rel}: branch {meta.get('branch')!r} does not match folder branch {folder_branch}")
            if len(rel.split("/")) != 4:
                E(f"{rel}: cards live at map/<branch>/<sub-branch>/<card>.md")
            for r in as_list(meta.get("related")):
                if r not in cards:
                    E(f"{rel}: related card `{r}` does not exist")
            if status in ("reviewed", "verified") and not as_list(meta.get("sources")):
                E(f"{rel}: a {status} card needs at least one source")
            if meta.get("grade") == "solid":
                errors.extend(check_solid(rel, as_list(meta.get("sources")), sources))
        elif et == "claim":
            if meta.get("grade") == "solid":
                errors.extend(check_solid(rel, as_list(meta.get("supporting")), sources))
            if meta.get("grade") == "dead" and status in ("reviewed", "verified") and not as_list(meta.get("opposing")):
                E(f"{rel}: a dead claim needs at least one opposing source")
            if status in ("reviewed", "verified") and not as_list(meta.get("grade_history")):
                E(f"{rel}: a {status} claim needs a grade_history entry")
        elif et == "case":
            folder_domain = rel.split("/")[1]
            if meta.get("domain") != folder_domain:
                E(f"{rel}: domain {meta.get('domain')!r} does not match folder `{folder_domain}`")
            mech = as_list(meta.get("mechanisms"))
            for m in mech:
                if m not in cards:
                    E(f"{rel}: mechanism `{m}` is not an existing model card")
            if status in ("reviewed", "verified"):
                if not mech:
                    E(f"{rel}: a {status} case needs at least one mechanism")
                if not as_list(meta.get("sources")):
                    E(f"{rel}: a {status} case needs at least one source")
                body_links = set(n.links())
                for m in mech:
                    if m not in body_links:
                        E(f"{rel}: mechanism `{m}` is not linked in the body")
            if str(meta.get("procedure", "")) == "2":
                v2 = case_v2_errors(n, sources)
                if status in ("reviewed", "verified"):
                    errors.extend(v2)
                else:
                    warnings.extend(v2)
            elif status == "verified":
                msg = f"{rel}: verified case not yet audited under case procedure version 2"
                (errors if CASE_V2_REQUIRED else warnings).append(msg)

    warnings.extend(below_verified_links(notes, by_slug))

    # A grade written right after a link to a graded note must match that note's grade.
    graded = {s: n.meta.get("grade") for s, n in by_slug.items() if n.meta.get("grade") in GRADES}
    label_re = re.compile(r"\[\[([a-z0-9-]+)\]\]\)?\s*[\(`,:]?\s*`?(solid|contested|dead|hypothesis)\b")
    skip = {"INDEX.md", "LEDGER.md", "GLOSSARY.md", "CASES.md", "BIBLIOGRAPHY.md", "changelog.md"}
    for n in notes:
        if n.rel.startswith((".claude/", "library/")) or n.path.name in skip:
            continue
        for m in label_re.finditer(FENCE_RE.sub("", n.body)):
            s, g = m.groups()
            if s in graded and graded[s] != g:
                warnings.append(f"{n.rel}: [[{s}]] labelled `{g}` but its grade is `{graded[s]}`")

    return errors, warnings


def main() -> int:
    errors, warnings = validate()
    quiet = "--quiet" in sys.argv
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    if not quiet or errors:
        print(f"validate: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
