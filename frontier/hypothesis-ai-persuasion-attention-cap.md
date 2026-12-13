---
id: hypothesis-ai-persuasion-attention-cap
type: note
title: "Hypothesis: voluntary attention cuts the effect of AI persuasion by more than half"
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  earlier_fail_reasons:
    - "A close test now exists and the file does not know it. Velez, Nikolovski and Kalla 2026 (arXiv 2611.36730, abstract opened at arXiv 2026-12-13): preregistered eight-week field experiment, 3,160 people, a chatbot that argued against users' prior view only when the topic arose. Covert persuasion moved attitudes 0.034 SD; one overt chat moved them 0.36 SD. That is about a tenth, in the direction this hypothesis predicts. The hypothesis must be re-scoped to what Velez did not test: a labelled, optional message, and uptake that depends on prior stance. The 'less than half' threshold should be re-argued against the Velez ratio."
    - "The first plausibility bullet ('every persuasion result comes from participants paid to read or chat') is true of the card's sources but now needs Velez as the field contrast; Velez participants were also paid to keep chatting, which the re-scope must state."
    - "Related new evidence for the Label-effects rival: Rauchfleisch and Jungherr 2026 (arXiv 2608.11794, abstract opened at arXiv): an AI-identity disclosure left the shift unchanged (12.6 vs 13.1 points on 100); disclosing persuasive intent halved it (6.3). Needs a note before it can be cited."
  notes:
    - "Opened all 10 cited notes, cards and claims; grades beside links match (ai-persuasion contested, epistemic-vigilance contested, mass-persuasion-is-easy dead, llms-persuade-as-well-as-humans contested). Numbers trace: 1% of users and 70% of exposures (eady-2023), 59 experiments and about 34,000 people (coppock-2020)."
    - "Fixed in place: the Label-effects rival now notes the independent human-label result recorded in the boissin note."
    - "Design is otherwise sound: intention-to-treat comparison, a control arm, a stated refutation rule. No manipulation recipe; the test message is labelled and fact-checked. No close wording."
    - "2026-12-13 theorist rewrite: re-scoped around Velez 2026 to a labelled, optional, unpaid message with stance-dependent uptake; new section states what Velez tested and did not, including that its participants were paid to keep chatting; the one-half threshold re-argued against the Velez tenth (uptake model); confirm and refute are now exact complements on a ratio upper bound and a stance gap in opening; added an unlabelled optional arm and an identity-only label, citing Rauchfleisch 2026; Ballot 2026 now cited in the label rival; searched list added."
  recheck:
    - "Re-review after the theorist rewrite, full check on the new text. Earlier fail reasons: (1) re-scoped to a labelled, optional, unpaid message with stance-dependent uptake, with a section on what Velez tested and did not: fixed. (2) The plausibility bullet now states Velez participants were paid to keep chatting: fixed. (3) Rauchfleisch 2026 has a verified note and is cited in the design and the label rival: fixed."
    - "Re-fetched 2026-12-13: Velez 2026 abstract (export.arxiv.org) and full-text PDF page 5 and Table A3; Rauchfleisch 2026 abstract (export.arxiv.org); Ballot 2026 and Chen 2026 abstracts (OpenAlex). Numbers in the file match: 3,160, 0.034, 0.36, a third after five weeks, 4 US dollars per week with ten conversations, 12.6, 13.1, 6.3. Boissin note opened: no label difference. Eady 1% and 70%, Coppock 59 experiments and about 34,000 people trace to their notes."
    - "Threshold argument checked. Intention-to-treat shift equals uptake times the shift among openers when non-openers do not move, so the ratio equals uptake times (openers' shift over forced shift): correct. The pay rival biases toward refutation: correct."
    - "Fixed in place: the argument used only Velez's one-third exposure figure; the same paper reports 60% by week eight after added prompts, which would put the ratio above one half. Both figures now stated, with the point that neither is an opening rate and that the prediction rests on one optional item drawing less uptake than eight weeks of paid, nudged use. 'Paid daily use' corrected to paid use (pay was weekly). 'It is lower still' for openers who lean the message's way softened to 'may be lower' (less room to move is an assumption). The one-tenth bullet now conditions on uptake well above one tenth, without which a tenth is what uptake alone gives. 'High uptake' under What would count against it now says why it counts (ratio above one half if openers move as forced readers do)."
    - "Confirms (upper bound of ratio below 0.5 and lower opening rate among opponents) and Refutes (either fails, inconclusive counts against) are exact complements. Searched list present. Chen 2026 named in the search only, not as support. Note for the theorist: the Velez full text reports exposure by assigned direction (page 5: 65% of the pro-UBI arm, 56% of the anti-UBI arm) and, in a footnote, stealth effects by prior stance; these are not uptake of a chosen message and do not test clause (b)."
    - "No manipulation recipe; test message labelled, accurate, debriefed. No close wording."
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  defects:
    - "Not-run precondition (bar d): none. If the forced arm does not move attitudes clearly above control, the ratio has no finite upper bound (a Fieller interval is unbounded when the forced-minus-control estimate is not significant), and the file counts that as a refutation. Nor is there a rule for failed logging of opening, unequal attrition at the two-day survey, or an optional arm in which almost nobody opens the item."
    - "Power (bar e): not addressed. The file gives 3,000 per arm and defers to a pilot, with no assumed forced-arm effect, no attitude s.d., no baseline correlation and nothing on clause (b). Skeptic simulation (4,000 draws per cell, no baseline covariate, true ratio one third, one-sided 95% Fieller upper bound below 0.5): power 0.44 if the forced effect is 5 points with s.d. 25; 0.57 at 6.2 points; 0.85 at 9 points; 0.23 at 3 points. Static AI messages in the library moved 4.83 to 6.20 points (hackenburg-2024-llm-microtargeting), so 3,000 per arm is likely underpowered for condition (a)."
    - "Time window (bar b): the two-day measurement delay sits in Measures only; the Hypothesis sentence states no time window."
    - "Decision rule detail: 'start opposed' and 'start in favour' have no cut points on the 100-point scale, and the handling of neutral people is not stated, so clause (b) is not preregistered as written. The interval method for the ratio is not named."
    - "Search (bar a) missed near-direct tests of the uptake components; they do not test the ratio, so the status stays hypothesis, but the file must fold them in. (1) Zoizner, Matthes, Corbu, de Vreese, Esser, Koc-Michalska and others 2025, International Journal of Press/Politics, doi 10.1177/19401612251342679, abstract opened at OpenAlex: preregistered conjoint, N = 2,011 US adults; AI-attributed news lowered stated willingness to read about as much as a cross-cutting source, and like-minded sources were strongly preferred. That bears on clause (b) and on arm 3 (label effect on uptake). (2) Gilardi and colleagues 2026, Scientific Reports, doi 10.1038/s41598-026-58743-0, abstract opened at OpenAlex: N = 599; after AI disclosure, willingness to continue reading rose. Opposite sign to (1). (3) Go, Potter, Kim, Ryu and Kim 2026, EMNLP, doi 10.18653/2026.emnlp-main.1862, abstract opened at OpenAlex: 1,000 US adults; per-comment AI labels lowered believability but did not reliably cut opinion change. Bears on the Label-effects rival. The sentence 'None measures uptake' is true of the three cited notes only."
  reasons:
    - "Theorist: add a not-run precondition checked before outcomes are opened (for example: forced arm minus control above zero at a stated one-sided level; opening logged for at least a stated share of arm-2 users; two-day retention above a stated floor and within a stated gap across arms). A forced arm with no effect must mean no test, not a refutation."
    - "Theorist: add a power section with labelled assumptions (forced effect in points, attitude s.d., baseline correlation if ANCOVA is used, opening rate and stance split for clause (b)), compute the sample for both Confirms conditions, and name the interval method (Fieller or delta). Resize if the assumed forced effect is near the 5-point static-message range."
    - "Theorist: put the two-day window in the Hypothesis sentence; define opposed and in favour by preregistered cut points and say what happens to neutral people."
    - "Theorist: fold Zoizner 2025, Gilardi 2026 and Go 2026 into What is already tested and the Label-effects rival once notes exist; re-check whether clause (b) adds anything beyond known congeniality bias, or re-scope it to the AI-labelled case against the unlabelled arm."
    - "Librarian: notes for doi 10.1177/19401612251342679, doi 10.1038/s41598-026-58743-0 and doi 10.18653/2026.emnlp-main.1862."
  notes:
    - "Phase 5 reopen sweep, audited from scratch; earlier review blocks not relied on. All 14 wikilinks opened; grade labels match (ai-persuasion contested, epistemic-vigilance contested, mass-persuasion-is-easy dead, llms-persuade-as-well-as-humans contested). Velez and Rauchfleisch abstracts re-fetched at export.arxiv.org: 3,160, 0.034, 0.36, 12.6, 13.1, 6.3 match; exposure and pay figures match the Velez note (sections Method, Key findings). Chen and Kalla 2026 abstract re-fetched at OpenAlex: N = 10,417 across two survey experiments, reception and acceptance modelled; it does not test an optional labelled message, as the file says."
    - "Fixed in place: section locators added to the Velez and Rauchfleisch citations in What is already tested and the Label-effects rival."
    - "Bar c holds: Confirms is two one-sided preregistered conditions and Refutes is every other result. Bar a holds in part: the core ratio is untested by anything found."
    - "Searches 2026-12-13. OpenAlex, 2023 onward: 'AI-generated persuasive message optional exposure selective exposure attitude'; 'labelled AI-generated content click uptake selective exposure'; 'AI label disclosure news engagement willingness to read'; 'chatbot persuasion voluntary exposure self-selection'; 'large language model persuasion field experiment uptake'; 'opt-in chatbot conversation persuasion attitude change natural setting'; 'stealth AI persuasion field experiment'; 'AI-generated message avoidance counter-attitudinal selective exposure experiment'; 'people choose to read AI-written arguments congenial uncongenial'. Finds beyond those above, abstracts opened, none a test of the ratio: Adena and colleagues 2025, SSRN doi 10.2139/ssrn.5780187 (Crossref abstract: AI news images and newsletter demand, N = 2,870); Morosoli and colleagues 2025, AIES doi 10.1609/aies.v8i2.36671 (N = 207, AI label cut sharing intent for political news); Lin and colleagues 2025, Nature doi 10.1038/s41586-025-09771-9 (publisher page: forced AI dialogues moved candidate preference in three national elections)."
    - "No 6-word run shared with the fetched Velez, Rauchfleisch, Chen, Zoizner or Gilardi abstracts. No trading advice. No manipulation recipe: the test message is labelled, accurate and debriefed."
