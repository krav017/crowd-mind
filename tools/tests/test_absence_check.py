"""Tests for tools/absence_check.py.

Every fixture is synthetic text written for these tests and built in `tmp_path`.
No test uses the network.
"""
from __future__ import annotations

import json
import sys
import textwrap
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import absence_check as ac  # noqa: E402
import validate  # noqa: E402


# ----------------------------------------------------------------------------
# A synthetic mini-repo
# ----------------------------------------------------------------------------

def note(slug, title, authors, year, doi, evidence_type, thesis, method, findings, critique,
         changes="Nothing yet.", extra_fm="", verified="true"):
    front = [
        "---",
        f"id: {slug}",
        "type: source-note",
        f'title: "{title}"',
        f"authors: {json.dumps(authors)}",
        f"year: {year}",
        'venue: "Journal of Synthetic Fixtures"',
        f"doi_or_url: {doi}",
        f"verified: {verified}",
        f"verified_via: https://api.example.org/works/doi:{doi}",
        "access: open",
        "tier: bench",
        f"evidence_type: {evidence_type}",
        "status: verified",
        "author_agent: librarian",
        "reviewer_agent: skeptic",
        "last_checked: 2026-12-20",
    ]
    body = [
        "---",
        "## Thesis", thesis, "",
        "## Method", method, "",
        "## Key findings", findings, "",
        "## Replication and critique", critique, "",
        "## What it changes in the map", changes, "",
        "## Cards that depend on it", "None yet.", "",
    ]
    return slug, "\n".join(front) + "\n" + extra_fm + "\n".join(body)


FILES: dict[str, str] = {}


def add(path, text):
    FILES[path] = textwrap.dedent(text)


for _slug, _text in [
    note("alpha-2020-feed-ranking-trial", "Feed ranking and hostility: a field trial",
         ["Alpha, Ann", "Abel, Bo"], 2020, "10.1000/alpha.2020", "primary-study",
         "A ranked feed raises hostile replies compared with a time-ordered feed.",
         "Randomized field experiment with 4,000 users. One arm kept the ranked feed and one arm "
         "got a time-ordered feed for eight weeks. Hostile replies were counted per user.",
         "- Hostile replies were higher under the ranked feed.\n"
         "- The abstract gives no effect size.",
         "No retraction found. No replication was found."),
    note("beta-2022-ranking-replication", "Feed ranking and hostility again: a replication",
         ["Beta, Cy"], 2022, "10.1000/beta.2022", "replication",
         "A second team repeats the ranked feed trial.",
         "Randomized field experiment with 6,000 users on another platform.",
         "- The ranked feed did not raise hostile replies.",
         "This is a failed replication of [[alpha-2020-feed-ranking-trial]].",
         changes="It is a direct test of [[hypothesis-ranking-hostility]] and it refutes the "
                 "eight-week version."),
    note("gamma-2019-older-essay", "An older essay on feeds", ["Gamma, Di"], 2019,
         "10.1000/gamma.2019", "critique",
         "Feeds were criticised before the trial.",
         "Essay.",
         "- No data.",
         "A critique that [[alpha-2020-feed-ranking-trial]] later answered."),
    note("delta-2024-bank-run-chatter", "Bank run chatter and deposit withdrawals",
         ["Delta, Eve", "Dorn, Fay"], 2024, "10.1000/delta.2024", "primary-study",
         "Social media posts about a bank go before hourly deposit withdrawals.",
         "Hourly panel of deposit withdrawals at 40 banks matched to social media posts that "
         "name each bank.",
         "- Withdrawals rose in the hour after a burst of social media posts.\n"
         "- The link was strongest for uninsured depositors.",
         "No retraction found. Epsilon and Zeta (2023, doi 10.5555/epsilon.2023) measured tweets "
         "and deposit outflows hour by hour at one failed bank and found the same order. "
         "Omega and Pi (arXiv 2501.01234) model depositor chat groups and withdrawals. "
         "Theta and colleagues 2021 surveyed depositors about social media posts and withdrawals."),
    note("kappa-2021-unverified-report", "A report nobody could open", ["Kappa, Gil"], 2021,
         "https://example.org/kappa", "report",
         "Unclear.", "Unclear.", "- Unclear.", "Nothing to add.",
         extra_fm='unverified_reason: "No record found on Crossref or OpenAlex."\n'
                  'review:\n  notes:\n    - "Librarian: no study by this author was found; '
                  'Delta and Dorn 2024 (doi 10.1000/delta.2024) has no note yet."\n',
         verified="false"),
]:
    FILES[f"library/bench/{_slug}.md"] = _text

