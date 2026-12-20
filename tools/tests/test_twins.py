"""Tests for tools/twins.py on a synthetic mini-repo built in tmp_path.

Every fixture sentence was written for this test. No source text, no network.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import twins  # noqa: E402

SOURCE_FM = """---
id: {slug}
type: source-note
title: "{title}"
authors: ["{author}"]
year: {year}
venue: "Journal of Synthetic Fixtures, 7(2), 101-120"
doi_or_url: 10.9999/fixture.{year}
verified: true
verified_via: https://example.org/works/10.9999/fixture.{year}
verified_on: 2026-12-20
access: open
tier: bench
evidence_type: primary-study
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  fixes:
    - "The earlier draft said the panel had 1,300 users; corrected to the abstract."
---
"""

ALPHA = SOURCE_FM.format(slug="alpha-2020-panel", title="A panel study of troll contact",
                         author="Alpha, Ann", year=2020) + """## Thesis
Contact with troll accounts did not change the attitudes of panel members.

## Method
A longitudinal panel of 1,239 Twitter users was surveyed in late 2017.
Six measures of attitudes were tracked for one month.

## Key findings
- The campaign raised voter turnout among young members in the panel.
- Staff guidance cut delays, with an odds ratio of 0.35 in the coded videos.
- About 13.3% of panel members saw any troll content.
- The second survey reached 32 million feeds and a 95.2% response.
- The first survey had a 91.5% response among panel members.

## Replication and critique
No correction is listed. [[beta-2019-survey]] reports 410 interviews on the same question.

## What it changes in the map
It is one test.

## Cards that depend on it
None yet.
"""

BETA = SOURCE_FM.format(slug="beta-2019-survey", title="A survey of forum readers",
                        author="Beta, Bo", year=2019) + """## Thesis
Forum readers rarely post.

## Method
A survey with 410 interviews.

## Key findings
- 55% of readers never posted.

## Replication and critique
None found.

## What it changes in the map
Little.

## Cards that depend on it
None.
"""

CARD = """---
id: card-one
type: model-card
title: Troll contact
status: verified
---
## Claim
Troll contact rarely moves attitudes.

## Evidence
[[alpha-2020-panel]] surveyed a longitudinal panel of 1,293 Twitter users in late 2017. The panel tracked 6 measures of attitudes. Alpha reports that 13.3 percent of panel members saw any troll content.

| study | sample |
|---|---|
| [[beta-2019-survey]] | 410 interviews |

```
ignored code with 999 widgets [[alpha-2020-panel]]
```
"""

CLAIM = """---
id: claim-one
type: claim
supporting: [alpha-2020-panel]
status: verified
---
## Why this grade
- [[alpha-2020-panel]] found the campaign lowered voter turnout among young members in the panel.
- [[alpha-2020-panel]] and [[beta-2019-survey]] both describe 61% agreement in forums.
"""

THEME = """---
id: theme-one
type: note
status: verified
---
## Shown
[[alpha-2020-panel]]: contact with troll accounts did change the attitudes of panel members.

