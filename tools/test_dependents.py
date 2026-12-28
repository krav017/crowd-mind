"""Tests for tools/dependents.py.

Every fixture is synthetic text built in `tmp_path`. No network. The one test that
uses randomness is seeded. The tool is always run with `--root tmp_path`, so no
test reads or writes the real repository.
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import dependents as D  # noqa: E402
import validate as V  # noqa: E402

P = D.PREFIX
HEAD = "## Cards that depend on it\n"


# ---------------------------------------------------------------- fixtures

def write(root: Path, rel: str, text: str) -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))
    return p


def source(root: Path, slug: str, section: str | None = "None yet.\n", folder: str = "bench",
           critique: str = "Text.", fm: str = "", status: str = "verified") -> Path:
    """A source note. `section` is the text under the dependents heading; None leaves
    the heading out."""
    text = (f"---\nid: {slug}\ntype: source-note\ntitle: T\nstatus: {status}\nauthor_agent: librarian\n"
            f"reviewer_agent: skeptic\n{fm}---\n"
            f"## Thesis\nText.\n## Replication and critique\n{critique}\n## What it changes in the map\nText.\n")
    if section is not None:
        text += HEAD + section
    return write(root, f"library/{folder}/{slug}.md", text)


def citer(root: Path, rel: str, *slugs: str, fm: str = "", status: str = "verified") -> Path:
    body = "Text. " + " ".join(f"See [[{s}]]." for s in slugs) + "\n"
    return write(root, rel, f"---\nid: {Path(rel).stem}\ntype: note\nstatus: {status}\n{fm}---\n{body}")


def section_of(path: Path) -> str:
    text = path.read_bytes().decode("utf-8")
    return text.split(HEAD, 1)[1]


def run(root: Path, *args: str) -> int:
    return D.main(["--root", str(root), *args])


# ---------------------------------------------------------------- the citer map

def test_citers_are_grouped_in_the_fixed_order_with_sorted_slugs(tmp_path):
    a = source(tmp_path, "a-2020-x")
    source(tmp_path, "z-2021-other-note", critique="Answers [[a-2020-x]].", folder="frontier-2020s")
    for rel in ("map/2-social-influence/conformity/card-b.md", "map/1-foundations-history/le-bon/card-a.md",
                "ledger/claims/claim-c.md", "cases/markets/case-d.md", "frontier/hypothesis-e.md",
                "mind/03-mechanism-selector.md", "mind/playbooks/play-f.md", "methods/guide-g.md",
                "applications/sales/manual-h.md", "exams/exam-i.md", "synthesis/unified-model.md",
                "forecasts/reasoning-k.md", "ledger/changelog.md"):
        citer(tmp_path, rel, "a-2020-x")
    assert run(tmp_path) == 0
    assert section_of(a) == (
        f"{P} cards: `[[card-a]]`, `[[card-b]]`; claims: `[[claim-c]]`; cases: `[[case-d]]`; "
        "frontier: `[[hypothesis-e]]`; mind: `[[03-mechanism-selector]]`, `[[play-f]]`; "
        "methods: `[[guide-g]]`; applications: `[[manual-h]]`; exams: `[[exam-i]]`; "
        "synthesis: `[[unified-model]]`; other notes: `[[changelog]]`, `[[reasoning-k]]`, "
        "`[[z-2021-other-note]]`.\n")


def test_empty_groups_are_left_out_and_no_citer_has_its_own_line(tmp_path):
    a = source(tmp_path, "a-2020-x")
    b = source(tmp_path, "b-2020-y")
    citer(tmp_path, "cases/physical/case-d.md", "a-2020-x")
    run(tmp_path)
    assert section_of(a) == f"{P} cases: `[[case-d]]`.\n"
    assert section_of(b) == f"{P} no file yet.\n"


def test_files_outside_the_scope_do_not_count(tmp_path):
    a = source(tmp_path, "a-2020-x")
    for rel in ("work/report.md", ".claude/agents/librarian.md", "INDEX.md", "GLOSSARY.md",
                "ledger/LEDGER.md", "library/BIBLIOGRAPHY.md", "cases/CASES.md", "README.md",
                "CLAUDE.md", "PROGRESS.md", "DECISIONS.md", "HANDOFF.md", "FINAL.md",
                "CROWD_MIND_PROMPT.md", "library/open-texts/old-book.md", "map/__pycache__/x.md"):
        citer(tmp_path, rel, "a-2020-x")
    run(tmp_path)
    assert section_of(a) == f"{P} no file yet.\n"


def test_frontmatter_lists_count_and_other_frontmatter_does_not(tmp_path):
    a = source(tmp_path, "a-2020-x")
    citer(tmp_path, "map/1-foundations-history/s/card-a.md", fm="sources: [a-2020-x]\n")
    citer(tmp_path, "ledger/claims/claim-s.md", fm="supporting:\n  - a-2020-x\n")
    citer(tmp_path, "ledger/claims/claim-o.md", fm="opposing: [a-2020-x]\n")
    citer(tmp_path, "frontier/rel.md", fm="related: [a-2020-x]\n")
    # Not citations: an independence link, and a link inside a frontmatter record.
    source(tmp_path, "b-2021-same-team", fm="shares_authors_with: [a-2020-x]\n")
    citer(tmp_path, "frontier/record-only.md", fm='review: {note: "compared with [[a-2020-x]]"}\n')
    run(tmp_path)
    assert section_of(a) == f"{P} cards: `[[card-a]]`; claims: `[[claim-o]]`, `[[claim-s]]`; frontier: `[[rel]]`.\n"


def test_links_in_code_are_not_citations_and_aliases_are(tmp_path):
    a = source(tmp_path, "a-2020-x")
    write(tmp_path, "methods/in-code.md", "Write `[[a-2020-x]]` like this:\n```\n[[a-2020-x]]\n```\n")
    write(tmp_path, "methods/alias.md", "See [[a-2020-x|the trial]] and [[a-2020-x#Method]].\n")
    run(tmp_path)
    assert section_of(a) == f"{P} methods: `[[alias]]`.\n"


def test_links_inside_a_dependents_section_are_ignored(tmp_path):
    """Neither a hand-written link nor the generated line in a note's own section makes
    that note a citer. A note's link to itself does not count either."""
    a = source(tmp_path, "a-2020-x", critique="As [[a-2020-x]] says of itself. See [[b-2021-y]].")
    b = source(tmp_path, "b-2021-y", section="Conformity, see also [[a-2020-x]].\n")
    run(tmp_path)
    assert section_of(a) == f"{P} no file yet.\n"                       # b's section link is not a citation
    assert section_of(b) == f"{P} other notes: `[[a-2020-x]]`.\n\nConformity, see also [[a-2020-x]].\n"
    # With live links the generated line in b links a. It still must not count.
    run(tmp_path, "--links")
    assert section_of(b).startswith(f"{P} other notes: [[a-2020-x]].\n")
    run(tmp_path, "--links")
    assert section_of(a) == f"{P} no file yet.\n"