# Unrelated notes, so that the fixture's own topic words are not the most common words
# in the index (the tool drops words found in more than a fifth of all passages).
FILLER = [
    ("tide", "harbour", "gauge", "mooring", "silt", "dredger"),
    ("orchard", "pollen", "beehive", "frost", "graft", "cider"),
    ("glacier", "moraine", "crevasse", "meltwater", "sledge", "icefall"),
    ("loom", "weaver", "shuttle", "warp", "dye", "spindle"),
    ("volcano", "ash", "lava", "crater", "tremor", "basalt"),
    ("railway", "signal", "siding", "timetable", "ballast", "junction"),
    ("vineyard", "trellis", "pruning", "cellar", "barrel", "harvest"),
    ("lighthouse", "beacon", "foghorn", "keeper", "lantern", "reef"),
    ("quarry", "granite", "chisel", "mason", "rubble", "crane"),
    ("observatory", "telescope", "comet", "eclipse", "meridian", "dome"),
    ("bakery", "oven", "yeast", "flour", "crust", "kneading"),
    ("canal", "lock", "barge", "towpath", "sluice", "aqueduct"),
    ("monastery", "scribe", "vellum", "abbot", "cloister", "psalter"),
    ("whaler", "harpoon", "blubber", "galley", "rigging", "anchorage"),
    ("pottery", "kiln", "glaze", "clay", "wheel", "firing"),
    ("apiary", "queen", "swarm", "comb", "nectar", "drone"),
]
for _i, _w in enumerate(FILLER):
    _slug, _text = note(
        f"filler-19{50 + _i}-{_w[0]}", f"The {_w[0]} and the {_w[1]}", [f"Filler{_w[0].title()}, Q"],
        1950 + _i, f"10.9999/filler.{_i}", "book",
        f"The {_w[0]} shapes the {_w[1]} through the {_w[2]}.",
        f"Archive of {_w[3]} ledgers. Each {_w[4]} entry was coded by {_w[5]} type.",
        f"- The {_w[2]} mattered more than the {_w[3]}.\n- The {_w[4]} mattered less than the {_w[5]}.",
        f"Later writers on the {_w[0]} accept the {_w[5]} account.")
    FILES[f"library/core-50/{_slug}.md"] = _text

add("frontier/frontier-theme.md", """\
    ---
    id: frontier-theme
    type: note
    title: "Frontier theme: feeds and bank runs"
    status: verified
    author_agent: theorist
    reviewer_agent: skeptic
    last_checked: 2026-12-20
    review:
      notes:
        - "No study was found in the first pass; this is a review record."
    ---
    ## Shown

    - **Shown**: replicated evidence.
    - **Unknown**: the library holds no test.
    - Ranked feeds raised hostile replies in one trial ([[alpha-2020-feed-ranking-trial]]).

    ## Unknown

    - **Bank runs.** No study links social media posts to hourly deposit withdrawals at banks.
      - A sub-bullet: forum posts were counted in one working paper.
    - **Feeds.** No trial tests a ranked feed against a time-ordered feed beyond [[alpha-2020-feed-ranking-trial]].

    ## Notes

    An outside find with no note, not cited as support: Delta and Dorn 2024 (doi 10.1000/delta.2024).

    A study of bank run chatter and deposit withdrawals, Delta (2024), has no note yet.

    The old line said "no study exists on feeds" and was cut. See Unknown, Bank runs.
    Whether chat groups speed a run is untested (searched: OpenAlex 2026-12-01, no study found).

    ## Searched

    - OpenAlex, 2026-12-01: no study found for hourly deposit data.
    """)

add("frontier/hypothesis-ranking-hostility.md", """\
    ---
    id: hypothesis-ranking-hostility
    type: note
    title: "Hypothesis: a ranked feed raises hostile replies over eight weeks"
    status: verified
    author_agent: theorist
    reviewer_agent: skeptic
    last_checked: 2026-12-20
    ---
    ## Hypothesis

    Over eight weeks a ranked feed raises hostile replies per user compared with a time-ordered feed.

    ## What is already tested

    The claim was tested directly in one trial ([[alpha-2020-feed-ranking-trial]]).
    No direct test was found on a second platform.

    ## Proposed test

    A result under zero would refute the claim.

    ## Current grade

    `hypothesis`. The claim is untested outside one platform.
    """)

