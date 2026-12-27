---
id: fake-news-exposure-is-concentrated
type: claim
claim: Fake news exposure and sharing are concentrated in a small share of users
grade: contested
supporting: [grinberg-2019-fake-news-twitter, guess-2020-untrustworthy-websites, guess-2019-fake-news-facebook, baribi-bartov-2024-supersharers, moore-2023-untrustworthy-websites-2020, budak-2024-misinformation-harms, bergeron-boutin-2026-untrustworthy-sources-meta, deverna-2024-superspreaders-low-credibility, altay-2026-misinformation-prevalence-review]
opposing: [moore-2023-untrustworthy-websites-2020]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
review:
  verdict: minor
  date: 2026-12-13
  fixes:
    - "red-team pass: stale text removed. The file said no preregistered study was in the library and that Nelson and Taneja 2018 had no source note; both were false after the new search. The grade conditions were rewritten to match the current reason for contested. Two sources cited in the body were added to supporting. Grade unchanged."
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "Second-key review. Solid needs a replication, meta-analysis or large preregistered study of the claim itself. The only replication in the library, Moore 2023, measures who is exposed and how many, not concentration, and it finds 26.2% of Americans exposed at least once. The one repeat of the concentration statistic comes from the original group. Two independent groups do agree on volume, so the grade can return to solid once an outside study reports the user-share statistic."}
carryback_p8: {date: 2026-12-27, added: [altay-2026-misinformation-prevalence-review, altay-2022-quantifying-infodemic, dahlke-2026-ai-untrustworthy-websites-2024, chen-2023-youtube-subscriptions, altay-2023-misinformation-on-misinformation], thin_lines_changed: 5}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; the eight listed notes, dahlke-2026, chen-2023 and the altay notes read. 19 concentration studies, median 70% (37 to 80%), 13 of 19 on Twitter/X, 12.0% median reach, 2.3% and 14.0%, 16.5%, 1.7% of the panel for 80% of minutes, and 62% match. Abstract of dahlke-2026 opened on OpenAlex: no user share of volume; its preprint PDF returned 403 today. Units from author lists: 7 for (grinberg and baribi-bartov one; the two Guess papers one), 1 against. Contested right. Carryback at score 3 read: the rest concerns belief or feeds, not concentration. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade

The seed grade was solid. It is lowered to contested on a rule, not on new contrary data. The claim is well supported for volume. At that first review it had no outside repeat of the concentration figure; later additions, below, supply some. It fails for the share of people exposed at least once.

In the 2016 data, two independent groups, with three kinds of data, agree on volume. [[grinberg-2019-fake-news-twitter]] matched Twitter accounts to registered voters in 2016. One person in 100 received 80% of all exposures to fake news sources, and one in 1,000 produced nearly 80% of the shares. [[guess-2020-untrustworthy-websites]] used web-traffic data from 2016. Dubious sites took up little of the average reader's diet, and most visits came from a minority that strongly prefers news agreeing with its views. Its abstract gives no percentages; a full-text figure is given below. [[guess-2019-fake-news-facebook]] linked a survey to Facebook data and found that sharing such articles was rare. The Grinberg group and the two Guess papers share no authors and no data. The two Guess papers share a first author and count as one group.

The pattern repeated in 2020, inside the first group. [[baribi-bartov-2024-supersharers]] found that 2,107 voters in a panel of 664,391 produced 80% of the fake news shared. Two of its three authors wrote the 2016 study. It is a repeat by the same line of work, not independent proof, and the library files it as a primary study.

Why not solid. The rule asks for a replication, a meta-analysis or a large preregistered study. The only listed study typed as a replication is [[moore-2023-untrustworthy-websites-2020]]. A different team reran the browsing design for 2020 and again found older adults and conservatives most exposed. Its open preprint was read by the skeptic and searched again by the reviewer. It cites earlier work for concentration and reports no user-share statistic of its own. So it replicates who is exposed, not how concentrated exposure is. At that review no preregistered study and no meta-analysis of concentration was in the library. The new search below changed the first of these.