def test_a_readme_is_listed_by_its_path(tmp_path):
    a = source(tmp_path, "a-2020-x")
    write(tmp_path, "simulations/threshold/README.md", "Sources: [[a-2020-x]].\n")
    citer(tmp_path, "forecasts/reasoning-k.md", "a-2020-x")
    run(tmp_path)
    assert section_of(a) == f"{P} other notes: `[[reasoning-k]]`, `simulations/threshold/README.md`.\n"
    run(tmp_path, "--links")
    assert section_of(a) == f"{P} other notes: [[reasoning-k]], `simulations/threshold/README.md`.\n"


# ---------------------------------------------------------------- what the rewrite removes and keeps

GEN_OLD = f"{P} cards: `[[gone]]`."
REMOVED = [
    "",                                                         # empty section
    "None yet.\n",
    "None yet\n",
    "None.\n",
    "- None yet.\n",
    "*None yet.*\n",
    "None yet (checked 2026-12-27).\n",                         # work/deps_o3.py, no citer
    "No card cites it.\n",
    "No card yet.\n",
    "Not yet cited.\n",
    "No file cites this note (searched: map/, 2026-12-19).\n",
    "\n\nNone yet.\n\n\n",
    GEN_OLD + "\n",                                             # an earlier line of this tool
    "Cited by (generated by tools/dependents.py from links): cards: [[gone]].\n",
    "Cited, as of 2026-12-27, by: cards [[gone]], [[gone-too]]; claims [[c]]; source notes [[n]].\n",
    "Cited, as of 2026-12-27, by: something this tool cannot parse.\n",
    "Cited by, as of 2026-12-19 (grep of `map`, `cases`, `ledger`, `frontier`, `mind`): cards [[gone]]; "
    "ledger claims [[c]]; other files `synthesis/unified-model.md`.\n",
    "As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`): cards [[gone]] and "
    "[[gone-too]]; claim [[c]]. No card cites it.\n",
    "As of 2026-12-26 this file cites the note: card [[gone]].\n",
    "As of 2026-12-26 two files cite the note: claims [[c]], [[d]]. No card cites it.\n",
]


