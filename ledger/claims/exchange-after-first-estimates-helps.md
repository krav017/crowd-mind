---
id: exchange-after-first-estimates-helps
type: claim
claim: On numeric questions with a true answer, exchanging estimates after a private first answer, through evenly connected networks or small-group discussion, usually lowers the error of the crowd average
grade: contested
supporting: [becker-2019-wisdom-partisan-crowds, jayles-2017-social-information, navajas-2018-debates, becker-2017-network-dynamics-wisdom]
opposing: [lorenz-2011-social-influence-wisdom, almaatouq-2022-initial-estimates, becker-2021-crowd-classification]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from crowd-wisdom-needs-independence: a preregistered study of 1,120 people with an internal replication (Becker 2019) plus the same result from unrelated labs (Jayles 2017, Navajas 2018); no failed replication of the narrow statement was found"}
  - {date: 2026-12-13, grade: contested, reason: "gurcay-2015 removed from supporting: its full text tests individual gains (second estimates beat first), not the crowd average. The sentence covers two routes. Averaged peer information meets the solid rule (Becker 2019 preregistered with internal replication; Jayles 2017 independent). Small-group discussion now rests on one study, Navajas 2018, one event. The sentence is wider than the part that meets the rule, so the lower grade stands until a second independent discussion source is noted."}
  - {date: 2026-12-13, grade: contested, reason: "Re-checked against the new note mercier-2022-discussion-crowds-wiser. It is a different team, but the format is free discussion in rooms of about 20 to 200 people, not small groups or evenly connected networks, and the crowd mean improved on one of two numeric questions and did not on the other. It is not a second independent confirmation of the small-group route. Grade unchanged."}
review:
  date: 2026-12-13
  by: skeptic
  note: "Edited by its author (skeptic) after the gurcay-2015 full-text correction. The earlier librarian signature no longer covers this text: a librarian must re-check and re-sign before status returns to verified."
  update: "2026-12-13 skeptic: the stale sentence saying Mercier and Claidiere has no source note is replaced by what mercier-2022-discussion-crowds-wiser shows (PubMed abstract and HAL manuscript re-read today: aggregate gain on Elevators in all six groups, none on World Cup, rooms of 20 to 208). The note is cited in the body as context, not added to supporting, because its format falls outside the claim's two routes. The first upgrade condition no longer names it as the example. Grade stays contested. Status set to reviewed; the librarian countersign below covered the earlier text and must be renewed before verified."
countersign:
  - {by: librarian, date: 2026-12-13, result: verified, note: "Opened all seven supporting and opposing notes plus gurcay-2015. Numbers in the body (1,120 people; 24 networks; 35% and 31%; N = 5,180; 144; 2,885 in four datasets) match the notes. Grade follows the rule: averaged peer information meets solid (Becker 2019 large-preregistered plus independent Jayles 2017), the discussion route rests on Navajas 2018 alone, so the wider sentence stays contested. Stale on signing: the body says Mercier and Claidiere has no source note; mercier-2022-discussion-crowds-wiser now exists (draft). It shows a crowd-mean gain on one of two numeric questions, in large rooms, via a shared underestimate. The librarian reads that as not enough for a second independent confirmation; grade decision left to the skeptic."}
  - {by: librarian, date: 2026-12-13, result: verified, note: "Re-sign after the skeptic replaced the Mercier sentence. Opened mercier-2022-discussion-crowds-wiser and re-fetched its PubMed abstract (PMID 34620497: N = 1958, groups of 22 to 212). Body statements match the note: 1,958 visitors; rooms of 20 to 208 (the HAL manuscript figure, which the note records beside the abstract range); Elevators error of the mean fell in all six groups; World Cup two up, two down; the gain came on a shared underestimate. Re-opened the other seven cited notes plus gurcay-2015: 1,120 people, all 24 networks, 35% and 31% (becker-2019 full-text check); N = 5,180 (navajas-2018); 144 (lorenz-2011); 2,885 in four datasets (almaatouq-2022). Gurcay is correctly described as an individual-level result. Mercier is cited as context, not support, which fits its format. Grade contested follows the rule: the discussion route still rests on Navajas 2018 alone."}