## Unknown
Long-run effects are untested (searched: [[alpha-2020-panel]], abstract, 450 words read).
"""

CASE = """---
id: case-one
type: case
status: verified
---
## Timeline
- Per the study, 77% of members left early ([[alpha-2020-panel]], p. 12).
- The panel had 1,239 users and 3 waves ([[alpha-2020-panel]], abstract).
- The second survey reached 32 million feeds and a 91.5% response ([[alpha-2020-panel]], abstract).
- A later wave ended with a 95.2% response ([[alpha-2020-panel]], abstract).
"""

GUIDE = """---
id: guide-one
type: note
status: verified
---
## Worked example
The staff effect in [[alpha-2020-panel]] was large, with 88 guards on site.
Staff guidance cut delays, with an odds ratio of 0.33 in the coded videos ([[alpha-2020-panel]]).
The second survey reached 32,000,000 feeds and a 91.5% response ([[alpha-2020-panel]]).
"""

FILES = {
    "library/core-50/alpha-2020-panel.md": ALPHA,
    "library/bench/beta-2019-survey.md": BETA,
    "map/1-foundations-history/sub/card-one.md": CARD,
    "ledger/claims/claim-one.md": CLAIM,
    "ledger/changelog.md": "| 2026-12-20 | [[alpha-2020-panel]] said 9,999 users before the fix |\n",
    "frontier/theme-one.md": THEME,
    "cases/physical/case-one.md": CASE,
    "methods/guide-one.md": GUIDE,
    "work/scratch.md": "Scratch says [[alpha-2020-panel]] had 5,555 users.\n",
    "INDEX.md": "- [[alpha-2020-panel]] 4,444\n",
    "CROWD_MIND_PROMPT.md": "Example [[alpha-2020-panel]] 3,333\n",
    "DECISIONS.md": "| 2026-12-20 | The alpha-2020-panel chain reached 4 files. |\n",
}


@pytest.fixture(scope="module")
def repo(tmp_path_factory):
    root = tmp_path_factory.mktemp("mini")
    for rel, text in FILES.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return root


@pytest.fixture(scope="module")
def ix(repo):
    return twins.Index(repo)


@pytest.fixture(scope="module")
def res(ix):
    return twins.sweep(ix)


def labels(text):
    return [f.label for f in twins.extract_figures(text)]


# -- statement splitting ------------------------------------------------------

def test_split_sentences_keeps_abbreviations_decimals_and_brackets():
    text = ("The share was 13.3% (see p. 12, e.g. Table 2). Smith et al. found more. "
            "Nothing is known (searched: the note. Two files read). [[a-b]] agrees.")
    parts = [s for _, s in twins.split_sentences(text)]
    assert parts == [
        "The share was 13.3% (see p. 12, e.g. Table 2).",
        "Smith et al. found more.",
        "Nothing is known (searched: the note. Two files read).",
        "[[a-b]] agrees.",
    ]


def test_body_blocks_items_rows_code_and_sections():
    body = ("## One\nFirst line\nsecond line.\n\n- item a\n  continued\n- item b\n\n"
            "| h1 | h2 |\n|---|---|\n| c1 | c2 |\n\n```\ncode 5\n```\n### Two\nLast.\n")
    blocks = list(twins.body_blocks(body, 10))
    forms = [(form, line, section) for form, line, _, section in blocks]
    assert forms == [
        ("sentence", 11, "One"), ("item", 14, "One"), ("item", 16, "One"),
        ("row", 18, "One"), ("row", 20, "One"), ("sentence", 26, "Two"),
    ]
    assert blocks[1][2] == "- item a\ncontinued"
    assert all("code 5" not in b[2] for b in blocks)


def test_statement_lines_and_forms(ix):
    rows = [s for s in ix.statements if s.form == "row" and s.file.startswith("map/")]
    assert [s.text for s in rows] == ["| study | sample |", "| [[beta-2019-survey]] | 410 interviews |"]
    panel = [s for s in ix.statements if s.file.startswith("map/") and "1,293" in s.text][0]
    assert (panel.line, panel.section, panel.kind, panel.form) == (11, "Evidence", "body", "sentence")
    assert not any("999 widgets" in s.text for s in ix.statements)


# -- figures ------------------------------------------------------------------

def test_figure_normalisation():
    assert labels("13.3% of users") == labels("13.3 percent of users") == labels("13.3 per cent of users")
    assert labels("13.3% of users")[0] == "13.3 percent"
    assert labels("A panel of 1,239 Twitter users")[0] == "1239 twitter"
    assert labels("reached 32 million feeds")[0] == "32000000 feed"
    assert labels("a one percent rise") == ["1 percent"]
    assert labels("better by 6 to 11%") == ["6 percent", "11 percent"]
    assert labels("a 4.50% rise and 0.50 points")[0] == "4.5 percent"
    assert labels("cost $6.9 billion") == ["6900000000 usd"]
    assert labels("calls from 18:34 to 22:11") == ["18:34 time", "22:11 time"]
    assert labels("fell 28 percentage points") == ["28 point"]


def test_figure_exemptions():
    assert labels("In 2017 and again in 2020 the panel met.") == []
    assert labels("Checked 2026-12-13 and on 13 April 2021, then March 5, 2019.") == []
    assert labels("See p. 12, pp. 5-6, section 4.1, Table 2, Fig. 3, figure 7 and para 27.") == []
    assert labels("(printed pp. iii-v, 1-2, 14-16, 29)") == []
    assert labels("1. The first finding.") == []
    assert labels("doi 10.1145/3449164, OpenAlex W3047455070, arXiv 2008.01273v2, PMC7333631") == []
    assert labels("See [[bail-2020-ira-twitter-attitudes]] and bail-2020-ira-twitter-attitudes.") == []
    assert labels("Opened https://example.org/a/12345 (200) and review.md:752.") == []
    assert labels("Study 2 and Experiment 1 of round 7.") == []
    # not exempt: a count that looks like a year, and a number after a locator word
    assert labels("2,000 users answered") == ["2000 user"]
    assert labels("1996 respondents answered") == ["1996 respondent"]
    assert labels("In the study 1,239 users and 40% moved (p. 85, 14% of them).") == [
        "1239 user", "40 percent", "14 percent"]


def test_searched_record_figures_are_marked():
    figs = twins.extract_figures("No test exists for 77% of cases (searched: OpenAlex, 198 hits).")
    assert [(f.value, f.searched) for f in figs] == [("77", False), ("198", True)]


def test_numbers_in_reads_number_words_and_multipliers():
    nums = twins.numbers_in("Six measures, 32 million feeds, a half, 2:45 p.m.")
    assert {"6", "32", "32000000", "50", "02:45", "14:45"} <= nums


# -- scope and slug grouping --------------------------------------------------

def test_scope_excludes_work_generated_and_prompt_files(ix):
    files = {s.file for s in ix.statements}
    assert "work/scratch.md" not in files
    assert "INDEX.md" not in files
    assert "CROWD_MIND_PROMPT.md" not in files
    assert "DECISIONS.md" in files          # indexed for lookups
    assert set(ix.sources) == {"alpha-2020-panel", "beta-2019-survey"}


def test_slug_grouping_and_attribution(ix):
    sts = ix.for_slug("alpha-2020-panel")
    by_file = {}
    for s in sts:
        by_file.setdefault(s.file, []).append(s)
    assert set(by_file) == {
        "library/core-50/alpha-2020-panel.md", "map/1-foundations-history/sub/card-one.md",
        "ledger/claims/claim-one.md", "ledger/changelog.md", "frontier/theme-one.md",
        "cases/physical/case-one.md", "methods/guide-one.md", "DECISIONS.md",
    }
    own = by_file["library/core-50/alpha-2020-panel.md"]
    assert {s.slugs["alpha-2020-panel"] for s in own} == {"own"}
    assert any(s.kind == "frontmatter" and "1,300 users" in s.text for s in own)
    card = {s.text[:12]: s.slugs["alpha-2020-panel"] for s in by_file["map/1-foundations-history/sub/card-one.md"]}
    assert card["[[alpha-2020"] == "direct"
    assert card["The panel tr"] == "carried"
    assert card["Alpha report"] == "name"
    theme = [s for s in by_file["frontier/theme-one.md"] if "untested" in s.text][0]
    assert theme.slugs["alpha-2020-panel"] == "searched"
    assert by_file["DECISIONS.md"][0].slugs["alpha-2020-panel"] == "bare"
    # a statement in a source note that links another note belongs to both
    cross = [s for s in ix.for_slug("beta-2019-survey") if s.file.endswith("alpha-2020-panel.md")]
    assert len(cross) == 1 and cross[0].slugs == {"alpha-2020-panel": "own", "beta-2019-survey": "direct"}


def test_figure_lookup_matches_both_spellings(ix):
    hits = ix.for_figure("13.3")
    assert {s.file for s in hits} == {"library/core-50/alpha-2020-panel.md",
                                      "map/1-foundations-history/sub/card-one.md"}
    assert {s.file for s in ix.for_figure("1,239")} >= {"cases/physical/case-one.md"}


def test_like_finds_the_twin_sentence(ix):
    hits = ix.like("The campaign raised voter turnout among young members.", top=2, body_only=True)
    assert {s.file for _, s in hits} == {"library/core-50/alpha-2020-panel.md",
                                         "ledger/claims/claim-one.md"}
    assert hits[0][0] > 0.6
    line = ix.at_line("ledger/claims/claim-one.md", 8)
    assert len(line) == 1 and "lowered" in line[0].text


# -- sweep: conflicts ---------------------------------------------------------

def conflict(res, tier, needle_a, needle_b):
    for hits in res["by_slug"].values():
        for c in hits["conflicts"]:
            texts = (c["a"]["text"], c["b"]["text"])
            if c["tier"] == tier and any(needle_a in t for t in texts) and any(needle_b in t for t in texts):
                return c
    return None


def test_figure_conflict_close_values_one_not_in_the_note(res):
    c = conflict(res, 1, "1,239 Twitter users", "1,293 Twitter users")
    assert c is not None and c["slug"] == "alpha-2020-panel"
    assert sorted(c["figures"][0]) == ["1239 twitter", "1293 twitter"]
    assert "a:1293 twitter" in c["not_in_source_note"] or "b:1293 twitter" in c["not_in_source_note"]
    assert conflict(res, 1, "odds ratio of 0.35", "odds ratio of 0.33") is not None


def test_figure_conflict_both_in_the_note(res):
    # 91.5% is in the note, but for the first survey: tier 4, a possible mislabel
    c = conflict(res, 4, "feeds and a 95.2% response", "32,000,000 feeds and a 91.5% response")
    assert c is not None and c["not_in_source_note"] == [] and c["anchors"] == ["32000000"]
    # the case file holds 95.2% too, so its pair with the note is two facts told twice
    assert conflict(res, 4, "feeds and a 95.2% response", "32 million feeds and a 91.5% response") is None
    assert res["noise_cut"]["conflict: both figures are in the source note and in both "
                            "files (two facts told in both places)"] >= 1


def test_direction_conflict(res):
    c = conflict(res, 3, "raised voter turnout", "lowered voter turnout")
    assert c is not None and c["direction"].startswith(("raised~lowered", "lowered~raised"))


def test_negation_conflict(res):
    c = conflict(res, 6, "did not change the attitudes", "did change the attitudes")
    assert c is not None and "chang" in c["negation"]


def test_no_conflict_within_one_file_or_for_matching_figures(res):
    for hits in res["by_slug"].values():
        for c in hits["conflicts"]:
            assert c["a"]["file"] != c["b"]["file"]
            assert c["a"]["kind"] == c["b"]["kind"] == "body"
            assert "changelog.md" not in c["a"]["file"] + c["b"]["file"]
    # "13.3%" in the note and "13.3 percent" in the card agree
    for tier in (1, 2, 4, 5):
        assert conflict(res, tier, "13.3%", "13.3 percent") is None


def test_helpers_for_disagreement():
    a = twins.Statement(0, "a.md", 1, "", "body", "sentence", "Hooded students gave longer shocks than others.")
    b = twins.Statement(1, "b.md", 1, "", "body", "sentence", "Hooded students gave shorter shocks than others.")
    assert twins.direction_conflict(a, b).startswith("longer~shorter")
    assert twins.negation_conflict(a, b) == ""
    c = twins.Statement(2, "c.md", 1, "", "body", "sentence", "The database is not wholly built from news reports.")
    d = twins.Statement(3, "d.md", 1, "", "body", "sentence", "The database is built from news reports.")
    assert "built" in twins.negation_conflict(c, d)
    assert twins.negation_conflict(d, d) == ""


def test_rounding_is_not_a_conflict():
    for coarse, fine in [("0.8", "0.766"), ("0.07", "0.065"), ("13", "13.3"), ("25000", "25123")]:
        assert twins.is_rounding(coarse, fine) and twins.is_rounding(fine, coarse)
    for x, y in [("1239", "1293"), ("0.33", "0.35"), ("3000", "2871"), ("464", "465"), ("12:30", "12:31")]:
        assert not twins.is_rounding(x, y)


# -- sweep: orphan figures ----------------------------------------------------

def orphans(res):
    return {(o["statement"]["file"], o["figure"]): o
            for hits in res["by_slug"].values() for o in hits["orphans"]}


def test_orphan_figures(res):
    found = orphans(res)
    assert set(found) == {
        ("cases/physical/case-one.md", "77 percent"),
        ("methods/guide-one.md", "88 guard"),
        ("methods/guide-one.md", "0.33"),
        ("map/1-foundations-history/sub/card-one.md", "1293 twitter"),
    }
    assert found[("cases/physical/case-one.md", "77 percent")]["tier"] == 2       # page locator
    assert found[("methods/guide-one.md", "88 guard")]["tier"] == 1
    assert found[("map/1-foundations-history/sub/card-one.md", "1293 twitter")]["near"] == "transposed 1239"


def test_orphan_exemptions(res):
    found = orphans(res)
    files = {f for f, _ in found}
    # two sources cited: not checked; searched record: not checked; changelog: not swept
    assert "ledger/claims/claim-one.md" not in files
    assert "frontier/theme-one.md" not in files
    assert "ledger/changelog.md" not in files
    # figures that are in the note in another spelling are not orphans
    assert ("methods/guide-one.md", "32000000 feed") not in found          # "32 million"
    assert ("methods/guide-one.md", "91.5 percent") not in found
    assert ("map/1-foundations-history/sub/card-one.md", "6 measure") not in found   # "Six measures"
    assert res["noise_cut"]["orphan: trivial integer below 10"] >= 1       # "3 waves"


# -- report -------------------------------------------------------------------

def test_report_counts_and_files(ix, res, tmp_path):
    c = res["counts"]
    assert c["source_notes"] == 2
    assert c["conflict_pairs"] == sum(len(h["conflicts"]) for h in res["by_slug"].values())
    assert c["orphan_figures"] == 4 == sum(c["orphan_by_folder"].values())
    assert c["orphan_by_folder"]["cases"] == 1 and c["orphan_by_folder"]["methods"] == 2
    assert c["conflict_by_folder"]["library"] >= 3
    assert set(res["thresholds"]["pairs_at_or_above"]) == {
        "all", "figure", "figure-tied", "direction", "negation"}
    md, js = twins.write_report(res, tmp_path / "out", "python3 tools/twins.py --sweep", "2026-12-20")
    text = md.read_text(encoding="utf-8")
    head = text.splitlines()[:5]
    assert head[2] == "- Date: 2026-12-20" and head[3].startswith("- Command:") and head[4].startswith("- Counts:")
    assert "### alpha-2020-panel" in text
    data = json.loads(js.read_text(encoding="utf-8"))
    assert data["date"] == "2026-12-20" and data["counts"] == c
    assert list(data["by_slug"]) == ["alpha-2020-panel"]


def test_short_never_cuts_inside_a_link():
    text = "A long sentence that cites [[alpha-2020-panel]] and then [[beta-2019-survey]] at the end."
    assert twins._short(text, 40) == "A long sentence that cites…"
    assert twins._short(text, 70).endswith("and then…")
    assert twins._short(text, 500) == text


def test_cli_modes(repo, capsys, tmp_path):
    assert twins.main(["--root", str(repo), "--slug", "alpha-2020-panel", "--body-only"]) == 0
    out = capsys.readouterr().out
    assert out.startswith("# alpha-2020-panel:")
    assert "## library/core-50/alpha-2020-panel.md (the note itself)" in out
    assert "{1293 twitter}" in out
    assert twins.main(["--root", str(repo), "--figure", "13.3%"]) == 0
    assert "2 statements in 2 files" in capsys.readouterr().out
    assert twins.main(["--root", str(repo), "--line", "ledger/claims/claim-one.md:8", "--top", "1"]) == 0
    assert "alpha-2020-panel.md" in capsys.readouterr().out
    assert twins.main(["--root", str(repo), "--like", "odds ratio in coded videos", "--top", "2"]) == 0
    assert "odds ratio" in capsys.readouterr().out
    assert twins.main(["--root", str(repo), "--report", str(tmp_path / "r")]) == 0
    assert (tmp_path / "r.md").is_file() and (tmp_path / "r.json").is_file()
    assert twins.main(["--root", str(repo), "--line", "nofile.md:1"]) == 1
