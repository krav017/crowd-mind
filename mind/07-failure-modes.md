---
id: 07-failure-modes
type: note
title: "Failure modes: how the expert goes wrong"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-28
r6t_p8: {date: 2026-12-28, changed: "Mode 3, campaign-list example: the one held count of real omitted campaigns is added as a relayed figure (13 South American campaigns, 11 nonviolent, 3 of the 11 successful), with the first author's answer on inclusion rules; the passage was re-read in the accepted manuscript of the re-analysis. No grade label changed. Status verified to draft, reviewer_agent cleared."}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read: two sentences added to mode 3. Against the notes lehoucq-2016-does-nonviolence-work (relayed count, essay not read) and dworschak-2023-civil-resistance-streetlight, and against the accepted manuscript opened today at White Rose Research Online (eprint 196441, p. 7): 13 missing South American cases, eleven nonviolent, three of the eleven listed as successful, and the 2016 response that grants omissions and says the inclusion criteria may have differed. The sentence marks the count as relayed and the essay as not opened. the-3-5-percent-rule is dead and critical-mass contested today. The advisory lead is applied and not over-stated; the simulated-cases sentence before it stays true. wording_check offline cross - 0 prose hits; 7-word run test against the manuscript text - 0 hits.", verdict: pass}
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
r6_p8: {date: 2026-12-27, changed: "Mode 3: the boom line names both counts by the same first author as one unit, gives the industry run-up result as open with what the 2026 abstract says on each side, and adds the held example of a campaign list that selects on success (Dworschak, argued and simulated). Mode 7: the feed-emotion clause follows the card claim, feeling not settled. Mode 10: the contagion claim is contested on two counts, the cohort method and the assigned-roommate studies that disagree; the finfluencer line states the selection rival and the one held figure; the guard asks how a tie was assigned. Mode 13: the behavioural half of ego depletion is named with its own contested claim. Crying bot: the held error rates of one bot-scoring tool added. Numbers re-read in goetzmann-2026, cookson-2023, rauchfleisch-2020 and dworschak-2023. No grade label changed."}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read with work/r6-mind-d.md; nine changed places, each sentence against what it rests on, and the whole body re-read. Mode 3 against the goetzmann-2015, goetzmann-2026 and greenwood-2019 notes and the three abstracts opened today at OpenAlex (10.3386/w21693; 10.3386/w34903: United States 1792 to 2024, bubbles extremely rare, 2019 findings repeated on 1871 to 1938 data without being named, booms no reliable sign of a crash, larger moves both ways; Greenwood has no abstract at OpenAlex, note used), against the card minsky-kindleberger-anatomy and synthesis section 6; the campaign-list example against the dworschak-2023 note (pp. 6-8, appendix A.3, Limits) and the claim the-3-5-percent-rule (same 323 campaigns). Mode 7 against the card claim of digital-emotion-contagion. Mode 10 against the claim network-contagion-of-obesity-and-happiness (three held weight studies, one for and two against; one happiness study, null; four roommate notes), the homophily card (Rival explanations, diagnostic question 4), the finfluencers card (selection rival) and the cookson-2023 abstract opened today (five times). Mode 13 against the claims ego-depletion (dead, as worded) and mental-effort-lowers-later-self-control (contested). Crying bot against the rauchfleisch-2020 note and the PLOS full text opened today: threshold 0.76, 15% bots, precision 0.59 so 41% people, recall 0.2 so about 80% missed. Leads r6-leads:106 and r6-o3-leads:19, 47, 64, 71, 124 to 127: cured or rightly read as no change. All 72 linked files exist; every grade label equals the grade in its file today (57 contested, 14 dead, 7 solid, 6 hypothesis in the ledger). Unchanged glosses re-read in 26 cards and claims. Thinness lines tried by grep over library, map, ledger/claims, cases and frontier: one team's model (mode 9) holds, the second analysis has no note. Two wording fixes in place. (1) The line on the missing campaigns said they were not found and coded; the cited pages relay another author's count of 13 real omissions, so the line now speaks only of the cases added in the tests, as the note's Limits do. (2) The cut-off was called common; the paper names 0.76 as the choice of one published study, so the line says that. No contradiction with the synthesis as signed. carryback at 3: 11 candidates read, none bears on a sentence here. wording_check --offline --cross: 0 prose hits. validate.py: 0 errors.", verdict: minor}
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

