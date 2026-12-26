---
id: 02-diagnostic-questions
type: note
title: "Diagnostic questions"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: question 34 and one bullet in How to use the answers. Question 34 against the forced-selling card (Best counter-evidence, How to use it) and the wardlaw-2020-flow-pressure note (verified: true; Key findings: only a very small quarterly fall once the return component is removed; Replication and critique: it does not test forced sales by leveraged holders facing margin calls). The absence clause was tried by grep of library, map and cases for margin call, fire sale, liquidation, deleveraging, forced sale and short covering: 18 notes and 7 market cases. No note or case measures a price effect of margin calls on leveraged holders; liquidity-cascades (Best counter-evidence) and the cases wall-street-crash-1929, flash-crash-2010 and gamestop-2021 say the same of the pages they read. The clause holds as worded. The sentence gives no count of measured cases, so the squeeze studies held on the short-squeezes card do not contradict it; the twin lines in 03 and 05 do give a count and failed on it. The procedure bullet against cases/README.md rules 2 to 5 and against questions 1, 3, 10, 31 and 36 as numbered here. No number added. No trade instruction (rule 7). wording_check: 0 prose hits.", verdict: pass}
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'Card forced-selling (Boundary conditions, Best counter-evidence, How to use it); synthesis/unified-model.md section 6; cases/README.md.'
  changes:
  - 'synthesis: question 34 now says forced flows move prices in theory and gives the state of measurement from the forced-selling card (very small after fund outflows, untested here for leveraged holders). No number added.'
  - 'procedure: How to use the answers, one bullet added tying questions 1, 3, 10, 31 and 36 to case procedure 2.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Diagnostic questions

Version 2. These are the 40 questions the expert asks first. They feed steps 1 and 2 of [[01-reasoning-protocol]] and set the features used in [[03-mechanism-selector]]. After each question comes "Detects": the cards it helps find. Grades in backticks were read from each card or ledger claim on the date above. Unless marked otherwise, every card listed is `contested`.

Ask all 40 on a hard case. On a quick case, ask the first two in each group.

## A. The crowd (1-6)

1. **Who exactly acted, and how many?** Counts from organisers, police and platforms differ. Detects: [[mcphail-critique]], [[critical-mass]].
2. **Is this one crowd or several groups counted together?** Sub-groups often behave differently. The single crowd mind is `dead`: [[the-group-mind]]. Detects: [[social-identity-model-of-crowds]], [[elaborated-social-identity-model]], [[le-bon-group-mind]] (`dead`, as the error to avoid).
3. **Who moved first, and what did they know or risk?** First movers show whether the start was informed, committed or accidental. Detects: [[committed-minorities]], [[threshold-models]], [[informational-cascades]].
4. **Who did not join, and how do they differ from those who did?** Without non-joiners, selection cannot be ruled out. Detects: [[homophily]], [[threshold-models]], [[resource-mobilization]].
5. **Is the gathering physical, mediated or both?** Physical crowds add density and flow. Mediated crowds add ranking and reach. Detects: [[crowd-density-and-flow]], [[crowd-crush]], [[engagement-ranking]], [[networked-protest]].
6. **What is the base rate for crowds like this?** Start from how such events usually go. That mass panic in disasters is rare is `contested`, not settled: [[mass-panic-in-disasters-is-rare]]. Detects: [[panic-myth]], [[collective-resilience]], [[forecasting-and-calibration]].

## B. Information (7-12)

7. **How ambiguous was the situation for a typical member?** Could each person check the answer alone, cheaply? If yes, informational influence is weak. Detects: [[informational-conformity]], [[conformist-transmission]], [[bystander-intervention]].
8. **What private information did members hold?** Cascades need people to set aside thin private information. In the lab they do so less than would pay: [[lab-cascades-form-but-subjects-under-follow]] (`solid`). Detects: [[informational-cascades]], [[epistemic-vigilance]], [[payoff-biased-learning]].
9. **Could members see what others chose, or only hear about it?** Visible choices are needed for imitation. Detects: [[social-proof]], [[cumulative-advantage]], [[descriptive-and-injunctive-norms]].
10. **Did one public signal reach everyone at about the same time?** If yes, independent response to a common signal is the leading rival. Detects: [[agenda-setting]], [[structural-virality]], and the first rival in [[04-rival-explanations]].
11. **Did new public information arrive, and did behaviour reverse?** The claim that cascades are fragile is `contested`: [[rational-herding-and-fragile-cascades]]. A fast reversal still supports a cascade over a norm. Detects: [[informational-cascades]], [[reflexivity]], [[debunking]] (`solid`).
12. **Who gains from the way the story is being told?** Reports of panic and frenzy often come from parties with an interest. Detects: [[panic-myth]], [[framing-effects]] (`solid`), [[propaganda]], [[lippmann-pseudo-environment]].