@pytest.mark.parametrize("section", REMOVED)
def test_old_generated_lines_and_no_dependent_lines_are_removed(tmp_path, section):
    a = source(tmp_path, "a-2020-x", section=section)
    citer(tmp_path, "map/1-foundations-history/s/card-a.md", "a-2020-x")
    assert run(tmp_path) == 0
    assert section_of(a) == f"{P} cards: `[[card-a]]`.\n"


KEPT = [
    "Cumulative advantage. Attention and ranking effects.",
    "None should depend on it for evidence. Useful as background for: conformity; obedience.",
    "None directly. It supports the timeline of the case.",
    "- [[debunking]] (Debunking and corrections). No other card cites this note (searched: map/, 2026-12-19).",
    "- Ledger claim that may cite it after review: [[some-claim]].",
    "Earlier plan: Intended for the housing bubble case autopsy.",
    "As of 2026-12-20 the card [[x]] cites it and the ledger claim [[y]] lists it under `opposing`.",
    "As of 2026-12-27 this file cites the note: card [[x]] (reciprocation).",
    "Candidate cards, which do not cite it yet: [[x]] and [[y]].",
    "Should cite it: frontier/hypothesis-x.md (What is already tested).",
    "  indented line with  two spaces and a trailing space ",
]


def test_hand_written_lines_are_kept_unchanged_below_the_generated_line(tmp_path):
    a = source(tmp_path, "a-2020-x", section="\n".join(KEPT) + "\n")
    citer(tmp_path, "map/1-foundations-history/s/card-a.md", "a-2020-x")
    run(tmp_path)
    assert section_of(a) == f"{P} cards: `[[card-a]]`.\n\n" + "\n".join(KEPT) + "\n"


def test_only_the_list_sentence_is_cut_from_a_mixed_line(tmp_path):
    section = (
        "Sentiment measures; boundary conditions. As of 2026-12-27 these files cite the note: card [[x]]; "
        "claims [[y]], [[z]]. No card cites it. Do not cite it as proof of virality.\n"
        "Cited by, as of 2026-12-19 (grep of `map`, `cases`): cases [[k]]; frontier files [[f]]. "
        "It gives the case dated awareness figures.\n"
        "Cited, as of 2026-12-27, by: cases [[k]].\n"
        "\n"
        "Earlier plan: Intended for the case autopsy.\n"
        "- None yet.\n"
        "- As of 2026-12-27 these files cite the note: card [[x]]. Related library note: [[n]].\n")
    a = source(tmp_path, "a-2020-x", section=section)
    run(tmp_path)
    assert section_of(a) == (
        f"{P} no file yet.\n\n"
        "Sentiment measures; boundary conditions. Do not cite it as proof of virality.\n"
        "It gives the case dated awareness figures.\n"
        "\n"
        "Earlier plan: Intended for the case autopsy.\n"
        "- Related library note: [[n]].\n")


def test_frontmatter_and_other_sections_are_never_touched(tmp_path):
    fm = 'review:\n  note: "## Cards that depend on it\\nNone yet."\nlast_checked: 2026-12-20\n'
    a = source(tmp_path, "a-2020-x", fm=fm,
               critique="None yet.\n```\n## Cards that depend on it\nNone yet.\n```\nNo card cites it.")
    before = a.read_bytes().decode("utf-8")
    citer(tmp_path, "exams/exam-i.md", "a-2020-x")
    run(tmp_path)
    after = a.read_bytes().decode("utf-8")
    cut = before.rindex(HEAD) + len(HEAD)
    assert after[:cut] == before[:cut]
    assert after[cut:] == f"{P} exams: `[[exam-i]]`.\n"


def test_section_that_is_not_the_last_one_keeps_what_follows(tmp_path):
    a = source(tmp_path, "a-2020-x", section="None yet.\nTopic line.\n\n## Notes\nKept text.\n\n\n")
    run(tmp_path)
    assert section_of(a) == f"{P} no file yet.\n\nTopic line.\n\n## Notes\nKept text.\n\n\n"
    b = source(tmp_path, "b-2020-y", section="## Notes\nKept.\n")
    run(tmp_path)
    assert section_of(b) == f"{P} no file yet.\n## Notes\nKept.\n"


@pytest.mark.parametrize("section", ["Topic line.", "Topic line.\n\n\n", "None yet.", "", "\nTopic line.\n"])
def test_file_ends_in_one_newline(tmp_path, section):
    a = source(tmp_path, "a-2020-x", section=section)
    run(tmp_path)
    text = a.read_bytes().decode("utf-8")
    assert text.endswith("\n") and not text.endswith("\n\n")
    assert f"{P} no file yet." in text