skeptic_fix_r6:
  date: 2026-12-20
  agent: skeptic
  trigger: "Sweep g4 F2-1 and F2-2: the becker-2021-crowd-classification note (status verified, reviewer skeptic, last_checked 2026-12-20) now records that the mean-up, vote-down split rests on a reanalysis with thresholds set after the fact."
  changes:
    - "Limits and counter-evidence, becker-2021 sentence. Old: the mean can improve while the majority gets worse. New: same, plus that the split comes from a reanalysis of three data sets with no vote, thresholds imposed after the fact at every percentile, and no no-exchange comparison (becker-2021 note, Method, Reanalysis, pp. 18-19; Replication and critique)."
  grade_effect: "none. contested stands; becker-2021 stays in opposing, with its scope stated."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
countersign_r6:
  date: 2026-12-20
  agent: librarian
  checked:
    - "becker-2021 sentence against becker-2021-crowd-classification and the arXiv preprint 2104.11300 (re-opened 2026-12-20): reanalysis of three published data sets with no decision threshold; thresholds set after the fact at every percentile from 1% to 99% of first answers (pp. 18-19); no comparison with groups that did not exchange (note, Method and Replication and critique). Match."
    - "Independence by hand: becker-2019, becker-2017 and becker-2021 are centola-lab; jayles-2017 and navajas-2018 share no surname with them or each other. Supporting: 3 units. Right."
    - "Lists: all 7 notes verified true with status verified. Grade contested: allowed; the discussion route rests on one study."
    - "Wording: no 7-token run shared with the OpenAlex abstracts of the cited notes or the becker-2021 preprint (script check)."
    - "Frontmatter loads with no duplicate keys."
  verdict: "signed; status verified"
skeptic_fix_r6c:
  date: 2026-12-20
  agent: skeptic
  trigger: "Theorist T-B2 pass corrected the twin text in frontier/hypothesis-exchange-helps-mean-hurts-vote.md and frontier/hypothesis-blind-first-forecast-gain.md. The becker-2021 sentence here blurred the preregistered vote-only experiment with the post hoc numeric reanalysis."
  opened:
    - "library/frontier-2020s/becker-2021-crowd-classification.md: Method (vote-only experiment preregistered, 20 subjects a trial, 5 tasks x 3 thresholds x 4 replications = 60, no numbers exchanged; reanalysis of Lorenz 2011, Gurcay 2015 and Becker 2017, thresholds set after the fact at every percentile 1% to 99%, pp. 18-19; no no-exchange comparison in either analysis); Key findings (N = 26 wrong-start groups lost 6.3 points, N = 33 right-start gained 9.3, pp. 15-16; mean improved in 72%, 55%, 68% of trials, pp. 20-21); Replication and critique (one analysing team, centola-lab; split rests on the reanalysis alone)."
    - "becker-2019, becker-2017, jayles-2017, navajas-2018, gurcay-2015, mercier-2022, lorenz-2011 and almaatouq-2022 notes: body numbers re-read and matched (1,120; 24 networks; 35% and 31%; no registry named; France and Japan; N = 5,180; chat in groups of 8 to 10, individual-level tests; 1,958, 20 to 208, six groups; 144; 2,885 in four data sets)."
  changes:
    - "Limits and counter-evidence, becker-2021 sentence. Old: the gain does not carry over to votes; the mean-up, vote-down split from a reanalysis of three data sets with thresholds after the fact and no no-exchange comparison. New: the preregistered vote-only experiment (60 trials of 20; wrong-start groups -6.3 points, right-start +9.3) stated apart from the post hoc reanalysis of the Lorenz 2011, Gurcay 2015 and Becker 2017 data sets, which alone carries the split, with thresholds set after the fact and no no-exchange control in either analysis (note, Method and Key findings, pp. 15-16, 18-19; Replication and critique). Added: the reanalysis found the mean improved in 72%, 55% and 68% of trials (Key findings, pp. 20-21), and one reanalysed set is becker-2017, already in supporting."
  grade_effect: "none. contested stands: the discussion route still rests on navajas-2018 alone. becker-2021 stays in opposing as a limit on votes, with its scope and its tie to becker-2017 stated."
  wording_check: "7-token script check of the body and this block against OpenAlex abstracts (re-fetched 2026-12-20) of every cited note, with PubMed abstracts for ehret-2022 (PMID 36138223) and mercier-2022 (PMID 34620497); 0 shared runs of 7 tokens. No abstract was served for navajas-2018 (OpenAlex, Crossref, Semantic Scholar) or galton-1907 (OpenAlex); not checked against those two. None of the 23 records is marked retracted."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
