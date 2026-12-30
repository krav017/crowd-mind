---
id: ludwig-2023-news-recommender-polarization
type: source-note
title: "Divided by the Algorithm? The (Limited) Effects of Content- and Sentiment-Based News Recommendation on Affective, Ideological, and Perceived Polarization"
authors: ["Ludwig, Katharina", "Grote, Alexander", "Iana, Andreea", "Alam, Mehwish", "Paulheim, Heiko", "Sack, Harald", "Weinhardt, Christof", "Müller, Philipp"]
year: 2023
venue: "Social Science Computer Review, 41(6), 2188-2210"
doi_or_url: 10.1177/08944393221149290
verified: true
verified_via: https://api.crossref.org/works/10.1177/08944393221149290
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (8 authors, Social Science Computer Review 41(6) 2188-2210, online 8 January 2023, CC BY-NC 4.0, no update notice) and OpenAlex (is_retracted false). Abstract matches n = 750 and the two time-moderated effects."
    - "Full text re-opened (KIT repository copy). Checked at location: 750 respondi AG panelists aged 18 to 74, quota on age, gender and education, desktop only (Sample and Procedure); 3,827 articles from 39 outlets, 1 January 2019 to 20 October 2020 (Corpus); six recommendations, four rounds; Wagner index, 12 items folded at the mid-score, 6 perceived-polarization items (Measures); no Model 1 effect in Tables 1 to 4; negative-sentiment by time interaction significant at p <= .05 in Table 1 and balanced-sentiment by time at p <= .01 in Table 2; very small effects (Discussion); no pre-exposure measure (Limitations)."
    - "Retraction and comment search: 54 citing works in OpenAlex screened by title; none is a comment, reply or replication."
    - "Close wording: no 7-word run shared with the abstract or the full text."
librarian_twin_r4: {date: 2026-12-27, changed: "deps line now lists the files that cite the note; body unchanged"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Diff against HEAD: only the deps line and the status fields changed. The line equals a grep of map, ledger, cases, mind, frontier, synthesis, exams, methods and applications for links to the note and its slug in source lists; three cards do cite it, as the librarian says. OpenAlex record opened: title, authors, volume, issue and pages match, not retracted. Findings not re-read; no finding changed.", verdict: pass}
---
## Thesis
A plain "more of the same" news recommender did not polarize German readers in a single session. Adding sentiment to the recommender mattered only for people who spent longer with it: a negativity-weighted recommender went with more affective polarization, and a balanced-sentiment one with less ideological polarization.

## Method
Online experiment with live recommender algorithms, four conditions: random article selection (control), a content-based recommender (tf-idf with cosine similarity), the same weighted toward negative sentiment, and the same weighted toward balanced sentiment. Participants chose from six recommended articles, read one, and repeated this four times, with recommendations growing more tailored. The corpus was 3,827 articles on immigration and refugees from 39 German outlets, legacy and alternative, January 2019 to October 2020, with outlet names removed. Outcomes, measured once after exposure: affective polarization (party feeling thermometers, Wagner's multi-party index), ideological polarization (12 immigration items folded at the midpoint), and perceived polarization (6 items). Analysis: linear regressions with covariates, then models with an interaction between condition and time spent with the recommender, which the software recorded.

Sample country, now verified: Germany. 750 participants from the respondi AG online-access panel, quota-matched on age, gender and education to the German-speaking online population of Germany, ages 18 to 74 (Method, Sample and Procedure). Desktop devices only.

Sources opened on 2026-12-13. Record: Crossref (above): 8 authors, Social Science Computer Review 41(6), 2188-2210, online 8 January 2023, CC BY-NC 4.0, no update notice. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.1177/08944393221149290 (is_retracted false). Full text: KIT repository copy of the published version, https://publikationen.bibliothek.kit.edu/1000150717/151032903.

## Key findings
- n = 750 (abstract; Method).
- No condition differed from random selection on any polarization measure in the main-effect models (Results; Tables 1 to 4, Model 1).
- Time moderated two effects. Longer use of the negative-sentiment recommender went with higher affective polarization than random selection (Results; Table 1, Model 2, interaction significant at p ≤ .05; Figure 4). Longer use of the balanced-sentiment recommender went with lower ideological polarization (Results; Table 2, Model 2, interaction p ≤ .01; Figure 5).
- No condition moved perceived polarization, which was high in all groups (Results; Discussion).
- The authors stress that all treatment effects were very small and should not be overinterpreted (Discussion).
- Exact coefficients are in Tables 1 and 2; the minus signs did not survive text extraction, so only significance levels are recorded here.

## Replication and critique
No retraction (OpenAlex flag false; no Crossref update). Among 54 citing works in OpenAlex, none has a title marking it as a comment, reply or replication (searched 2026-12-13).

Limits. The authors note there was no pre-exposure measure of polarization (Limitations). Time spent with the recommender was chosen by participants, not assigned, so the time interactions are not randomized contrasts: people who read longer may differ in ways that also relate to polarization. The exposure was four articles in one sitting, on one topic. No preregistration is mentioned in the text read. The sample is quota-matched online panelists, not a probability sample.

## What it changes in the map
It adds a non-US test. Like the larger US studies, it finds no main effect of a similarity-based recommender on polarization. Its one positive signal, negativity weighting raising affective polarization among longer readers, is post hoc in form and rests on a self-selected moderator. Treat it as a hypothesis-generating result for sentiment-weighted ranking, not as support for the broad claim.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[echo-chambers]]`, `[[engagement-ranking]]`; claims: `[[algorithms-drive-polarization]]`, `[[echo-chambers-enclose-most-users]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`; methods: `[[computational-social-science]]`.
