---
id: misinformation-spread
type: model-card
title: Misinformation
branch: 7
grade: contested
sources: [vosoughi-2018-true-false-news, juul-2021-cascade-size-matching, drolsbach-2023-community-fact-checked, pfander-2025-news-judgements-meta, grinberg-2019-fake-news-twitter, baribi-bartov-2024-supersharers, allen-2020-fake-news-ecosystem, altay-2023-misinformation-on-misinformation, altay-2026-misinformation-prevalence-review, deverna-2024-superspreaders-low-credibility, bergeron-boutin-2026-untrustworthy-sources-meta, altay-2022-quantifying-infodemic, cinelli-2020-covid-infodemic, tay-2026-short-format-claims, aslett-2023-online-search-misinformation, allen-2024-vaccine-skeptical-facebook, moore-2023-untrustworthy-websites-2020, guess-2020-untrustworthy-websites, dahlke-2026-ai-untrustworthy-websites-2024, dechene-2010-truth-effect-meta, mosleh-2025-news-quality-seven-platforms]
related: [conspiracy-belief, prebunking, debunking, epistemic-vigilance, virality-drivers, structural-virality, echo-chambers, engagement-ranking, informational-cascades, propaganda, moral-outrage]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the rewritten bullet against the dechene-2010 note, signed today, and the 2026 full text (PMC13066098): d = 0.39 to 0.50, g = 0.37 over 182 studies, headlines 0.17 (0.01 to 0.34) against 0.41 for plain statements, 309 of 366 effect sizes on plain statements: match, and less than half is right. Grade unchanged; sources verified and cited; carryback.py at score 5 read. wording_check --cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Failed points cured. Compared with the notes: moore-2023 (26.2%, 22.5 to 29.8, against 44.3%), dahlke-2026 (16.5%), guess-2020 (62%), dechene-2010, altay-2026 (median 70%, 37 to 80), mosleh-2025; all match. The 2026 repetition pool was read in full text (PMC13066098, NCBI efetch): 309 effects from standard statements, 43 from news headlines, 12 from claims, no moderation by truth status. Fixed in place, three wordings: most, not all, of the repeated items are trivia and other plain statements; repetition works against doubt (the pool finds it helps true and false items alike) and the doubt is less once met before; the grade line names the systematic review beside the meta-analyses. Grade contested kept. wording_check --offline --cross: 0 prose hits.", verdict: minor}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: frontmatter record only (theorist_fix_r6, base-rate entry, the old value): stored source wording replaced by a pointer. No body line is in the diff. The new and note values of the entry keep the facts (0.15% of all daily media consumption; 14.2% of daily media time). Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 1 prose hit, line 86, the share 5.2% with its object, classed fact-string in work/cross-triage-rest.md; a figure, not a restated finding.", verdict: pass}
glossary:
  misinformation: false or misleading content, whatever the intent of the person who passes it on
  supersharer: one of the few accounts that produce most of the fake news shared in a panel
  cascade size matching: comparing only cascades that reached the same number of people, so that size does not masquerade as structure
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true and status verified. Re-fetched the abstracts of Vosoughi 2018, Grinberg 2019, Baribi-Bartov 2024, Pfander 2025, Drolsbach 2023 and Allen 2020 (PubMed): 126,000 stories, 1% and 80%, 0.1%, 2,107 of 664,391, 5.2%, d = 1.12 and 0.32, 36.62%, 0.15% and 14.2% all match."
    - "Grade contested stands and equals the ledger claims false-news-spreads-faster-than-true and fake-news-exposure-is-concentrated. The one meta-analysis covers judgment, not spread."
    - "No retraction flags on OpenAlex. Counter-evidence (size matching, community fact-checks, supersharer reach, definition critique) is stated fairly. Four rival explanations, ten sections, usable diagnostic questions. No trading instruction. No text close to source wording."
  fixes:
    - "Evidence, grade bullet: the statement that the concentration finding lacks independent replication contradicted the Grinberg note and the ledger claim, which cite other teams; reworded. Grade unchanged."
theorist_fix_r6:
  date: 2026-12-20
  agent: theorist
  answers: "r6-fixlist item 10"
  changed:
    - {where: "Evidence, base-rate bullet", old: "(old wording removed 2026-12-26; see git history)", new: "In US data, fake news was 0.15% of all daily media consumption; numbers unchanged", note: "allen-2020 Key findings (14.2% of daily media time; 0.15% of the daily media diet)", finding: "item 10 (wording)"}