countersign_r6c:
  date: 2026-12-20
  agent: librarian
  opened:
    - "becker-2021-crowd-classification note, read in full after the skeptic's review_r6sign2 (status verified, reviewer skeptic, 2026-12-20; findings unchanged since review_r6sign)."
    - "https://arxiv.org/pdf/2104.11300 (HTTP 200, 1,114,437 bytes; printed page numbers equal PDF pages): 6.3 and 9.3 with N = 26 and N = 33 on p. 15; percentile thresholds on p. 18; 72%, 55% and 68% on p. 21."
    - "becker-2019, becker-2017, jayles-2017, navajas-2018, gurcay-2015, mercier-2022, lorenz-2011 and almaatouq-2022 notes, at the lines that carry the body's numbers."
    - "OpenAlex records for all nine cited DOIs (HTTP 200, 2026-12-20). Abstracts served for seven; mercier-2022 from PubMed efetch (PMID 34620497); navajas-2018 from its arXiv record 1703.00045 (export.arxiv.org API, HTTP 200), which the skeptic could not obtain. None is marked retracted."
  checked:
    - "Split stated right. Vote-only experiment: preregistered, 20 subjects a trial, 5 tasks x 3 thresholds x 4 replications = 60 trials, no numbers exchanged; wrong-start groups (N = 26) down 6.3 points, right-start (N = 33) up 9.3 (note, Method and Key findings, pp. 15-16). Reanalysis: Lorenz 2011, Gurcay 2015 and Becker 2017 data, no vote in the originals, thresholds set after the fact at every percentile from 1% to 99%, no no-exchange comparison in either analysis (note, Method, pp. 18-19; Replication and critique). All match."
    - "Mean improved in 72%, 55% and 68% of trials: in the note's Key findings, section 5.2, which the note pages as pp. 19-21; the preprint puts the sentence on p. 21, so the claim's 'pp. 20-21' covers it."
    - "Independence: becker-2017 is first-authored by Becker and is one of the three reanalysed sets; becker-2021, becker-2017 and becker-2019 all carry centola-lab. The body says becker-2021 is not independent of the support. Right."
    - "Other body numbers match their notes: 1,120 people, 24 networks, 35% and 31%, no registry named (becker-2019); France and Japan (jayles-2017); N = 5,180 and four group answers (navajas-2018); individual-level tests after chat (gurcay-2015); 1,958 visitors, rooms of 20 to 208, all six Elevators groups, World Cup two up and two down, a shared low start (mercier-2022); 144 (lorenz-2011); 2,885 in four data sets (almaatouq-2022)."
    - "Grade contested is justified. The averaged-estimate route has becker-2019 (large-preregistered, with an internal replication) plus jayles-2017 from another lab, but the sentence also covers small-group discussion, which rests on navajas-2018 alone; mercier-2022 falls outside both routes. becker-2021 adds a limit on votes, not a new independent unit."
    - "Lists: all seven supporting and opposing notes are verified true with status verified."
    - "7-token check of the whole file against the abstracts above: 0 shared runs. Against the becker-2021 preprint text, one run, the list 'in 72%, 55% and 68% of trials', which is numbers and function words only; not counted as copied prose."
    - "Frontmatter loads under a strict loader with no duplicate keys."
  advisory: "Not blocking. The 72%, 55% and 68% figures sit on preprint p. 21; a later edit could give that single page instead of pp. 20-21."
  verdict: "signed; status verified"
skeptic_fix_r6d:
  date: 2026-12-20
  agent: skeptic
  trigger: "Librarian advisory in this file: the 72%, 55% and 68% figures sit on one page."
  location: "Limits and counter-evidence, becker-2021 reanalysis sentence"
  before: "(note, Key findings, pp. 20-21)"
  after: "(note, Key findings, p. 21)"
  opened: "https://arxiv.org/pdf/2104.11300 (HTTP 200, 1,114,437 bytes): the sentence with 72%, 55% and 68% is on PDF p. 21; p. 20 does not hold it."
  grade: "unchanged; locator only. No grade_history row."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