add("map/7-media-digital-crowds/ai/synthetic-card.md", """\
    ---
    id: synthetic-card
    type: model-card
    title: Synthetic card
    branch: 7
    grade: hypothesis
    sources: [delta-2024-bank-run-chatter]
    related: []
    status: verified
    author_agent: theorist
    reviewer_agent: skeptic
    last_checked: 2026-12-20
    ---
    ## Claim
    Social media posts about a bank speed deposit withdrawals.
    ## Evidence
    No replication, meta-analysis or preregistered study is in the library.
    """)

add("ledger/claims/no-study-has-tested-chat-groups.md", """\
    ---
    id: no-study-has-tested-chat-groups
    type: claim
    claim: No study has tested whether depositor chat groups speed withdrawals
    grade: hypothesis
    supporting: []
    opposing: []
    status: verified
    author_agent: skeptic
    reviewer_agent: librarian
    last_checked: 2026-12-20
    grade_history:
      - {date: 2026-12-20, grade: hypothesis, reason: no test was found}
    ---
    ## Why this grade
    The library holds no test of chat groups.
    ## What would change the grade
    A panel of depositors.
    """)

add("HANDOFF.md", """\
    # Handoff

    ## 4. Known weak spots and provisional items

    - W39. A card needs a line.
    - W40. Outside studies named by skeptics have no notes: Iota 2025 on depositor panels.
    - W41. Something else entirely.
    - W57. Outside studies named during the fixes:
      - Lambda 2023, doi 10.8888/lambda.2023: bank tweets and deposit withdrawals in Europe;
      - the Delta paper, doi 10.1000/delta.2024, still listed as having no note.
    - W58. The work folder was deleted.

    ## 5. Open librarian requests

    ### 5a. From the frontier work

    - [frontier-theme] Source note for Eta 2025 (doi 10.7777/eta.2025), a panel of depositors and their withdrawals after bank tweets.

    ### 5b. From the case audits

    - **some-case** (1)
      - Open the regulator report on hourly deposit withdrawals and social media posts at the failed bank.
    """)

add("DECISIONS.md", """\
    # Decisions

    | date | decision | why |
    |---|---|---|
    | 2026-12-01 | Keep the line. | No study was found in the library. |
    """)

add("README.md", "# Readme\n\nAbsence claims such as no study found must name the search.\n")
add("INDEX.md", "# Index\n\nNo study is listed here.\n")
add("CROWD_MIND_PROMPT.md", "# Prompt\n\nWrite no study claims without a search.\n")
add("work/notes.md", "# Work\n\nNo study was found by the working group.\n")


@pytest.fixture()
def repo(tmp_path):
    for rel, text in FILES.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return tmp_path


@pytest.fixture()
def loaded(repo):
    with ac.repo_root(repo):
        docs = ac.load_docs()
        lib = ac.Library(docs)
        statements = ac.extract_statements(docs)
        items, info = ac.build_evidence(docs, lib)
    return docs, lib, statements, items, info


def by_sentence(statements, fragment, file=None):
    got = [s for s in statements if fragment in s.sentence and (file is None or s.file == file)]
    assert got, f"no statement contains {fragment!r}"
    return got[0]


# ----------------------------------------------------------------------------
# Text helpers
# ----------------------------------------------------------------------------

def test_split_sentences_keeps_abbreviations_together():
    text = "See p. 12 and Fig. 3 of Smith et al. 2020. A second sentence follows. 1. Not a split"
    parts = [text[a:b] for a, b in ac.split_sentences(text)]
    assert parts[0] == "See p. 12 and Fig. 3 of Smith et al. 2020."
    assert parts[1] == "A second sentence follows."
    assert len(parts) == 3


def test_stem_and_tokens():
    assert ac.stem("polarization") == ac.stem("polarized") == ac.stem("polarizes")
    assert ac.stem("studies") == "study"
    toks = ac.tokens("Deposit withdrawals rose (doi 10.1000/x.1) after [[some-note]] posts.")
    assert "deposit" in toks and "deposit_withdraw" in toks
    assert not any("some" in t or "10" in t for t in toks)     # links and DOIs are stripped


def test_index_cosine_and_minimum_shared_words():
    chunks = [ac.Chunk(item="a", file="f", line=1, section="", text="hourly deposit withdrawals at banks"),
              ac.Chunk(item="b", file="f", line=2, section="", text="hostile replies under a ranked feed"),
              ac.Chunk(item="c", file="f", line=3, section="", text="deposit insurance law")]
    index = ac.Index(chunks)
    q = index.query_vector([("hourly deposit withdrawals at banks", 1.0)])
    scores = index.scores(q)
    assert scores[0] == pytest.approx(1.0)
    assert 1 not in scores                      # no shared word
    assert 2 not in scores                      # one shared word is not enough
    assert 2 in index.scores(q, min_words=1)