recheck_r6:
  date: 2026-12-20
  auditor: skeptic
  verdict: pass
  scope: "Skeptic recheck of theorist_fix_r6 (r6-fixlist item 10), work/gate5/recheck-r6.md."
  findings:
    - "Item 10 resolved: the base-rate bullet no longer shares a 7-token run with the Allen 2020 abstract; numbers unchanged (0.15%, at most 14.2%)."
  checked:
    - "Changed sentence against allen-2020-fake-news-ecosystem (Key findings: 0.15% of the daily media diet; at most 14.2% of daily media time); note verified: true and status verified; meaning and numbers match."
    - "Wording: no 7-token run shared with the Allen 2020 abstract (PubMed 32284969), script check of the card body."
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32284969&rettype=abstract&retmode=text"
  fixes: []
  twins: []
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): misinformation-spread, 1 frontmatter row (reword by pointer; the line 74 row is a fact-string, no action)'
  opened:
  - 'Frontmatter record theorist_fix_r6 read. No body line changed, so no note was re-read.'
  changes:
  - 'Frontmatter only: the stored old wording in theorist_fix_r6 (changed, base-rate bullet, old) replaced by a pointer. The rest of the record is kept. Body unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-27, added: [altay-2026-misinformation-prevalence-review, deverna-2024-superspreaders-low-credibility, bergeron-boutin-2026-untrustworthy-sources-meta, altay-2022-quantifying-infodemic, cinelli-2020-covid-infodemic, tay-2026-short-format-claims, aslett-2023-online-search-misinformation, allen-2024-vaccine-skeptical-facebook], thin_lines_changed: 1, r2_sign58: {date: 2026-12-27, added: [moore-2023-untrustworthy-websites-2020, guess-2020-untrustworthy-websites, dahlke-2026-ai-untrustworthy-websites-2024, dechene-2010-truth-effect-meta, mosleh-2025-news-quality-seven-platforms], thin_lines_changed: 1, changed: "claim: concentration is in volume, not in who is ever exposed; browsing series for 2016, 2020 and 2024 added; repetition set beside discernment; pooled top-1% figure and a sample no fact-checker picked added; four works of one author line counted as one; grade untouched"}, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "repetition line: the 2010 sizes as the 2026 meta-analysis reports them replace 'size not in the abstract'; the headline figure, g = 0.17, added; grade untouched"}, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "Boundary conditions, Evidence and the fact-checker rival: the authors' own test on 13,240 unchecked cascades added from the vosoughi-2018 note; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Three passages against the 2018 paper, p. 1150 (13,240 cascades, three students, 2016) and the mosleh-2025 note. No outside repeat is claimed. Contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
---
## Claim
False content can out-travel true content among fact-checked rumors, but most of its volume is made, shared and viewed by a small, motivated minority, even though many more people meet it at least once, and most readers can tell it from true news when asked to judge headlines.

## Mechanism
1. Supply. A small set of sources and heavy sharers produce most false content. They share by hand and persistently.
2. Appeal. A false story is free of facts, so it can be more novel and more emotionally charged than a true one. See [[virality-drivers]] and [[moral-outrage]].
3. Sharing. People pass on what is surprising or useful to their side. Sharing is not belief.
4. Reach. A larger share-per-exposure rate yields larger cascades. The route through the network looks the same as for true news of equal size. See [[structural-virality]].
5. Filtering. Most receivers check the story against prior beliefs and source trust, and reject it. See [[epistemic-vigilance]]. Repetition works against this filter.
6. Concentration. Exposure piles up among people who seek such content and already agree with it. See [[echo-chambers]].

## Boundary conditions
- The reach advantage is shown for Twitter, 2006 to 2017, mainly for stories that professional fact-checkers chose to check. The authors' own test on unchecked rumors covers one year, 2016.
- The sign flips under a different selection of posts on the same platform.
- Most concentration figures come from United States elections, from Twitter and from lists of fake news sources. The skew was weaker on Facebook. For TikTok, YouTube, WhatsApp and Telegram, behavioural exposure is close to unmeasured ([[altay-2026-misinformation-prevalence-review]], Key findings). Misleading content from mainstream outlets is not counted.
- Low average exposure does not mean low harm. Harm may sit in the tail.

