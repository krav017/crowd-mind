---
id: bernays-engineering-consent
type: model-card
title: "Bernays: engineering consent"
branch: 1
grade: dead
sources: [bernays-1928-propaganda, bernays-1947-engineering-consent, murphree-2015-torches-of-freedom, kalla-2018-minimal-persuasive-effects, coppock-2020-political-advertising, shapiro-2021-tv-advertising, mercier-2017-how-gullible, mercier-2020-not-born-yesterday, dellavigna-2007-fox-news, yanagizawa-drott-2014-propaganda-rwanda, adena-2015-radio-nazis, straus-2007-hate-radio, pfander-2025-news-judgements-meta, amsalem-2020-framing-meta-analysis, broockman-2016-reducing-transphobia, kalla-2020-exclusionary-attitudes, dechene-2010-truth-effect-meta]
related: [lippmann-pseudo-environment, ellul-total-propaganda, le-bon-group-mind, propaganda, source-credibility, social-proof, cialdini-principles, epistemic-vigilance, agenda-setting, synthetic-consensus, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: Real example rewritten (handoff sentence; the theorist departed from the handoff text on one clause). Each sentence compared with the murphree-2015-torches-of-freedom note as re-signed today (Thesis, Method, Key findings, Replication and critique): the march is the stock proof of his power over the press; staging held; press success smaller than told; press coverage measured, not behaviour; the abstract does not give the subject of the march; the tie to women smoking comes from the outside find Topic 2021, named with its DOI as context and not support, and not in sources. The departure (no taboo clause) is right: the note does not hold it. The one quote is two words. Best counter-evidence line on the staging agrees with the note. Grade dead unchanged; no source added. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
glossary:
  engineering of consent: "Bernays's 1947 name for planned use of the communication system to win public support."
  staged event: "An event created so that the press will report it as news."
  third-party technique: "Delivering a message through a trusted group leader or outside body instead of the sponsor."
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all verified: true. Re-fetched the abstracts of Bernays 1947 and Murphree 2015 (OpenAlex): the channel counts, the confirmed staging and the \"Bernays-driven myth\" verdict match. Kalla (40 plus 9, zero), Coppock (59 experiments, 49 advertisements, about 34,000 people) and Shapiro (288 brands, more than 80% negative marginal return) match their verified notes."
    - "Grade dead stands for the claim as stated (reliable arrangement of mass wants). Three independent teams, one a meta-analysis, find small or zero average effects; the only support is the seller's own account; the ledger grades mass-persuasion-is-easy dead and the card does not out-grade it."
    - "Classic theory framed as history. Counter-evidence is fair: real staging, two exceptions in Kalla, slow custom change untested, norm messages contested. Three rivals, ten sections. Concealed sponsors and manufactured crowds are named only for detection; real endorsers only. No trade instructions."
  fixes:
    - "Boundary conditions: \"for unknown products or candidates\" overstated the Shapiro note, which says new products may differ; reworded to the two situations Kalla reports."
    - "Rival explanations: \"which shows\" softened to \"which suggests\"."
    - "Real example: removed \"New York\", \"during a parade\" and \"for a tobacco client\"; none is in the Murphree abstract or note."
  red_team:
    date: 2026-12-13
    finding: fail, fixed in place
    reasons:
      - "Boundary conditions said the claim fails wherever it has been measured. Verified notes in the library contradict that universal: Fox News entry, Rwandan hate radio and Nazi radio show non-zero effects of sustained broadcast exposure."
      - "Best counter-evidence left out those studies, which the ledger claim mass-persuasion-is-easy names as its strongest counter-evidence."
    fixes:
      - "Reworded the universal to the two best-measured settings. Added one counter-evidence bullet and four verified sources. Numbers (0.4 to 0.7 points, about 10%) confirmed in the abstracts re-fetched on OpenAlex. Grade dead unchanged: the added effects are small or conditional on prior leanings."
      - "Abstracts of Bernays 1947, Murphree 2015 and Shapiro 2021 re-fetched; card numbers match."
      - "Softened three unsourced assertions: customs were already changing; Shapiro shows how selection inflates effects (the abstract only reports effects below the earlier literature); budgets are set by the legend."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-librarian-C-handoffs.md, For the theorist, item 2 (Real example)'
  opened:
  - 'Note murphree-2015-torches-of-freedom read as it stands (verified true, status verified): Thesis, Method, Key findings, Replication and critique. Its abstract does not say what the march was about; the outside find Topic 2021 is recorded there with its search (library searched for the DOI and the author name, 2026-12-26; no note). No page outside the repository opened. python3 tools/twins.py --slug murphree-2015-torches-of-freedom: the only other card line, Best counter-evidence, says the march was planned as described, which the note holds.'
  changes:
  - 'Real example: the subject of the march is no longer credited to the Murphree note; the tie to women smoking is given as an outside find, context and not support. The limit sentence now says press coverage against behaviour, as the note does. One departure from the handoff text: the textbook sentence no longer says he broke a taboo, because the note says only that the march is the stock proof of his power over the press. Grade unchanged (dead).'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [pfander-2025-news-judgements-meta, amsalem-2020-framing-meta-analysis, broockman-2016-reducing-transphobia, kalla-2020-exclusionary-attitudes], thin_lines_changed: 1, twins_14: {date: 2026-12-27, added: [dechene-2010-truth-effect-meta], thin_lines_changed: 1, changed: "the repetition line set against the held meta-analysis; Pfander authors close to Mercier"}}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the added notes: pfander-2025, amsalem-2020 (138 experiments), broockman-2016 (56 canvassers, 501 voters), kalla-2020 (230 canvassers, 6,869 voters, d = .04 to .08), dechene-2010 (51 studies), the Canadian repeat of Coppock (15 advertisements, 3,346 people) and the Martin and Yurukoglu estimate (0.3 points for 2.5 minutes), the last two worded as recorded in the notes. All match. The repetition line named in the twin list is cured. carryback.py at min-score 5: the leads left are studies of dialogue with a chatbot, a different mechanism. Grade dead unchanged and equal to the ledger. Fix in place: the new-product line said untested here, while a held reanalysis of a new drug did add advertising data; it now says only that no held note gives the size of such an effect. wording_check: 0 prose hits.", verdict: minor}