## C. Identity and emotion (13-18)

13. **Which shared identity, if any, was salient at that moment?** That crowds act on shared identity is `contested`: [[crowds-follow-shared-identity-and-norms]]. That identification goes with taking part is `solid`: [[identification-predicts-collective-action-participation]]. Detects: [[self-categorization-theory]], [[social-identity-model-of-crowds]], [[identity-fusion]], [[fandoms]].
14. **What is the local norm, and who defines it?** The norm sets the direction. Anonymity is argued to tighten conformity to it, good or bad. Detects: [[deindividuation-and-side]], [[normative-conformity]], [[identity-leadership-model]].
15. **Was there an outgroup, and how did it act toward the crowd?** Treatment seen as indiscriminate can unite a mixed crowd: [[indiscriminate-policing-escalates-crowd-conflict]] (`contested`). Detects: [[elaborated-social-identity-model]], [[riot-escalation]], [[policing-legitimacy]], [[ingroup-and-outgroup]] (`solid`).
16. **Do members privately agree with what they do in public?** A gap points to a hidden majority. Detects: [[pluralistic-ignorance]], [[preference-falsification]], [[spiral-of-silence-model]].
17. **Which emotions were expressed, and did they come before or after the action?** Emotion that follows action is a result, not a cause. Detects: [[emotional-contagion-appraisal]], [[emotional-contagion-mimicry]], [[digital-emotion-contagion]], [[moral-outrage]], [[collective-effervescence]].
18. **Is "panic" or "hysteria" a description of behaviour or a label from outside?** Ask what people did. Helping and queuing are not panic. Detects: [[collective-fear]], [[shared-fate]], [[panic-myth]]. Playbook: [[assess-a-claim-of-mass-panic]].

## D. Network and platform (19-25)

19. **How are members connected: tight clusters or loose ties?** That costly behaviour spreads better through clusters is `contested`: [[complex-contagion]]. Short paths are `solid`: [[small-world-networks]]. Detects: [[clustering-and-weak-ties]], [[simple-versus-complex-contagion]].
20. **Did adoption need one exposure or several?** Several points to reinforcement. One points to simple spread. Detects: [[simple-versus-complex-contagion]], [[threshold-models]], [[diffusion-of-innovations]].
21. **Did spread come from one big broadcast or many small chains?** A single large account is broadcast, not person-to-person contagion. Detects: [[structural-virality]], [[network-degree-and-hubs]], [[bass-diffusion-model]].
22. **Did a ranking or recommendation system choose what people saw?** Ranking changes exposure strongly. Its effect on attitudes is small or undetected in the card, and [[algorithms-drive-polarization]] is `contested`. Detects: [[engagement-ranking]], [[attention-economy]], [[echo-chambers]].
23. **What does the platform reward: replies, shares, watch time, purchases?** That moral and outgroup-hostile content travels further is `contested`: [[moral-outgroup-content-spreads-further]]. Detects: [[virality-drivers]], [[moral-outrage]], [[pile-ons]], [[affective-polarization]].
24. **Are the participating accounts real, independent people?** Check account age, timing and repeated wording. Detects: [[synthetic-consensus]] (`hypothesis`), [[misinformation-spread]], [[ai-persuasion]]. Playbook: [[detect-synthetic-consensus]].
25. **Was the "influencer" a cause or a marker?** [[influencers-start-cascades]] is `contested`. A high tie count alone does not make a reliable starter. Detects: [[network-degree-and-hubs]], [[prestige-bias]], [[parasocial-bonds]], [[finfluencers]], [[source-credibility]].

## E. Incentives and forced actors (26-30)