**3. Selecting on the outcome.** Studying only the manias, the riots and the hits. [[minsky-kindleberger-anatomy]] (`contested`) says most price booms do not crash. The count behind that line is of national stock markets ([[goetzmann-2015-bubble-investing]]). The same first author later counted United States shares from 1792 to 2024 and again found bubbles extremely rare, in a working paper read in abstract only; the two counts are one unit ([[goetzmann-2026-bubbles-booms-crashes]]). A boom still changes the odds. In United States industry portfolios a sharp run-up went with a substantially higher chance of a crash, in a study read in abstract only with no rate read ([[greenwood-2019-bubbles-for-fama]]). That result is open, not settled. The 2026 abstract says both that it repeated the 2019 findings on older data, without naming which, and that a boom is no dependable sign of a crash, only of larger moves in both directions. See [[bubbles-are-identifiable-in-advance]] (`contested`). Cautionary example: [[the-3-5-percent-rule]] (`dead`), a rule read off a list of past campaigns. An outside re-analysis argues that failed nonviolent campaigns are the cases most likely to be missing from that list, and reports that one of the three works the nonviolent list was mainly drawn from studies transitions to democracy, which selects on success ([[dworschak-2023-civil-resistance-streetlight]], manuscript pp. 6-8 and appendix A.3). The cases he adds to test the argument are simulated, not found and coded. One count of real omissions is held, relayed by that re-analysis from a review essay that was not opened: 13 South American campaigns missing from the list, 11 of them nonviolent, of which 3 succeeded ([[lehoucq-2016-does-nonviolence-work]], as reported on manuscript p. 7). The book's first author granted that some cases were left out and said the essay's inclusion rules may have differed from the book's, also as relayed there. [[critical-mass]] (`contested`) says no fixed share holds.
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

**7. Confusing real with large.** An effect can be replicated and small. [[framing-effects]] is `solid` and barely reaches behaviour. [[ingroup-and-outgroup]] is `solid` and small. [[digital-emotion-contagion]] (`contested`) shifts the tone of posts by a small amount; whether the reader also comes to feel that emotion is not settled. Cautionary examples: [[mass-persuasion-is-easy]] and [[subliminal-advertising-controls-buyers]], both `dead`.
- Sign: "studies show X works", with no size.
- Guard: ask for the size and the unit. If the size is not in the card, describe direction only and plan for a small effect.

**8. Trusting the report.** Press accounts of crowds favour panic and frenzy. Cautionary examples, all `dead` as popularly stated: [[war-of-the-worlds-mass-panic]], [[the-38-genovese-witnesses]], [[tulip-mania-as-economic-catastrophe]], [[the-8-second-attention-span]]. The underlying claim that panic is rare is itself only `contested`: [[mass-panic-in-disasters-is-rare]], card [[panic-myth]].
- Sign: the evidence is a headline, an eyewitness quote or a count from an interested party.
- Guard: separate what was observed from what was reported. Look for records made at the time. See [[assess-a-claim-of-mass-panic]].

## Errors of attribution

**9. Seeing crowds where there are only correlated individuals.** Many people do the same thing at once. They may each have responded to the same news, price or deadline. [[institutional-herding-is-modest]] (`contested`) is the market lesson, with a limit. The low readings come from one same-quarter measure, and one team's model says that measure reads low when herding is present. "Modest" describes the reading, not yet the behaviour.
- Sign: the evidence is simultaneity alone.
- Guard: ask whether each person could see the others' choices before acting. Look for a common signal that came first. See [[tell-herding-from-common-information]].

