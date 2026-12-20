"""Tests for tools/wording_check.py.

Every text here is synthetic and written for the tests. No test uses the network:
the fetcher's opener is replaced by a fake, or the tool runs with --offline on a
cache built in tmp_path.
"""
from __future__ import annotations

import json
import sys
import urllib.error
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import wording_check as wc  # noqa: E402

ABSTRACT = ("We followed nine hundred riders on a harbour ferry for six weeks and counted how "
            "often each rider copied the seat choice of the rider ahead. Copying rose when the "
            "deck was crowded and fell when the weather was calm.")
TITLE = "Seat Copying Among Riders of a Harbour Ferry"


def src(text, kind="abstract", url="https://example.org/a", ref_zone=None):
    return wc.SourceText(kind, "test", url, text, ref_zone)


def note_file(body, extra_fm="", title=TITLE):
    return (
        "---\n"
        "id: tester-2020-ferry\n"
        "type: source-note\n"
        f'title: "{title}"\n'
        'authors: ["Tester, Ada", "Sample, Ben"]\n'
        "year: 2020\n"
        'venue: "Journal of Invented Results"\n'
        "doi_or_url: 10.9999/ferry.2020\n"
        "verified: true\n"
        "verified_via: https://api.openalex.org/works/doi:10.9999/ferry.2020\n"
        "status: verified\n"
        f"{extra_fm}"
        "---\n"
        f"{body}"
    )


def runs_of(text, source, min_run=7, **kw):
    return wc.check_text(wc.read_note_text(text), [src(source, **kw)], [TITLE], min_run)


# ------------------------------------------------------------------ tokens

def test_tokenize_lowercases_and_splits_on_non_alphanumerics():
    assert wc.tokenize("Crowd-size: 1,200 people (n=45)!") == \
        ["crowd", "size", "1", "200", "people", "n", "45"]


def test_tokenize_folds_accents_ligatures_and_underscores():
    assert wc.tokenize("Na\u00efve \ufb01eld_notes caf\u00e9") == ["naive", "field", "notes", "cafe"]


def test_surface_tokens_keep_case():
    assert wc.surface_tokens("Seoul on 29 October") == ["Seoul", "on", "29", "October"]


def test_rebuild_abstract_places_each_word_at_its_positions():
    inv = {"the": [0, 3], "crowd": [1], "followed": [2], "leader": [4]}
    assert wc.rebuild_abstract(inv) == "the crowd followed the leader"
    assert wc.rebuild_abstract(None) == ""
    assert wc.rebuild_abstract({}) == ""


def test_strip_tags_removes_jats_markup():
    assert wc.strip_tags("<jats:p>Riders <jats:italic>copied</jats:italic> seats &amp; rows.</jats:p>") == \
        "Riders copied seats & rows."


# ------------------------------------------------------------ quote removal

def test_quotes_are_removed_and_collected():
    nt = wc.read_note_text('The paper calls this "a quiet kind of herding" and moves on.\n')
    assert nt.tokens == ["the", "paper", "calls", "this", None, "and", "moves", "on"]
    assert [q.tokens for q in nt.quotes] == [["a", "quiet", "kind", "of", "herding"]]


def test_curly_and_single_quotes_are_removed():
    nt = wc.read_note_text(
        "First \u201cseat choice spreads\u201d then \u2018deck was full\u2019 then 'calm days differ' end.\n")
    assert [t for t in nt.tokens if t] == ["first", "then", "then", "end"]
    assert [" ".join(q.tokens) for q in nt.quotes] == \
        ["seat choice spreads", "deck was full", "calm days differ"]


def test_apostrophes_are_not_quotes():
    nt = wc.read_note_text("The riders' choices and the study's limits don't match.\n")
    assert nt.quotes == []
    assert "riders" in nt.tokens and "limits" in nt.tokens


def test_a_removed_quote_breaks_a_run():
    # Without the quote the words on both sides would form a 7-token run with the source.
    source = "alpha beta gamma delta epsilon zeta eta theta"
    text = 'alpha beta gamma delta "omitted words here" epsilon zeta eta theta\n'
    assert runs_of(text, source)["hits"] == []


def test_urls_dois_and_wikilinks_break_runs_and_add_no_tokens():
    nt = wc.read_note_text("See https://example.org/riders-on-a-harbour-ferry and doi:10.9999/ferry.2020 "
                           "and [[tester-2020-ferry]] here.\n")
    assert [t for t in nt.tokens if t] == ["see", "and", "and", "here"]
    assert nt.tokens.count(None) == 3


# --------------------------------------------------------------- note scope

def test_exempt_frontmatter_fields_are_not_read():
    # The title holds a 7-token run of the "source"; it must not be reported.
    source = "seat copying among riders of a harbour ferry"
    out = runs_of(note_file("## Thesis\nOwn words only.\n"), source)
    assert out["hits"] == [] and out["exempt"] == []
    nt = wc.read_note_text(note_file("## Thesis\nOwn words only.\n"))
    assert "invented" not in nt.tokens      # venue
    assert "ada" not in nt.tokens           # authors
    assert "9999" not in nt.tokens          # doi_or_url and verified_via
    assert "verified" in nt.tokens          # the other fields are read


def test_frontmatter_change_record_is_checked_with_line_and_section():
    fm = ("review:\n"
          "  verdict: minor\n"
          "  checks:\n"
          "    - \"Counts match: each rider copied the seat choice of the rider ahead, as stated.\"\n")
    out = runs_of(note_file("## Thesis\nOwn words only.\n", extra_fm=fm), ABSTRACT)
    assert len(out["hits"]) == 1
    hit = out["hits"][0]
    assert hit["run"] == "each rider copied the seat choice of the rider ahead"
    assert hit["section"] == "frontmatter: review > checks"
    assert hit["line"] == 15
    assert hit["class"] == "prose"


def test_yaml_single_quoted_record_with_inner_quote_goes_to_the_quote_list():
    fm = ("recheck:\n"
          "  reasons:\n"
          "  - 'Key findings repeats ''copying rose when the deck was crowded'' from the abstract.'\n")
    nt = wc.read_note_text(note_file("## Thesis\nOwn words.\n", extra_fm=fm))
    assert [" ".join(q.tokens) for q in nt.quotes] == ["copying rose when the deck was crowded"]
    assert nt.quotes[0].section == "frontmatter: recheck > reasons"


def test_body_hit_reports_line_and_heading():
    body = ("## Thesis\nOwn words here.\n\n## Key findings\n"
            "- The team counted how often each rider copied the seat choice in front.\n")
    out = runs_of(note_file(body), ABSTRACT)
    assert [h["run"] for h in out["hits"]] == ["counted how often each rider copied the seat choice"]
    assert out["hits"][0]["section"] == "body: Key findings"
    assert out["hits"][0]["line"] == 17
    assert out["hits"][0]["matched"][0]["text"] == "abstract"