countersign_r6d:
  date: 2026-12-20
  agent: librarian
  answers: "skeptic_fix_r6d (locator for 72%, 55% and 68% narrowed to p. 21)"
  opened:
    - "https://arxiv.org/pdf/2104.11300 (HTTP 200, 1,114,437 bytes, re-downloaded 2026-12-20). PDF p. 21, printed page 21: the sentence giving 72%, 55% and 68% for the Lorenz, Gurcay and Becker data. PDF p. 20 holds none of the three figures."
    - "library/frontier-2020s/becker-2021-crowd-classification.md, Key findings (Reanalysis) and review lines."
    - "OpenAlex records by DOI for all nine linked notes (HTTP 200, 2026-12-20); none marked retracted. Abstracts served for seven; mercier-2022 from PubMed efetch (PMID 34620497); navajas-2018 from arXiv 1703.00045 (export.arxiv.org)."
  checked:
    - "Locator p. 21 is right for all three figures. The note pages its Reanalysis bullet as pp. 19-21 and its review as pp. 20-21; both ranges contain p. 21, so the claim's single page does not contradict the note."
    - "Body otherwise unchanged; grade contested holds, since the small-group discussion route still rests on navajas-2018 alone."
    - "7-token check of the whole file against all abstracts above: 0 shared runs. Against the preprint text: one run, 'in 72%, 55% and 68% of trials', numbers and function words only; not counted as copied prose."
    - "Frontmatter loads under a strict loader with no duplicate keys."
  advisory: "Not blocking. The becker-2021 note could narrow its own locator for the three figures to p. 21 at its next edit."
  verdict: "signed; status verified"
carryback_p8: {date: 2026-12-27, added: [farrell-2011-social-influence-letter, almaatouq-2020-adaptive-networks, frey-2021-sequential-wisdom, da-2020-harnessing-wisdom-crowds, simoiu-2019-wisdom-at-scale, kontalexi-2026-mean-vs-median, burdea-2025-communication-voting-truth], thin_lines_changed: 1, r3_fix: {date: 2026-12-27, added: [burdea-2025-communication-voting-truth], changed: "advisory in work/r3-countersign.md: the outside study of talk before a vote named beside becker-2021; in neither list"}, r5_twins: {date: 2026-12-27, added: [mellers-2014-forecasting-tournament], changed: "group sizes that go with 1,958 people corrected to 22 to 212; tournament contrast named as outside the claim, since the report does not say whether a private first forecast came first; lists and units unchanged at 3 for, 3 against, 1 on both sides, 5 in all"}}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; 15 cited notes read. The four data sets of Almaatouq 2022 match its note. Frey, Da and Simoiu do test exposure before the first answer. 5 units by author lists (Becker and Centola papers count once). Contested right: small-group discussion still rests on Navajas 2018; library grep on discussion, teams and estimates found no second test of the crowd average (gurcay-2015 tests members, mellers-2014 a reanalysed tournament, burdea-2025 votes).", verdict: pass, r3_recheck: {date: 2026-12-27, checked: "git diff HEAD read: one passage on burdea-2025 added. Figures and scope match the note; the abstract at OpenAlex agrees on direction. In neither list, right: it measures votes. Units 3 for, 3 against, 1 on both sides, 5 in all; contested. No new prose hit.", verdict: pass}, r5_twins_sign: {date: 2026-12-27, checked: "mercier-2022 note: 1,958 goes with 22 to 212; the manuscript's Method gives 20 to 208 without explanation. Ungar 2012 opened: it does not say that people forecast alone first, so the tournament is rightly outside this claim. Units 3 for, 3 against, 1 on both sides, 5 in all. The two run hits sit in older dated records. wording_check offline cross on the whole file and a 7-word run test on the pages opened: 0 prose hits in the new text.", verdict: pass}}
---
## Why this grade

Parent claim: [[crowd-wisdom-needs-independence]]

The statement is narrow on purpose. It covers numeric questions with a known answer, a private first answer, and exchange that no single voice dominates.

Support comes from three labs. [[becker-2019-wisdom-partisan-crowds]] is the strong item: a preregistered design with 1,120 people. The error of the group mean fell in all 24 networks, by 35% on average. A second experiment in the same paper repeated the design and found a 31% fall. It extends [[becker-2017-network-dynamics-wisdom]] from the same lab. Unrelated teams agree. [[jayles-2017-social-information]], in France and Japan, found social information improved collective accuracy. [[navajas-2018-debates]], N = 5,180, found averaged small-group consensus answers beat averaged first answers. [[gurcay-2015-social-influence-estimation]] is not support for this claim. Its full text tests individuals: after online chat, second estimates beat first estimates, but no table tests the group median against an independent crowd. It shows that discussion improves members, which is a different claim.

