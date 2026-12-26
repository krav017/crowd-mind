"""Tests for tools/carryback.py.

Every fixture is synthetic text written for these tests and built in `tmp_path`.
No test uses the network.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import carryback as cb  # noqa: E402


# ----------------------------------------------------------------------------
# A synthetic mini-repo
# ----------------------------------------------------------------------------

def note(slug, year, evidence_type, method, critique, verified="true"):
    return f"library/bench/{slug}.md", "\n".join([
        "---",
        f"id: {slug}",
        "type: source-note",
        f'title: "Synthetic study {slug}"',
        f'authors: ["{slug.split("-")[0].title()}, Ann"]',
        f"year: {year}",
        'venue: "Journal of Synthetic Fixtures"',
        f"doi_or_url: 10.1000/{slug}",
        f"verified: {verified}",
        f"verified_via: https://api.example.org/works/doi:10.1000/{slug}",
        "access: open",
        "tier: bench",
        f"evidence_type: {evidence_type}",
        "status: verified",
        "author_agent: librarian",
        "reviewer_agent: skeptic",
        "last_checked: 2026-12-20",
        "---",
        "## Thesis", "A synthetic thesis.", "",
        "## Method", method, "",
        "## Key findings", "- A synthetic finding.", "",
        "## Replication and critique", critique, "",
        "## What it changes in the map", "Nothing yet.", "",
        "## Cards that depend on it", "None yet.", "",
    ])


def card(slug, sources, related, body):
    return "\n".join([
        "---", f"id: {slug}", "type: model-card", f"title: {slug}", "branch: 2",
        "grade: contested", f"sources: [{', '.join(sources)}]", f"related: [{', '.join(related)}]",
        "status: verified", "author_agent: theorist", "reviewer_agent: skeptic",
        "last_checked: 2026-12-20", "---",
    ]) + "\n" + body


CARD_ONE_BODY = """\
## Claim
Peer cues move sign-ups.

## Evidence
The first trial is [[alpha-2010-original]]. A second sample is [[shared-2011-second]].
A field case is [[eta-2019-cardonly]].
The result has only a same-lab replication.

