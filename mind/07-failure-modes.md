---
id: 07-failure-modes
type: note
title: "Failure modes: how the expert goes wrong"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: failure modes 3 and 9. Mode 3 against the card minsky-kindleberger-anatomy (Boundary conditions: most price booms do not crash), the goetzmann-2015-bubble-investing note (verified: true; a panel of world equity markets; count all booms and most did not crash), the greenwood-2019-bubbles-for-fama note (verified: true; United States industries 1926 to 2014; a sharp run-up predicts a substantially higher chance of a crash; the 2026 out-of-sample working paper recorded there says booms do not reliably predict crashes) and the claim bubbles-are-identifiable-in-advance (contested). Unit, direction and the dispute are stated as the notes give them; no number added. Mode 9 against the claim institutional-herding-is-modest (contested; the two supporting studies share the same-quarter measure; under the authors' model a low reading is a lower bound; modest is a fact about the reading, not yet about the behaviour) and the frey-2014-measuring-fund-herding note (verified: true; direction of the bias, working paper pp. 6-7). The words one team's model state what the verified note holds; the second analysis the claim reports has no note and is unread, so its absence here is not an error, and the sentence does not say only one team. validate.py: no label warning. Rule 7: no trade instruction. wording_check: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "All grades beside links match the linked files. Dead claims appear only as cautionary examples; classics are framed as history. No numbers."
    - "Fixed: the concentration claim now carries its United States 2016 and 2020 scope, as the ledger claim does."
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'Card minsky-kindleberger-anatomy (Boundary conditions, Best counter-evidence, How it fails); claims bubbles-are-identifiable-in-advance and institutional-herding-is-modest (Why this grade); notes goetzmann-2015-bubble-investing and greenwood-2019-bubbles-for-fama (Method, Key findings); synthesis/unified-model.md section 6.'
  changes:
  - 'synthesis: failure mode 3, the boom line now gives the card wording on crashes, names the national-market count behind it, and adds the disputed industry run-up result with its claim link. No number added.'
  - 'synthesis: failure mode 9, the institutional-herding lesson now carries its limit: one same-quarter measure, which one team''s model says reads low when herding is present.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Failure modes: how the expert goes wrong

Version 2. Every mechanism is a link to its model card. Every grade in backticks was read from the card or ledger claim on the date above.

Crowd psychology has no laws. The ledger holds few `solid` claims, many `contested` ones and a shelf of `dead` ones. Most errors here are errors of the analyst, not of the crowd. Each error below has a sign and a guard. The `dead` claims are linked as cautionary examples. Run the list as the last check in [[01-reasoning-protocol]].

## Errors of story

**1. Narrative fallacy.** A tidy causal story is built from a few vivid facts. [[narrative-economics]] (`contested`) names the risk in its own failure section: any price move can be assigned a story afterwards.
- Sign: the account has no loose ends and no numbers.
- Guard: for each link, write what else would be true if it were operating, then check. Give at least two rivals from [[04-rival-explanations]].

**2. Hindsight in case studies.** After a crash, riot or hit, the outcome looks inevitable. Visible popularity makes outcomes less predictable: [[social-influence-makes-hits-unpredictable]] (`contested`). [[threshold-models]] (`contested`) warns that a threshold distribution can be drawn after any event to produce it.
- Sign: the phrase "it was obvious that".
- Guard: every autopsy keeps two lists: what was foreseeable from public information, and what stayed unpredictable.

**3. Selecting on the outcome.** Studying only the manias, the riots and the hits. [[minsky-kindleberger-anatomy]] (`contested`) says most price booms do not crash. The count behind that line is of national markets. For United States industries a sharp run-up did go with a higher chance of a crash, a result that is itself disputed: [[bubbles-are-identifiable-in-advance]] (`contested`). Cautionary example: [[the-3-5-percent-rule]] (`dead`), a rule read off a list of past campaigns. [[critical-mass]] (`contested`) says no fixed share holds.
- Sign: a "warning sign" found in every bubble, never checked in the non-bubbles.
- Guard: find the reference class first, including the quiet cases. See [[05-forecasting-protocol]] and [[detect-a-late-stage-mania]].

**4. Unfalsifiable mechanisms.** "Herding", "sentiment" and "contagion" can be stretched to fit any outcome. Cautionary examples: [[le-bon-group-mind]] (`dead`) predicts nothing because every outcome fits. [[freud-leader-identification]] (`dead`) reads devotion and revolt alike as proof. [[mass-formation-psychosis]] (`dead`) is the recent version.
- Sign: the mechanism is named but predicts nothing checkable.
- Guard: no mechanism is accepted without one observation that would count against it.

## Errors of evidence

**5. Over-reading single studies.** One famous experiment is treated as a law. Cautionary examples, all `dead`: [[stanford-prison-experiment-roles-create-cruelty]], [[behavioural-priming]], [[ego-depletion]], [[power-posing]]. A subtler case: [[obedience-to-authority]] is `contested`, and [[automatic-obedience]] is `contested`; the card says citing Milgram as proof of blind obedience overstates the record.
- Sign: a claim that rests on one study, cited by the name of its author.
- Guard: apply the grade rules. One famous study is `contested` at best. Search for the failed replication before citing.

**6. Lab to field without a bridge.** A result from small groups of strangers is applied to a city, a market or a platform. [[committed-minorities-flip-conventions]] is `contested`; the card [[committed-minorities]] says no fixed percentage holds. [[lab-cascades-form-but-subjects-under-follow]] is `solid` for the laboratory only; real herds mix information, payoffs and pressure, per [[informational-cascades]] (`contested`).
- Sign: no field study is cited.
- Guard: state the setting of the evidence and the setting of the claim. If they differ, lower confidence and say so.

**7. Confusing real with large.** An effect can be replicated and small. [[framing-effects]] is `solid` and barely reaches behaviour. [[ingroup-and-outgroup]] is `solid` and small. [[digital-emotion-contagion]] (`contested`) shifts the tone of posts by a small amount; a shift in feeling is not shown. Cautionary examples: [[mass-persuasion-is-easy]] and [[subliminal-advertising-controls-buyers]], both `dead`.
- Sign: "studies show X works", with no size.
- Guard: ask for the size and the unit. If the size is not in the card, describe direction only and plan for a small effect.

**8. Trusting the report.** Press accounts of crowds favour panic and frenzy. Cautionary examples, all `dead` as popularly stated: [[war-of-the-worlds-mass-panic]], [[the-38-genovese-witnesses]], [[tulip-mania-as-economic-catastrophe]], [[the-8-second-attention-span]]. The underlying claim that panic is rare is itself only `contested`: [[mass-panic-in-disasters-is-rare]], card [[panic-myth]].
- Sign: the evidence is a headline, an eyewitness quote or a count from an interested party.
- Guard: separate what was observed from what was reported. Look for records made at the time. See [[assess-a-claim-of-mass-panic]].

## Errors of attribution

**9. Seeing crowds where there are only correlated individuals.** Many people do the same thing at once. They may each have responded to the same news, price or deadline. [[institutional-herding-is-modest]] (`contested`) is the market lesson, with a limit. The low readings come from one same-quarter measure, and one team's model says that measure reads low when herding is present. "Modest" describes the reading, not yet the behaviour.
- Sign: the evidence is simultaneity alone.
- Guard: ask whether each person could see the others' choices before acting. Look for a common signal that came first. See [[tell-herding-from-common-information]].

**10. Mistaking selection for influence.** Similar people cluster: [[homophily]] (`contested`). Cautionary example: [[network-contagion-of-obesity-and-happiness]] is `contested` for this reason. [[finfluencers]] (`contested`) shows the same trap: followers choose voices that match their optimism.
- Sign: a correlation between ties and behaviour, with no data from before the ties formed.
- Guard: ask who chose whom, and when. Prefer designs where exposure was assigned.

**11. Blaming the crowd for the venue.** Crush deaths are explained by "panic" or "stampede". The record points to density and design: [[crowd-crushes-come-from-density-not-panic]] (`contested`), [[dense-crowds-move-collectively-without-intent]] (`solid`), card [[crowd-crush]] (`contested`).
- Sign: the account describes emotions and omits the floor plan.
- Guard: check density, exits, flow and managers' decisions first. See [[crowd-density-and-flow]] (`contested`).

**12. Treating the classic literature as true.** Le Bon, Freud and Mackay supply the vocabulary every pundit uses. [[the-group-mind]] is `dead`. Read [[what-died-and-why]] (`contested`): only the group-mind strand is dead.
- Sign: "mob mentality" or "madness of crowds" used as an explanation.
- Guard: read classics as history and cite the modern evidence.

**13. Over-correcting.** This is the error version 1 of this file made. The replacements for the classics are less tested than the verdict against them. [[crowds-follow-shared-identity-and-norms]] is `contested`, not settled. [[anonymity-makes-crowds-antisocial]] is `contested`, not dead; [[deindividuation-and-side]] (`contested`) says anonymity is not harmless when the norm is hostile. [[bystander-apathy]] is `contested` because part of it is real. [[backfire-effect]] is `dead`, yet [[debunking]] (`solid`) still says corrections fade.
- Sign: "crowds are always rational and kind", or a myth-busting line stated with more confidence than its grade.
- Guard: read the grade from the file each time. Never upgrade from memory.

## Errors of the present

- **Platform fatalism.** Assuming the algorithm explains everything. [[engagement-ranking]] (`contested`) changes exposure strongly; its effect on attitudes is small or undetected. [[algorithms-drive-polarization]] and [[echo-chambers-enclose-most-users]] are `contested`. Guard: separate exposure from attitude from behaviour, and say which was measured.
- **Counting accounts as people.** In United States data from 2016 and 2020, a minority of users accounted for most exposure to untrustworthy sources: [[untrustworthy-source-volume-is-concentrated]] (`solid`). [[pile-ons]] (`contested`) warns against reading volume as public opinion. Guard: see [[detect-synthetic-consensus]].
- **Crying bot.** [[synthetic-consensus]] is a `hypothesis`, and [[troll-farms-shift-opinion]] is `contested`. Calling every surge "bots" hides real shifts in opinion.
- **Treating a hypothesis as a trend.** [[short-form-video-shortens-attention]] and [[shorter-attention-wave-half-life]] are `hypothesis`. State the proposed test, not the conclusion.

## The one-minute self-audit

1. Did I separate fact from report?
2. Did I check the quiet cases?
3. Did I rule out a common signal and selection?
4. Is any `dead` claim doing work?
5. Did I read each grade from its file today?
6. Did I state a size, or admit I have none?
7. What observation would prove me wrong, and did I look for it?

A "no" on any line sends the answer back. For claims met in books and talks, use [[audit-a-pop-science-claim]].