# ----------------------------------------------------------------------------
# Triggers and kinds
# ----------------------------------------------------------------------------

@pytest.mark.parametrize("sentence,tag", [
    ("The effect is untested.", "untested"),
    ("It has not yet been tested on phones.", "not-tested"),
    ("No direct test was found.", "no-test"),
    ("No randomized experiment exists.", "no-study"),
    ("There is no evidence on this point.", "no-evidence"),
    ("The result was never replicated.", "no-replication"),
    ("None found.", "none-found"),
    ("No published critique or reply was found.", "no-critique"),
    ("No erratum is listed.", "no-correction"),
    ("No retraction found.", "no-retraction"),
    ("The size of the effect is not known.", "unknown"),
    ("Turnout was not measured.", "not-measured"),
    ("The data have not been released.", "has-not-been"),
    ("That question remains open.", "remains-open"),
    ("No source dates the event.", "no-record"),
    ("The library holds no trial of this.", "library-holds-no"),
    ("The study has no note yet.", "no-note"),
    ("It cannot be cited here.", "cannot-cite"),
])
def test_triggers(sentence, tag):
    assert tag in {t[0] for t in ac.find_triggers(sentence)}


def test_validator_phrases_are_covered():
    # Everything the validator's ABSENCE_RE catches is also a statement here.
    for phrase in ("not established", "not documented", "nothing in the library", "no document"):
        assert ac.find_triggers(f"That is {phrase} so far.")


def test_bin_name_is_not_a_trigger():
    assert not ac.find_triggers("See Unknown, Bank runs.")
    assert ac.find_triggers("Unknown: how many depositors left.")
    assert ac.find_triggers("The cause is unknown.")


@pytest.mark.parametrize("sentence,in_library,section,kind", [
    ("No retraction found.", True, "Replication and critique", "bibliographic"),
    ("No retraction on the record.", True, "Replication and critique", "bibliographic"),
    ("No replication was found.", True, "Replication and critique", "critique-absence"),
    ("No replication was found.", False, "Evidence", "substantive"),
    ("The paper has no source note yet.", False, "", "no-note"),
    ("The paper gives no evidence on turnout.", True, "Key findings", "source-scope"),
    ("The abstract gives no effect size.", True, "Key findings", ""),       # not an absence claim
    ("The study found no evidence of a squeeze.", False, "", "source-scope"),
    ("No return figures were read on an opened page.", True, "Method", "source-scope"),
    ("No study links posts to withdrawals.", False, "", "substantive"),
    ("No study in the library has data on this.", False, "", "substantive"),
    ("Whether it holds on phones is untested.", False, "", "substantive"),
])
def test_sentence_kinds(sentence, in_library, section, kind):
    assert ac.sentence_kind(sentence, in_library, section) == kind


# ----------------------------------------------------------------------------
# Statement extraction, live against record
# ----------------------------------------------------------------------------

def test_scope_of_the_scan(loaded):
    _, _, statements, _, _ = loaded
    files = {s.file for s in statements}
    assert "work/notes.md" not in files
    assert "INDEX.md" not in files
    assert "CROWD_MIND_PROMPT.md" not in files
    assert "frontier/frontier-theme.md" in files


def test_statement_fields(loaded):
    _, _, statements, _, _ = loaded
    s = by_sentence(statements, "is untested (searched", "frontier/frontier-theme.md")
    assert s.heading == "Notes" and s.cls == "live" and s.kind == "substantive"
    assert s.before == "See Unknown, Bank runs." and s.after == ""
    assert s.line == FILES["frontier/frontier-theme.md"].splitlines().index(
        "Whether chat groups speed a run is untested (searched: OpenAlex 2026-12-01, no study found).") + 1
    ids = [x.id for x in statements]
    assert len(ids) == len(set(ids)) and ids == sorted(ids)


def test_frontmatter_is_read_only_for_claim_and_unverified_reason(loaded, repo):
    _, _, statements, _, _ = loaded
    fm = [s for s in statements if s.where == "frontmatter"]
    assert {s.heading for s in fm} == {"frontmatter: claim", "frontmatter: unverified_reason"}
    assert all(s.cls == "live" for s in fm)
    with ac.repo_root(repo):
        more = ac.extract_statements(ac.load_docs(), include_frontmatter=True)
    rec = [s for s in more if s.record_kind == "frontmatter-review"]
    assert any("No study was found in the first pass" in s.sentence for s in rec)
    assert all(s.cls == "record" for s in rec)