## Best counter-evidence
This step is untested outside students.
The ledger entry is [[claim-one]].
"""

FILES = dict([
    note("alpha-2010-original", 2010, "primary-study", "A trial with 200 students.",
         "A later critique is [[gamma-2015-critique]]. A second test went the other way: Boon and "
         "colleagues (2014, Journal of Tests 3, 1-9, doi 10.1000/boon.2014) found nothing. "
         "No retraction is listed."),
    note("beta-2018-rerun", 2018, "primary-study", "A trial with 900 adults.",
         "It failed to replicate [[alpha-2010-original]]."),
    note("gamma-2015-critique", 2015, "critique", "An essay.",
         "A critique of the design in [[alpha-2010-original]]."),
    note("delta-2012-neutral", 2012, "primary-study",
         "It borrows the sign-up scale from [[alpha-2010-original]].", "No retraction is listed."),
    note("eps-2020-pooled", 2020, "meta-analysis",
         "It pools 30 trials, one of them [[alpha-2010-original]].", "No retraction is listed."),
    note("theta-2022-unverified", 2022, "replication", "A trial with 3,000 adults.",
         "A failed replication of [[alpha-2010-original]].", verified="false"),
    note("iota-2005-older", 2005, "critique", "An essay.",
         "See also [[alpha-2010-original]]."),
    note("shared-2011-second", 2011, "primary-study", "A trial with 150 students.",
         "No retraction is listed."),
    note("zeta-2021-claimonly", 2021, "primary-study", "A panel of 40 firms.",
         "No retraction is listed."),
    note("eta-2019-cardonly", 2019, "primary-study", "A field case.", "No retraction is listed."),
    note("omega-2000-extra", 2000, "meta-analysis", "It pools 12 surveys.",
         "No retraction is listed."),
    note("lambda-2008-start", 2008, "primary-study", "A survey of 80 clubs.",
         "The measure was reworked in [[kappa-2016-mid]]."),
    note("kappa-2016-mid", 2016, "primary-study", "A survey of 300 clubs.",
         "A multisite test is [[mu-2023-multisite]]. A small study is [[nu-2022-plain]]."),
    note("mu-2023-multisite", 2023, "large-preregistered", "Forty sites.", "No retraction is listed."),
    note("nu-2022-plain", 2022, "primary-study", "One site.", "No retraction is listed."),
])
FILES.update({
    "map/2-social-influence/norms/card-one.md": card(
        "card-one", ["alpha-2010-original", "shared-2011-second", "eta-2019-cardonly"], [],
        CARD_ONE_BODY),
    "map/2-social-influence/norms/card-two.md": card(
        "card-two", ["alpha-2010-original", "gamma-2015-critique", "eps-2020-pooled",
                     "theta-2022-unverified"], [],
        "## Claim\nA second card.\n\n## Evidence\nSee [[alpha-2010-original]]. The Boon test "
        "(doi 10.1000/boon.2014) went the other way.\n"),
    "map/2-social-influence/norms/card-three.md": card(
        "card-three", ["alpha-2010-original", "shared-2011-second", "omega-2000-extra"],
        ["card-one"], "## Claim\nA third card.\n"),
    "map/2-social-influence/norms/README.md": "# norms\n\nSee [[alpha-2010-original]].\n",
    "library/BIBLIOGRAPHY.md": "# Bibliography\n\n- [[alpha-2010-original]]\n",
    "ledger/claims/claim-one.md": "\n".join([
        "---", "id: claim-one", "type: claim", "claim: Peer cues move sign-ups.",
        "grade: contested", "supporting: [alpha-2010-original, shared-2011-second]",
        "opposing: [zeta-2021-claimonly, beta-2018-rerun]", "status: verified",
        "author_agent: skeptic", "reviewer_agent: theorist", "last_checked: 2026-12-20",
        "grade_history:", "  - {date: 2026-12-01, grade: contested, reason: seed}", "---",
        "## Why this grade",
        "Support: [[alpha-2010-original]] and [[shared-2011-second]].",
        "Against: [[zeta-2021-claimonly]] found no link in 40 firms.",
        "",
        "## What would change the grade",
        "A large preregistered trial.", "",
    ]),
    "frontier/hypothesis-peer-cues.md": "\n".join([
        "---", "id: hypothesis-peer-cues", "type: note", "title: Peer cues fade",
        "status: draft", "author_agent: theorist", "reviewer_agent:", "last_checked: 2026-12-20",
        "---", "The base result is [[alpha-2010-original]]. No direct test exists.", "",
    ]),
})


@pytest.fixture()
def repo(tmp_path):
    for rel in sorted(FILES):
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(FILES[rel], encoding="utf-8")
    return tmp_path


def unit(result, slug):
    return next(u for u in result["units"] if u["slug"] == slug)


def cands(result, slug):
    return {c["slug"]: c for c in unit(result, slug)["candidates"]}


# ----------------------------------------------------------------------------
# Scope
# ----------------------------------------------------------------------------

def test_units_and_skips(repo):
    r = cb.run(root=repo, min_score=0)
    paths = {u["path"] for u in r["units"]}
    assert "map/2-social-influence/norms/README.md" not in paths
    assert "library/BIBLIOGRAPHY.md" not in paths
    assert r["summary"]["units_scanned"] == {"card": 3, "claim": 1, "frontier": 1, "library": 15}
    assert unit(r, "hypothesis-peer-cues")["type"] == "frontier"


def test_paths_restrict_units(repo):
    r = cb.run(root=repo, paths=["map", "ledger/claims"], min_score=0)
    assert set(r["summary"]["units_scanned"]) == {"card", "claim"}
    one = cb.run(root=repo, paths=[str(repo / "ledger" / "claims" / "claim-one.md")], min_score=0)
    assert [u["slug"] for u in one["units"]] == ["claim-one"]
    # Siblings outside the selected paths still feed route b.
    assert "eta-2019-cardonly" in cands(one, "claim-one")


# ----------------------------------------------------------------------------
# Route a
# ----------------------------------------------------------------------------

def test_route_a_via_critique_section_of_a(repo):
    c = cands(cb.run(root=repo, min_score=0), "card-one")["gamma-2015-critique"]
    assert "a-sec" in c["routes"] and "a-back" in c["routes"]
    assert c["answers"] == ["alpha-2010-original"]
    assert c["evidence_type"] == "critique" and c["year"] == 2015
    assert c["score_parts"] == {"type": 3, "later": 2, "cues": 1}
    assert "[[" in c["sentence"] and len(c["sentence"]) <= 200
    assert c["sentence_at"].startswith("library/bench/")


def test_route_a_via_cue_sentence_in_b(repo):
    r = cb.run(root=repo, min_score=0)
    c = cands(r, "hypothesis-peer-cues")["beta-2018-rerun"]
    assert c["routes"] == ["a-back"]
    assert c["links"][0]["cues"] == ["replicat", "fail"]
    assert c["score"] == 4                       # later 2 + two cue words
    assert c["sentence"] == "It failed to replicate [[alpha-2010-original]]."
    lines = (repo / "library/bench/beta-2018-rerun.md").read_text().split("\n")
    at = lines.index("It failed to replicate [[alpha-2010-original]].") + 1
    assert c["sentence_at"] == f"library/bench/beta-2018-rerun.md:{at}"


def test_type_or_cue_filter(repo):
    c = cands(cb.run(root=repo, min_score=0), "hypothesis-peer-cues")
    assert "delta-2012-neutral" not in c         # primary study, no cue word in the sentence
    assert c["eps-2020-pooled"]["routes"] == ["a-back"]     # strong type passes without a cue
    assert c["eps-2020-pooled"]["score"] == 5
    assert c["iota-2005-older"]["score"] == 3    # older critique: the type term only


def test_no_candidate_when_unit_already_links_b(repo):
    c = cands(cb.run(root=repo, min_score=0), "card-two")
    for linked in ("gamma-2015-critique", "eps-2020-pooled", "theta-2022-unverified",
                   "alpha-2010-original"):
        assert linked not in c
    assert "beta-2018-rerun" in c                # the one it does not link is still found


def test_clip_keeps_the_link_and_never_halves_one():
    long = ("Start. " + "word " * 30 + "[[early-2001-note]] " + "filler " * 20
            + "then [[target-2020-note]] closes the " + "tail " * 30 + "[[late-2022-note]] end.")
    plain = cb.clip(long)
    assert len(plain) <= 200 and plain.endswith("...")
    for out in (plain, cb.clip(long, focus="target-2020-note"), cb.clip(long, focus="late-2022-note"),
                cb.clip(long, n=165), cb.clip(long, n=60, focus="target-2020-note")):
        assert out.count("[[") == out.count("]]")
        assert all("]]" in part for part in out.split("[[")[1:])
    assert "[[target-2020-note]]" in cb.clip(long, focus="target-2020-note")
    assert cb.clip(long, focus="late-2022-note").endswith("[[late-2022-note]] end.")
    assert cb.clip("Short [[a-2000-b]].") == "Short [[a-2000-b]]."


def test_cue_words_ignore_slug_text():
    assert cb.cue_hits("See [[x-2016-failed-replication]] for the scale.") == ()
    assert cb.cue_hits("It could not reproduce the effect.") == ("did-not", "reuse")


# ----------------------------------------------------------------------------
# Route b and c
# ----------------------------------------------------------------------------

def test_route_b_claim_to_card(repo):
    c = cands(cb.run(root=repo, min_score=0), "card-one")
    z = c["zeta-2021-claimonly"]
    assert z["routes"] == ["b"] and z["siblings"] == ["claim-one"]
    assert z["sibling_links"][0]["roles"] == ["opposing"]
    assert z["score_parts"] == {"listed": 2}
    assert z["sentence"].startswith("Against: [[zeta-2021-claimonly]]")
    b = c["beta-2018-rerun"]                     # found by a and by b
    assert b["routes"] == ["a-back", "b"]
    assert b["score_parts"] == {"later": 2, "cues": 2, "both": 2, "listed": 2}


def test_route_b_card_to_claim(repo):
    c = cands(cb.run(root=repo, min_score=0), "claim-one")
    e = c["eta-2019-cardonly"]
    assert e["routes"] == ["b"] and e["siblings"] == ["card-one"]
    assert e["sibling_links"][0]["roles"] == ["sources"]
    assert e["score"] == 1


def test_weak_routes_are_capped(repo):
    r = cb.run(root=repo, min_score=0)
    o = cands(r, "card-one")["omega-2000-extra"]            # card to card, a meta-analysis
    assert o["routes"] == ["c"] and o["score"] == cb.WEAK_CAP
    assert o["score_parts"]["weak_cap"] == -1
    w = cands(r, "claim-one")["omega-2000-extra"]           # two shared slugs, no link
    assert w["routes"] == ["b-weak"] and w["score"] == cb.WEAK_CAP


# ----------------------------------------------------------------------------
# Library notes
# ----------------------------------------------------------------------------

def test_library_back_link(repo):
    r = cb.run(root=repo, min_score=0)
    c = cands(r, "alpha-2010-original")
    assert c["beta-2018-rerun"]["routes"] == ["back"]
    assert c["beta-2018-rerun"]["answers"] == ["alpha-2010-original"]
    assert c["eps-2020-pooled"]["routes"] == ["back"]
    assert "gamma-2015-critique" not in c        # alpha links it already
    assert "delta-2012-neutral" not in c         # no cue word, not a strong type
    assert "iota-2005-older" not in c            # older, and its sentence has no cue word


def test_library_hop(repo):
    c = cands(cb.run(root=repo, min_score=0), "lambda-2008-start")
    assert list(c) == ["mu-2023-multisite"]      # nu is a plain primary study
    assert c["mu-2023-multisite"]["routes"] == ["hop"]
    assert c["mu-2023-multisite"]["answers"] == ["kappa-2016-mid"]
    assert c["mu-2023-multisite"]["score"] == 5


def test_unverified_note_is_flagged(repo):
    r = cb.run(root=repo, min_score=0)
    t = cands(r, "card-one")["theta-2022-unverified"]
    assert t["unverified"] is True
    assert cands(r, "card-one")["gamma-2015-critique"]["unverified"] is False
    assert r["summary"]["unverified_candidates"] >= 1
    assert "flags=unverified" in "\n".join(cb.unit_block(unit(r, "card-one")))


# ----------------------------------------------------------------------------
# Inline items and thinness lines
# ----------------------------------------------------------------------------

def test_inline_item_inside_a_cited_note(repo):
    r = cb.run(root=repo, min_score=0)
    items = unit(r, "card-one")["inline"]
    assert [i["key"] for i in items] == ["doi:10.1000/boon.2014"]
    assert items[0]["a"] == "alpha-2010-original" and items[0]["year"] == 2014
    assert items[0]["score"] == 4                # identifier 2 + later than alpha 2
    assert unit(r, "card-two")["inline"] == []   # card-two names the DOI
    assert unit(r, "alpha-2010-original")["inline"] == []


def test_thinness_lines(repo):
    r = cb.run(root=repo, min_score=0)
    lines = (repo / "map/2-social-influence/norms/card-one.md").read_text().split("\n")
    thin = unit(r, "card-one")["thin"]
    by_line = {t["line"]: t for t in thin}
    same_lab = lines.index("The result has only a same-lab replication.") + 1
    untested = lines.index("This step is untested outside students.") + 1
    assert set(by_line) == {same_lab, untested}
    assert by_line[same_lab]["tags"] == ["only-a", "same-lab"]
    assert by_line[untested]["tags"] == ["untested"]
    front = unit(r, "hypothesis-peer-cues")["thin"]
    assert [t["tags"] for t in front] == [["no-direct-test", "no-test"]]


@pytest.mark.parametrize("text,tag", [
    ("Only one study has tested it.", "only-one"),
    ("The claim rests on a single study.", "single-study"),
    ("The one clear success was a one-off choice.", "one-clear"),
    ("There is no independent confirmation.", "no-independent"),
    ("It has not been replicated.", "no-replication"),
    ("It has no source note here.", "no-note"),
    ("Two datasets, without source notes, say otherwise.", "without-notes"),
    ("There is no journal version.", "no-journal-version"),
    ("It is not peer reviewed.", "no-journal-version"),
    ("The paper is preprint only.", "preprint-only"),
])
def test_thinness_patterns(text, tag):
    assert tag in {t for t, rx in cb.THIN_RES if rx.search(text)}


# ----------------------------------------------------------------------------
# Order, threshold, determinism, command line
# ----------------------------------------------------------------------------

def test_score_ordering(repo):
    u = unit(cb.run(root=repo, min_score=0), "card-one")
    got = [(c["slug"], c["score"]) for c in u["candidates"]]
    assert got == [
        ("beta-2018-rerun", 8),            # link route + sibling opposing list
        ("theta-2022-unverified", 7),      # replication, later, two cue words
        ("gamma-2015-critique", 6),
        ("eps-2020-pooled", 5),
        ("iota-2005-older", 3),
        ("omega-2000-extra", 2),           # weak route, capped
        ("zeta-2021-claimonly", 2),
    ]
    assert u["top_score"] == 8


def test_min_score(repo):
    r = cb.run(root=repo, min_score=5)
    assert [c["slug"] for c in unit(r, "card-one")["candidates"]] == [
        "beta-2018-rerun", "theta-2022-unverified", "gamma-2015-critique", "eps-2020-pooled"]
    assert unit(r, "card-one")["inline"] == []
    assert cb.run(root=repo)["min_score"] == cb.DEFAULT_MIN_SCORE
    assert r["units"][0]["top_score"] >= r["units"][-1]["top_score"]


def test_report_is_deterministic(repo, tmp_path_factory):
    out = tmp_path_factory.mktemp("out")
    a = cb.write_report(cb.run(root=repo, min_score=0), out / "a")
    b = cb.write_report(cb.run(root=repo, min_score=0), out / "b.md")
    assert a[0].read_bytes() == b[0].read_bytes()
    assert a[1].read_bytes() == b[1].read_bytes()
    data = json.loads(a[1].read_text())
    assert data["summary"]["candidates"] == sum(len(u["candidates"]) for u in data["units"])
    md = a[0].read_text()
    assert "| card | 3 |" in md
    assert "### UNIT map/2-social-influence/norms/card-one.md" in md
    assert "- THIN L" in md and "- CAND score=8 slug=beta-2018-rerun " in md
    assert "- INLINE score=4 key=doi:10.1000/boon.2014 in=alpha-2010-original year=2014" in md
    # Sorted by top score: the first block holds the highest score in the file.
    first = md.index("\n### UNIT")
    top = max(u["top_score"] for u in data["units"])
    assert f"top_score={top} " in md[first: md.index("\n### UNIT", first + 1)]


def test_cli(repo, capsys):
    assert cb.main(["--root", str(repo), "--report", "work/carryback", "--min-score", "0"]) == 0
    assert (repo / "work" / "carryback.md").is_file()
    data = json.loads((repo / "work" / "carryback.json").read_text())
    assert data["tool"] == "carryback" and data["min_score"] == 0
    assert "--root" not in (repo / "work" / "carryback.md").read_text()
    capsys.readouterr()
    assert cb.main(["--root", str(repo), "--unit", "card-one", "--min-score", "0"]) == 0
    out = capsys.readouterr().out
    assert out.startswith("### UNIT map/2-social-influence/norms/card-one.md")
    assert "slug=zeta-2021-claimonly" in out
    assert cb.main(["--root", str(repo), "--unit", "no-such-unit"]) == 1
    # A second run must not read its own report as a unit.
    again = cb.run(root=repo, min_score=0)
    assert all(not u["path"].startswith("work/") for u in again["units"])