def test_windows_line_endings_are_kept(tmp_path):
    a = source(tmp_path, "a-2020-x", section="None yet.\nTopic line.\n")
    a.write_bytes(a.read_bytes().replace(b"\n", b"\r\n"))
    run(tmp_path)
    data = a.read_bytes()
    assert data.endswith(f"{HEAD.strip()}\r\n{P} no file yet.\r\n\r\nTopic line.\r\n".encode())
    assert b"\n" not in data.replace(b"\r\n", b"")
    assert run(tmp_path, "--check") == 0


# ---------------------------------------------------------------- runs, flags, exit codes

def small_repo(root: Path) -> dict[str, Path]:
    notes = {
        "a": source(root, "a-2020-x", section="None yet.\n"),
        "b": source(root, "b-2021-y", section="Topic only. Planned card on herding.\n", folder="core-50"),
        "c": source(root, "c-2022-z", section="Cited, as of 2026-12-27, by: cards [[card-a]].\nEarlier plan: none.\n",
                    folder="frontier-2020s", critique="Extends [[a-2020-x]]."),
    }
    citer(root, "map/1-foundations-history/s/card-a.md", "a-2020-x", "c-2022-z")
    citer(root, "ledger/claims/claim-c.md", "b-2021-y", fm="supporting: [a-2020-x]\n")
    return notes


def snapshot(root: Path) -> dict[str, bytes]:
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def test_second_run_changes_nothing(tmp_path, capsys):
    small_repo(tmp_path)
    assert run(tmp_path) == 0
    assert "3 source notes, 3 changed, 0 with no citer" in capsys.readouterr().out
    first = snapshot(tmp_path)
    assert run(tmp_path) == 0
    assert "3 source notes, 0 changed" in capsys.readouterr().out
    assert snapshot(tmp_path) == first
    assert not list(tmp_path.rglob("*.dependents-tmp"))


def test_check_writes_nothing_and_exits_1_only_when_stale(tmp_path, capsys):
    notes = small_repo(tmp_path)
    before = snapshot(tmp_path)
    assert run(tmp_path, "--check") == 1
    out = capsys.readouterr().out
    assert "3 source notes, 3 stale" in out
    assert snapshot(tmp_path) == before
    assert run(tmp_path) == 0
    assert run(tmp_path, "--check") == 0
    assert "0 stale" in capsys.readouterr().out.splitlines()[-1]
    # A new citer makes exactly one note stale again.
    citer(tmp_path, "exams/exam-i.md", "b-2021-y")
    assert run(tmp_path, "--check", "-v") == 1
    out = capsys.readouterr().out
    assert "1 stale" in out and "stale   library/core-50/b-2021-y.md" in out
    assert section_of(notes["b"]).startswith(f"{P} claims: `[[claim-c]]`.\n")     # still the old line


def test_paths_limits_the_run_to_the_given_notes(tmp_path, capsys):
    notes = small_repo(tmp_path)
    before = snapshot(tmp_path)
    assert run(tmp_path, "--paths", str(notes["a"]), "library/frontier-2020s") == 0
    assert "2 source notes, 2 changed" in capsys.readouterr().out
    after = snapshot(tmp_path)
    assert after["library/core-50/b-2021-y.md"] == before["library/core-50/b-2021-y.md"]
    # The citer map still comes from the whole repo.
    assert section_of(notes["a"]) == f"{P} cards: `[[card-a]]`; claims: `[[claim-c]]`; other notes: `[[c-2022-z]]`.\n"
    assert section_of(notes["c"]) == f"{P} cards: `[[card-a]]`.\n\nEarlier plan: none.\n"
    assert run(tmp_path, "--check", "--paths", "b-2021-y") == 1                   # a bare slug works too
    assert run(tmp_path, "--check", "--paths", "a-2020-x", "no-such-note") == 0
    assert "`no-such-note` is not a source note" in capsys.readouterr().out


def test_note_without_the_section_is_left_alone_with_a_warning(tmp_path, capsys):
    small_repo(tmp_path)
    bare = source(tmp_path, "d-2023-bare", section=None)
    twice = source(tmp_path, "e-2023-twice", section="None yet.\n" + HEAD + "None yet.\n")
    before = bare.read_bytes(), twice.read_bytes()
    assert run(tmp_path) == 0
    out = capsys.readouterr().out
    assert "WARN  library/bench/d-2023-bare.md: expected one `## Cards that depend on it` section, found 0" in out
    assert "WARN  library/bench/e-2023-twice.md: expected one `## Cards that depend on it` section, found 2" in out
    assert "5 source notes, 3 changed, 0 with no citer, 2 left alone" in out
    assert (bare.read_bytes(), twice.read_bytes()) == before
    assert run(tmp_path, "--check") == 0            # a note left alone is warned about, not stale