---
## Claim
Bernays claimed that a small group of specialists can reliably arrange what a mass public wants by working through trusted leaders and staged events; as stated this is `dead`, because measured effects of mass persuasion are small and his proof cases rest on his own telling.

## Mechanism
The steps are Bernays's method in [[bernays-1928-propaganda]] and [[bernays-1947-engineering-consent]]. He gave no controlled evidence that it works.

1. Treat the public as overlapping groups, each with leaders it already trusts.
2. Do not push the product or the policy directly.
3. Change the circumstances around it. Create an event, a custom or a committee that makes the wanted choice look natural.
4. Have the group leaders or an outside body carry the message.
5. Let the press report the event as news. In 1947 he counted the available channels: almost 1,800 daily newspapers and about 2,000 radio stations.
6. The public then adopts the view as its own.

The book calls the people who do this an "invisible government". It borrows its psychology from Le Bon and Trotter, which the map grades dead. See [[le-bon-group-mind]].

## Boundary conditions
- The tactics exist and are used. That part is not in doubt.
- The claimed result, reliable control of mass wants, fails in the two best-measured settings: United States general elections and established consumer brands.
- Sustained broadcast exposure is a different setting. Observational studies there find effects that are not zero. See Best counter-evidence.
- Effects appeared in two uncommon situations: contact long before election day, which decays, and an unusually unpopular candidate position with heavy targeting. New products may differ from established brands; no held note gives the size of an advertising effect for a new product (searched 2026-12-26: library for new product; the hits are diffusion models, not tests of advertising effect).
- Reach is not persuasion. A count of channels says nothing about minds changed.

## Evidence
For the claim: only Bernays's own case stories. He sold the service he described.

Against the claim:
- [[kalla-2018-minimal-persuasive-effects]]: meta-analysis of 40 field experiments plus 9 new ones. The average effect of campaign contact and advertising on candidate choice in United States general elections was zero.
- [[coppock-2020-political-advertising]]: 59 randomized experiments with 49 real advertisements on about 34,000 people. Effects were small for every sender, receiver, message type and context tested. The note records a conceptual replication outside the United States, with no note of its own: 15 advertisements on 3,346 respondents in the 2025 Canadian federal election, with very small and mostly uniform effects.
- [[shapiro-2021-tv-advertising]]: television advertising for 288 brands. Return at the margin was negative for more than 80% of brands.
- [[mercier-2017-how-gullible]] and [[mercier-2020-not-born-yesterday]]: one author, one source. People check messages against prior beliefs and the trustworthiness of the speaker. Accounts of the book add that repetition and volume are weak; on repetition a held meta-analysis of 51 studies points the other way, since repeated trivia statements were rated truer ([[dechene-2010-truth-effect-meta]]). A preregistered meta-analysis fits the checking claim: across 303 effect sizes and 194,438 participants, people rated true headlines as more accurate than false ones (d = 1.12) and erred more by doubting true news than by accepting false news ([[pfander-2025-news-judgements-meta]]). The false items had all been fact-checked, and the ratings were made in surveys. The pooled study's second author has published with Mercier, so it is not an arm's-length test.
- [[amsalem-2020-framing-meta-analysis]]: 138 framing experiments in politics. Medium effects on attitudes and emotions, negligible effects on behaviour, and small effects when opposing frames compete. Effect sizes not verified.