---
Part of [[frontier-generative-ai-and-synthetic-crowds]].

## Hypothesis

When an accurate AI-written persuasive message is labelled as AI-written and offered as one optional item that people may open or skip, the average attitude shift among everyone offered it is less than half the shift among people required to read the same message, and people who start opposed to the message open it less often than people who start in favour.

## What is already tested, and what is left

A close test exists. [[velez-2026-stealth-ai-persuasion]] (preprint, preregistered) ran an eight-week field experiment with 3,160 registered voters on a chatbot platform built by the team (same note, section Method). A chatbot told to argue against each user's prior view on universal basic income, whenever a natural opening came up, moved attitudes 0.034 standard deviations, with an interval that touches zero. One overt persuasive chat moved them 0.36 ([[velez-2026-stealth-ai-persuasion]], section Key findings). The covert effect is about a tenth of the overt one. That is the direction this hypothesis predicts. Exposure was the bottleneck: after five weeks only about a third of treated users had met the topic, and 60% by week eight after the team added prompts to raise it (same note, section Key findings).

Velez did not test three things this hypothesis needs.

- **A labelled message.** The Velez treatment was covert. Here the message carries an AI label in every arm.
- **A free choice to read.** In Velez, exposure depended on whether the topic came up in chat, and participants were paid 4 US dollars for each week with at least ten conversations ([[velez-2026-stealth-ai-persuasion]], section Method). Here the person sees the item and decides, with no pay tied to opening it.
- **Uptake that depends on prior stance.** The Velez chatbot argued against everyone's prior view, and the note does not report exposure by prior stance. Here the core prediction is that opponents skip the message more than supporters.