def test_live_against_record(loaded):
    _, _, statements, _, _ = loaded
    theme = "frontier/frontier-theme.md"
    assert by_sentence(statements, "OpenAlex, 2026-12-01", theme).record_kind == "searched-section"
    assert by_sentence(statements, "The old line said", theme).record_kind == "quoted"
    assert by_sentence(statements, "the library holds no test", theme).record_kind == "legend"
    assert by_sentence(statements, "No study was found in the library", "DECISIONS.md").record_kind == "log-file"
    assert by_sentence(statements, "must name the search", "README.md").record_kind == "rule-text"
    for s in statements:
        assert (s.cls == "record") == bool(s.record_kind)
    # A live claim that ends in a (searched: ...) bracket stays live; the phrase inside
    # the bracket does not make a second statement.
    s = by_sentence(statements, "is untested (searched", theme)
    assert s.cls == "live" and s.tags == ["untested"]


def test_unknown_bin_takes_one_statement_per_bullet(loaded):
    _, _, statements, _, _ = loaded
    bins = [s for s in statements if s.kind == "unknown-bin"]
    assert [s.sentence for s in bins] == ["**Bank runs.**", "**Feeds.**"]
    assert "sub-bullet" in bins[0].paragraph          # the sub-bullet is folded in
    assert all(s.cls == "live" and s.heading == "Unknown" for s in bins)
    assert not [s for s in statements if "sub-bullet" in s.sentence]


# ----------------------------------------------------------------------------
# Identifiers and the evidence index
# ----------------------------------------------------------------------------

def test_find_ids():
    text = ("See doi 10.1234/abc.def-5. and https://doi.org/10.2139/ssrn.4365063, arXiv 2512.01991v2, "
            "PMC6955293, PMID 38840016, OpenAlex W3117097858 and NBER w34807 (10.1016/s0022-1031(03)00096-0).")
    keys = {k for k, _, _ in ac.find_ids(text)}
    assert keys == {"doi:10.1234/abc.def-5", "ssrn:4365063", "arxiv:2512.01991", "pmc:6955293",
                    "pmid:38840016", "openalex:w3117097858", "doi:10.3386/w34807",
                    "doi:10.1016/s0022-1031(03)00096-0"}
    assert ac.doi_key("10.48550/arxiv.2512.01991") == "arxiv:2512.01991"


def test_find_author_years():
    text = ("Smith (2020) and Jones and Brown 2021 agree; Lee et al. 2019 does not. "
            "van Bruchem and colleagues 2023 add CCTV. In March 2020 the feed changed. Komlos 2023 too.")
    got = {(y["surname"], y["year"], y["strong"]) for y in ac.find_author_years(text)}
    assert ("smith", "2020", True) in got
    assert ("jones", "2021", True) in got
    assert ("lee", "2019", True) in got
    assert ("van-bruchem", "2023", True) in got
    assert ("komlos", "2023", False) in got
    assert not any(s == "march" for s, _, _ in got)


def test_evidence_index_kinds(loaded):
    _, lib, _, items, info = loaded
    # Library notes, with sentence chunks from the listed sections only.
    delta = items["note:delta-2024-bank-run-chatter"]
    assert delta.kind == "note" and "doi:10.1000/delta.2024" in delta.ids
    assert {c.section for c in delta.chunks} <= {"title", "Thesis", "Method", "Key findings",
                                                 "Replication and critique"}
    assert not any("No retraction found" in c.text for c in delta.chunks)     # boilerplate is dropped
    # A study named by DOI in note text, with its author-year folded in.
    eps = items["study:doi:10.5555/epsilon.2023"]
    assert eps.kind == "mention" and "ay:epsilon-2023" in eps.ids
    assert eps.chunks[0].file == "library/bench/delta-2024-bank-run-chatter.md"
    # arXiv-only and author-year-only mentions.
    assert items["study:arxiv:2501.01234"].kind == "mention"
    theta = items["study:ay:theta-2021"]
    assert theta.kind == "mention" and theta.strong
    # HANDOFF section 5 requests, W40 and W57.
    reqs = [i for i in items.values() if i.kind == "request"]
    assert {i.meta["handoff"] for i in reqs} == {"librarian-request", "outside-study-W40",
                                                 "outside-study-W57"}
    assert any(i.meta.get("target") == "frontier-theme" for i in reqs)
    assert any(i.meta.get("target") == "some-case" for i in reqs)
    assert not any("W41" in c.text or "W39" in c.text for i in reqs for c in i.chunks)
    assert items["study:doi:10.7777/eta.2025"].in_handoff
    assert items["study:doi:10.8888/lambda.2023"].in_handoff
    # An id that belongs to a library note is not an unlinked study; it is kept for check 1.
    assert "study:doi:10.1000/delta.2024" not in items
    assert any(r["key"] == "doi:10.1000/delta.2024" and r["file"] == "frontier/frontier-theme.md"
               for r in info["resolved"])
    assert lib.by_ay[("delta", "2024")] == {"delta-2024-bank-run-chatter"}


