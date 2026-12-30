---
id: mimetic-desire
type: model-card
title: "Mimetic desire (Girard), a philosophical lens"
branch: 5
grade: hypothesis
sources: [girard-1961-deceit-desire-novel, lebreton-2012-mimetic-desires-brain, brohmer-2021-goal-contagion-meta, corcoran-2020-goal-contagion-null, tarde-1890-laws-of-imitation, henrich-2001-evolution-of-prestige, shalizi-2011-homophily-contagion, salganik-2006-music-lab, van-de-rijt-2019-self-correcting, salganik-2009-web-experiments-cultural-markets, epstein-2021-local-trends]
related: [tarde-imitation, prestige-bias, social-proof, status-seeking, cumulative-advantage, conformist-transmission, informational-cascades, homophily, positioning-and-crowding, meme-stocks, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, Corcoran line: the null on pursuit rests on Study 2 only (twin of the corrected girard-1961 note; edit made by the orchestrator)"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Corcoran bullet against its note, Method and Key findings: 840 students, pursuit measured in Study 2 only, no uptake: match. Grade hypothesis unchanged, proposed test present", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: van-de-rijt-2019 (gap between popularity and quality usually closes; new experiment with a clear quality ranking), salganik-2009 (same team, 2,930 new participants, similar results), epstein-2021 (another lab, images, 16 worlds, some analyses called underpowered). All match. Abstracts of Lebreton 2012 and Ticini 2017 re-opened on OpenAlex; the outside study found an effect for tools only and calls itself preliminary. Absence line on steps 5 and 6 tried by library grep for rivalry, scapegoat, envy and goal contagion: no held test. No ledger claim exists. Grade hypothesis unchanged, proposed test present. Sources all verified and cited; wording check clean.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Real example, the quality sentence); listed in work/fix-theorist-4-handoffs.md as a departure from the triage text. Compared with the Key findings of the salganik-2006-music-lab note (verified), which holds the abstract sentence as its one quotation: the best songs seldom did badly and the worst seldom did well. The card paraphrases it, says no more than it (the triage wording about the bottom and the top was correctly not used), and does not quote it. Grade hypothesis unchanged, proposed test still present. wording_check --offline --cross: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "re-fetched abstracts: Lebreton 2012, Brohmer 2021, Corcoran 2020, Salganik 2006; all numbers trace"
    - "claim and evidence: 'rests on one lab' corrected to 'no independent direct replication', after an outside study using the task was found"
    - "real example: the per-world detail is not in the opened abstract; replaced with the abstract's unpredictability finding"
    - "grade hypothesis kept: the lens as a whole is untested and a proposed test is given; no ledger claim exists to cap it"
glossary:
  mimetic desire: "Girard's thesis that people want an object because a model wants it or seems to."
  mediator: "The model whose apparent desire points the subject at an object."
  external mediation: "Copying a model who is out of reach, so no contest follows."
  internal mediation: "Copying a peer who can reach the same object, so copying turns into rivalry."
  goal contagion: "Inferring another person's goal from their behaviour and then pursuing it oneself."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): mimetic-desire, 1 row (reword; twin of cumulative-advantage)'
  opened:
  - 'Note salganik-2006-music-lab read (Key findings). The note holds the abstract sentence as its one quotation; the card paraphrases it and does not quote it.'
  changes:
  - 'Real example: the quality sentence reworded in my own words, the same sentence as in cumulative-advantage. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
redteam_fix_r1: {date: 2026-12-26, changed: "Music Lab lines now carry the held self-correction critique and the two held replications."}
carryback_p8: {date: 2026-12-26, added: [van-de-rijt-2019-self-correcting, salganik-2009-web-experiments-cultural-markets, epstein-2021-local-trends], thin_lines_changed: 1}
---
## Claim
Girard's lens says people want things because a model wants them, and that close models turn copied wanting into rivalry; only a narrow laboratory core has been tested, and it has no independent direct replication.

## Mechanism
This is a lens from literary criticism, not a measured model. Its steps are:
1. A subject is unsure what is worth wanting.
2. A model, the mediator, wants an object or appears to.
3. The subject reads the model's wanting as a sign of the object's value and wants it too.
4. If the model is distant, such as a hero from books, the copying is open and causes no conflict.
5. If the model is a peer, both reach for the same scarce object. Each one's wanting raises the other's.
6. The contest grows and the object fades behind it. The rival becomes the real focus.

## Boundary conditions
- The lens applies best where value is uncertain and wanting is visible, as with fashion and status goods.
- Steps 5 and 6, and the later scapegoat thesis, have no test in the library.
- The source is a reading of novels. It cannot show that any specific desire was copied ([[girard-1961-deceit-desire-novel]]).