def test_multi_line_frontmatter_value_gets_the_line_of_its_words():
    fm = ("notes_long: >\n"
          "  first line of filler words only\n"
          "  then each rider copied the seat choice of the rider ahead again\n")
    out = runs_of(note_file("## Thesis\nOwn.\n", extra_fm=fm), ABSTRACT)
    assert out["hits"][0]["line"] == 14


# ------------------------------------------------------------- run finder

def test_maximal_run_is_reported_once_at_full_length():
    source = "one two three four five six seven eight nine ten eleven"
    tokens = wc.tokenize("zero two three four five six seven eight nine ten twelve")
    runs = wc.find_runs(tokens, wc.SourceIndex(source), 7)
    assert [(i, j) for i, j, _ in runs] == [(1, 9)]      # nine tokens, one run


def test_runs_below_the_minimum_are_not_reported():
    source = "one two three four five six seven eight"
    tokens = wc.tokenize("x one two three four five six y")
    assert wc.find_runs(tokens, wc.SourceIndex(source), 7) == []
    assert [(i, j) for i, j, _ in wc.find_runs(tokens, wc.SourceIndex(source), 6)] == [(1, 6)]


def test_two_separate_runs_and_overlapping_runs():
    source = ("a1 a2 a3 a4 a5 a6 a7 filler b1 b2 b3 b4 b5 b6 b7 filler "
              "c1 c2 c3 c4 c5 c6 c7 c8 filler c3 c4 c5 c6 c7 c8 c9 c10")
    tokens = wc.tokenize("a1 a2 a3 a4 a5 a6 a7 mine b1 b2 b3 b4 b5 b6 b7 mine "
                         "c1 c2 c3 c4 c5 c6 c7 c8 c9 c10")
    runs = [(i, j) for i, j, _ in wc.find_runs(tokens, wc.SourceIndex(source), 7)]
    assert runs == [(0, 6), (8, 14), (16, 23), (18, 25)]


def test_a_break_stops_a_run():
    source = "one two three four five six seven eight"
    tokens = ["one", "two", "three", "four", wc.BREAK, "five", "six", "seven", "eight"]
    assert wc.find_runs(tokens, wc.SourceIndex(source), 7) == []


def test_run_must_start_and_end_on_source_word_boundaries():
    # "at" is the tail of "boat" and "in" the head of "inside": neither completes a run.
    source = "boat one two three four five inside"
    assert wc.find_runs(wc.tokenize("at one two three four five in"), wc.SourceIndex(source), 7) == []
    assert len(wc.find_runs(wc.tokenize("boat one two three four five inside"),
                            wc.SourceIndex(source), 7)) == 1


def test_paragraph_wrapped_over_lines_is_still_one_run():
    body = "## Thesis\nThey counted how often each rider\ncopied the seat choice of the rider ahead.\n"
    out = runs_of(note_file(body), ABSTRACT)
    assert out["hits"][0]["tokens"] == 13


# --------------------------------------------- line breaks, hyphens, PDF text

def test_run_broken_by_a_line_break_in_the_source_is_found():
    source = "counted how often each rider\ncopied the seat\nchoice of the rider ahead"
    out = runs_of("counted how often each rider copied the seat choice\n", source, kind="fulltext")
    assert out["hits"][0]["tokens"] == 9
    assert out["hits"][0]["found_by"] == "tokens"


def test_end_of_line_hyphenation_is_undone():
    assert wc.join_pdf_lines("the cross-\nwalk was crowd-\ned at noon") == \
        "the crosswalk was crowded at noon"
    source = "pedestrians at the cross-\nwalk waited longer when the crowd-\ning was heavy and loud"
    note = "Pedestrians at the crosswalk waited longer when the crowding was heavy.\n"
    out = runs_of(note, source, kind="fulltext")
    assert out["hits"][0]["run"] == "pedestrians at the crosswalk waited longer when the crowding was heavy"
    assert out["hits"][0]["found_by"] == "tokens"   # visible once the hyphenation is undone


def test_hyphen_inside_a_word_is_found_only_by_the_compact_copy():
    source = "the non-linear threshold model fits the riot data well enough"
    note = "The nonlinear threshold model fits the riot data well.\n"
    out = runs_of(note, source, kind="fulltext")
    assert out["hits"][0]["tokens"] == 9
    assert out["hits"][0]["found_by"] == "compact"


def test_pdf_page_report_lists_pages_without_a_text_layer():
    page = "A page of ordinary words that fills more than eighty characters of text layer, easily. "
    raw = page * 3 + "\f" + "  \n 3 \n" + "\f" + page * 2 + "\f" + "\f"
    assert wc.pdf_page_report(raw) == (4, [2, 4])


def test_text_without_word_spaces_switches_to_loose_boundaries():
    words = "counted how often each rider copied the seat choice of the rider ahead".split()
    glued = "".join(words * 60)                    # a text layer with no spaces at all
    idx = wc.SourceIndex(" ".join([glued[i:i + 40] for i in range(0, len(glued), 40)]))
    assert idx.loose
    assert wc.find_runs(wc.tokenize("how often each rider copied the seat choice"), idx, 7)


# -------------------------------------------------------- exemption classes

def test_class_title():
    source = f"{TITLE}. Ada Tester. " + ABSTRACT
    out = runs_of("The note restates seat copying among riders of a harbour ferry here.\n",
                  source, kind="fulltext")
    assert out["hits"] == []
    assert [e["class"] for e in out["exempt"]] == ["title"]


def test_class_numbers():
    source = "The effect was d = 0.42, 95% CI 0.31 to 0.53, n = 1 204, p = 0.003 overall."
    out = runs_of("Reported d = 0.42, 95% CI 0.31 to 0.53, n = 1 204 in all.\n", source)
    assert out["hits"] == []
    assert [e["class"] for e in out["exempt"]] == ["numbers"]


def test_class_names_list_of_people_and_institutions():
    source = "Ada Tester, Ben Sample, Cora Mock and Dan Fixture of the University of Northport wrote it."
    out = runs_of("Authors: Ada Tester, Ben Sample, Cora Mock and Dan Fixture of the University "
                  "of Northport.\n", source, kind="fulltext")
    assert out["hits"] == []
    assert [e["class"] for e in out["exempt"]] == ["names"]


def test_class_names_place_and_date():
    source = "The crush took place in Northport on 14 March 2019 near the East Gate."
    out = runs_of("It happened in Northport on 14 March 2019 near the East Gate.\n", source)
    assert out["hits"] == []
    assert [e["class"] for e in out["exempt"]] == ["names"]


