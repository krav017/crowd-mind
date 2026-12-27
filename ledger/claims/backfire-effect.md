---
id: backfire-effect
type: claim
claim: Correcting a false belief makes people believe it more strongly
grade: dead
supporting: [nyhan-2010-when-corrections-fail]
opposing: [wood-2019-elusive-backfire-effect, guess-2020-counter-attitudinal-backlash, swire-thompson-2020-backfire-review, nyhan-2021-backfire-durability, chan-2017-debunking-meta, walter-2019-continued-influence-meta]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 12 cited notes opened, with their Replication and critique sections. chan-2017 (52 samples, 6,878, d 1.14 to 1.33) and walter-2019 (32 studies, r = -.05) match and share no author. The five studies of partisan messages match their notes, and none measures belief in a false claim after a correction. Library grep for backfire tried: no held meta-analysis pools it. Units: 1 for (the 2010 study), 5 against (Wood, by record only; Guess; Swire-Thompson; Chan; Walter; the 2021 paper not counted as independent). Dead stands. wording_check --offline --cross: 0 prose hits.", verdict: pass}
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one reworded sentence. The old wording is in git history at ebc3b01 and is not repeated here, since it carried the copied run. New: two used Mechanical Turk samples and the third a sample representative of the national population. Same count of experiments and same two kinds of sample as the old sentence, and it matches the guess-2020-counter-attitudinal-backlash note, Method (three survey experiments, two with Mechanical Turk workers, the third built to represent the national population). No number, list or grade changed. Lists: 5 slugs exist, all verified true. Grade dead unchanged since 2026-12-13; no history row owed. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: dead, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-26
  agent: skeptic
  triage:
  - 'work/cross-triage-rest.md, item R5: line 21, class reword'
  opened:
  - 'library/frontier-2020s/guess-2020-counter-attitudinal-backlash.md, Method and Key findings read as they stood on 2026-12-26 (verified: true).'
  changes:
  - 'Why this grade, Guess sentence: a 14-token run shared with the source abstract reworded from the note, Method. Same three experiments and the same two kinds of sample. No number or link changed.'
  grade_effect: 'none; dead stands. No changelog row.'
  status_change: 'verified to draft; reviewer_agent cleared; needs the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [chan-2017-debunking-meta, walter-2019-continued-influence-meta, bail-2018-opposing-views-polarization, levy-2021-social-media-news-polarization, huang-2018-hard-propaganda, adena-2015-radio-nazis, peisakhin-2018-russian-television-ukraine], thin_lines_changed: 1}
---
## Why this grade

As a general rule the claim is false. Corrections usually move beliefs toward the facts.

The origin is [[nyhan-2010-when-corrections-fail]]. By its first author's own later account, it found that corrections could sometimes backfire on contested issues among people whose views were challenged. That is a narrow result. The popular claim turned it into a law.

Later tests did not find the effect. [[guess-2020-counter-attitudinal-backlash]] ran three survey experiments: two used Mechanical Turk samples and the third a sample representative of the national population. It found no backlash, even under conditions that theory says should favour it. Its target is wider than the claim: attitude backlash to counter-attitudinal information, not only belief change after a factual correction. [[wood-2019-elusive-backfire-effect]] reports the same direction from a different team. That note rests on the title and record only, so it carries less weight here. The review [[swire-thompson-2020-backfire-review]] covers both the worldview and the familiarity versions and concludes that backfire does not hold up. It points to unreliable measures as a source of apparent backfire. A follow-up described in that note tested 21 items in two experiments with 388 and 532 participants. No item backfired against a test-retest control. Less reliable items showed more apparent backfire. Finally, the original author wrote in [[nyhan-2021-backfire-durability]] that corrections typically improve accuracy at least somewhat. That paper is not independent of the 2010 study, but it is an admission against interest.

Two meta-analyses by separate teams show corrections working on average. [[chan-2017-debunking-meta]] pooled 52 samples with 6,878 participants and put the debunking effect at d between 1.14 and 1.33. [[walter-2019-continued-influence-meta]] pooled 32 studies and found only a small influence of the false claim left after correction, r = -.05 (abstract only). Corrections that clash with the audience's worldview worked less well there. That is a weaker correction, not a reversed one.

Counter-evidence, stated fairly. The 2010 study is real and its data are archived. No meta-analysis in the library pools backfire itself (searched: library grep for backfire, 2026-12-27; neither of the two above reports a rate of it), so the rate is not known to be zero. Single items or subgroups may still backfire at times.

Reversals do occur after other kinds of message, and the claim does not cover them. Republicans who followed a bot carrying liberal voices on Twitter became more conservative ([[bail-2018-opposing-views-polarization]]), although exposure to opposing news outlets on Facebook lowered hostility in another experiment ([[levy-2021-social-media-news-polarization]]). Crude state propaganda worsened opinions of the regime in China ([[huang-2018-hard-propaganda]]). Partisan broadcasts moved people with opposed leanings the other way, at least in part, in 1930s Germany and in Ukraine ([[adena-2015-radio-nazis]], [[peisakhin-2018-russian-television-ukraine]]). These studies measure attitudes, votes or acts after partisan messages. None measures belief in a false claim after a correction.

Boundary: corrections work on beliefs, but the gain often fades or is swamped by cues from elites. Misperceptions can last for years without any backfire.

## What would change the grade

Up to contested:
- A preregistered, high-powered experiment with reliable belief measures and a test-retest control that finds belief rising after correction, in a subgroup named in advance, and an independent team repeating it.
- A meta-analysis of correction experiments that finds a non-trivial share of pre-specified conditions with reliable backfire.

Needed in the library: opened abstracts or full texts for Nyhan and Reifler 2010 and Wood and Porter 2019, with design numbers. A note for Swire-Thompson and colleagues (2022, DOI 10.1037/xge0001131). A meta-analysis of fact-checking effects.
