"""Tests for tools/validate.py, tools/stats.py and tools/redteam_sample.py.

Every fixture is synthetic text built in a temporary folder. No network. The one
test that reads the real repository only counts simulation folders.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import pytest
import yaml

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))

import build_index  # noqa: E402
import redteam_sample  # noqa: E402
import stats  # noqa: E402
import validate as V  # noqa: E402


# ---------------------------------------------------------------- fixtures

def write(root: Path, rel: str, text: str) -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def fm(**fields) -> str:
    return "---\n" + yaml.safe_dump(fields, sort_keys=False) + "---\n"


def source(root: Path, slug: str, status: str = "verified", folder: str = "bench", **extra) -> Path:
    meta = dict(id=slug, type="source-note", title=f"Title of {slug}", authors=[f"{slug.title()}, A."],
                year=2020, venue="Journal", doi_or_url="https://example.org/" + slug, verified=True,
                verified_via="https://example.org/" + slug, access="open", tier="bench",
                evidence_type="primary-study", status=status, author_agent="librarian",
                reviewer_agent="skeptic", last_checked="2026-12-20")
    meta.update(extra)
    body = "".join(f"## {s}\nText.\n" for s in V.SCHEMAS["source-note"]["sections"])
    return write(root, f"library/{folder}/{slug}.md", fm(**meta) + body)


def free_note(root: Path, rel: str, status: str = "verified", body: str = "Text.\n") -> Path:
    slug = Path(rel).stem
    return write(root, rel, fm(id=slug, type="note", title=slug, status=status, author_agent="theorist",
                               reviewer_agent="skeptic", last_checked="2026-12-20") + body)


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """An empty stand-in repository. Tools read `validate.ROOT` at call time."""
    monkeypatch.setattr(V, "ROOT", tmp_path)
    return tmp_path


# ---------------------------------------------------------------- W2: duplicate YAML keys

def test_unique_key_loader_raises_on_top_level_duplicate():
    with pytest.raises(V.DuplicateKeyError):
        yaml.load("status: draft\ntitle: x\nstatus: verified\n", Loader=V.UniqueKeyLoader)


def test_unique_key_loader_raises_on_nested_duplicates():
    nested_block = "review:\n  verdict: pass\n  date: 2026-12-20\n  verdict: fail\n"
    nested_flow = "grade_history:\n  - {date: 2026-12-13, grade: solid, grade: contested}\n"
    for text in (nested_block, nested_flow):
        with pytest.raises(V.DuplicateKeyError):
            yaml.load(text, Loader=V.UniqueKeyLoader)


def test_unique_key_loader_accepts_clean_yaml_and_repeated_keys_in_sibling_maps():
    text = "a: 1\nitems:\n  - {date: 1, grade: solid}\n  - {date: 2, grade: dead}\nreview:\n  date: 3\n"
    assert yaml.load(text, Loader=V.UniqueKeyLoader) == yaml.safe_load(text)


def test_parse_records_every_duplicate_and_keeps_the_note_readable(repo):
    p = write(repo, "frontier/dup.md",
              "---\nid: dup\nstatus: draft\nreview:\n  by: skeptic\n  by: librarian\nstatus: verified\n---\nBody.\n")
    n = V.parse(p)
    assert len(n.dup_keys) == 2
    assert any(d.startswith("by ") for d in n.dup_keys) and any(d.startswith("status ") for d in n.dup_keys)
    assert n.fm_error == ""
    assert n.meta["status"] == "verified"  # the plain loader's reading: last value wins
    assert n.body == "Body.\n"


def test_parse_has_no_duplicates_on_a_clean_note(repo):
    n = V.parse(free_note(repo, "frontier/clean.md"))
    assert n.dup_keys == [] and n.meta["status"] == "verified"


def test_validate_reports_a_duplicate_key_as_an_error(repo):
    write(repo, "frontier/dup.md", "---\nid: dup\ntitle: one\ntitle: two\n---\nBody.\n")
    free_note(repo, "frontier/clean.md")
    errors, _ = V.validate()
    hits = [e for e in errors if "duplicate frontmatter key" in e]
    assert len(hits) == 1
    assert hits[0].startswith("frontier/dup.md:") and "title" in hits[0]


# ---------------------------------------------------------------- W41: verified file links a draft

def test_verified_file_linking_a_draft_source_gets_a_warning_naming_both(repo):
    source(repo, "alpha-2020-study", status="draft")
    source(repo, "beta-2021-study", status="verified")
    free_note(repo, "frontier/theme.md", body="See [[alpha-2020-study]] and [[beta-2021-study]].\n")
    _, warnings = V.validate()
    hits = [w for w in warnings if "whose status is" in w]
    assert len(hits) == 1
    assert "frontier/theme.md" in hits[0]
    assert "library/bench/alpha-2020-study.md" in hits[0]
    assert "`draft`" in hits[0]


def test_reviewed_target_and_frontmatter_citation_are_caught_once(repo):
    source(repo, "alpha-2020-study", status="reviewed")
    write(repo, "ledger/claims/some-claim.md",
          fm(id="some-claim", type="claim", claim="x", grade="contested", supporting=["alpha-2020-study"],
             opposing=[], status="verified", author_agent="skeptic", reviewer_agent="librarian",
             last_checked="2026-12-20", grade_history=[{"date": "2026-12-20", "grade": "contested", "reason": "r"}])
          + "## Why this grade\n[[alpha-2020-study]] again.\n## What would change the grade\nText.\n")
    notes = V.load_notes()
    by_slug = {n.slug: n for n in notes}
    out = V.below_verified_links(notes, by_slug)
    assert len(out) == 1 and "`reviewed`" in out[0] and "ledger/claims/some-claim.md" in out[0]


def test_no_warning_when_the_linking_file_is_not_verified_or_the_target_is_free_form(repo):
    source(repo, "alpha-2020-study", status="draft")
    free_note(repo, "frontier/draft-theme.md", status="draft", body="See [[alpha-2020-study]].\n")
    free_note(repo, "methods/guide.md", status="draft")
    free_note(repo, "frontier/theme.md", body="See [[guide]].\n")  # a draft methods guide is not in scope
    notes = V.load_notes()
    assert V.below_verified_links(notes, {n.slug: n for n in notes}) == []


# ---------------------------------------------------------------- W25, W36: independent units

def meta(slug, first, group=None, shares=None, etype="primary-study"):
    m = {"id": slug, "authors": [f"{first}, A."], "verified": True, "evidence_type": etype}
    if group:
        m["independence_group"] = group
    if shares:
        m["shares_authors_with"] = shares
    return m


def test_old_rules_still_hold():
    a, b, c = meta("a", "Smith"), meta("b", "Smith"), meta("c", "Jones")
    assert V.independent_groups([a, b, c]) == 2  # same first author counts once
    d, e = meta("d", "Lee", group="lab-x"), meta("e", "Kim", group="lab-x")
    assert V.independent_groups([d, e]) == 1  # same group counts once
    assert V.independent_groups([a, c, d]) == 3
    assert V.independent_groups([]) == 0
    assert V.independent_groups([{"title": "no author"}, {"title": "no author either"}]) == 2


def test_shares_authors_with_joins_in_either_direction():
    a = meta("a", "Smith", group="lab-1", shares=["b"])
    b = meta("b", "Jones", group="lab-2")
    c = meta("c", "Lee")
    assert V.independent_groups([a, b, c]) == 2
    assert V.independent_groups([b, a, c]) == 2  # the link sits on `a` only; order does not matter


def test_shares_authors_with_is_transitive_and_merges_whole_groups():
    a = meta("a", "Smith", shares=["b"])
    b = meta("b", "Jones", shares=["c"])
    c = meta("c", "Lee")
    d = meta("d", "Park")
    assert V.independent_groups([a, c, d]) == 3          # b is not in view: no chain
    assert V.independent_groups([a, c, d], [a, b, c, d]) == 2  # the chain runs through b
    # Four group labels, three units: the W25 case.
    w = meta("w", "Centola", group="centola-lab", shares=["x"])
    x = meta("x", "Iacopini", group="naming-game")
    y = meta("y", "Ye", group="groningen")
    z = meta("z", "Xie")
    assert len({m.get("independence_group") or V.first_author(m) for m in (w, x, y, z)}) == 4
    assert V.independent_groups([w, x, y, z]) == 3
    # A second note of x's group is joined to w as well.
    x2 = meta("x2", "Ashery", group="naming-game")
    assert V.independent_groups([w, x2], [w, x, x2, y, z]) == 1


def test_solid_rule_counts_units_not_labels(tmp_path):
    def note(m):
        return V.Note(path=tmp_path / f"{m['id']}.md", slug=m["id"], meta=m)
    a = meta("a", "Smith", group="lab-1", etype="replication")
    b = meta("b", "Jones", group="lab-2")
    sources = {m["id"]: note(m) for m in (a, b)}
    assert V.check_solid("card", ["a", "b"], sources) == []
    a["shares_authors_with"] = ["b"]
    errs = V.check_solid("card", ["a", "b"], sources)
    assert len(errs) == 1 and "has 1" in errs[0]


def test_unknown_slug_in_shares_authors_with_is_an_error(repo):
    source(repo, "alpha-2020-study", shares_authors_with=["beta-2021-study", "ghost-1999-nothing"])
    source(repo, "beta-2021-study")
    errors, _ = V.validate()
    hits = [e for e in errors if "shares_authors_with" in e]
    assert len(hits) == 1 and "ghost-1999-nothing" in hits[0] and "alpha-2020-study.md" in hits[0]


# ---------------------------------------------------------------- W1: stats

def simulation(root: Path, name: str, status: str | None, entry: bool = True) -> None:
    head = fm(type="simulation", status=status, author_agent="modeler", reviewer_agent="skeptic") if status else ""
    write(root, f"simulations/{name}/README.md", head + f"# {name}\n")
    if entry:
        write(root, f"simulations/{name}/{name}.py", "print('run')\n")
        write(root, f"simulations/{name}/test_{name}.py", "def test_x():\n    assert True\n")


TABLES = """## 1. First
| Pattern | Move |
|---|---|
| a | b |
| c | d |
| e | f |