def test_class_names_product_list_with_version_numbers():
    source = "We ran Alpha 4o, Beta 3.5 Sonnet and Gamma 1.5 Pro on the task."
    out = runs_of("Models: Alpha 4o, Beta 3.5 Sonnet and Gamma 1.5 Pro.\n", source)
    assert out["hits"] == [] and [e["class"] for e in out["exempt"]] == ["names"]


def test_a_number_with_a_few_capitalised_words_is_prose_not_names():
    source = "We surveyed 1,239 Northport and Southport Ferry riders who agreed to take part."
    out = runs_of("A sample of 1,239 Northport and Southport Ferry riders who agreed.\n", source)
    assert [h["class"] for h in out["hits"]] == ["prose"]


def test_class_reference_only_when_every_occurrence_is_in_the_reference_list():
    cited = "queues that form before the gates open at dawn"
    main = "Body text about riders and decks. " * 40
    text = main + "\nReferences\n" + f"Mock, C. (2011). {cited.capitalize()}. Journal of Lines, 4, 1-9.\n"
    zone = wc.find_reference_zone(text)
    assert zone is not None
    note = f"A later critique cites Mock on {cited} as a rival view.\n"
    out = runs_of(note, text, kind="fulltext", ref_zone=zone)
    assert out["hits"] == [] and [e["class"] for e in out["exempt"]] == ["reference"]
    # The same words in the body text are prose.
    text2 = main + f"We study {cited} here. " + "\nReferences\n" + f"Mock, C. (2011). {cited}.\n"
    out2 = runs_of(note, text2, kind="fulltext", ref_zone=wc.find_reference_zone(text2))
    assert [h["class"] for h in out2["hits"]] == ["prose"]


def test_class_prose_is_the_default_and_a_run_in_both_texts_is_reported_once():
    full = "Introduction. " + ABSTRACT + " More text follows."
    nt = wc.read_note_text("They counted how often each rider copied the seat choice ahead.\n")
    out = wc.check_text(nt, [src(ABSTRACT), src(full, kind="fulltext", url="https://example.org/f")],
                        [TITLE])
    assert len(out["hits"]) == 1
    assert sorted(m["text"] for m in out["hits"][0]["matched"]) == ["abstract", "fulltext"]


def test_reported_run_is_cut_to_fourteen_tokens():
    words = [f"w{i}" for i in range(30)]
    shown = wc.display(words)
    assert shown.startswith("w0 w1") and shown.endswith("[+16 tokens]")
    assert len(shown.split(" ... ")[0].split()) == 14


# ------------------------------------------------------------------ quote rule

def test_one_short_matched_quote_is_allowed():
    out = runs_of('The authors write "copying rose when the deck was crowded" once.\n', ABSTRACT)
    assert out["hits"] == [] and out["quote_rule"] == []
    assert out["quotes"][0]["words"] == 7


def test_two_matched_quotes_break_the_rule():
    out = runs_of('It says "copying rose when the deck was crowded" and "fell when the weather '
                  'was calm" too.\n', ABSTRACT)
    assert out["hits"] == []
    assert len(out["quote_rule"]) == 1 and "2 distinct" in out["quote_rule"][0]


def test_same_quote_twice_counts_once():
    out = runs_of('First "copying rose when the deck was crowded". Again: "copying rose when the '
                  'deck was crowded".\n', ABSTRACT)
    assert out["quote_rule"] == []


def test_matched_quote_of_fifteen_words_breaks_the_rule():
    out = runs_of('Quote: "counted how often each rider copied the seat choice of the rider ahead. '
                  'Copying rose when".\n', ABSTRACT)
    assert any("15 or more" in r for r in out["quote_rule"])
    assert out["quote_rule_body"] == out["quote_rule"]


def test_long_quote_with_few_source_words_is_not_a_long_quote():
    # 16 quoted words, 9 of them from the source: one matched quote, not a 15-word one.
    out = runs_of('Old wording: "our own words stand here before this copying rose when the deck '
                  'was crowded and fell".\n', ABSTRACT)
    assert out["quotes"][0]["words"] == 16 and out["quotes"][0]["shared_words"] == 9
    assert out["quote_rule"] == []


def test_quotes_in_frontmatter_records_are_counted_apart_from_body_quotes():
    fm = ("recheck:\n"
          "  reasons:\n"
          "  - 'Repeats ''copying rose when the deck was crowded'' and ''fell when the weather was calm''.'\n")
    out = runs_of(note_file("## Thesis\nOwn words.\n", extra_fm=fm), ABSTRACT)
    assert len(out["quote_rule"]) == 1 and out["quote_rule_body"] == []


def test_quote_that_is_not_from_the_source_is_ignored():
    out = runs_of('A critic called it "a tidy story with very little behind it" later.\n', ABSTRACT)
    assert out["quotes"] == [] and out["quote_rule"] == []


# -------------------------------------------------------------- ids, parsing