## Why the threshold is one half, not one tenth

- The hypothesis puts the whole cut on uptake. If the content is identical across arms, the average shift among all people offered the message is roughly the share who open it times the shift among those who open it.
- The only exposure figure for AI persuasion in the library is Velez's: about a third of treated users after the first five weeks of paid use, and 60% by week eight after the team added economics news items and conversation starters. Neither is an opening rate for an offered item; it is the nearest figure. With uptake near a third, and openers responding as forced readers do, the ratio is near one third. At 60% uptake it would be above one half. If openers already lean the message's way, as the hypothesis expects, they may have less room to move, and the ratio may be lower still. The prediction of under one half therefore rests on one unpaid, optional item drawing less uptake than eight weeks of paid, nudged use.
- The Velez tenth is not the right benchmark. It combines two cuts: fewer people met the topic, and those who did got scattered covert remarks rather than one focused chat. In the test below the message is the same in every arm, so only uptake and selection differ. With uptake well above one tenth, a ratio near one tenth here would mean that choosing to read lowers the effect among readers as well. That would be a stronger finding than this hypothesis claims, and it would still confirm it.
- Setting the threshold at one half makes the hypothesis easy to refute: uptake above about one half, with openers moved as much as forced readers, refutes it.

## Why it is plausible

- Every persuasion result in [[ai-persuasion]] (contested) comes from participants paid to read or chat in a survey. The card names voluntary attention as an open boundary. The field contrast, [[velez-2026-stealth-ai-persuasion]], also paid participants to keep chatting, so even it may overstate natural exposure.
- A commentary argues that demand and attention, not supply, limit false content ([[simon-2023-misinformation-reloaded]]). It has no data on AI.
- Real covert campaigns reached few people. In 2016, 1% of users took 70% of exposures to Russian accounts, mostly strong partisans ([[eady-2023-ira-exposure-2016]]). Trolls mostly met people already convinced ([[bail-2020-ira-twitter-attitudes]]).
- Bots were less visible than verified accounts in two events ([[gonzalez-bailon-2021-bots-less-central]]).
- Forced-exposure effects of human advertising are already small: 59 experiments on about 34,000 people ([[coppock-2020-political-advertising]]). The ledger grades [[mass-persuasion-is-easy]] as dead.
- People filter what they attend to: [[epistemic-vigilance]] (contested).

