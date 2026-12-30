---
id: dynamic-norms
type: model-card
title: Dynamic norms
branch: 2
grade: contested
sources: [sparkman-2017-dynamic-norms, aldoh-2021-dynamic-norms-replication, reintgen-kamphuisen-2026-dynamic-norms-meta, andreoni-2021-social-tipping, cialdini-1990-focus-theory]
related: [descriptive-and-injunctive-norms, social-proof, threshold-models, critical-mass, committed-minorities, diffusion-of-innovations, pluralistic-ignorance]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, theory-base bullet: the preregistered replication of the focus-theory littering studies added, with its reversed result and its follow-up on salience (abstract opened at OpenAlex); Rival explanations, publication bias: the meta-analysis's own bias tests and its published-only pool added from its open full text (sections 4.2.1 and 5.7); grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Replication sentences against the OpenAlex abstract of 10.1016/j.jenvp.2021.101573 (n = 1,798, both results, the follow-up on salience); bias tests and the published-only pool against the open PDF at pure.rug.nl (sections 4.2.1 and 5.7). Narrowing the auditor's salience clause is right. Fixed in place: the authors' own pointer to a weakening approval norm added before the card's reading. Grade contested holds", verdict: minor}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence, against the sparkman-2017, aldoh-2021 and reintgen-kamphuisen-2026 notes; abstracts opened for Sparkman and Walton 2017, Aldoh 2024 (N = 1,294), Weikertova and Urban 2023 (d = 0.07) and Reintgen Kamphuisen 2026. All numbers match; the two studies without a note are worded as recorded in the notes and not counted. Thin line on transfer to other domains holds: the four library notes that mention dynamic norms are pro-environmental or theory. Candidates bergquist-2019, rhodes-2020 and foxcroft-2015 concern static norms.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands: one founding paper, one null direct replication, one meta-analysis with r = .03 to .10. No ledger claim exists."
    - "Fixed: removed the static-norm comparator from two sentences. The abstract of Sparkman and Walton 2017 does not name the comparison condition."
    - "Abstracts of Sparkman 2017, Aldoh 2021 and Reintgen Kamphuisen 2026 re-fetched on OpenAlex; all numbers match."
glossary:
  dynamic norm: Information that a behaviour is becoming more or less common over time.
  static norm: Information about how common a behaviour is right now.
  preconformity: Acting now in line with a norm one expects to hold in the future.
carryback_p8: {date: 2026-12-26, added: [], thin_lines_changed: 1}
---
## Claim
Telling people that a minority behaviour is growing can move them toward it even while the majority still does the opposite, but the average effect is very small and the best-known result failed direct replication.

## Mechanism
1. A behaviour is done by a minority. A static norm message would work against it.
2. A message reports the trend instead: more people are starting to do this.
3. The receiver projects the trend forward and expects a different norm in the future.
4. The receiver conforms early to that expected norm. The original authors call this preconformity.
5. The receiver also infers that the change matters to other people, which adds an approval signal.
6. If step 3 fails and people do not update their forecast, nothing follows.

## Boundary conditions
- The message must be believed. A trend claim that clashes with what people see has no force.
- Pooled moderators, from one meta-analysis: general reference groups beat specific ones, short time frames beat long ones, and messages about people changing beat messages about a behaviour changing.
- Adding an injunctive appeal helped, which ties the effect back to [[descriptive-and-injunctive-norms]].
- The pooled evidence covers pro-environmental behaviour only. Transfer to other domains is untested here (searched 2026-12-26: library and ledger for dynamic norm; four notes, all on meat, water or other pro-environmental behaviour).
- A perceived trend is not a tipping point. Groups often stay in a harmful norm when moving first is costly. [[andreoni-2021-social-tipping]]