def test_extract_ids():
    ids = wc.extract_ids({"doi_or_url": "10.9999/Ferry.2020",
                          "verified_via": "https://api.openalex.org/works/doi:10.9999/ferry.2020"})
    assert ids["doi"] == "10.9999/ferry.2020"
    ids = wc.extract_ids({"doi_or_url": "https://arxiv.org/abs/2501.01234",
                          "verified_via": "http://export.arxiv.org/api/query?id_list=2501.01234"})
    assert ids["doi"] == "" and ids["arxiv"] == "2501.01234"
    ids = wc.extract_ids({"doi_or_url": "https://www.example.gov/report.pdf",
                          "verified_via": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1234567/"})
    assert ids["pmc"] == ["PMC1234567"] and ids["urls"][0] == "https://www.example.gov/report.pdf"
    ids = wc.extract_ids({"doi_or_url": "10.1002/(SICI)1099-0000(199601)26:1<115::AID-X740>3.0.CO;2-Z"})
    assert ids["doi"].endswith("3.0.co;2-z")
    ids = wc.extract_ids({"doi_or_url": "https://openlibrary.org/works/OL1W",
                          "verified_via": "https://api.crossref.org/works/10.9999/abc?mailto=x"})
    assert ids["doi"] == "10.9999/abc"


def test_jats_reference_list_is_set_apart():
    xml = ("<article><front><article-title>T</article-title></front><body><p>Main words here.</p>"
           "</body><back><ref-list><ref><mixed-citation>Mock C. Cited title.</mixed-citation></ref>"
           "</ref-list></back></article>")
    text, zone = wc.jats_to_text(xml)
    assert "Main words here." in text[:zone[0]]
    assert "Cited title" in text[zone[0]:zone[1]]


def test_reference_zone_needs_a_late_heading_and_stops_at_an_appendix():
    body = "Sentence of body text. " * 60
    text = "References\n" + body + "\nReferences\nMock (2011). Title.\n" + "x " * 300 + "\nAppendix A\nMore prose.\n"
    lo, hi = wc.find_reference_zone(text)
    assert text[lo:hi].lstrip().startswith("Mock (2011)")
    assert "More prose" not in text[lo:hi]
    assert wc.find_reference_zone(body) is None


def test_html_to_text_drops_scripts_and_keeps_words():
    page = ("<html><head><title>T</title><style>p{}</style></head><body><script>var a='hidden';</script>"
            "<h1>Riders</h1><p>Seat choice <b>spreads</b>.</p></body></html>")
    text = wc.html_to_text(page)
    assert "hidden" not in text and "Riders" in text and "Seat choice spreads." in text


def test_bot_check_page_is_recognised():
    assert wc.looks_like_bot_check("Just a moment... Enable JavaScript and cookies to continue")
    assert not wc.looks_like_bot_check(ABSTRACT)


def test_title_confirmed():
    compact = "".join(wc.tokenize(f"{TITLE} by Ada Tester. " + ABSTRACT))
    assert wc.title_confirmed(TITLE, ["Tester, Ada"], compact)
    assert not wc.title_confirmed("Bank Runs in Small Towns", ["Other, Al"], compact)


# ---------------------------------------------------------------- cache path

def test_cache_inside_the_repo_is_refused(monkeypatch, tmp_path):
    with pytest.raises(wc.CachePathError):
        wc.cache_root(str(wc.ROOT / "work" / "cache"))
    with pytest.raises(wc.CachePathError):
        wc.cache_root(str(wc.ROOT))
    monkeypatch.setenv("CROWD_MIND_CACHE", str(wc.ROOT / "library" / ".cache"))
    with pytest.raises(wc.CachePathError):
        wc.cache_root()
    monkeypatch.setenv("CROWD_MIND_CACHE", str(tmp_path / "cache"))
    assert wc.cache_root() == (tmp_path / "cache").resolve() / "wording"


def test_symlink_into_the_repo_is_refused(tmp_path):
    link = tmp_path / "link"
    link.symlink_to(wc.ROOT / "work")
    with pytest.raises(wc.CachePathError):
        wc.cache_root(str(link))


def test_main_exits_2_on_a_cache_path_inside_the_repo(tmp_path, capsys):
    code = wc.main(["--folder", str(tmp_path), "--offline", "--quiet",
                    "--cache", str(wc.ROOT / "work" / "cache")])
    assert code == 2
    assert "inside the repository" in capsys.readouterr().err
    assert not (wc.ROOT / "work" / "cache").exists()


# ------------------------------------------------------- fetcher, no network

class FakeOpener:
    """Stands in for urllib: answers from a table, counts calls, never opens a socket."""

    def __init__(self, table):
        self.table, self.calls = table, []

    def open(self, req, timeout=None):
        url = req.full_url
        self.calls.append(url)
        assert req.get_header("User-agent") == "crowd-mind-tools/1.0"
        status, headers, body = self.table[url]
        if status != 200:
            import email.message
            h = email.message.Message()
            for k, v in headers.items():
                h[k] = v
            raise urllib.error.HTTPError(url, status, "x", h, None)

        class R:
            def __init__(s):
                s.status, s.headers, s._b = 200, headers, body

            def read(s, n=-1):
                b, s._b = s._b, b""
                return b

            def __enter__(s):
                return s

            def __exit__(s, *a):
                return False
        return R()


@pytest.fixture
def fetcher(tmp_path, monkeypatch):
    monkeypatch.setattr(wc, "DEFAULT_DELAY", 0)
    monkeypatch.setattr(wc, "HOST_DELAY", {})
    return wc.Fetcher(wc.Cache(tmp_path / "cache" / "wording"))


def test_host_is_dropped_after_two_refusals_and_not_called_again(fetcher):
    table = {f"https://pub.example/{i}": (403, {}, b"") for i in range(4)}
    fetcher.opener = FakeOpener(table)
    assert fetcher.get("https://pub.example/0").status == 403
    assert fetcher.get("https://pub.example/1").status == 403
    third = fetcher.get("https://pub.example/2")
    assert third.not_called and third.status is None
    assert len(fetcher.opener.calls) == 2
    assert "pub.example" in fetcher.blocked


def test_server_errors_drop_a_host_for_the_run_but_are_not_saved_as_refusals(fetcher):
    fetcher.opener = FakeOpener({f"https://api.example/{i}": (500, {}, b"") for i in range(5)})
    for i in range(3):
        assert fetcher.get(f"https://api.example/{i}").status == 500
    assert fetcher.get("https://api.example/3").not_called
    fetcher.blocked["pub.example"] = "403, 2 in a row"
    fetcher.save_state()
    again = wc.Fetcher(fetcher.cache)
    assert "pub.example" in again.blocked and "api.example" not in again.blocked


def test_europe_pmc_full_text_gets_an_ncbi_fallback():
    c = wc.with_pmc_fallback([("https://www.ebi.ac.uk/europepmc/webservices/rest/PMC123456/fullTextXML", "x"),
                              ("https://pub.example/a.pdf", "y")])
    assert [u for u, _ in c][1].endswith("efetch.fcgi?db=pmc&id=123456&retmode=xml")
    assert len(c) == 3


def test_two_script_only_pages_in_a_row_drop_the_host(fetcher):
    shell = b"<html><body><script>challenge()</script><p>Loading</p></body></html>"
    fetcher.opener = FakeOpener({f"https://wall.example/{i}.pdf": (200, {"Content-Type": "text/html"}, shell)
                                 for i in range(3)})
    assert "script-only" in fetcher.text("https://wall.example/0.pdf")["error"]
    fetcher.text("https://wall.example/1.pdf")
    assert "wall.example" in fetcher.blocked
    assert fetcher.text("https://wall.example/2.pdf")["status"] is None
    assert len(fetcher.opener.calls) == 2


def test_a_good_page_between_two_refusals_keeps_the_host(fetcher):
    page = ("<html><body><p>" + "Riders copy seats on busy decks. " * 30 + "</p></body></html>").encode()
    fetcher.opener = FakeOpener({"https://mixed.example/a": (403, {}, b""),
                                 "https://mixed.example/b": (200, {"Content-Type": "text/html"}, page),
                                 "https://mixed.example/c": (403, {}, b"")})
    for x in "abc":
        fetcher.text(f"https://mixed.example/{x}")
    assert "mixed.example" not in fetcher.blocked


def test_a_host_that_only_redirects_to_a_dropped_host_is_dropped_too(fetcher):
    table = {f"https://www.shop.example/{i}": (302, {"Location": f"https://papers.shop.example/{i}"}, b"")
             for i in range(5)}
    table.update({f"https://doi.org/10.9999/{i}": (302, {"Location": f"https://papers.shop.example/d{i}"}, b"")
                  for i in range(5)})
    fetcher.opener = FakeOpener(table)
    fetcher.blocked["papers.shop.example"] = "403, 2 in a row"
    for i in range(4):
        assert fetcher.get(f"https://www.shop.example/{i}").not_called
        assert fetcher.get(f"https://doi.org/10.9999/{i}").not_called
    assert "www.shop.example" in fetcher.blocked          # after three dead redirects
    assert "doi.org" not in fetcher.blocked               # a resolver is never dropped
    assert sum(u.startswith("https://www.shop.example") for u in fetcher.opener.calls) == 3


def test_http_202_is_a_refusal_not_a_document(fetcher):
    fetcher.opener = FakeOpener({"https://hold.example/a": (200, {}, b"x")})
    class Held(FakeOpener):
        def open(self, req, timeout=None):
            r = super().open(req, timeout)
            r.status = 202
            return r
    fetcher.opener = Held({"https://hold.example/a": (200, {}, b"<html>wait</html>")})
    rec = fetcher.text("https://hold.example/a")
    assert rec["status"] == 202 and rec["text"] == "" and "202" in rec["error"]
    assert fetcher.strikes["hold.example"] == 1


def test_cached_full_text_is_reused_without_calling_earlier_copies(fetcher):
    job = wc.Job(slug="tester-2020-ferry", path=Path("x"), rel="x", title=TITLE,
                 authors=["Tester, Ada"], ids={})
    job.candidates = [("https://www.ebi.ac.uk/europepmc/webservices/rest/PMC123456/fullTextXML", "Europe PMC"),
                      ("https://pub.example/a.pdf", "pdf")]
    fallback = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=123456&retmode=xml"
    fetcher.cache.put("text", fallback, {"url": fallback, "final_url": fallback, "status": 200, "error": "",
                                         "format": "xml", "text": f"{TITLE}. Ada Tester. " + ABSTRACT * 3,
                                         "pages": None, "unread_pages": [], "ref_zone": None})
    fetcher.opener = None                             # any network call would raise
    wc.gather_fulltext(job, fetcher)
    assert [s.kind for s in job.sources] == ["fulltext"] and job.sources[0].title_confirmed


def test_a_429_drops_the_host_at_once(fetcher):
    fetcher.opener = FakeOpener({"https://slow.example/a": (429, {}, b"")})
    fetcher.get("https://slow.example/a")
    assert "slow.example" in fetcher.blocked


def test_redirects_are_followed_by_hand_and_http_is_upgraded(fetcher):
    fetcher.opener = FakeOpener({
        "https://doi.example/10.9999/x": (302, {"Location": "http://pub.example/full"}, b""),
        "https://pub.example/full": (200, {"Content-Type": "text/html"}, b"<p>ok</p>"),
    })
    r = fetcher.get("http://doi.example/10.9999/x")
    assert r.status == 200 and r.final_url == "https://pub.example/full"
    assert fetcher.opener.calls == ["https://doi.example/10.9999/x", "https://pub.example/full"]


def test_text_records_failures_and_caches_them(fetcher):
    page = "<html><body>" + "<p>" + ("Riders copy seats on busy decks. " * 30) + "</p></body></html>"
    fetcher.opener = FakeOpener({
        "https://pub.example/ok": (200, {"Content-Type": "text/html; charset=utf-8"}, page.encode()),
        "https://pub.example/gone": (404, {}, b""),
        "https://pub.example/bot": (200, {"Content-Type": "text/html"},
                                    b"<html><body>Just a moment... checking your browser</body></html>"),
    })
    ok = fetcher.text("https://pub.example/ok")
    assert ok["format"] == "html" and "Riders copy seats" in ok["text"]
    gone = fetcher.text("https://pub.example/gone")
    assert gone["status"] == 404 and gone["text"] == ""
    bot = fetcher.text("https://pub.example/bot")
    assert bot["text"] == "" and "bot check" in bot["error"]
    n = len(fetcher.opener.calls)
    fetcher.text("https://pub.example/ok")
    fetcher.text("https://pub.example/gone")
    assert len(fetcher.opener.calls) == n           # both answers came from the cache


def test_offline_fetcher_never_opens_a_connection(tmp_path):
    f = wc.Fetcher(wc.Cache(tmp_path / "c" / "wording"), offline=True)
    f.opener = None                                   # any call would raise
    assert f.text("https://pub.example/x")["error"].startswith("offline")
    assert f.json("crossref", "10.9999/x", "https://api.crossref.org/works/10.9999/x")[2].startswith("offline")
    assert wc.load_openalex(f, ["10.9999/x"])["10.9999/x"]["error"].startswith("offline")


# ------------------------------------------------------------ end to end

def _inverted(text):
    inv = {}
    for i, w in enumerate(text.split()):
        inv.setdefault(w, []).append(i)
    return inv


def test_offline_run_writes_both_reports(tmp_path, monkeypatch, capsys):
    lib = tmp_path / "library" / "bench"
    lib.mkdir(parents=True)
    body = ("## Thesis\nRiders imitate the person in front when choosing a seat.\n\n"
            "## Key findings\n- The team counted how often each rider copied the seat choice in front.\n"
            "- Imitation was stronger on full decks.\n")
    (lib / "tester-2020-ferry.md").write_text(note_file(body), encoding="utf-8")
    clean = note_file("## Thesis\nA book with no abstract on record.\n").replace(
        "tester-2020-ferry", "plain-1999-book").replace("10.9999/ferry.2020", "https://openlibrary.org/works/OL1W")
    (lib / "plain-1999-book.md").write_text(clean, encoding="utf-8")
    (lib / "README.md").write_text("# bench\n", encoding="utf-8")
    cache_dir = tmp_path / "cache"
    cache = wc.Cache(cache_dir / "wording")
    cache.put("openalex", "10.9999/ferry.2020", {"status": 200, "error": "", "data": {
        "doi": "https://doi.org/10.9999/ferry.2020", "title": TITLE,
        "abstract_inverted_index": _inverted(ABSTRACT),
        "open_access": {"oa_url": None}, "best_oa_location": None, "ids": {}}})
    cache.put("europepmc", "10.9999/ferry.2020", {"status": 200, "data": None, "error": ""})

    def no_network(self, url):
        raise AssertionError(f"network call in an offline run: {url}")
    monkeypatch.setattr(wc.Fetcher, "_once", no_network)

    report = tmp_path / "out" / "wording-report"
    argv = ["--folder", str(tmp_path / "library"), "--offline", "--quiet", "--cache", str(cache_dir),
            "--report", str(report), "--count-also", "6"]
    assert wc.main(argv) == 0
    assert wc.main(argv + ["--strict"]) == 1
    data = json.loads(report.with_suffix(".json").read_text(encoding="utf-8"))
    c = data["counts"]
    assert c["notes_scanned"] == 2
    assert c["notes_with_abstract"] == 1 and c["notes_with_fulltext"] == 0
    assert c["notes_with_neither"] == 1
    assert c["notes_with_prose_hits"] == 1 and c["prose_hits"] == 1
    assert c["prose_hits_at_6"] == 1 and c["quote_rule_hits"] == 0
    hit = data["notes"]["tester-2020-ferry"]["hits"][0]
    assert hit["run"] == "counted how often each rider copied the seat choice"
    assert hit["section"] == "body: Key findings" and hit["matched"][0]["text"] == "abstract"
    md = report.with_suffix(".md").read_text(encoding="utf-8")
    assert md.splitlines()[2].startswith("- Date: ") and "- Command: `python3 tools/wording_check.py" in md
    assert "counted how often each rider copied the seat choice" in md
    assert "plain-1999-book.md" in md.split("## Notes with neither")[1].split("##")[0]
    # The report holds the shared run and nothing else from the source.
    assert "fell when the weather was calm" not in md
    assert "fell when the weather was calm" not in report.with_suffix(".json").read_text(encoding="utf-8")
    # --notes limits the scan.
    assert wc.main(["--folder", str(tmp_path / "library"), "--offline", "--quiet", "--cache",
                    str(cache_dir), "--notes", "plain-1999-book"]) == 0
    assert "notes scanned 1;" in capsys.readouterr().out


# ------------------------------------------------------------ cross-source mode

MARKET_TITLE = "Queue Joining Among Shoppers in a Covered Market"
MARKET = ("We tracked four hundred shoppers in a covered market and recorded when each shopper "
          "joined the longest queue at a stall. Joining rose when the stall owner shouted prices "
          "and fell on rainy mornings.")
MARKET_RUN = "recorded when each shopper joined the longest queue at a stall"


def cross_index(*entries, n=7, wanted=None):
    """entries: (slug, doi, text) or (slug, doi, text, kind, ref_zone, title)."""
    index = wc.CrossIndex(n, wanted)
    for slug, doi, text, *rest in entries:
        kind = rest[0] if rest else "abstract"
        zone = rest[1] if len(rest) > 1 else None
        title = rest[2] if len(rest) > 2 else ""
        index.add(wc.CrossSource(slug, doi, wc.SourceText(kind, "test", f"https://example.org/{slug}/{kind}",
                                                       text, zone), titles=[title]))
    return index


def target(text, slug="tester-2020-ferry", doi="10.9999/ferry.2020", own=True, links=(),
           folder="library"):
    return wc.Target(rel=f"{folder}/{slug}.md", folder=folder, slug=slug, note=wc.read_note_text(text),
                     doi=doi if own else "", own=own, links=set(links), titles=[TITLE] if own else [])


def cross_of(text, index, **kw):
    t = target(text, **kw)
    return wc.cross_scan([t], index)[t.rel]


def test_note_shingles_never_cross_a_break():
    toks = ["a", "b", "c", "d", wc.BREAK, "e", "f", "g"]
    got = wc.note_shingles(toks, 3)
    assert got == {wc._shingle(["a", "b", "c"]), wc._shingle(["b", "c", "d"]), wc._shingle(["e", "f", "g"])}
    assert wc.note_shingles(["a", "b"], 3) == set()


def test_cross_index_names_the_sources_that_share_a_shingle():
    index = cross_index(("tester-2020-ferry", "10.9999/ferry.2020", ABSTRACT),
                        ("buyer-2021-market", "10.9999/market.2021", MARKET))
    assert index.candidates(wc.tokenize("They " + MARKET_RUN + " every day.")) == {1}
    assert index.candidates(wc.tokenize("Nothing here is shared with either of the two texts.")) == set()
    assert index.candidates(wc.tokenize("each shopper joined the longest queue")) == set()  # 6 tokens


def test_cross_index_keeps_only_the_wanted_shingles():
    note = wc.tokenize("They " + MARKET_RUN + " every day.")
    index = cross_index(("buyer-2021-market", "", MARKET), wanted=wc.note_shingles(note, 7))
    assert index.shingles_read == len(wc.tokenize(MARKET)) - 6
    assert len(index.by_shingle) == 5  # the 11-token run holds five 7-token shingles
    assert index.candidates(note) == {0}


def test_cross_hit_names_the_other_source_and_whether_it_is_linked():
    index = cross_index(("tester-2020-ferry", "10.9999/ferry.2020", ABSTRACT),
                        ("buyer-2021-market", "10.9999/market.2021", MARKET))
    body = ("## Replication and critique\nA later team " + MARKET_RUN + " in another town.\n")
    res = cross_of(note_file(body), index)
    assert [h["run"] for h in res["hits"]] == [MARKET_RUN]
    hit = res["hits"][0]
    assert hit["matched"][0]["source"] == "buyer-2021-market" and hit["matched"][0]["text"] == "abstract"
    assert hit["section"] == "body: Replication and critique" and hit["class"] == "prose"
    assert hit["sources_matched"] == 1 and hit["linked"] is False and hit["found_by"] == "tokens"
    linked = cross_of(note_file(body + "See [[buyer-2021-market]].\n"), index, links={"buyer-2021-market"})
    assert linked["hits"][0]["linked"] is True


def test_cross_mode_leaves_out_the_notes_own_source():
    index = cross_index(("tester-2020-ferry", "10.9999/ferry.2020", ABSTRACT),
                        ("buyer-2021-market", "10.9999/market.2021", MARKET))
    body = "## Key findings\nThe team counted how often each rider copied the seat choice in front.\n"
    res = cross_of(note_file(body), index)
    assert res["hits"] == [] and res["exempt"] == []
    # The same text scanned as a card has no source of its own: the run is a hit.
    card = cross_of(body, index, slug="seat-copying", own=False, folder="map")
    assert [h["matched"][0]["source"] for h in card["hits"]] == ["tester-2020-ferry"]


def test_a_run_the_own_source_already_covers_is_not_repeated():
    # A second paper repeats part of the ferry abstract. The plain mode reports that run.
    review = "As one study put it, the authors counted how often each rider copied the seat choice of others."
    index = cross_index(("tester-2020-ferry", "10.9999/ferry.2020", ABSTRACT),
                        ("reader-2022-review", "10.9999/review.2022", review, "fulltext"))
    body = "## Key findings\nThe team counted how often each rider copied the seat choice of the rider ahead.\n"
    assert cross_of(note_file(body), index)["hits"] == []
    # A run that reaches past what the own source holds is new, and is reported.
    body = "## Key findings\nThe authors counted how often each rider copied the seat choice of others.\n"
    res = cross_of(note_file(body), index)
    assert [h["run"] for h in res["hits"]] == \
        ["the authors counted how often each rider copied the seat choice of others"]
    assert res["hits"][0]["matched"][0]["source"] == "reader-2022-review"


def test_same_doi_or_same_text_under_a_second_slug_is_still_the_own_source():
    body = "## Key findings\nThe team counted how often each rider copied the seat choice in front.\n"
    same_doi = cross_index(("tester-2019-ferry-preprint", "10.9999/ferry.2020", ABSTRACT))
    assert cross_of(note_file(body), same_doi)["hits"] == []
    same_text = cross_index(("tester-2020-ferry", "10.9999/ferry.2020", ABSTRACT),
                            ("tester-2019-ferry-preprint", "10.9999/other", ABSTRACT))
    assert cross_of(note_file(body), same_text)["hits"] == []
    other_doi = cross_index(("tester-2019-ferry-preprint", "10.9999/other", ABSTRACT))
    assert len(cross_of(note_file(body), other_doi)["hits"]) == 1


def test_cross_mode_removes_quotes_and_breaks_runs_like_the_plain_mode():
    index = cross_index(("buyer-2021-market", "", MARKET))
    quoted = '## Thesis\nThe buyers paper says it "' + MARKET_RUN + '" and no more.\n'
    assert cross_of(note_file(quoted), index)["hits"] == []
    linked = "## Thesis\nThey recorded when each shopper joined [[buyer-2021-market]] the longest queue at a stall.\n"
    assert cross_of(note_file(linked), index)["hits"] == []


def test_cross_mode_uses_the_same_exempt_classes():
    paper = ("Body text about harbours and decks. " * 30 + "\nReferences\n"
             "Grey, T. (2001). Patterns of queue joining under noise in open street stalls. Invented Press.\n")
    zone = wc.find_reference_zone(paper)
    index = cross_index(
        ("buyer-2021-market", "", "Sample sizes were 120 and 340 and 560 and 780 and 910 in the five towns.",
         "abstract", None, MARKET_TITLE),
        ("reader-2022-review", "", paper, "fulltext", zone))
    body = ("## Replication and critique\n"
            "- Sizes: 120 and 340 and 560 and 780 and 910 in all.\n"
            "- Compare Queue Joining Among Shoppers in a Covered Market, a later paper.\n"
            "- Grey wrote on patterns of queue joining under noise in open street stalls.\n")
    res = cross_of(note_file(body), index)
    assert res["hits"] == []
    assert sorted(e["class"] for e in res["exempt"]) == ["numbers", "reference"]


def test_a_library_title_is_a_title_run_in_any_file():
    # The title of one library source appears in the text of another.
    citing = "Earlier work, Queue Joining Among Shoppers in a Covered Market, found the same pattern in queues."
    index = cross_index(("reader-2022-review", "", citing))
    index.add_title(MARKET_TITLE)
    body = "## Evidence\nThe first study was Queue Joining Among Shoppers in a Covered Market.\n"
    res = cross_of(body, index, slug="queue-joining", own=False, folder="map")
    assert res["hits"] == [] and [e["class"] for e in res["exempt"]] == ["title"]
    assert wc.CrossIndex().titles_near(wc.tokenize(MARKET_TITLE)) == []


def test_a_phrase_found_in_many_sources_lists_them_once_each():
    phrase = "each rider was randomly assigned to one of three decks"
    entries = [(f"author-20{i:02d}-deck", "", f"In study {i} {phrase} before boarding began.", "fulltext")
               for i in range(9)]
    index = cross_index(*entries)
    res = cross_of(note_file("## Method\nHere " + phrase + " at the gate.\n"), index)
    hit, = res["hits"]
    assert hit["sources_matched"] == 9 and len(hit["matched"]) == wc.MATCHED_SHOWN
    assert "and 3 more sources" in wc._cross_matched(hit)


def test_abstract_only_index_still_knows_the_own_full_text():
    own_full = "Methods. " + ABSTRACT + " We also timed how long every rider waited at the gate before boarding."
    other_full = "We timed how long every rider waited at the gate before boarding in a second port."
    index = wc.CrossIndex()
    index.add(wc.CrossSource("tester-2020-ferry", "10.9999/ferry.2020",
                             wc.SourceText("fulltext", "test", "https://example.org/own", own_full), shingled=False))
    index.add(wc.CrossSource("reader-2022-review", "", wc.SourceText("fulltext", "test", "https://example.org/r",
                                                                      other_full), shingled=False))
    index.add(wc.CrossSource("buyer-2021-market", "", wc.SourceText("abstract", "test", "https://example.org/b",
                                                                     MARKET)))
    body = ("## Method\nThe team timed how long every rider waited at the gate before boarding.\n"
            "They " + MARKET_RUN + ".\n")
    res = cross_of(note_file(body), index)
    assert [h["matched"][0]["source"] for h in res["hits"]] == ["buyer-2021-market"]


def test_long_quote_from_another_source_is_listed():
    index = cross_index(("buyer-2021-market", "", MARKET))
    long_q = "we tracked four hundred shoppers in a covered market and recorded when each shopper joined the longest queue"
    body = f'## Evidence\nThe paper says: "{long_q}".\nIt also says "{MARKET_RUN}".\n'
    res = cross_of(body, index, slug="queue-joining", own=False, folder="map")
    assert res["hits"] == []
    q, = res["long_quotes"]
    assert q["words"] == 18 and q["shared_words"] == 18 and q["matched"]["source"] == "buyer-2021-market"


def _lib(tmp_path):
    """A two-note library and one card under tmp_path/repo, and a cache beside it: the
    ferry note describes the market paper in that paper's words; the card restates the
    ferry paper's open full text. Returns (repo, cache folder)."""
    cache_dir = tmp_path / "cache"
    tmp_path = tmp_path / "repo"
    lib = tmp_path / "library" / "bench"
    lib.mkdir(parents=True)
    body = ("## Thesis\nRiders imitate the person in front when choosing a seat.\n\n"
            "## Replication and critique\nA later team " + MARKET_RUN + " in another town.\n")
    (lib / "tester-2020-ferry.md").write_text(note_file(body), encoding="utf-8")
    market = note_file("## Thesis\nShoppers join long queues.\n", title=MARKET_TITLE).replace(
        "tester-2020-ferry", "buyer-2021-market").replace("ferry.2020", "market.2021")
    (lib / "buyer-2021-market.md").write_text(market, encoding="utf-8")
    (lib / "README.md").write_text("# bench\n", encoding="utf-8")
    cards = tmp_path / "map" / "1-foundations"
    cards.mkdir(parents=True)
    (cards / "seat-copying.md").write_text(
        "---\nid: seat-copying\ntype: model-card\ntitle: Seat copying\nsources: [tester-2020-ferry]\n---\n"
        "## Evidence\nOn the night boat every third rider moved to the row that the crew had filled first.\n"
        "## Real example\nA plain sentence written for the card alone.\n", encoding="utf-8")
    cache = wc.Cache(cache_dir / "wording")
    pdf_url = "https://example.org/ferry.pdf"
    full = (TITLE + ". Tester and Sample. " + ABSTRACT + " On the night boat every third rider moved to the "
            "row that the crew had filled first, and the pattern held across all six weeks of counting.")
    for doi, title, abstract, pdf in (("10.9999/ferry.2020", TITLE, ABSTRACT, pdf_url),
                                      ("10.9999/market.2021", MARKET_TITLE, MARKET, None)):
        cache.put("openalex", doi, {"status": 200, "error": "", "data": {
            "doi": "https://doi.org/" + doi, "title": title, "abstract_inverted_index": _inverted(abstract),
            "open_access": {"oa_url": None}, "best_oa_location": {"pdf_url": pdf} if pdf else None, "ids": {}}})
        cache.put("europepmc", doi, {"status": 200, "data": None, "error": ""})
    cache.put("text", pdf_url, {"url": pdf_url, "final_url": pdf_url, "status": 200, "error": "",
                                "format": "pdf", "text": full, "pages": 1, "unread_pages": [], "ref_zone": None})
    return tmp_path, cache_dir


def test_offline_cross_run_over_the_library(tmp_path, monkeypatch, capsys):
    repo, cache_dir = _lib(tmp_path)

    def no_network(self, url):
        raise AssertionError(f"network call in an offline run: {url}")
    monkeypatch.setattr(wc.Fetcher, "_once", no_network)
    report = tmp_path / "out" / "cross"
    argv = ["--cross", "--offline", "--quiet", "--cache", str(cache_dir), "--library", str(repo / "library"),
            "--folder", str(repo / "library"), "--report", str(report)]
    assert wc.main(argv) == 0
    assert wc.main(argv + ["--strict"]) == 1
    data = json.loads(report.with_suffix(".json").read_text(encoding="utf-8"))
    c = data["counts"]
    assert c["mode"] == "cross" and c["files_scanned"] == 2 and c["library_notes_in_index"] == 2
    assert c["abstracts_in_index"] == 2 and c["fulltexts_in_index"] == 1
    assert c["files_with_prose_hits"] == 1 and c["prose_hits"] == 1 and c["prose_hits_abstract"] == 1
    ferry, = [r for rel, r in data["files"].items() if rel.endswith("tester-2020-ferry.md")]
    assert ferry["hits"][0]["run"] == MARKET_RUN
    assert ferry["hits"][0]["matched"][0]["source"] == "buyer-2021-market"
    md = report.with_suffix(".md").read_text(encoding="utf-8")
    assert md.splitlines()[2].startswith("- Date: ") and "- Command: `python3 tools/wording_check.py --cross" in md
    assert "## Counts by folder" in md and "`buyer-2021-market` abstract" in md
    # The report holds the shared run and nothing else from either source.
    for leak in ("fell on rainy mornings", "fell when the weather was calm"):
        assert leak not in md and leak not in report.with_suffix(".json").read_text(encoding="utf-8")
    # --notes limits the scan, not the index.
    capsys.readouterr()
    assert wc.main(argv[:-2] + ["--notes", "buyer-2021-market"]) == 0
    assert "files scanned 1; source texts in the index 3; files with prose hits 0" in capsys.readouterr().out


def test_paths_scan_other_folders_against_every_source_text(tmp_path, monkeypatch):
    repo, cache_dir = _lib(tmp_path)
    monkeypatch.setattr(wc, "ROOT", repo)   # relative --paths and folder names resolve here
    report = tmp_path / "out" / "cross"
    base = ["--offline", "--quiet", "--cache", str(cache_dir), "--report", str(report)]
    assert wc.main(base + ["--paths", "library", "map"]) == 0   # --paths implies --cross
    data = json.loads(report.with_suffix(".json").read_text(encoding="utf-8"))
    assert data["counts"]["files_scanned"] == 4   # two notes, the folder README, the card
    assert {k: v["prose_hits"] for k, v in data["by_folder"].items()} == {"library": 1, "map": 1}
    card = data["files"]["map/1-foundations/seat-copying.md"]
    hit, = card["hits"]
    assert hit["run"].startswith("on the night boat every third rider moved to the row")
    assert hit["matched"][0] == {"text": "fulltext", "via": "pdf", "url": "https://example.org/ferry.pdf",
                                 "title_confirmed": True, "source": "tester-2020-ferry"}
    assert hit["linked"] is True and hit["section"] == "body: Evidence"
    md = report.with_suffix(".md").read_text(encoding="utf-8")
    assert "| map | 1 | 1 | 1 |" in md and "| library | 3 | 1 | 1 |" in md
    # With abstracts only in the index the full-text run is not found.
    assert wc.main(base + ["--paths", "map", "--cross-texts", "abstract"]) == 0
    data = json.loads(report.with_suffix(".json").read_text(encoding="utf-8"))
    assert data["counts"]["prose_hits"] == 0 and data["counts"]["fulltexts_in_index"] == 0


def test_generated_indexes_and_open_texts_are_left_out(tmp_path, monkeypatch):
    monkeypatch.setattr(wc, "ROOT", tmp_path)
    (tmp_path / "library" / "open-texts").mkdir(parents=True)
    (tmp_path / "library" / "bench").mkdir()
    (tmp_path / "library" / "open-texts" / "old-book.LICENSE.md").write_text("Public domain.\n", encoding="utf-8")
    (tmp_path / "library" / "BIBLIOGRAPHY.md").write_text("# Bibliography\n", encoding="utf-8")
    (tmp_path / "library" / "bench" / "tester-2020-ferry.md").write_text(note_file("## Thesis\nText.\n"),
                                                                        encoding="utf-8")
    (tmp_path / "library" / ".pytest_cache").mkdir()
    (tmp_path / "library" / ".pytest_cache" / "README.md").write_text("cache\n", encoding="utf-8")
    targets, skipped = wc.collect_targets(["library"], tmp_path / "library", None)
    assert [t.rel for t in targets] == ["library/bench/tester-2020-ferry.md"]
    assert targets[0].own and targets[0].doi == "10.9999/ferry.2020" and targets[0].folder == "library"
    assert skipped == ["library/BIBLIOGRAPHY.md", "library/open-texts/old-book.LICENSE.md"]
    # Without --paths only source notes are scanned.
    (tmp_path / "library" / "bench" / "README.md").write_text("# bench\n", encoding="utf-8")
    targets, _ = wc.collect_targets(None, tmp_path / "library", None)
    assert [t.slug for t in targets] == ["tester-2020-ferry"]
