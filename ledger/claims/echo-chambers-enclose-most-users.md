---
id: echo-chambers-enclose-most-users
type: claim
claim: Most people online live in ideological echo chambers
grade: contested
supporting: [cinelli-2021-echo-chamber-effect, gonzalez-bailon-2023-ideological-segregation, nyhan-2023-like-minded-sources, bakshy-2015-ideologically-diverse-news, terren-2021-echo-chambers-systematic-review, levy-2021-social-media-news-polarization]
opposing: [guess-2021-online-media-diets, flaxman-2016-filter-bubbles, dubois-2018-echo-chamber-overstated, eady-2019-political-bubbles, ross-arguedas-2022-echo-chambers-review, bakshy-2015-ideologically-diverse-news, nyhan-2023-like-minded-sources, terren-2021-echo-chambers-systematic-review, hosseinmardi-2021-radical-content-youtube, chen-2023-youtube-subscriptions]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one changed paragraph and two list entries. Against the terren-2021 note (Method; Key findings; Replication and critique): 55 studies classified, clear echo chambers only in digital trace studies, none in self-report studies, no pooled effect, search ended before the 2023 Facebook studies, guess-2021 used tracking data and still found moderate overlapping diets: all match. Second author is Borge-Bravo on the record; the claim now cites the note and no longer prints the name. Lists: 10 distinct slugs exist, all verified true (gonzalez-bailon-2023 reads draft pending the g-k signatures). terren-2021 on both lists is fair, as for bakshy-2015 and nyhan-2023: its two halves point opposite ways. Units: supporting 4, opposing 8. Grade contested follows; the review gives no share of users enclosed, so the dead test is not met. No grade change. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_r6:
  date: 2026-12-20
  agent: skeptic
  trigger: "Coordinator request: the news-diet sentence shared a 7-token run (the two years joined around the 2016 overlap figure) with the Guess 2021 abstract (guess-2021-online-media-diets)."
  changes:
    - "Why this grade, news-diet paragraph. Old: both overlap figures and both years sat in one clause worded like the abstract. New: the 2015 figure and the 2016 figure sit in two clauses. Same numbers and years; wording only."
  grade_effect: "none. contested stands."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
countersign_r6:
  date: 2026-12-20
  agent: librarian
  checked:
    - "News-diet sentence against guess-2021-online-media-diets and its OpenAlex abstract (re-fetched 2026-12-20): nearly 65% overlap in 2015, roughly 50% in 2016. Numbers, years and direction match. The body sentence now shares no 7-token run with the abstract."
    - "Lists: all 9 notes verified true with status verified. Grade contested: allowed."
    - "Wording: body clean against the OpenAlex abstracts of every cited note (script check)."
    - "Frontmatter loads with no duplicate keys."
  advisory: "Not blocking. The skeptic_fix_r6 record repeats the old sentence, so the frontmatter still holds the run the fix removed from the body. It is marked as the old text; a later edit could shorten that record to a paraphrase."
  verdict: "signed; status verified"
countersign_r6b: "librarian, 2026-12-20: the skeptic_fix_r6 trigger and Old lines are a paraphrase; script check against the Guess 2021 OpenAlex abstract (doi 10.1111/ajps.12589, re-fetched today) finds no shared run of 7 or more tokens anywhere in the file; nothing of substance changed; status verified stands."
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0046 (S-A)'
  opened:
  - 'library/frontier-2020s/terren-2021-echo-chambers-systematic-review.md, read in full (verified: true, evidence_type review).'
  - 'https://api.openalex.org/works/doi:10.12840/issn.2255-4165.028 (200): abstract rebuilt; 55 studies, trace data against self-reports match; is_retracted false.'
  changes:
  - 'Why this grade, last paragraph: the stale without-a-source-note line now cites the note, with its limits (classification only, search ended before 2023, the Guess 2021 exception).'
  lists: 'terren-2021-echo-chambers-systematic-review added to supporting and to opposing, as bakshy-2015 and nyhan-2023 already are: it reports results on both sides, split by method. It gives no share of users enclosed.'
  grade_effect: none; contested stands. The down-to-dead test asks for a review that puts the enclosed share under half on trace data too; this review does not.
  twins: 'python3 tools/twins.py --slug terren-2021-echo-chambers-systematic-review: copies in map/7-media-digital-crowds/polarization/echo-chambers.md, frontier/frontier-feeds-and-polarization.md and frontier/review.md agree; no other ledger copy.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [levy-2021-social-media-news-polarization, hosseinmardi-2021-radical-content-youtube, chen-2023-youtube-subscriptions, cookson-2023-echo-chambers, freiling-2025-industry-control-reply, bagchi-2024-algorithms-curb-misinformation, liu-2025-youtube-filter-bubble, ludwig-2023-news-recommender-polarization, hobolt-2023-partisan-echo-chambers], thin_lines_changed: 0}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; all 19 cited notes read, sibling card compared. By strict author links 9 units, 7 of them opposing: Guess is on both Meta papers, and Chen and Nyhan are on one, so the 12 in the sweep file is too high; the body states no total. Fixed: those overlaps are now stated, and the German test is described as more of the same news, not slanted. Contested signable: no held source gives the enclosed share on trace data for most users in either direction. Leftover candidates test feeling toward parties, not enclosure.", verdict: minor}