**10. Mistaking selection for influence.** Similar people cluster: [[homophily]] (`contested`). Cautionary example: [[network-contagion-of-obesity-and-happiness]] is `contested` on two counts. The cohort method behind it cannot separate spread from friends being alike. And where the tie was assigned, among college roommates, the three held studies of weight disagree in sign and the one held study of happiness found no spread. Roommates are not chosen friends, so the better design did not settle the case. [[finfluencers]] (`contested`) names the same rival for market advice: followers may already have been optimistic and would have bought anyway. On one investor network a declared bull was five times more likely than a bear to follow a user who was bullish on the same stock ([[cookson-2023-echo-chambers]]).
- Sign: a correlation between ties and behaviour, with no data from before the ties formed.
- Guard: ask who chose whom, and when. Prefer designs where exposure was assigned, and ask how. In one roommate study, students who named no roommate were matched, in principle, on a short survey of habits ([[van-woerden-2020-roommate-bmi]]).

**11. Blaming the crowd for the venue.** Crush deaths are explained by "panic" or "stampede". The record points to density and design: [[crowd-crushes-come-from-density-not-panic]] (`contested`), [[dense-crowds-move-collectively-without-intent]] (`solid`), card [[crowd-crush]] (`contested`).
- Sign: the account describes emotions and omits the floor plan.
- Guard: check density, exits, flow and managers' decisions first. See [[crowd-density-and-flow]] (`contested`).

**12. Treating the classic literature as true.** Le Bon, Freud and Mackay supply the vocabulary every pundit uses. [[the-group-mind]] is `dead`. Read [[what-died-and-why]] (`contested`): only the group-mind strand is dead.
- Sign: "mob mentality" or "madness of crowds" used as an explanation.
- Guard: read classics as history and cite the modern evidence.

**13. Over-correcting.** This is the error version 1 of this file made. The replacements for the classics are less tested than the verdict against them. [[crowds-follow-shared-identity-and-norms]] is `contested`, not settled. [[anonymity-makes-crowds-antisocial]] is `contested`, not dead; [[deindividuation-and-side]] (`contested`) says anonymity is not harmless when the norm is hostile. [[bystander-apathy]] is `contested` because part of it is real. [[backfire-effect]] is `dead`, yet [[debunking]] (`solid`) still says corrections fade. [[ego-depletion]] is `dead` as worded, with a supply of willpower that runs down; the after-effect alone is graded apart: [[mental-effort-lowers-later-self-control]] (`contested`).
- Sign: "crowds are always rational and kind", or a myth-busting line stated with more confidence than its grade.
- Guard: read the grade from the file each time. Never upgrade from memory.

## Errors of the present

- **Platform fatalism.** Assuming the algorithm explains everything. [[engagement-ranking]] (`contested`) changes exposure strongly; its effect on attitudes is small or undetected. [[algorithms-drive-polarization]] and [[echo-chambers-enclose-most-users]] are `contested`. Guard: separate exposure from attitude from behaviour, and say which was measured.
- **Counting accounts as people.** In United States data from 2016 and 2020, a minority of users accounted for most exposure to untrustworthy sources: [[untrustworthy-source-volume-is-concentrated]] (`solid`). [[pile-ons]] (`contested`) warns against reading volume as public opinion. Guard: see [[detect-synthetic-consensus]].
- **Crying bot.** [[synthetic-consensus]] is a `hypothesis`, and [[troll-farms-shift-opinion]] is `contested`. Calling every surge "bots" hides real shifts in opinion. Bot scores err both ways. In a 2019 test of one widely used Twitter scoring tool, at a cut-off of 0.76 taken from one published study and with bots at 15% of accounts, about 41% of the accounts flagged would be people and about 80% of the real bots would be missed ([[rauchfleisch-2020-bot-detection-false-positives]]).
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