The counter-evidence comes from the same paper. It reports that 26.2% of Americans visited an untrustworthy site at least once in 2020, and 44.3% in 2016. Being exposed once is common. That is why it is also listed as opposing. In the 2020 panel the supersharers reached 5.2% of the voters registered there, so a small supply can meet a large audience.

Other limits. Most of the data are from the United States; the Twitter sample in [[deverna-2024-superspreaders-low-credibility]] was drawn from all public tweets and is not tied to one country. Fake news is defined by lists of sources, not by checking stories. [[budak-2024-misinformation-harms]] is a review by authors of the underlying studies and adds no independent weight. A published reply to it exists and has no source note (Ecker and colleagues, 2024, Nature, record opened at https://api.openalex.org/works/doi:10.1038/d41586-024-01587-3, text not read). [[altay-2023-misinformation-on-misinformation]] argues in the same direction as the review and brings no new data.
New search, 2026-12-13. The missing outside studies now have notes. [[bergeron-boutin-2026-untrustworthy-sources-meta]], a preregistered whole-platform study, reports how many users made up 80% of exposure in 2020: 23% on Facebook and 11% on Instagram. [[deverna-2024-superspreaders-low-credibility]], a third team, confirms top-heavy sharing on Twitter. [[nelson-2018-small-disloyal-fake-news-audience]] was opened as an abstract and gives no user-share figure. In [[guess-2020-untrustworthy-websites]] the full text gives 62% of visits to the fifth of people with the most conservative news diets. That fifth was picked by diet and not by exposure, so the figure cannot be set beside a user-share statistic. The parent stays contested: "a small share of users" does not fit Facebook, where the share is about a fifth, and one-time exposure remains common.

Added 2026-12-27. [[altay-2026-misinformation-prevalence-review]], a systematic review by one author, counts 19 concentration studies. Five give a figure for exactly the top 1% of users: the median is 70% of exposure or sharing, with a range of 37% to 80%. It is a preprint, 13 of the 19 studies use Twitter/X, 12 include the United States, and it draws on studies listed here, so it is not a separate vote. Its median for meeting such material at least once is 12.0% of people. That is far below the 26.2% above and still not a tiny group. In four countries between 2017 and 2021 untrustworthy outlets took 2.3% of web visits but 14.0% of Facebook engagement ([[altay-2022-quantifying-infodemic]], same author; outlet shares, not user shares). The team behind the 2020 browsing study put exposure at 16.5% of US adults in 2024, sites written by AI not counted, with more visits per exposed person ([[dahlke-2026-ai-untrustworthy-websites-2024]]). It reports no user share of volume.

Narrow version graded solid: [[untrustworthy-source-volume-is-concentrated]]

## What would change the grade

The two conditions set at the second-key review are now met: a third team reports a user-share statistic ([[deverna-2024-superspreaders-low-credibility]]) and a preregistered study reports one ([[bergeron-boutin-2026-untrustworthy-sources-meta]]). They are credited to the narrow claim, not to this one. This claim stays contested because of its wording, not for lack of studies.

Back up to solid:
- Only if the sentence is narrowed to name the measure (volume, not ever-exposure) and the platforms. That narrowed sentence is the separate claim linked above.
- Or new data showing that on the largest platforms a share of users well below a fifth accounts for most exposure, and that one-time exposure is rare.

Stays contested or weakens:
- A study with comparable data that finds visits or shares spread evenly across users, on any major platform.
- Evidence that source lists miss most false content, and that item-level false content from mainstream or private channels is widely spread across users. The concentration result would then describe only a narrow slice.
- Data from outside the United States showing a flat distribution.

Still open: the same measure in closed messaging apps and on video platforms. The 2026 review found almost no behavioural exposure data there. The nearest held study is about a kind of channel and not about false items: on YouTube in 2020, 1.7% of a US panel supplied 80% of the minutes spent on alternative-channel videos ([[chen-2023-youtube-subscriptions]]).

The best supported narrow version is [[untrustworthy-source-volume-is-concentrated]].

The claim must not be stretched. Concentrated volume does not mean few people ever see fake news, and it does not mean the harm is small.