---
## Why this grade

The seed grade stands, and it leans toward dead. The answer depends on what is measured.

Measured as news diet, the claim fails. [[guess-2021-online-media-diets]] tracked Americans' browsing. Most people had moderate diets. The overlap between Democrats' and Republicans' diets was nearly 65% in 2015; a year later it was roughly 50%. [[flaxman-2016-filter-bubbles]] studied 50,000 news readers and found most reading was direct visits to mainstream sites. [[eady-2019-political-bubbles]] found 51% overlap in the media accounts followed on Twitter by users at opposite ends. [[dubois-2018-echo-chamber-overstated]], a survey of 2,000 British internet users, found only a small segment at risk. [[ross-arguedas-2022-echo-chambers-review]] cites British estimates of 6 to 8% of the public in partisan online news echo chambers. Eady and Guess share authors, Guess is also on both Meta papers below, and the review is not peer reviewed. Two US browsing panels point the same way for YouTube. In [[hosseinmardi-2021-radical-content-youtube]], over 300,000 people, most news viewing went to mainstream sources and far-right viewers were a small, stable share. In [[chen-2023-youtube-subscriptions]], 1.7% of participants supplied 80% of the minutes spent on alternative-channel videos. Its first two authors are also on a Meta paper below, [[nyhan-2023-like-minded-sources]].

Measured inside platforms, there is real support. [[cinelli-2021-echo-chamber-effect]] found like-minded clusters dominated interactions on Facebook and Twitter. Its sample is content on contested topics, not typical users. On an investor network, a declared bull was five times more likely than a bear to follow another bull on the same stock ([[cookson-2023-echo-chambers]]). That is about stocks, not ideology. [[gonzalez-bailon-2023-ideological-segregation]] found high ideological segregation in news on Facebook. [[nyhan-2023-like-minded-sources]] found like-minded sources supply the majority of what Facebook users see. The same study found political news is a small fraction of those exposures, so it sits on both lists. The two Meta papers count as one source. Both rest on Meta's own classifiers for user ideology, which outsiders cannot audit ([[freiling-2025-industry-control-reply]]). Emergency ranking changes also fell inside the study period; that critique targets a companion paper on feed ranking ([[bagchi-2024-algorithms-curb-misinformation]]). The gonzalez-bailon note records a 2025 study by another team that also finds an ideological gap in news engagement, in link data that Facebook released. [[bakshy-2015-ideologically-diverse-news]] also cuts both ways: friend networks are homophilous, yet friends still supply cross-cutting content. In a field experiment by an outside researcher, Facebook was less likely to show people posts from an outlet they had subscribed to when it leaned the other way ([[levy-2021-social-media-news-polarization]]). That narrows a feed and does not show that it is closed.

So a majority of feed content can be like-minded while few people are sealed off from other views. "Echo chamber" in the popular sense means the second. No verified source shows that for most users. What one-sided exposure does is a separate question. One-session tests barely moved views, with slanted recommendations on a YouTube-like site ([[liu-2025-youtube-filter-bubble]]) and with more-of-the-same news in Germany ([[ludwig-2023-news-recommender-polarization]]), while half an hour of same-party talk in England widened the gap between parties ([[hobolt-2023-partisan-echo-chambers]]). None of the three measures how many people are enclosed.

A systematic review fits this split. [[terren-2021-echo-chambers-systematic-review]] classified 55 studies: those finding clear echo chambers all used digital trace data, and those finding none all used self-reports (note, Key findings; abstract only). It sorts studies by method and pools no effect, and its search ended before the 2023 Facebook studies. The split is a tendency, not a law: [[guess-2021-online-media-diets]] used tracking data and still found moderate, overlapping diets (note, Replication and critique). The review sits on both lists, because its trace-data half favours the claim and its self-report half does not.

## What would change the grade

Down to dead:
- A source note for a systematic review or meta-analysis that puts the enclosed share well under half on trace data as well as on surveys.
- Cross-platform tracking of the same people showing that those clustered on one platform read widely elsewhere.

Up:
- Representative panel data, covering feeds as well as browsing, in which more than half of users get nearly all political content from one side. Nothing verified here comes close.

A narrower claim is supported now: "a small, highly partisan minority lives in echo chambers, and it produces a large share of visible political activity."