Prose between tables.

## Out of scope: how to detect it
| Tactic | How to detect it |
|:---|---:|
| g | h |
| i | j |
"""


def test_simulation_needs_an_entry_point_and_takes_its_readme_status(repo):
    simulation(repo, "alpha", "reviewed")
    simulation(repo, "beta", "verified")
    simulation(repo, "gamma", None)                     # no frontmatter: draft
    simulation(repo, "scoring_tests", "verified", entry=False)
    write(repo, "simulations/scoring_tests/test_other_tool.py", "def test_x():\n    assert True\n")
    s = stats.collect()
    assert s["simulation"] == {"reviewed": 1, "verified": 1, "draft": 1, "total": 3}
    assert s["simulations"] == {"alpha": "reviewed", "beta": "verified", "gamma": "draft"}


def test_real_repository_has_three_simulations():
    names = [d.name for d in stats.simulation_folders()]
    assert names == ["cascade", "contagion", "threshold"]
    assert stats.collect()["simulation"]["total"] == 3


def test_exam_questions_and_application_rows_take_the_file_status(repo):
    free_note(repo, "exams/exam-a.md", status="verified", body="### Q1\nx\n### Q2 Title\nx\n### Q3\nx\n")
    free_note(repo, "exams/exam-b.md", status="reviewed", body="## Questions\n### Q4\nx\n### Not a question\n")
    free_note(repo, "applications/sales/manual-a.md", status="verified", body=TABLES)
    free_note(repo, "applications/trading/manual-b.md", status="draft", body=TABLES)
    s = stats.collect()
    assert s["exam question"] == {"verified": 3, "reviewed": 1, "total": 4, "files": 2}
    assert s["application row"] == {"verified": 5, "draft": 5, "total": 10}
    assert s["application manual"] == {"verified": 1, "draft": 1, "total": 2}


def test_application_row_rule_skips_header_and_separator_lines(repo):
    rows = stats.application_rows(V.parse(free_note(repo, "applications/sales/manual-a.md", body=TABLES)))
    assert [r["id"] for r in rows] == ["t01-r01", "t01-r02", "t01-r03", "t02-r01", "t02-r02"]
    assert rows[0]["section"] == "1. First" and rows[3]["section"] == "Out of scope: how to detect it"
    assert rows[3]["label"] == "g"


def test_synthesis_and_free_form_folders_are_counted(repo):
    s = stats.collect()
    assert s["synthesis"] == {"total": 0}
    free_note(repo, "synthesis/unified-model.md", status="reviewed")
    free_note(repo, "mind/00-identity.md")
    free_note(repo, "frontier/review.md")
    free_note(repo, "frontier/hypothesis-x.md", status="draft")
    free_note(repo, "methods/networks.md")
    write(repo, "mind/README.md", "# mind\n")
    s = stats.collect()
    assert s["synthesis"] == {"reviewed": 1, "total": 1}
    assert s["mind file"] == {"verified": 1, "total": 1}
    assert s["frontier file"] == {"verified": 1, "draft": 1, "total": 2}
    assert s["methods guide"] == {"verified": 1, "total": 1}
    table = stats.render(s)
    for t in stats.TARGETS:
        assert f"| {t} |" in table


# ---------------------------------------------------------------- README counts

def test_folder_count_leaves_out_generated_indexes_and_readmes(tmp_path):
    """The count bug of 2026-12-27: cases/README.md said 41 for 40 cases because the
    generated cases/CASES.md was counted. The same held for LEDGER and BIBLIOGRAPHY."""
    for rel in ("cases/README.md", "cases/CASES.md", "cases/physical/README.md",
                "cases/physical/case-a.md", "cases/markets/case-b.md",
                "ledger/README.md", "ledger/LEDGER.md", "ledger/changelog.md", "ledger/claims/claim-a.md",
                "library/README.md", "library/BIBLIOGRAPHY.md", "library/bench/note-a.md",
                "library/open-texts/text-a.txt", "library/bench/__pycache__/x.py", "library/bench/figure.png",
                "INDEX.md", "GLOSSARY.md", "mind/00-identity.md"):
        write(tmp_path, rel, "x\n")
    count = lambda rel: build_index.folder_count(tmp_path / rel, tmp_path)  # noqa: E731
    assert count("cases") == 2                 # two cases; not CASES.md, not the READMEs
    assert count("cases/physical") == 1
    assert count("ledger") == 2                # the claim and the hand-kept changelog; not LEDGER.md
    assert count("ledger/claims") == 1
    assert count("library") == 2               # the note and the open text; not BIBLIOGRAPHY.md
    assert count("mind") == 1
    # A file that only shares a generated file's name, in another folder, still counts.
    write(tmp_path, "mind/CASES.md", "x\n")
    assert count("mind") == 2


def test_every_generated_index_is_left_out_of_the_counts(tmp_path):
    for rel in build_index.GENERATED:
        write(tmp_path, rel, "x\n")
    write(tmp_path, "cases/physical/case-a.md", "x\n")
    assert build_index.folder_count(tmp_path, tmp_path) == 1


# ---------------------------------------------------------------- red-team sample

@pytest.fixture
def sample_repo(repo):
    for i in range(11):
        source(repo, f"author{i:02d}-2020-study")
    for i in range(5):
        free_note(repo, f"frontier/hypothesis-{i}.md")
    free_note(repo, "frontier/review.md")
    free_note(repo, "synthesis/unified-model.md")
    for i in range(3):
        free_note(repo, f"mind/0{i}-file.md")
    free_note(repo, "methods/networks.md")
    free_note(repo, "applications/sales/manual-a.md", body=TABLES)
    free_note(repo, "applications/trading/manual-b.md", body=TABLES)
    free_note(repo, "exams/exam-a.md", body="".join(f"### Q{i}\nx\n" for i in range(1, 12)))
    write(repo, "frontier/README.md", "# frontier\n")
    return repo


def test_unit_counts_per_type(sample_repo):
    units = redteam_sample.all_units()
    assert {t: len(u) for t, u in units.items()} == {
        "model-card": 0, "claim": 0, "source-note": 11, "case": 0, "frontier": 6, "mind": 3,
        "playbook": 0, "methods": 1, "synthesis": 1, "application-row": 10, "exam-question": 11}
    assert [u["id"] for u in units["exam-question"]][:3] == ["Q1", "Q2", "Q3"]


def test_stratum_sizes_are_ceil_of_frac_times_n_plus_always_included(sample_repo):
    r = redteam_sample.draw(seed=7, frac=0.2)
    c = r["counts"]
    assert c["source-note"]["drawn"] == math.ceil(0.2 * 11) == 3
    assert c["frontier"] == {"units": 6, "drawn": 1, "forced": 1, "sampled": 2}   # review.md on top of ceil(0.2 * 5)
    assert c["synthesis"] == {"units": 1, "drawn": 0, "forced": 1, "sampled": 1}
    assert c["mind"]["drawn"] == 1 and c["methods"]["drawn"] == 1
    assert c["application-row"]["drawn"] == 2      # 0.2 * 10 is exactly 2, not 3
    assert c["exam-question"]["drawn"] == 3
    assert c["model-card"]["sampled"] == 0
    by_type = {}
    for u in r["sample"]:
        by_type[u["type"]] = by_type.get(u["type"], 0) + 1
    assert by_type == {t: v["sampled"] for t, v in c.items() if v["sampled"]}
    forced = [u["path"] for u in r["sample"] if u["forced"]]
    assert forced == ["frontier/review.md", "synthesis/unified-model.md"]
    keys = [(u["path"], u["id"]) for u in r["sample"]]
    assert len(keys) == len(set(keys))
    assert r["always_missing"] == []


def test_sample_is_deterministic_for_a_seed_and_changes_with_the_seed(sample_repo):
    a = redteam_sample.draw(seed=20261224, frac=0.2)
    b = redteam_sample.draw(seed=20261224, frac=0.2)
    assert a == b
    others = {json.dumps(redteam_sample.draw(seed=s, frac=0.2)["sample"]) for s in range(1, 9)}
    assert len(others) > 1


def test_missing_always_file_is_reported_and_full_fraction_takes_everything(repo):
    for i in range(4):
        free_note(repo, f"frontier/hypothesis-{i}.md")
    r = redteam_sample.draw(seed=1, frac=1.0)
    assert r["counts"]["frontier"] == {"units": 4, "drawn": 4, "forced": 0, "sampled": 4}
    assert r["always_missing"] == ["frontier/review.md", "synthesis/unified-model.md"]
    with pytest.raises(ValueError):
        redteam_sample.draw(seed=1, frac=0)


def test_cli_writes_markdown_and_json_with_a_header(sample_repo, tmp_path_factory):
    out = tmp_path_factory.mktemp("out") / "sample.md"
    assert redteam_sample.main(["--seed", "5", "--frac", "0.2", "--out", str(out), "--date", "2026-12-20"]) == 0
    md = out.with_suffix(".md").read_text(encoding="utf-8")
    data = json.loads(out.with_suffix(".json").read_text(encoding="utf-8"))
    assert md.splitlines()[2] == "Date: 2026-12-20" and md.splitlines()[3].startswith("Command: `python3 tools/redteam_sample.py")
    assert data["seed"] == 5 and data["frac"] == 0.2 and data["date"] == "2026-12-20"
    assert all(set(u) >= {"type", "path", "id", "forced"} for u in data["sample"])
    assert data["sample"] == redteam_sample.draw(seed=5, frac=0.2)["sample"]
