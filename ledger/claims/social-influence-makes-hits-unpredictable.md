---
id: social-influence-makes-hits-unpredictable
type: claim
claim: Visible popularity makes cultural hits more unequal and less predictable
grade: contested
supporting: [salganik-2006-music-lab, salganik-2008-leading-herd-astray, macy-2019-opinion-cascades, epstein-2021-local-trends, muchnik-2013-social-influence-bias, van-de-rijt-2014-success-breeds-success, salganik-2009-web-experiments-cultural-markets, glenski-2017-rating-effects-reddit]
opposing: [van-de-rijt-2019-self-correcting, godinho-de-matos-2016-culling-the-herd]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one added passage and one reworded sentence. Lederrey sentences against the lederrey-2018 note (Method; Key findings): observational natural experiment, the same beers matched across two rating sites, second rating half a standard deviation higher after a very high first rating than after a very low one, still visible after 20 or more ratings, no count of beers in the abstract: match. Weighing it below the randomized film study is fair. Van de Rijt rewording (2026-12-26): the old wording is in git history at ebc3b01 and is not repeated here, since it carried the copied run; the new sentence says the authors read the result as a sign that cumulative advantage matters less than earlier work assumed. Same reading and same comparison as the old sentence, and consistent with the van-de-rijt-2014 note on diminishing returns to larger seeded advantages. Lists: 7 slugs exist, all verified true (glenski-2017 and godinho-de-matos-2016 are body-only and read draft pending the g-k signatures). lederrey-2018 in neither list is fair. Units: supporting 5, opposing 1. Grade contested unchanged; history rows for solid and contested on 2026-12-13 present. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "Second-key review. The only source typed as a replication, Epstein 2021, counted 549 voters in 16 worlds and stopped short of its preregistered 1,000. That meets the downgrade condition this file set. The other independent multiple-worlds study uses political opinions, not cultural products, and the self-correction critique stands unanswered."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0093 (L-B downstream, Lederrey and West)'
  opened:
  - 'library/bench/lederrey-2018-when-sheep-shop.md and library/bench/godinho-de-matos-2016-culling-the-herd.md, read in full (both verified: true).'
  - 'https://api.openalex.org/works/doi:10.1145/3178876.3186160 (200): abstract rebuilt; same product on two rating sites, half a standard deviation on the second rating, long-lasting effect; is_retracted false.'
  changes:
  - 'New search paragraph, early-signal half: the conflicting persistence result added after the quick-correction sentence.'
  lists: 'lederrey-2018-when-sheep-shop is in neither list, like the other notes of that paragraph: it bears on how long an early signal lasts, not on inequality or unpredictability across worlds.'
  grade_effect: none; contested stands.
  twins: 'python3 tools/twins.py --slug lederrey-2018-when-sheep-shop: no copy outside the note. No other ledger file cites godinho-de-matos-2016 or muchnik-2013.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
  pass_2:
    date: 2026-12-26
    agent: skeptic
    triage:
    - 'work/cross-triage-rest.md, item R5: line 46, class reword'
    opened:
    - 'library/bench/van-de-rijt-2014-success-breeds-success.md, Key findings read as they stood on 2026-12-26 (verified: true).'
    - 'Cached Europe PMC abstract of the van de Rijt paper, read 2026-12-26: the authors present the point as what their findings suggest.'
    changes:
    - 'Why this grade, van de Rijt bullet, second sentence: a 7-token run shared with the source abstract reworded. The triage wording said the authors conclude; the abstract hedges, so the verb "read that as" is kept.'
    grade_effect: 'none; contested stands. No changelog row.'
    status_change: 'none. Stays draft; reviewer_agent left empty for the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [salganik-2009-web-experiments-cultural-markets, glenski-2017-rating-effects-reddit, godinho-de-matos-2016-culling-the-herd, stein-2023-realtime-user-ratings], thin_lines_changed: 3, note: "the first three were already discussed in the body and now stand in the lists; stein-2023 in the body only, since it tests political statements"}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All cited notes opened with their critique sections; Glenski, Stein, Epstein, Fox, Lederrey and Godinho lines match. Units by hand: 6 for (Salganik; Macy; Epstein; Muchnik; van de Rijt; Glenski), 2 against; the van de Rijt group is on both sides. Contested stands. Carryback at 3: merton-1948 is left, an essay that does not bear. Card social-proof agrees. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade

The seed grade does not survive the second-key review. The inequality half is well supported. The unpredictability half has not been replicated at scale by an outside team for cultural products.

[[salganik-2006-music-lab]] ran parallel worlds with 14,341 participants. Showing download counts raised both inequality and unpredictability. [[salganik-2008-leading-herd-astray]] is the same lab and does not count as independent.