26. **What does acting cost each person, and what does not acting cost?** Low cost makes imitation cheap. High cost demands reinforcement or a motive. Detects: [[simple-versus-complex-contagion]], [[threshold-models]], [[loss-aversion-model]], [[significance-quest]].
27. **Who was forced to act by a rule, a contract or a limit?** Forced actors move without changing their minds. Detects: [[forced-selling]], [[short-squeezes]], [[obedience-to-authority]], [[engaged-followership]].
28. **Does one person's action raise the payoff of the same action for others?** If yes, the behaviour can feed itself. Detects: [[feedback-loops]], [[reflexivity]], [[critical-mass]], [[liquidity-cascades]].
29. **Who is paid, ranked or judged relative to peers?** Relative judgment rewards staying with the herd. Detects: [[reputational-herding]], [[analyst-herding]], [[institutional-herding]], [[status-seeking]].
30. **Is there a deadline, a scarce supply or a queue?** These make waiting costly and compress decisions in time. Detects: [[cialdini-principles]], [[crowd-density-and-flow]], [[crowd-safety-engineering]].

## F. Markets (31-35)

These questions describe mechanisms. None is an instruction to trade.

31. **Did price and volume move before or after the news or attention spike?** Order separates reaction from anticipation. Detects: [[attention-driven-trading]], [[narrative-economics]], [[sentiment-measures]].
32. **Did related assets move together?** A whole-sector move points to common information, not asset-specific herding. Detects: [[retail-herding]], [[institutional-herding]]. Playbook: [[tell-herding-from-common-information]].
33. **How one-sided was positioning before the move?** Crowded positions carry a hidden exit risk; the evidence that crowding alone predicts crashes is mixed. Detects: [[positioning-and-crowding]], [[short-squeezes]], [[meme-stocks]].
34. **Was the move driven by flows with no choice: margin calls, redemptions, deadlines?** In theory these move prices without any change in belief. The measured price effect is thin: very small after fund outflows once the measure was corrected, and untested in this library for leveraged holders facing margin calls. Detects: [[forced-selling]], [[liquidity-cascades]], [[limits-to-arbitrage]].
35. **Who was the marginal trader: retail, institutions or market makers?** [[retail-attention-herds-predict-poor-returns]] is `contested`. Detects: [[retail-herding]], [[noise-traders]], [[trading-apps]], [[crypto-cycles]], [[market-reflexivity]], [[minsky-kindleberger-anatomy]].

## G. Evidence quality (36-40)

36. **Is this a fact or a report, and who recorded it?** Several famous crowd stories are `dead`: [[war-of-the-worlds-mass-panic]], [[the-38-genovese-witnesses]], [[tulip-mania-as-economic-catastrophe]]. Detects: [[panic-myth]], [[what-died-and-why]].
37. **What is the denominator?** A handful of angry posts means little without the total. In United States data from 2016 and 2020, exposure to listed untrustworthy sources was concentrated in a minority of users: [[untrustworthy-source-volume-is-concentrated]] (`solid`). Detects: [[misinformation-spread]], [[echo-chambers]], [[pile-ons]].
38. **Was this case chosen because it was extreme?** Extreme cases drift back toward average without any cause. Detects: [[cumulative-advantage]], [[heuristics-and-biases]], [[agent-based-models]] (as a null model).
39. **Would this pattern appear if people acted independently?** If yes, no influence has been shown yet. Detects: [[homophily]], [[voter-model]], [[wisdom-of-crowds]]. See [[04-rival-explanations]].
40. **What grade does the claim behind my explanation hold in the file today?** Open the card and the ledger claim. Lean on `solid` only inside its wording. Hold `contested` loosely. Never rest on `dead`. Detects: my own overreach. Playbook: [[audit-a-pop-science-claim]].

## How to use the answers

- Questions 7, 9, 13, 19, 22, 26 and 27, with the timing answers in 10 and 31, give the eight features for [[03-mechanism-selector]].
- Questions 4, 10, 32 and 39 feed the two mandatory rivals.
- Questions 36 to 40 decide how much weight any answer can bear.
- A "Detects" list is a set of candidates, not a finding. Each candidate still needs the step 4 check.
- In a case autopsy the answers follow case procedure 2 in `cases/README.md`. The answer to question 3 cites its source and the place in it. Every count and time in questions 1, 10 and 31 names its report. An answer of "unknown" or "not found" ends with what was searched. Question 36 also asks for the strongest account that disagrees, stated in its own section.
- An unanswered question is recorded as "unknown". Unknowns lower the confidence stated in step 7.