## Evidence
- [[girard-1961-deceit-desire-novel]]: interpretation of European novels. No data. History and vocabulary only.
- [[lebreton-2012-mimetic-desires-brain]]: laboratory experiment with brain imaging. Objects shown as the goal of another agent's action were rated more desirable than other objects. Sample and effect size not verified. The same lab found it again; no independent direct replication was found. One outside team used a similar rating task with brain stimulation; it reports an effect for tools only and its authors call the finding preliminary (Ticini and colleagues 2017, recorded in the source note). It is not a direct replication and has no source note of its own.
- [[salganik-2006-music-lab]]: web experiment, 14,341 participants. Showing earlier download counts made success more unequal and less predictable. Visible wanting moved choice, with no single model and no rivalry. The original team repeated the design with 2,930 new participants and got similar results [[salganik-2009-web-experiments-cultural-markets]]. Another lab adapted it to images and reports more inequality and less predictability under social influence; with 16 worlds its authors call some analyses underpowered [[epstein-2021-local-trends]].
- [[henrich-2001-evolution-of-prestige]] and [[tarde-1890-laws-of-imitation]]: theory. Both say people copy successful or superior models. Neither is a test of Girard; see [[prestige-bias]] and [[tarde-imitation]].

Grade: hypothesis. The lens as a whole is untested. The narrow core, step 3, would be contested if graded alone. No ledger claim exists yet.

Proposed test: a preregistered, multi-site direct replication of the object-rating design, run outside the original lab. Add a second arm in which the model is a peer who competes for the same single item, and measure effort to win and ratings of the rival. Step 3 predicts a rating rise in both arms. Steps 5 and 6 predict more effort and hostility in the peer arm only.

## Best counter-evidence
- [[brohmer-2021-goal-contagion-meta]]: meta-analysis of 48 effects and 4,751 participants. The pooled effect was g = 0.30, 95% CI 0.21 to 0.40. A selection model that corrects for publication bias gave g = 0.15, 95% CI -0.02 to 0.32. That interval includes zero. Goal contagion is a neighbour of Girard's claim, not the same thing.
- [[corcoran-2020-goal-contagion-null]]: three experiments, 840 students. Observers inferred the other person's goal. In the one study that measured pursuit (Study 2), they did not take it up. Same team as the meta-analysis, so one source. The null used text stories and one goal.
- Critics summarised in the Girard note call the full system unfalsifiable: the scapegoat thesis absorbs counter-examples.

## Rival explanations
- Independent people responding to the same signal. Two people may want the same house because it is a good house. Shared wanting needs no model when the object's quality is plain to both.
- Selection, not influence. People with similar tastes become friends and rivals. Their desires then match because of who they are. Observational data cannot separate this from copying ([[shalizi-2011-homophily-contagion]]).
- Informational social learning. A model's choice is evidence about quality. The observer updates a belief and wants the object for itself. No rivalry follows; see [[informational-cascades]] and [[social-proof]].
- Status. An object many people chase signals rank. The desire is for rank; see [[status-seeking]].

## Real example
The Music Lab experiment of 2006. The same unknown songs were offered in separate online worlds. Where participants saw earlier download counts, success became less predictable and the gap between hits and the rest widened. The authors report that the highest-quality songs seldom fared badly and the lowest-quality songs seldom fared well ([[salganik-2006-music-lab]]). A later critique reanalysed experiments of this kind and ran a longer one. It argues that the gap between popularity and quality usually closes once enough choices accumulate; its own experiment used options with a clear quality ranking, which songs often lack ([[van-de-rijt-2019-self-correcting]]). The Music Lab fits step 3 only. Nothing in it shows rivalry.

## How to use it
- Use it to generate questions, not to explain. Ask who the model is, then look for evidence.
- Marketing and sales: show real, verifiable use by people the buyer regards as peers or near superiors. Fabricated demand signals are out of scope.
- Trading: crowded positions in assets with uncertain value fit the lens; see [[positioning-and-crowding]] and [[meme-stocks]]. The lens gives a story, not a probability, and no signal to act on.

## How it fails or backfires
- It explains everything after the fact. Any desire can be assigned a model in hindsight.
- It hides quality: a product wanted for good reasons is misread as hype.
- Staged demand, once detected, destroys trust; see [[synthetic-consensus]].

## Diagnostic questions
1. Can a specific model be named, and did the subject see that model's choice before wanting the object?
2. Does the wanting drop when the model loses interest and the object stays the same?
3. Would the person want it if nobody else could know they had it?
4. Is the model a peer who competes for the same item, or a distant figure?
5. Has attention moved from the object to beating a rival?
6. Could shared information about quality explain the same pattern?