## Evidence
- Founding paper: five experiments, three online and two in the field. A message that Americans were starting to eat less meat raised stated interest in eating less. In a cafe, the abstract reports that meatless orders doubled. Sample sizes were not verified. [[sparkman-2017-dynamic-norms]]
- Meta-analysis: 49 articles supplied 79 studies. The overall effect on pro-environmental behaviour is r = .03 to .10. Wording choices moderate it. [[reintgen-kamphuisen-2026-dynamic-norms-meta]]
- Theory base: a norm guides action only when attention is on it. A trend message is one way to direct that attention. [[cialdini-1990-focus-theory]] The attention step is in doubt. The note records a preregistered replication of the littering studies behind the theory (total n = 1,798, no note of its own). People again littered less in clean settings. But one piece of litter in a clean setting, meant to draw attention to the norm, went with as much littering as a fully littered one, the reverse of the original result. The replication's abstract (opened 2026-12-30) adds a follow-up experiment in which the single piece did make the norm more salient. Its authors point instead to approval: the sense that littering is wrong seems to fade as litter builds up. Our reading: noticing a norm may not be enough to move behaviour.

Grade: contested. One positive founding paper, one null direct replication, and a meta-analysis that finds an effect close to zero. No ledger claim exists for dynamic norms yet.

## Best counter-evidence
- Direct replication in Britain. Group sizes: 276 for the dynamic norm, 284 for the static norm and 286 with no norm. The dynamic message changed none of the outcomes. It also failed to shift what people predicted about future meat eating, which is the first link in the proposed mechanism. The note records a later, larger online study by the same team (N = 1,294, no note of its own) that again found no advantage of dynamic over static norms, apart from a short-lived gain when a visual cue was added. [[aldoh-2021-dynamic-norms-replication]]
- The pooled estimate of r = .03 to .10 sits far below what the founding field result implies. Early effects look inflated. The note records a separate preprint that pooled vegetarian-food studies at d = 0.07. [[reintgen-kamphuisen-2026-dynamic-norms-meta]]
- Limits of the counter-evidence: the replication was online, in another country, and measured self-reports. It did not rerun the cafe study.

## Rival explanations
- Independent people responding to the same signal. If meat eating really is falling, the same prices, health news and menus that drive the trend also reach the message receivers. They may change for those reasons, not because of the trend message.
- Selection, not influence. A field site such as a single cafe draws customers already open to the behaviour. The effect may describe them only.
- Implied approval. The message may work as a plain injunctive cue ("people now think this matters"), with no forecasting step.
- Publication bias. Small early positive studies are published more easily than nulls. The meta-analysis tested its pool for this and found no strong sign of it: the funnel plot had no marked asymmetry, Egger's test was not significant (t(74) = .51, p = .607), and trim-and-fill added no studies (section 4.2.1 of the open full text at pure.rug.nl, opened 2026-12-30). It pooled published studies only (section 5.7), so nulls that never reached print would not be in it. [[reintgen-kamphuisen-2026-dynamic-norms-meta]]

## Real example
In the founding paper's cafe experiment, customers were told that people were starting to eat less meat, and meatless orders were counted. The abstract reports that meatless orders doubled. It does not name the comparison condition. A later British online replication of the survey version found no effect on any outcome.

## How to use it
- Marketing and sales: when a product or habit is still a minority choice, report true growth ("up from X to Y in two years") instead of a small static share. Use real figures only.
- Trading: narratives of the form "adoption is accelerating" are dynamic norm messages. They can draw in participants before a majority holds the position. The same framing is used to sell weak trends, so check the underlying series. See [[narrative-economics]] and [[diffusion-of-innovations]]. This describes a mechanism, not an instruction.
- Plan for a very small effect. Test before relying on it.

## How it fails or backfires
- No belief update: people do not accept that the trend will continue, so nothing moves.
- Exposed exaggeration: a trend claim that proves false damages the source.
- Reactance: an audience that identifies with the current majority may treat the trend as a threat and resist it.

## Diagnostic questions
1. Is the reported trend real, and can the audience check it?
2. Do receivers expect the trend to continue? Was that belief measured?
3. Is the outcome observed behaviour or stated interest?
4. Would a static norm or a plain request have done as well in the same test?
5. Are the people being told about the trend exposed to the same forces that cause the trend?