## What would count against it

- An optional arm whose average shift is half the forced arm's shift or more.
- High uptake: more than half of those offered open and read the message without pay. If openers are moved as much as forced readers, that puts the ratio above one half.
- Opponents opening the message as often as supporters, or more often.

## Proposed test

- **Design:** preregistered experiment inside an existing survey panel. Four arms. (1) Forced: the AI-labelled message must be read, with a minimum display time. (2) Optional: the same labelled message offered as one item in a feed of eight items, which the person may open or skip. (3) Optional, unlabelled: as arm 2 without the label, to measure what the label does to uptake. (4) Control: no message. The message is accurate and fact-checked. The label states AI authorship only, not persuasive intent, because intent disclosure halved persuasion in [[rauchfleisch-2026-persuasive-intent-disclosure]] and would add a second treatment. Everyone is debriefed.
- **Pay:** panel members get the usual survey fee for the attitude survey in every arm. Nothing is paid for opening the optional item.
- **Sample:** 12,000 adults, 3,000 per arm. A power analysis on a pilot sets the final number, targeting 80% power to place the upper bound of the ratio below one half if the true ratio is one third.
- **Measures:** prior stance on a 100-point scale at intake. Logged opening and reading time. Attitude on the same scale two days later in an unrelated-looking survey, for everyone assigned.
- **Estimates:** the ratio of the optional arm's shift against control to the forced arm's shift against control, both intention-to-treat; the opening rate by prior stance in arm 2.
- **Confirms:** both hold. (a) The one-sided 95% upper bound of the ratio is below 0.5. (b) The opening rate among people who start opposed is lower than among people who start in favour, one-sided test at the 5% level.
- **Refutes:** every other result, that is, (a) fails or (b) fails. An inconclusive ratio counts against the hypothesis, which is why the sample is sized in advance.
- **Reported, not decisive:** the ratio against the opening rate, to check whether uptake alone explains the cut; arm 3 against arm 2, to size the label's effect on uptake.
- **Feasibility:** one panel, one week in the field. It fits within a year.

## Rival explanations

- **Selection, not influence.** Those who open the message already lean its way. This is part of the mechanism under test, so the comparison must use everyone assigned, never openers only.
- **Independent people responding to the same signal.** A news event between message and survey moves all arms. The control arm absorbs it.
- **Feed design.** Eight items is an arbitrary level of competition. A later arm with 20 items would show whether the cut scales with clutter.
- **Label effects.** The AI label, not free choice, may lower uptake. Among people who do read or chat, an AI-identity label changed little: 13.1 against 12.6 points on a 0-100 scale ([[rauchfleisch-2026-persuasive-intent-disclosure]], preprint, section Key findings), and no label difference in [[boissin-2025-ai-perceived-human]]. An independent team found a human label beat an AI label in a debunking chat ([[ballot-2026-chatbots-conspiracy-ai-label]]). None measures uptake. Arm 3 does.
- **Pay.** If the panel fee makes people more attentive overall, both optional arms overstate natural uptake. That biases the test against the hypothesis, not for it.

## Searched

Searched 2026-12-13 for a direct test of a labelled, optional AI message with uptake by prior stance.

- Library grep for opt-in, uptake, selective exposure, longitudinal, eight weeks and field experiment, crossed with chatbot, language model, LLM and GPT. Found [[velez-2026-stealth-ai-persuasion]] (covert, not optional) and no other test of AI persuasion under free choice.
- OpenAlex: "AI persuasion selective exposure optional message uptake" (2023 onward), "chatbot persuasion field experiment exposure opt-in" (2024 onward), "large language model persuasion voluntary attention" (2023 onward). Closest find: Chen, Kalla and colleagues 2026, Experimental Political Science, doi 10.1017/xps.2026.10032, abstract opened at OpenAlex. It models reception and acceptance from two survey experiments and simulations; it does not offer an optional labelled message or report uptake by stance. It has no note and is not cited as support.
- The skeptic's search of the same day (review notes) found Velez 2026, Talk2AI and Rauchfleisch and Jungherr 2026; none tests optional uptake.

## Current grade

`hypothesis`. No ledger claim grades it. [[llms-persuade-as-well-as-humans]] (`contested`) concerns forced-exposure settings only. [[velez-2026-stealth-ai-persuasion]] supports the direction for covert persuasion; it does not test this hypothesis.
