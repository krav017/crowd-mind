---
id: grinberg-2019-fake-news-twitter
type: source-note
title: "Fake news on Twitter during the 2016 U.S. presidential election"
authors: ["Grinberg, Nir", "Joseph, Kenneth A.", "Friedland, Lisa", "Swire-Thompson, Briony", "Lazer, David M. J."]
year: 2019
venue: "Science, 363(6425), 374-378"
doi_or_url: 10.1126/science.aau2706
verified: true
verified_via: https://api.openalex.org/works?search=Fake%20news%20on%20Twitter%20during%20the%202016%20U.S.%20presidential%20election&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: lazer-twitter-voter-panel
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "... nearly 80% of the shares of fake news sources."
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "... news sources were older, conservative-leaning and heavy consumers of political news."
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- One cluster of fake news sources had a shared audience on"
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Mainstream media still supplied most political news exposure, for people across"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: fail
  checked: "The reworded sentences are faithful: meaning, numbers and links unchanged against the diff. The note is held back for an older line."
  reasons:
    - "Key findings, first bullet (1% and 80%), shares a run of 7 tokens with the abstract. It is older than this batch. The sweep left it out because its label list counts 'of' as a statistic label. The bullet keeps the abstract's subject, verb and figures in the same order, so it is the source's wording, not a number string. The batch reworded the second bullet for the same construction. Reword and resubmit."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- 80% of exposures to fake news sources fell on 1% of individuals."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.openalex.org/works?search=Fake%20news%20on%20Twitter%20during%20the%202016%20U.S.%20presidential%20election&per-page=1 (200)"
    - "https://api.openalex.org/works/doi:10.1126/science.aau2706 (200)"
    - "https://api.crossref.org/works/10.1126/science.aau2706 (200)"
  checked:
    - "Record: the verified_via OpenAlex search returns this work first (DOI 10.1126/science.aau2706); OpenAlex by DOI and Crossref match title, five authors, Science 363(6425), 374-378, January 2019; is_retracted false; closed access, so paywalled is right."
    - "Reworded first Key findings line (r6b): 80% of exposures on 1% of individuals, as in the before-line and the abstract. Four reworded r6 lines: same meaning."
    - "Held run from review_wording_r6 (7 tokens in the 1% and 80% bullet) is broken. 7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: no run of 7 or more; longest is 6 tokens."
    - "evidence_type primary-study, independence_group lazer-twitter-voter-panel: right."
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the held 2026 Meta study added with its weaker skew and its authors' comparison with Twitter, and deverna-2024 added for supply; deps line lists citing files"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: the sentence that three outside studies reach the same conclusion is replaced by what each one measures (rare sharing, 62% of visits from one fifth of people, exposure with no concentration figure); deverna-2024 described as a team with no author in common"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Full diff against ebc3b01, note read whole. Opened today: OpenAlex abstract of this paper; Guess 2020 full text at PMC7239673 (62% of visits from the 20% with the most conservative diets); Guess 2019 and Moore 2023 abstracts (rare sharing; 26.2%, older adults and conservatives); DeVerna 2024 PLOS text (73 to 78%). bergeron-boutin-2026 compared with its note. One fix in place: the 62% group is chosen by news diet, not by exposure, so the sentence that called it far less concentrated than the 1% figure compared unlike groups and was narrowed.", verdict: minor}
---
## Thesis
Fake news on Twitter in 2016 was a concentrated phenomenon. A tiny group of accounts saw and shared most of it, while most people's political news came from mainstream outlets.

## Method
Observational study of Twitter accounts matched to registered United States voters during the 2016 election. The authors measured exposure to and sharing of content from fake news sources. Record and abstract opened on OpenAlex. The panel size is not in the abstract.

## Key findings
- 80% of exposures to fake news sources fell on 1% of individuals.
- 0.1% of individuals accounted for nearly 80% of the shares of fake news sources.
- The people most engaged with fake news sources were older, conservative-leaning and heavy consumers of political news.
- One cluster of fake news sources had a shared audience on the extreme right.
- Mainstream media still supplied most political news exposure, for people across the political spectrum.

## Replication and critique
No retraction (OpenAlex). The concentration result was repeated for the 2020 election by an overlapping team in [[baribi-bartov-2024-supersharers]]. Independent teams using other data agree in part, and each measures something different. On Facebook in 2016, passing on links to such sites was uncommon ([[guess-2019-fake-news-facebook]]); the abstract gives no concentration figure. In web browsing in 2016, the fifth of Americans with the most conservative news diets made 62% of the visits to untrustworthy sites ([[guess-2020-untrustworthy-websites]]; figure re-read in the open full text, PMC7239673, on 2026-12-27). That group is picked by its news diet, not by how much it was exposed, so the figure cannot be set directly beside 1% of people taking 80%. The 2020 browsing repeat, [[moore-2023-untrustworthy-websites-2020]], finds older adults and conservatives the most exposed and 26.2% of Americans exposed at all; it does not measure concentration. On Facebook and Instagram in 2020 the skew was weaker: 80% of exposure to untrustworthy sources fell on 23% of users on Facebook and 11% on Instagram, and the authors say this is less concentrated than the earlier Twitter results ([[bergeron-boutin-2026-untrustworthy-sources-meta]]; one of its 30 authors, Lazer, is an author here). Another team, with no author in common, finds top-heavy supply on Twitter in 2020: removing the 1,000 top-ranked accounts removed 73 to 78% of retweeted low-credibility content ([[deverna-2024-superspreaders-low-credibility]]). Limits: one platform, one election, registered voters only, and fake news defined by source, not by story.

## What it changes in the map
It is the anchor source for concentrated exposure. It supplies the two verified percentages most often quoted.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[misinformation-spread]]`; claims: `[[fake-news-exposure-is-concentrated]]`, `[[influencers-start-cascades]]`, `[[untrustworthy-source-volume-is-concentrated]]`; cases: `[[covid-infodemic-2020]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; methods: `[[computational-social-science]]`; synthesis: `[[unified-model]]`; other notes: `[[allen-2020-fake-news-ecosystem]]`, `[[altay-2026-misinformation-prevalence-review]]`, `[[baribi-bartov-2024-supersharers]]`, `[[bergeron-boutin-2026-untrustworthy-sources-meta]]`, `[[budak-2024-misinformation-harms]]`, `[[dahlke-2026-ai-untrustworthy-websites-2024]]`, `[[deverna-2024-superspreaders-low-credibility]]`, `[[guess-2019-fake-news-facebook]]`, `[[guess-2020-untrustworthy-websites]]`, `[[jaidka-2026-elite-effect]]`, `[[moore-2023-untrustworthy-websites-2020]]`, `[[nelson-2018-small-disloyal-fake-news-audience]]`.

Related library note: [[vosoughi-2018-true-false-news]].