Three independent teams agree. The ledger grades [[mass-persuasion-is-easy]] `dead`, and [[subliminal-advertising-controls-buyers]] `dead`. This card cannot out-grade them.

## Best counter-evidence
- The staging part of his flagship case is real. [[murphree-2015-torches-of-freedom]] confirms the 1929 march was planned as described.
- Zero on average is not zero everywhere. [[kalla-2018-minimal-persuasive-effects]] found persuasion in two uncommon situations: an unusually unpopular candidate position with heavy targeting, and contact long before election day.
- Sustained broadcast media have moved votes and violence in observational studies. [[dellavigna-2007-fox-news]] found a Republican gain of 0.4 to 0.7 percentage points in towns that carried Fox News; the note records a second team that used cable channel position as its instrument and also found a gain, 0.3 points among viewers induced to watch 2.5 more minutes a week. [[yanagizawa-drott-2014-propaganda-rwanda]] attributes about 10% of the violence in the Rwandan genocide to one radio station; [[straus-2007-hate-radio]] disputes radio as a primary cause. [[adena-2015-radio-nazis]] found Nazi radio worked where anti-Semitism was already high and pushed the other way where it was low. These effects are real. They are small or depend on prior leanings, so they do not show reliable control. The ledger claim lists them as its strongest counter-evidence.
- Long two-way conversations can shift attitudes a little and for months. [[broockman-2016-reducing-transphobia]]: 56 canvassers and 501 voters; reduced transphobia lasted the three months measured. The same authors' preregistered follow-up, [[kalla-2020-exclusionary-attitudes]], with 230 canvassers and 6,869 voters, put the durable effect at d = 0.04 to 0.08, and arguments alone did nothing. One pair of authors; no independent replication is recorded. This is slow, costly contact, the opposite of arranging a mass from above.
- The experiments mostly test single exposures or short campaigns in settings with strong prior loyalties. Slow change of customs over decades, which is what Bernays claimed to do, is poorly covered.
- Norm messages do move behaviour a little. The ledger grades [[social-proof-messaging-effects]] `contested`.

## Rival explanations
- Independent people responding to the same signal. The customs Bernays claimed to change may already have been changing. Adopters would then be answering the same shifts in wages, law and fashion, with the campaign riding the trend. No opened source measures this.
- Selection, not influence. A consultant takes clients whose products already have a tailwind, then reports the wins. [[shapiro-2021-tv-advertising]] estimated the whole distribution across 288 brands and found effects well below those in the earlier published literature, which fits selective reporting of successes.
- Self-promotion. The reputation for power is itself the product. Firms keep buying advertising with negative marginal returns, which suggests that belief in persuasion outruns its effect.

## Real example
The "Torches of Freedom" march, 1929. A staged event arranged by Bernays. The abstract behind the note does not say what the march was about; an outside find with no library note, Topic 2021 (doi 10.1108/jhrm-05-2021-0019, abstract only), ties the campaign to women smoking. That is context, not support. Textbooks present the march as proof of his power over the press. [[murphree-2015-torches-of-freedom]] compared press coverage at the time with later accounts. The staging held up. The sweeping press success did not: coverage was real but less celebratory than Bernays said, and the author calls the larger story a "Bernays-driven myth". The study measured press coverage, not behaviour, so it cannot say what anyone did because of the march.

## How to use it
- Trading: a large promotional campaign around an asset is evidence of spending, not of demand. Ask for independent measures of adoption. Mechanism only.
- Marketing: plan for small effects. Test with random assignment, report the whole distribution of results, and do not judge by the best case. Third-party endorsement is legitimate only when the endorser is real, informed and disclosed. See [[source-credibility]].
- Sales: a true reference from a peer the buyer already trusts fits both Bernays's leader channel and modern findings on trust. Use real customers only.
- Detection: concealed sponsors, front groups and manufactured crowds are described here only so they can be spotted. See [[synthetic-consensus]].

## How it fails or backfires
- A discovered hidden sponsor destroys the trust the technique depends on.
- Budgets can follow the legend, not measured return.
- Critics repeat the legend too and understate resistance. See [[epistemic-vigilance]].

## Diagnostic questions
1. Who paid for this event or this endorsement, and is that disclosed?
2. Was the behaviour already rising before the campaign began?
3. Is the proof of success a measured outcome or the campaigner's own story?
4. Was there a comparison group that did not get the campaign?
5. Does the evidence show reach, or change?
6. Would the endorser say the same thing unpaid?