def test_links_flag_writes_live_wikilinks_and_replaces_the_other_form(tmp_path):
    notes = small_repo(tmp_path)
    run(tmp_path, "--links")
    assert section_of(notes["a"]) == f"{P} cards: [[card-a]]; claims: [[claim-c]]; other notes: [[c-2022-z]].\n"
    assert run(tmp_path, "--links", "--check") == 0
    assert run(tmp_path, "--check") == 1            # the two forms replace each other
    run(tmp_path)
    assert section_of(notes["a"]) == f"{P} cards: `[[card-a]]`; claims: `[[claim-c]]`; other notes: `[[c-2022-z]]`.\n"


def test_default_form_raises_no_validator_warning_for_a_draft_citer(tmp_path, monkeypatch):
    """Why the default is a code span: a verified note that back-links a draft file with a
    live link gets the validator's "links a file below verified" warning."""
    monkeypatch.setattr(V, "ROOT", tmp_path)
    a = source(tmp_path, "a-2020-x")
    source(tmp_path, "b-2021-y", critique="Answers [[a-2020-x]].", status="draft")

    def warnings() -> list[str]:
        notes = V.load_notes()
        return V.below_verified_links(notes, {n.slug: n for n in notes})

    run(tmp_path)
    assert "`[[b-2021-y]]`" in section_of(a)
    assert warnings() == []
    assert V.parse(a).links() == []
    run(tmp_path, "--links")
    assert [w.split(":")[0] for w in warnings()] == ["library/bench/a-2020-x.md"]


# ---------------------------------------------------------------- a seeded random repo

def test_random_repo_matches_an_independent_count_and_is_stable():
    """Seeded: 14 notes and 30 citing files with random link sets. The expected line is
    built here from the drawn links, not by the tool."""
    import tempfile

    rng = random.Random(20261227)
    folders = [("cards", "map/4-collective-dynamics/s"), ("claims", "ledger/claims"), ("cases", "cases/digital"),
               ("frontier", "frontier"), ("mind", "mind/playbooks"), ("methods", "methods"),
               ("applications", "applications/trading"), ("exams", "exams"), ("synthesis", "synthesis"),
               ("other notes", "forecasts")]
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        slugs = [f"author{i:02d}-20{10 + i}-study" for i in range(14)]
        expected: dict[str, dict[str, set[str]]] = {s: {} for s in slugs}
        old_forms = ["None yet.\n", "", "Topic line.\n", "Cited, as of 2026-12-27, by: cards [[x]].\n",
                     GEN_OLD + "\n\nTopic line.\n"]
        hand = {}
        for s in slugs:                                   # notes that also cite each other
            others = rng.sample([x for x in slugs if x != s], rng.randint(0, 3))
            form = rng.choice(old_forms)
            hand[s] = "Topic line.\n" if "Topic line." in form else ""
            source(root, s, section=form, critique=" ".join(f"[[{o}]]" for o in others) or "Text.",
                   folder=rng.choice(["bench", "core-50", "frontier-2020s"]))
            for o in others:
                expected[o].setdefault("other notes", set()).add(s)
        for i in range(30):
            label, folder = rng.choice(folders)
            name = f"file-{i:02d}"
            body_links = rng.sample(slugs, rng.randint(0, 5))
            fm_links = rng.sample(slugs, rng.randint(0, 2))
            citer(root, f"{folder}/{name}.md", *body_links,
                  fm=f"sources: [{', '.join(fm_links)}]\n" if fm_links else "")
            for s in set(body_links) | set(fm_links):
                expected[s].setdefault(label, set()).add(name)
        assert D.main(["--root", str(root)]) == 0
        for s in slugs:
            parts = [f"{label}: " + ", ".join(f"`[[{x}]]`" for x in sorted(expected[s][label]))
                     for label in D.ORDER if expected[s].get(label)]
            line = f"{P} " + ("; ".join(parts) + "." if parts else "no file yet.")
            path = next(root.glob(f"library/*/{s}.md"))
            assert section_of(path) == line + "\n" + ("\n" + hand[s] if hand[s] else ""), s
        first = snapshot(root)
        assert D.main(["--root", str(root), "--check"]) == 0
        assert D.main(["--root", str(root)]) == 0
        assert snapshot(root) == first