# ----------------------------------------------------------------------------
# Pairing
# ----------------------------------------------------------------------------

def test_pairing_finds_the_recorded_studies(loaded):
    docs, _, statements, items, _ = loaded
    ac.pair_statements(statements, items, docs, threshold=0.05)
    s = by_sentence(statements, "**Bank runs.**")
    got = {c["item"]: c for c in s.candidates}
    note_c = got["note:delta-2024-bank-run-chatter"]
    assert note_c["kind"] == "note" and note_c["other_file"] and not note_c["file_cites"]
    assert note_c["evidence_type"] == "primary-study"
    theta = got["study:ay:theta-2021"]
    assert theta["kind"] == "mention" and theta["file"] == "library/bench/delta-2024-bank-run-chatter.md"
    assert theta["other_file"] and not theta["file_cites"]
    claim = by_sentence(statements, "No study has tested whether depositor chat groups")
    assert "study:arxiv:2501.01234" in {c["item"] for c in claim.candidates}
    assert s.candidates == sorted(s.candidates, key=lambda c: -c["score"])
    assert len(s.candidates) <= ac.DEFAULT_TOP
    assert all(c["shared"] for c in s.candidates)


def test_a_candidate_the_paragraph_cites_is_not_a_hit(loaded):
    docs, _, statements, items, _ = loaded
    ac.pair_statements(statements, items, docs, threshold=0.05)
    s = by_sentence(statements, "**Feeds.**")
    assert "note:alpha-2020-feed-ranking-trial" not in {c["item"] for c in s.candidates}
    assert s.n_paragraph_cited >= 1
    # The replication of that trial is not cited in the paragraph, so it is a hit.
    assert "note:beta-2022-ranking-replication" in {c["item"] for c in s.candidates}


def test_unpaired_kinds_and_self_pairs(loaded):
    docs, _, statements, items, _ = loaded
    ac.pair_statements(statements, items, docs, threshold=0.01)
    for s in statements:
        if s.kind in ac.UNPAIRED_KINDS:
            assert not s.paired and not s.candidates
        slug = Path(s.file).stem
        assert f"note:{slug}" not in {c["item"] for c in s.candidates}
    card = by_sentence(statements, "No replication, meta-analysis", "map/7-media-digital-crowds/ai/synthetic-card.md")
    assert card.kind == "substantive" and card.paired
    marks = {c["item"]: c for c in card.candidates}
    if "note:delta-2024-bank-run-chatter" in marks:       # the card's own source
        assert marks["note:delta-2024-bank-run-chatter"]["file_cites"]


def test_own_request_is_not_fresh(loaded):
    docs, _, statements, items, _ = loaded
    ac.pair_statements(statements, items, docs, threshold=0.01)
    s = by_sentence(statements, "**Bank runs.**")
    own = [c for c in s.candidates if c["kind"] == "request" and "HANDOFF.md" in c["file"]
           and c["paragraph_links_file"]]
    for c in own:
        assert not ac.is_fresh(c)


# ----------------------------------------------------------------------------
# Exact checks
# ----------------------------------------------------------------------------

def test_exact_no_note_but_note_exists(loaded):
    docs, lib, _, _, info = loaded
    hits, cut = ac.check_no_note(docs, lib, info["resolved"])
    live = [h for h in hits if h["cls"] == "live"]
    by_id = [h for h in live if h["match"] == "id"]
    assert {h["file"] for h in by_id} == {"frontier/frontier-theme.md"}
    assert by_id[0]["note"] == "delta-2024-bank-run-chatter"
    assert by_id[0]["matched"] == "doi:10.1000/delta.2024"
    by_name = [h for h in live if h["match"] == "author-year"]
    assert by_name and by_name[0]["note"] == "delta-2024-bank-run-chatter"
    assert by_name[0]["title_overlap"] >= 2
    # Records: the frontmatter review line and the HANDOFF W57 line.
    rec = {(h["file"], h["record_kind"]) for h in hits if h["cls"] == "record"}
    assert ("library/bench/kappa-2021-unverified-report.md", "frontmatter-review") in rec
    assert ("HANDOFF.md", "log-file") in rec
    assert all(h["check"] == "no-note-but-note-exists" for h in hits)