## Evidence
- Reach. An observational study of about 126,000 fact-checked stories on Twitter found false stories beat true ones on every diffusion measure, most of all in politics, and that bots did not explain the gap ([[vosoughi-2018-true-false-news]]). The same authors found nearly the same gap in 13,240 cascades that no fact-checker had covered, with three students as judges (same note, p. 1150). Another team's sample, also not picked by fact-checkers, leans the same way, weakly. On seven platforms, a user's posts linking to the lowest-quality sites drew roughly 7% more engagement than the same user's posts linking to the highest-quality ones. That study rates sources and not stories, and good-quality news drew far more engagement in total ([[mosleh-2025-news-quality-seven-platforms]]). The ledger grades [[false-news-spreads-faster-than-true]] as contested.
- Concentration. In a 2016 panel of registered voters, 1% of individuals received 80% of fake news exposures and 0.1% produced nearly 80% of shares ([[grinberg-2019-fake-news-twitter]]). In 2020, 2,107 voters out of 664,391 produced 80% of fake news shares ([[baribi-bartov-2024-supersharers]]). Both come from one research line. Other teams agree in part. On Twitter in 2020, removing the 1,000 top-ranked accounts removed 73 to 78% of retweeted low-credibility content ([[deverna-2024-superspreaders-low-credibility]]). On Facebook the skew was milder: 23% of users took 80% of exposure to untrustworthy sources, and on Instagram 11% did ([[bergeron-boutin-2026-untrustworthy-sources-meta]]; one of its 30 authors also worked on the 2016 panel). A 2026 review found 5 studies with a figure for exactly the top 1% of users. In the median one, that 1% held 70% of exposure or sharing; the range runs from 37% to 80% ([[altay-2026-misinformation-prevalence-review]]). All of this is about volume. It does not mean that few people ever meet false content; see Best counter-evidence. The ledger grades [[fake-news-exposure-is-concentrated]] as contested and the narrower [[untrustworthy-source-volume-is-concentrated]] as solid.
- Base rate. In US data, fake news was 0.15% of all daily media consumption, and news of any kind at most 14.2% ([[allen-2020-fake-news-ecosystem]]). In four countries in 2020, untrustworthy outlets took 2.3% of web visits but 14.0% of Facebook engagement ([[altay-2022-quantifying-infodemic]]). A 2026 systematic review puts the median at 1.3% of the online diet in behavioural studies, while 57.7% of survey respondents say they have seen misinformation ([[altay-2026-misinformation-prevalence-review]]).
- Discernment. A preregistered meta-analysis of 67 articles and 194,438 participants found true news rated more accurate than false news, d = 1.12. Readers erred toward doubt: they were better at rejecting false news than accepting true news, d = 0.32 ([[pfander-2025-news-judgements-meta]]).
- Grade. The meta-analyses and the systematic review cited here cover judgment and how much people meet or share, not the reach gap between true and false stories. That gap lacks an independent replication in the library. The altay-2023 note records a 2020 study, without a note of its own, in which fake and real news spread in distinct ways on Weibo and on Twitter in Japan; no check at equal cascade size is on record. The concentration finding has support from other teams, but the size of the skew differs by platform and by measure. The card cannot out-grade the ledger, so it is contested.