Two independent labs reused the design. [[macy-2019-opinion-cascades]] used political opinions with n = 4581. Influence worlds diverged, and the same position was owned by opposite parties in different worlds. That is a conceptual replication in another domain, not a test on cultural products. [[epstein-2021-local-trends]] is the only independent source typed as a replication. It reports the Music Lab pattern with images. Its full text shows 549 voters and 2,370 votes in 16 worlds, four per condition. The authors preregistered 1,000 participants, stopped early and call some analyses underpowered. This file named a small Epstein sample as a reason to downgrade. The condition is met.

Field experiments with random assignment back the causal step. [[muchnik-2013-social-influence-bias]] treated more than 100,000 items on a news site. One positive first vote raised final ratings by 25% on average. [[van-de-rijt-2014-success-breeds-success]] gave arbitrary early success in four live systems and saw later success rise each time. Both show that an early signal moves later choices. Neither measures unpredictability across parallel worlds.

Independence is not the problem. Beyond the Music Lab the supporting list holds five further first authors and labs, on different platforms and content types: Macy, Epstein, Muchnik, van de Rijt and Glenski. The problem is the rule for solid: it needs one replication, meta-analysis or large preregistered study, and the one independent replication here is small. No failed replication of the multiple-worlds result turned up in OpenAlex searches on 2026-12-13.

Counter-evidence and limits:
- [[van-de-rijt-2019-self-correcting]] is the strongest counter-evidence. In reanalysed experiments and a new one run to convergence, the better option won. Unpredictability is strong when options are close in quality or choices are few. It is weak when one option is clearly better.
- Quality bounds luck. In the 2008 study the best songs recovered.
- Negative pushes were corrected in Muchnik 2013, but on Reddit they stuck. A random down-vote cut final ratings by 37.4% for comments and by 5.15% for posts ([[glenski-2017-rating-effects-reddit]]).
- Larger seeded advantages gave little extra gain in van de Rijt 2014. Its authors read that as a sign that cumulative advantage matters less than earlier work assumed.
- No source is a large preregistered study of cultural hits. The nearest is [[stein-2023-realtime-user-ratings]]: 4,000 people, preregistered. There, visible tallies moved true-or-false ratings of political statements. It comes from van de Rijt's group, so it is not a new lab.

New search, 2026-12-13. The grade stays contested and no narrow version reaches solid. Unpredictability half: [[fox-2021-academic-literature-market]] is a second small independent multiple-worlds test, with 215 users in 4 worlds, and it is an unreviewed preprint. [[salganik-2009-web-experiments-cultural-markets]] replicates with 2,930 participants but is the same lab. [[abeliuk-2017-taming-unpredictability]] shows unpredictability depends on the ranking policy. Early-signal half: [[cai-2009-observational-learning-restaurant]] and [[godinho-de-matos-2016-culling-the-herd]] add randomized field evidence for a short-run effect, and the second finds quick correction for known, costly films. On how long an early signal lasts, the library holds a conflicting result. [[lederrey-2018-when-sheep-shop]] matched the same beers across two rating sites. After a very high first rating the second rating averaged half a standard deviation above the one that followed a very low first rating, and the effect was still visible after 20 or more ratings (note, Key findings; abstract only, with no count of beers). It is observational, so it weighs less than the randomized film study. The settings also differ: free ratings of beers there, paid and well-known films here. [[glenski-2017-rating-effects-reddit]] was proposed as the replication of Muchnik. It is not one: a random up-vote raised Reddit posts by 11.02% on average but did nothing for comments, the item type Muchnik treated. No meta-analysis of popularity-signal experiments was found. [[tucker-2011-popularity-information-field]] and [[krumme-2012-quantifying-social-influence]] qualify the inequality half.

## What would change the grade

Up to solid:
- A large preregistered multiple-worlds replication with cultural products that finds more inequality and more divergence between worlds under influence.
- Or a meta-analysis of multiple-worlds experiments.
- Or split the claim. "A visible early popularity signal raises later popularity" rests on Salganik, Muchnik and van de Rijt 2014 and looks firmer than the unpredictability half. It would still not reach solid today. No independent replication, meta-analysis or large preregistered study of that step is held, a random up-vote did nothing for Reddit comments, and the field results on how long the gain lasts conflict.

Down to dead: not plausible for the inequality half. The unpredictability half would fall if a large preregistered replication found no extra divergence between worlds, or if field data showed that seeded early advantages wash out even for products of similar quality.

The claim should be narrowed, not downgraded further, if self-correction is shown to hold only where a clear quality ranking exists.