def test_exact_no_note_skips_a_line_that_links_the_note(repo):
    (repo / "frontier" / "linked.md").write_text(
        "---\nid: linked\ntype: note\ntitle: Linked\n---\n"
        "The study has since received a note, [[delta-2024-bank-run-chatter]] "
        "(doi 10.1000/delta.2024); it was first listed with no note.\n", encoding="utf-8")
    with ac.repo_root(repo):
        docs = ac.load_docs()
        lib = ac.Library(docs)
        _, info = ac.build_evidence(docs, lib)
        hits, cut = ac.check_no_note(docs, lib, info["resolved"])
    assert not [h for h in hits if h["file"] == "frontier/linked.md"]
    assert cut["note-linked-in-window"] >= 1


def test_exact_no_critique_but_critique_linked(loaded):
    docs, lib, statements, _, info = loaded
    hits, cut = ac.check_no_critique(statements, docs, lib, info["resolved"])
    assert len(hits) == 1
    h = hits[0]
    assert h["x"] == "alpha-2020-feed-ranking-trial" and h["y"] == "beta-2022-ranking-replication"
    assert h["kind_match"] and h["tier"] == "contradicted" and h["via"] == "wikilink"
    assert "replicat" in h["y_words"] and h["strength"] == "directed"       # "failed replication"
    assert set(h["x_says_none_of"]) == {"no-replication", "no-retraction"}
    assert cut == {"y-older-than-x": 1}                                     # the 2019 essay


def test_exact_no_critique_cut_when_x_already_names_y(repo):
    p = repo / "library/bench/alpha-2020-feed-ranking-trial.md"
    p.write_text(p.read_text(encoding="utf-8").replace(
        "No replication was found.",
        "No replication was found before 2022; see [[beta-2022-ranking-replication]]."),
        encoding="utf-8")
    with ac.repo_root(repo):
        docs = ac.load_docs()
        lib = ac.Library(docs)
        statements = ac.extract_statements(docs)
        _, info = ac.build_evidence(docs, lib)
        hits, cut = ac.check_no_critique(statements, docs, lib, info["resolved"])
    assert not hits and cut["x-already-links-y"] == 1


@pytest.mark.parametrize("citer", ["[[beta-2022-ranking-replication]]", "`[[beta-2022-ranking-replication]]`"])
def test_generated_cited_by_line_is_not_read_as_the_note_naming_its_critic(repo, citer):
    """tools/dependents.py writes the citers of a note into the note. That line must not
    count as X linking or naming Y, or every no-critique hit would be cut."""
    p = repo / "library/bench/alpha-2020-feed-ranking-trial.md"
    text = p.read_text(encoding="utf-8")
    line = f"Cited by (generated by tools/dependents.py from the repo's links): other notes: {citer}."
    assert "None yet." in text
    p.write_text(text.replace("None yet.", line + "\n\nSee also the hostility theme."), encoding="utf-8")
    with ac.repo_root(repo):
        docs = ac.load_docs()
        lib = ac.Library(docs)
        statements = ac.extract_statements(docs)
        _, info = ac.build_evidence(docs, lib)
        hits, cut = ac.check_no_critique(statements, docs, lib, info["resolved"])
    x = next(d for d in docs if d.slug == "alpha-2020-feed-ranking-trial")
    assert "beta-2022-ranking-replication" not in x.links and "beta-2022" not in x.body
    assert not any("generated by tools/dependents.py" in para.text for para in x.paras)
    kept = next(para for para in x.paras if "hostility theme" in para.text)
    assert kept.line == text.split("\n").index("None yet.") + 3      # line numbers are unchanged
    assert [h["x"] for h in hits] == ["alpha-2020-feed-ranking-trial"]
    assert "x-already-links-y" not in cut


def test_blank_dependents_lines_keeps_every_other_line():
    text = "a\n  Cited by (generated by tools/dependents.py from the repo's links): no file yet.\nb\n"
    assert ac.blank_dependents_lines(text) == "a\n\nb\n"
    assert ac.blank_dependents_lines("Cited by, as of 2026-12-19: [[x]].\n") == "Cited by, as of 2026-12-19: [[x]].\n"