Why contested, not solid. The sentence names two routes. Averaged peer information, the route in Becker 2019, Becker 2017 and Jayles 2017, meets the solid rule: a large preregistered study with an internal replication, plus an unrelated lab. Small-group discussion rests on Navajas 2018 alone: one event, one audience, not preregistered. With Gurcay 2015 removed, that route has no second independent source in the library. A study by a different team, [[mercier-2022-discussion-crowds-wiser]], now has a source note, and it does not fill the gap. Its 1,958 visitors discussed freely in rooms of 22 to 212 people, not in small groups (note, Key findings; the Method section of the manuscript gives 20 to 208 and does not explain the gap). The error of the group mean fell in all six groups on one numeric question and did not fall on the other, where two groups improved and two got worse. The one gain came where most people shared an underestimate. It shows that large-room discussion did not harm the crowd mean on these two questions; it does not show that small-group discussion usually lowers it. It is not counted as support.

Limits and counter-evidence. The preregistered study and the original finding share one lab, and the paper names no registry. [[lorenz-2011-social-influence-wisdom]], 144 people, saw no gain in collective error. It is older and smaller, and no replication of it was found. [[farrell-2011-social-influence-letter]] replied that its data show less spread, not less accuracy, and a gain for individuals. [[almaatouq-2022-initial-estimates]], a pooled reanalysis of four experiments with 2,885 people, shows the result depends on how first estimates are distributed. So "usually" does not mean "always". The four are Lorenz 2011, Becker 2017, Gurcay 2015 and Becker 2019, all cited here, so it adds no independent data on either side. Even ties are not the only shape that works: groups of 12 that could rewire toward accurate members cut group error by 18% against fixed networks ([[almaatouq-2020-adaptive-networks]]). [[becker-2021-crowd-classification]] warns that the gain may not carry over to votes, on two kinds of evidence of unequal weight. Its own experiment was preregistered and exchanged votes only, in 60 trials of 20 people. Groups whose first majority was wrong lost 6.3 points of accuracy on average; groups that started right gained 9.3 (becker-2021 note, Method and Key findings, pp. 15-16). No numbers were exchanged, so that experiment cannot show a mean improving while the vote worsens. That split comes from a post hoc reanalysis of three earlier numeric data sets, Lorenz 2011, Gurcay 2015 and Becker 2017, which had no vote. The authors set vote thresholds after the fact at every percentile of first answers, and neither analysis has a no-exchange control (note, Method, Reanalysis, pp. 18-19; Replication and critique). On this claim's own measure the reanalysis leans the other way: the mean improved in 72% of trials in the first set, 55% in the second and 68% in the third (note, Key findings, p. 21). One of the three sets is [[becker-2017-network-dynamics-wisdom]], already in supporting, and the analysing team shares its lab, so the item is not independent of the support. For votes, talk is not the same as a tally. In [[burdea-2025-communication-voting-truth]], by an unrelated team, a short chat in groups of five raised the share of right group votes from 53.1% to 59.7%, with gains on hard items and losses on easy ones (note, Key findings, pp. 7-8). It measured true-or-false votes, not an average of estimates, so it is in neither list and does not fill the gap on small-group discussion. Opinion questions, and exposure before the first answer, are outside this claim. The harm found in [[frey-2021-sequential-wisdom]], [[da-2020-harnessing-wisdom-crowds]] and [[simoiu-2019-wisdom-at-scale]] came from that early exposure and is not counted here. Nor is a gain found in a forecasting tournament, where people who saw the spread of others' forecasts did better than people kept blind (a 2012 report by the tournament team, recorded in the [[mellers-2014-forecasting-tournament]] note). The report does not say whether they had first forecast alone, so it does not test this claim. A 2026 preprint on the Simoiu data proves, for its model of such early exposure, that a shown mean does no harm while a shown median can ([[kontalexi-2026-mean-vs-median]]).

## What would change the grade

Up to solid:
- A verified source note for a second, independent study of small-group discussion that measures the crowd average across more than two questions. [[mercier-2022-discussion-crowds-wiser]] does not meet this: large rooms, two numeric questions, one gain and one null.
- Or narrowing the sentence to exchange of averaged peer estimates, which the current sources already meet. That would be a new, narrower claim.

Down to dead, or narrowed:
- A preregistered replication of the Becker 2019 design by an unrelated lab in which the error of the group mean does not fall in most networks.
- A meta-analysis of before-and-after crowd error in which exchange after a private first answer helps in fewer than half of the designs.
- Evidence that the gain in Jayles 2017 and Navajas 2018 comes only from correcting a shared underestimation bias, and reverses on questions without that bias.

Narrower still, if a study crosses network structure with the distribution of first estimates and finds evenly spread exchange raises error on heavy-tailed questions. The claim would then need the words "on questions where first answers are not heavy-tailed".

No change: further same-lab studies, or more evidence that discussion improves individual estimates. Neither adds an independent test of the crowd average after discussion.
