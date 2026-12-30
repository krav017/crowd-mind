---
id: cumulative-advantage
type: model-card
title: Cumulative advantage
branch: 4
grade: contested
sources: [merton-1968-matthew-effect, van-de-rijt-2014-success-breeds-success, salganik-2006-music-lab, bol-2018-matthew-effect-funding, van-de-rijt-2019-self-correcting, diprete-2006-cumulative-advantage-review, muchnik-2013-social-influence-bias, salganik-2008-leading-herd-astray, glenski-2017-rating-effects-reddit, salganik-2009-web-experiments-cultural-markets, epstein-2021-local-trends, macy-2019-opinion-cascades, godinho-de-matos-2016-culling-the-herd, lederrey-2018-when-sheep-shop, fox-2021-academic-literature-market, abeliuk-2017-taming-unpredictability]
related: [social-proof, informational-cascades, feedback-loops, network-degree-and-hubs, diffusion-of-innovations, bass-diffusion-model, status-seeking, prestige-bias, virality-drivers, engagement-ranking, attention-driven-trading, wisdom-of-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Mechanism step 6, the participation rival and the glossary: near-losers are said to apply less often, as the Bol 2018 abstract has it; Rival explanations, selection bullet: the widening-gap point marked as the library's own inference (diprete-2006 note); grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Step 6, the participation rival and the glossary against the Bol 2018 abstract (non-winners apply less often, part of the gap); the selection bullet against the diprete-2006 abstract and note, which mark the widening-gap point as the library's inference. Both abstracts re-opened at OpenAlex", verdict: pass}
r6t_p8: {date: 2026-12-28, changed: "Sources: the Fox 2021 preprint and the Abeliuk 2017 note added. Evidence, repeats of the Music Lab: the held outside reuse with academic papers added with its size, Gini figures and limits, and the count stated as three outside reuses, two of them small tests among products, with its search and the one held market study left uncounted; the typed-replications line now says the preprint is a primary study (OpenAlex abstract opened; Crossref and OpenAlex searched for a journal version)"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read. fox-2021 note (Method, Key findings, Replication and critique): 48 papers, psychologists, 215 users, one control world (71 users) and three influence worlds (56, 43 and 45), Gini 0.38 against 0.66, 0.66 and 0.60, no stated preregistration: all match. OpenAlex record and abstract of 10.31222/osf.io/w968j opened: direction of both results confirmed; the figures are not in the abstract and rest on the note, since the OSF download returned 403 and was not retried. Crossref and OpenAlex title searches today: the preprint only, no journal version. The count was tried: grep of library/ for Music Lab, multiple-worlds, multiple worlds, parallel worlds and cultural market gives 12 notes; the outside reuses of the design are epstein-2021, fox-2021 and macy-2019, and abeliuk-2017 is named and left out with a reason its OpenAlex abstract bears out (no separate worlds, no sample size). The line agrees with the ledger claim, still contested. The lead is cured. Own 7-word run test against the abstract: 0 hits. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: the added sentences on glenski-2017 (11.02%, 5.15%, 37.4%), salganik-2009 (2,930 people, 48 songs), epstein-2021 (549 users, 16 worlds, planned 1,000), macy-2019 (4,581), godinho-de-matos-2016 and lederrey-2018, each compared with its note. Fixed in place: the count of independent groups said three and left out the Glenski team; it now names four. Ledger grade label matches. Sources verified and cited; wording_check 0 prose hits.", verdict: minor}
carryback_p8: {date: 2026-12-26, added: [glenski-2017-rating-effects-reddit, salganik-2009-web-experiments-cultural-markets, epstein-2021-local-trends, macy-2019-opinion-cascades, godinho-de-matos-2016-culling-the-herd, lederrey-2018-when-sheep-shop], thin_lines_changed: 1}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Boundary conditions, quality bullet); listed in work/fix-theorist-4-handoffs.md as a departure from the triage text. Compared with the Key findings of the salganik-2006-music-lab note (verified): quality mattered only in part; the top songs seldom did badly and the bottom songs seldom did well. The departure is right: the triage wording about ending near the bottom or top says more than the note holds. Both halves, the hedge (seldom) and the link are kept; the card paraphrases and does not repeat the note's one quotation. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
glossary: {Matthew effect: "Merton's name for already-recognized people receiving extra credit and attention for comparable work", multiple-worlds design: "an experiment that runs the same items in separate parallel groups to see whether outcomes diverge", participation effect: "a gap that opens partly because early losers compete less often", self-correction: "the tendency of a popularity gap that does not match quality to close as more choices accumulate"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the near-miss counter-finding recorded in the Bol note to the counter-evidence"
    - "changed 'no longer applying' and 'stopped applying' to 'applied less often' to match the abstract"
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): cumulative-advantage, 1 row (reword; twin of mimetic-desire)'
  opened:
  - 'Note salganik-2006-music-lab read (Key findings). The note holds the abstract sentence as its one quotation; the card paraphrases it and does not quote it.'
  changes:
  - 'Boundary conditions, quality bullet: reworded in my own words, the same sentence as in mimetic-desire. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
An early lead in success, even an arbitrary one, raises the chance of later success, so outcomes become more unequal than quality differences alone would make them; the effect starts easily, has diminishing returns and often fades when quality differences are clear.

## Mechanism
1. Two people or products of similar quality start level.
2. One gets an early edge: a grant, a first up-vote, a spot high on a chart. The edge can be luck.
3. The edge is visible. Others use it as a cheap signal of quality. See [[social-proof]].
4. Attention and resources flow to the leader. Work by the already known is more visible ([[merton-1968-matthew-effect]]).
5. The leader also gets more credit for the same work ([[merton-1968-matthew-effect]]).
6. Near-losers apply less often. The field thins ([[bol-2018-matthew-effect-funding]]).
7. The new success becomes the next round's signal. The loop repeats. See [[feedback-loops]].

The term has several senses ([[diprete-2006-cumulative-advantage-review]]). This card means the causal one: advantage itself produces later advantage.

## Boundary conditions
- Strongest when options are close in quality, quality is hard to judge and few choices have been made.
- Weak when one option is clearly better and many choices accumulate ([[van-de-rijt-2019-self-correcting]]).
- Returns diminish. Larger initial gifts did not produce much larger later gains ([[van-de-rijt-2014-success-breeds-success]]).
- Asymmetric on one rating system: upward pushes stuck and downward pushes were mostly corrected ([[muchnik-2013-social-influence-bias]]). The asymmetry did not carry over to another platform. In a randomized test on Reddit by another team, a random up-vote raised the final rating of posts by 11.02% on average and did nothing for comments, the item type treated in the first study. Down-votes stuck: final ratings fell by 5.15% for posts and 37.4% for comments ([[glenski-2017-rating-effects-reddit]]).
- Quality bounds luck. The highest-quality songs seldom fared badly and the lowest-quality songs seldom fared well ([[salganik-2006-music-lab]]).

## Evidence
- [[merton-1968-matthew-effect]]: the founding essay. Theory from cases of joint authorship and multiple discovery. No sample, no test.
- [[salganik-2006-music-lab]]: a web experiment with 14,341 participants. Showing earlier download counts raised both inequality and unpredictability of song success.
- [[salganik-2008-leading-herd-astray]]: the same lab, 12,207 participants. Inverted download counts became real for most songs. The very best songs climbed back.
- Repeats of the Music Lab. The original team got similar results with 2,930 new participants and 48 songs ([[salganik-2009-web-experiments-cultural-markets]]). A different lab adapted the design to images and reports more inequality and more unpredictability under social influence, with 549 users in 16 worlds; the authors stopped short of their preregistered 1,000 and call some analyses underpowered ([[epstein-2021-local-trends]]). A second outside team ran the design with 48 academic papers shown to psychologists: 215 users in one control world and three influence worlds. Download inequality, as a Gini coefficient, was 0.38 without download counts and 0.60 to 0.66 with them, and which papers led was less predictable. It is a preprint with about 50 people per world, and the text read states no preregistration; no journal version was found in Crossref or OpenAlex title searches on 2026-12-28 ([[fox-2021-academic-literature-market]]). Another lab moved the design to political positions with 4,581 participants: the same position took opposite partisan alignments in different worlds ([[macy-2019-opinion-cascades]]). That makes three held reuses of the design by outside labs, two of them small tests of inequality and unpredictability among products (searched 2026-12-28: `library/` for Music Lab, multiple-worlds, multiple worlds and parallel worlds). The count leaves out one held randomized market of science stories by an outside lab, [[abeliuk-2017-taming-unpredictability]], whose note was written from an abstract that names neither separate worlds nor a sample size.
- [[muchnik-2013-social-influence-bias]]: a randomized field experiment on a news site with more than 100,000 items. One positive first vote raised the chance of a positive next rating by 32% and raised final ratings by 25% on average.
- [[van-de-rijt-2014-success-breeds-success]]: randomized field experiments in live systems. Arbitrary gifts of money, ratings, awards or endorsements all raised later success against controls.
- [[bol-2018-matthew-effect-funding]]: a natural experiment at a grant threshold. Narrow winners gathered more than twice the funding of narrow losers over the next 8 years. Part of the gap came from losers applying less often.

At least four independent groups give randomized or near-randomized evidence for the causal step: the Music Lab team, the Muchnik team, the Glenski team, and the lab behind the Bol and van de Rijt papers. The Bol and van de Rijt papers share one lab and count as one. Two held notes are typed as replications, both of the Music Lab: one by the original lab, and one by another lab that is small and underpowered. The preprint with academic papers is typed as a primary study and is smaller still. No meta-analysis or large preregistered study of the causal step is held. The ledger claim [[social-influence-makes-hits-unpredictable]] is graded contested, and a card may not out-grade the ledger. The grade is contested.

## Best counter-evidence
[[van-de-rijt-2019-self-correcting]] reanalysed earlier experiments in which early social information favoured inferior options. In each, the better options gained over time. In a new experiment run to convergence, the better option ended up dominant in every trial. Durable success of a worse option therefore needs special conditions that block correction. The limit of this critique: its new experiment used options with a clear quality ranking, which songs and opinions often lack.

Field tests of lasting bias disagree. In a randomized experiment on a paid video-on-demand service, films moved up or down the peer-rating lists returned to their true position fairly quickly ([[godinho-de-matos-2016-culling-the-herd]]). In an observational comparison of the same beers on two rating sites, the pull of a first rating was still noticeable after 20 or more ratings ([[lederrey-2018-when-sheep-shop]]).

A second limit concerns science funding. A study of a different funder, recorded in the critique section of [[bol-2018-matthew-effect-funding]], found that near-miss applicants who stayed in the system later outperformed narrow winners. An early win brought more money in one program; it did not bring better later work in the other.

## Rival explanations
- Selection, not influence. Stable unobserved quality produces both the early win and the later wins. A widening gap is not proof that advantage causes advantage. This is the library's inference from the review's caution that the term has several meanings, not a statement of the review ([[diprete-2006-cumulative-advantage-review]], Replication and critique). Random assignment and threshold designs exist to rule this out.
- Independent people responding to the same signal. Each chooser judges quality alone and many reach the same verdict. Popularity then tracks quality with no feedback.
- Resources, not signal. An early grant buys time and equipment. Later success follows from the means, not from reputation.
- Participation. Narrow losers apply less often. The winner faces fewer rivals.

## Real example
In a large academic grant program, applicants scored just above the funding cutoff were compared with those just below. Review scores were almost identical. Over the following 8 years the narrow winners gathered more than twice as much funding. Narrow losers applied for other grants less often ([[bol-2018-matthew-effect-funding]]). The verified note does not name the program.

## How to use it
- Marketing: early real traction is worth more than the same traction later. Show true counts early. Never fabricate them; manipulated rankings reduced total downloads in [[salganik-2008-leading-herd-astray]].
- Marketing: forecast a range of outcomes for a launch, not a winner. See [[virality-drivers]].
- Sales: real early endorsements and awards are legitimate proof. Expect diminishing returns from adding more.
- Trading: attention concentrates on what is already visible. See [[attention-driven-trading]]. This describes where attention goes, not where prices go.

## How it fails or backfires
- Assuming the lead compounds without limit. It does not.
- Assuming a weak product can be carried by seeded popularity. Crowds often correct, given enough choices.
- Faking the early signal. It is out of scope ethically, it degrades the market and it is detectable when popularity and independent quality measures diverge.

## Diagnostic questions
1. Was the early lead visible to later choosers?
2. How close in quality are the leader and the runners-up, by a measure taken without popularity cues?
3. How many independent choices have accumulated since the lead appeared?
4. Did near-losers drop out?
5. Would the leader still lead if rankings were hidden?