def test_exact_untested_but_tested(loaded):
    docs, lib, statements, items, _ = loaded
    index = ac.pair_statements(statements, items, docs, threshold=0.05)
    hits, info = ac.check_untested(docs, lib, items, index, design_threshold=0.05)
    assert info["units"] == 3 and info["units_with_tested_section"] == 1
    hyp = [h for h in hits if h["unit"] == "hypothesis-ranking-hostility"]
    own = [h for h in hyp if h["signal"] == "own-text"]
    assert [h["sentence"] for h in own] == [
        "The claim was tested directly in one trial ([[alpha-2020-feed-ranking-trial]])."]
    linked = [h for h in hyp if h["signal"] == "note-links-unit"]
    assert linked and linked[0]["note"] == "beta-2022-ranking-replication"
    assert linked[0]["unit_cites_note"] is False
    design = [h for h in hyp if h["signal"] == "cited-note-design"]
    assert design and design[0]["note"] == "alpha-2020-feed-ranking-trial"
    assert design[0]["note_section"] in ("Method", "Thesis", "Key findings")
    kinds = {h["unit_kind"] for h in hits}
    assert "frontier-hypothesis" in kinds
    assert {u[1] for u in ac.hypothesis_units(docs)} == {"frontier-hypothesis", "hypothesis-card",
                                                         "hypothesis-claim"}


# ----------------------------------------------------------------------------
# Whole run and report
# ----------------------------------------------------------------------------

def test_run_counts_are_consistent(repo):
    before = validate.ROOT
    result = ac.run(root=repo, threshold=0.05, strong=0.08)
    assert validate.ROOT == before                       # the shared root is restored
    c = result["counts"]
    assert c["live"] + c["record"] == c["statements"] == len(result["statements"])
    assert sum(v.get("live", 0) + v.get("record", 0) for v in c["by_folder"].values()) == c["statements"]
    assert c["by_folder"]["(root)"] == {"record": c["by_folder"]["(root)"]["record"]}
    sim = c["similarity"]
    assert sim["live_with_candidate"] + sim["live_without_candidate"] == sim["live_paired"]
    assert c["exact"]["no-critique-but-critique-linked"]["contradicted"] == 1
    assert c["exact"]["no-note-but-note-exists"]["live"] >= 2
    assert c["triage"]["unknown_bin_with_candidate"] == 2
    ids = [h["id"] for h in result["exact"]]
    assert len(ids) == len(set(ids)) and all(i.startswith("X") for i in ids)


def test_run_is_deterministic(repo):
    a = ac.run(root=repo, threshold=0.05)
    b = ac.run(root=repo, threshold=0.05)
    assert [s.public() for s in a["statements"]] == [s.public() for s in b["statements"]]
    assert a["exact"] == b["exact"]


def test_report_files(repo, capsys):
    rc = ac.main(["--root", str(repo), "--report", "work/absence-report", "--threshold", "0.05",
                  "--strong", "0.08", "--calibrate"])
    assert rc == 0
    md = (repo / "work/absence-report.md").read_text(encoding="utf-8")
    data = json.loads((repo / "work/absence-report.json").read_text(encoding="utf-8"))
    head = md.splitlines()[:6]
    assert head[0] == "# Absence-claim check"
    assert head[2].startswith("- Date: ") and head[3].startswith("- Command: `python3 tools/absence_check.py")
    assert head[4].startswith("- Counts: ")
    for title in ("## 1. Exact check", "## 2. Exact check", "## 3. Exact check",
                  "## 4. Unknown-bin items", "## 5a.", "## 5b.", "## 7."):
        assert title in md
    assert "[[" not in md                                 # no wikilink, so no broken link for the validator
    assert "[[alpha-2020-feed-ranking-trial]]" in (repo / "work/absence-report.json").read_text(encoding="utf-8")
    assert data["counts"]["statements"] == len(data["statements"])
    assert {s["cls"] for s in data["statements"]} == {"live", "record"}
    assert data["calibration"]["thresholds"]
    listed = set(data["triage"]["unknown_bin"])
    assert listed and listed <= {s["id"] for s in data["statements"]}
    for x in data["exact"]:
        assert x["id"] in md or x["cls"] == "record" or x["check"] != "no-note-but-note-exists"
    # The report quotes the repo's own lines; it stores no file outside the report pair.
    assert sorted(p.name for p in (repo / "work").iterdir()) == [
        "absence-report.json", "absence-report.md", "notes.md"]
    assert "absence_check:" in capsys.readouterr().out
