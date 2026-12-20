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
last_checked: 2026-12-20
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
---
## Why this grade

Parent claim: [[crowd-wisdom-needs-independence]]

The statement is narrow on purpose. It covers numeric questions with a known answer, a private first answer, and exchange that no single voice dominates.

Support comes from three labs. [[becker-2019-wisdom-partisan-crowds]] is the strong item: a preregistered design with 1,120 people. The error of the group mean fell in all 24 networks, by 35% on average. A second experiment in the same paper repeated the design and found a 31% fall. It extends [[becker-2017-network-dynamics-wisdom]] from the same lab. Unrelated teams agree. [[jayles-2017-social-information]], in France and Japan, found social information improved collective accuracy. [[navajas-2018-debates]], N = 5,180, found averaged small-group consensus answers beat averaged first answers. [[gurcay-2015-social-influence-estimation]] is not support for this claim. Its full text tests individuals: after online chat, second estimates beat first estimates, but no table tests the group median against an independent crowd. It shows that discussion improves members, which is a different claim.

Why contested, not solid. The sentence names two routes. Averaged peer information, the route in Becker 2019, Becker 2017 and Jayles 2017, meets the solid rule: a large preregistered study with an internal replication, plus an unrelated lab. Small-group discussion rests on Navajas 2018 alone: one event, one audience, not preregistered. With Gurcay 2015 removed, that route has no second independent source in the library. A study by a different team, [[mercier-2022-discussion-crowds-wiser]], now has a source note, and it does not fill the gap. Its 1,958 visitors discussed freely in rooms of 20 to 208 people, not in small groups. The error of the group mean fell in all six groups on one numeric question and did not fall on the other, where two groups improved and two got worse. The one gain came where most people shared an underestimate. It shows that large-room discussion did not harm the crowd mean on these two questions; it does not show that small-group discussion usually lowers it. It is not counted as support.

Limits and counter-evidence. The preregistered study and the original finding share one lab, and the paper names no registry. [[lorenz-2011-social-influence-wisdom]], 144 people, saw no gain in collective error. It is older and smaller and has no replication. [[almaatouq-2022-initial-estimates]], a pooled reanalysis of four experiments with 2,885 people, shows the result depends on how first estimates are distributed. So "usually" does not mean "always". [[becker-2021-crowd-classification]] shows the gain does not carry over to votes: the mean can improve while the majority gets worse. That split comes from a reanalysis of three earlier data sets that had no vote; the authors imposed vote thresholds after the fact at every percentile of first answers and ran no comparison without exchange (becker-2021 note, Method, Reanalysis, pp. 18-19; Replication and critique). Opinion questions, and exposure before the first answer, are outside this claim.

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