## Best counter-evidence
- A reanalysis of the same Twitter data compared cascades of equal size. The gaps in depth, breadth and speed almost vanished. What remains is that false checked stories reached more people ([[juul-2021-cascade-size-matching]]).
- On posts checked by Twitter's community fact-checkers, misleading posts got an estimated 36.62% fewer retweets than others ([[drolsbach-2023-community-fact-checked]]). Same platform, opposite sign.
- Across five platforms early in the COVID-19 pandemic, reliable and questionable sources spread in the same pattern ([[cinelli-2020-covid-infodemic]]). That study classed sources, not single stories.
- Meeting it once is common. In tracked browsing of a US panel of 1,151 adults, 26.2% visited an untrustworthy site at least once around the 2020 election (95% interval 22.5% to 29.8%), against 44.3% in 2016. Older adults and conservatives were the most exposed ([[moore-2023-untrustworthy-websites-2020]]). The same team puts 2024 at 16.5%, sites written by AI not counted, with more visits per exposed person ([[dahlke-2026-ai-untrustworthy-websites-2024]]). Neither study gives a user-share figure for volume. In 2016 the fifth of people with the most conservative news diets made 62% of the visits ([[guess-2020-untrustworthy-websites]]; two of its authors also worked on the Facebook study above). That group was picked by diet, not by exposure, so the figure cannot be set beside 1% of people taking 80%.
- Repetition works against doubt. A meta-analysis of 51 studies found that a statement seen before is rated truer than a new one ([[dechene-2010-truth-effect-meta]]; trivia statements; d = 0.39 to 0.50, as a 2026 meta-analysis reports it). That later pool, recorded in the same note, covers 182 studies and gives g = 0.37. Most of its items are trivia and other plain statements. For news headlines, the closest match to this card, the effect is less than half as large: g = 0.17 (interval 0.01 to 0.34), against 0.41 for plain statements. The note also records a 2015 experiment in which repetition helped even statements that people knew to be false. Readers can separate true from false on average and still doubt a false story a little less once they have met it before.
- Against the minimal view: supersharers still reached 5.2% of registered voters using Twitter ([[baribi-bartov-2024-supersharers]]). A small supply can meet a large audience.
- The discernment studies use survey ratings of already checked items. Fresh falsehoods met while scrolling may be harder to spot. A 2026 critique says the headline-rating design supports conclusions about judging a short claim and little beyond that ([[tay-2026-short-format-claims]]). In four experiments, being told to search online before judging a news story raised belief in false ones; in the first, the chance of rating it true rose by 0.057 ([[aslett-2023-online-search-misinformation]]).
- Counting only flagged falsehoods can miss most of the harm. A study of Facebook in early 2021 estimated that unflagged, mostly mainstream, vaccine-skeptical stories lowered vaccination intentions 46 times as much in total as flagged misinformation did ([[allen-2024-vaccine-skeptical-facebook]]).
- A critique argues that results hinge on how misinformation is defined ([[altay-2023-misinformation-on-misinformation]]). It is an argument, not new data. Its lead author also led the four-country study, co-wrote the discernment meta-analysis and wrote the 2026 prevalence review, all cited above, so the four are one line of work. A published reply to the minimal view exists (Ecker and colleagues 2024, recorded in the altay-2023 note); its text was not read.

## Rival explanations
- Selection, not influence. People who already hold the view seek out false content that fits it. Exposure then marks belief and does not cause it.
- Selection by fact-checkers. Checkers pick false stories that have already gone viral. The reach gap is then built into the sample. The authors' test on unchecked rumors weakens this rival but does not remove it: it is their own work on one year, and the [[vosoughi-2018-true-false-news]] note records no outside repeat (searched there: library grep, 2026-12-27).
- Independent people responding to the same signal. A shocking event sends many people to post similar false guesses at once, with no one copying anyone.
- Ranking, not readers. Feeds promote what gets reactions. See [[engagement-ranking]].

## Real example
During the 2020 United States presidential election, researchers tracked 664,391 registered voters on Twitter. A group of 2,107 produced 80% of the fake news the panel shared. They retweeted by hand, not by automation ([[baribi-bartov-2024-supersharers]]).

## How to use it
- Analysis: start from the base rate. Ask what share of attention the false content holds before forecasting any effect on a crowd.
- Marketing and sales: a false rumor about a product usually lives in a small cluster. Find the few accounts that drive it and answer with real proof where their audience is. See [[debunking]].
- Trading: a viral false story shows what a motivated minority wants to pass on. It is weak evidence of what most holders believe. This describes a mechanism, not a signal to act on.

## How it fails or backfires
- Treating share counts as belief counts overstates impact.
- Broad warnings about fake news can raise doubt about true news, where the larger room for gain already lies.
- Averages hide the tail. A low mean share can sit beside heavy use by a few.

## Diagnostic questions
1. How was the false content sampled, and who chose which items to check?
2. What share of total attention does it hold, and for whom?
3. How many accounts produce most of the shares?
4. Are engagement numbers being read as belief?
5. Did the audience hold the view before exposure?
6. Does the reach gap survive a comparison of cascades of equal size?
