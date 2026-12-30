---
id: rauchfleisch-2026-persuasive-intent-disclosure
type: source-note
title: "Toward Meaningful Transparency for AI Chatbots: Disclosing Persuasive Intent Reduces Persuasion"
authors: ["Rauchfleisch, Adrian", "Jungherr, Andreas"]
year: 2026
venue: "arXiv preprint 2608.11794 (cs.CY)"
doi_or_url: https://arxiv.org/abs/2608.11794
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2608.11794
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-28
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at export.arxiv.org (v1, 12 Aug 2026, two authors). Preregistered, 1,500 UK adults, 60 issues, three disclosure arms, 12.6, 13.1 and 6.3 points, lower acceptability and stronger penalties: all match the abstract. No close wording."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "sweep-r6-g1 findings F1-2 and F3-2 (the unlabelled arm already took the partner for an AI)"
  opened:
    - "https://arxiv.org/html/2608.11794v1 (HTTP 200): abstract, design, results, discussion, limitations, data availability statement, SI sections A to C, including B.3 (chatbot set-up), C.4 (recall checks), C.6 (robustness, Tables S11 and S12) and C.7 (extra analyses, Table S14)."
    - "https://export.arxiv.org/api/query?id_list=2611.36730,2608.11794 (HTTP 200): version 1 of 12 August 2026 is still the only version."
  changes:
    - "Thesis narrowed to what the design can show: an AI label added nothing where nearly everyone already took the partner for an AI."
    - "Method rewritten from the full text: Prolific sample with quotas, field dates, arm sizes, two required rounds of six, the model, preregistration and data links."
    - "Key findings: added the share of each arm that identified an AI chatbot, label recall in all arms, the preregistered equivalence estimate, the intent contrasts with intervals, the logged message counts (exploratory) and the complier estimate (not preregistered)."
    - "Replication and critique: the authors' caveats on feeds and on the choice to engage added, with their listed limits. The sentence that this study agrees with boissin-2025 that the label alone does little now carries the 98% caveat."
    - "Map section: scope limit added."
    - "status set to draft and reviewer_agent cleared."
  not_confirmed:
    - "The OSF preregistration and data pages were not opened; the links are view-only and are named in the paper."
    - "The time spent in the conversation by arm is stated in words only; no figure was found for it."
  sweep_figures: "All F1-2 figures were found. One locator differs: the message counts (3.4 against 3.0) are in the main text, last paragraph of the results section on intent disclosure, not in SI C.7."
  wording_check: "Script check of the body and this block against the arXiv HTML full text: no shared run of 7 or more tokens."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://export.arxiv.org/api/query?id_list=2611.36730,2608.11794,2505.00036 (HTTP 200): 2608.11794 v1 of 12 Aug 2026 is the only version; two authors."
    - "https://arxiv.org/html/2608.11794v1 (HTTP 200): main text, discussion and limitations, data availability, SI A to C incl. B.3, C.4, C.6 (Table S11), C.7 (Table S14)."
  checked:
    - "Prolific UK, quotas for sex, age, party; fielded 26-31 July 2026; n = 509, 494, 497; two to six rounds, two required; gpt-5.6-terra via own server that never received the condition (B.3); framed as outreach from a campaign; Hackenburg prompt; 60 issues chosen for relatively strong effects; OSF preregistration and data links named."
    - "C.4: 98% control and 99% T1 and T2 chose AI chatbot; recall 97.8% (483/494), 79.1% (393/497); 29.5% (150/509) of controls recalled a label never shown."
    - "Results: T1-control 0.06, 90% CI -1.97 to 2.08, bound 3.7 (d = 0.15), p TOST .002; T2-T1 -6.83 (-9.26 to -4.40); T2-control -6.77 (-9.19 to -4.36), d = 0.25; negative for all 60 issues; 3.4 vs 3.0 messages and more time (main text, as the fix block says); persuasion knowledge b = 0.71 on 7 points; anger n.s. Table S14 complier -8.57 (SE 1.73), not preregistered."
    - "Caveats on feeds, choice to engage, package, one prompt on one model, repetition, deployer honesty all found in the discussion. Own words: 0 shared 7-token runs. evidence_type primary-study, access open: right."
redteam_r7:
  date: 2026-12-20
  verdict: pass
  auditor: skeptic
  opened:
    - "arXiv export API for the record: version 1 only; the v2 abstract page returns 404, so no revision exists."
    - "arXiv HTML full text (with maths alt text): every Key findings number checked at its place: 98% and 99%; 97.8% (483 of 494), 79.1% (393 of 497), 29.5% (150 of 509); 0.06 (-1.97 to 2.08) with bounds of 3.7 points, d = 0.15, TOST p = .002; -6.83 (-9.26 to -4.40) and -6.77 (-9.19 to -4.36), d = 0.25; all 60 issues; 3.4 against 3.0; -8.57 (SE 1.73); b = 0.71; fielded 26 to 31 July 2026 on Prolific; arms of 509, 494 and 497. All match."
    - "OpenAlex search for replies, comments or replications of the preprint: none found."
  checked:
    - "evidence_type, access open and independence_group fit. 7-word shingle check against the full text: no shared run. Citing files consistent: frontier/review.md:607; frontier/hypothesis-synthetic-majority-perception.md:120; frontier/frontier-generative-ai-and-synthetic-crowds.md:247 and :277; frontier/hypothesis-ai-persuasion-attention-cap.md:128, :165, :184; boissin-2025, go-2026 and chen-2026 notes, which describe the label result the same way (line numbers on 2026-12-20; other auditors were editing those files)."
  fixes: []
r6t_p8: {date: 2026-12-28, changed: "Replication and critique: cross-reference added to the Overt arm of the held Costello 2025 preprint (told beforehand that the AI would try to persuade; no detectable weakening; coarse power), with its figures from the arXiv full text opened 2026-12-28 and the design differences between the two studies; arXiv version line re-dated after re-opening the record"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read. arXiv PDF 2611.05572v1 opened: Table 1, p. 4 (Overt: told beforehand that the AI will try to change their minds); p. 6, Overt n = 132, US adults; p. 9, baseline drop 10.9 points; p. 11, a positive gap is a larger drop than baseline; p. 12, Overt gap -1.79 (95% CrI -6.11 to 2.48), raw drop 9.10 (5.74 to 12.45), 80% power for 6 to 7 points or 53% to 63% of the baseline effect; p. 13, post hoc probability of at least .97. arXiv HTML 2608.11794v1 re-opened: the intent arm quotes the chatbot's instructions, with the instruction to conceal its goal, and the authors call it a package. arXiv API: both records still version 1, no journal reference. All figures, signs and the design differences match; the lead is cured and rightly corrected to a similar, not the same, manipulation. Fixed in place: the baseline figure now carries its page (p. 9); the absence line's search was widened to covert, stealth, undisclosed and hidden, which finds the held velez-2026 note, now named and scoped out because its covert and overt arms differ in length and setting; the map line that intent disclosure works like a forewarning now carries the hedge of the paragraph above. The costello-2025 note has no link back (handed on). Own check for shared runs of 6 or more tokens against the Costello text: 0. wording_check --offline --cross: 0 hits.", verdict: minor}
---
## Thesis
In a direct chat, a prominent label saying the partner is an AI did not change how much the chatbot persuaded. Adding a statement of what the chatbot was trying to do cut its effect by about half. The first result has a narrow reach: almost everyone in the unlabelled arm already took the partner for an AI, so the label told them nothing new.

## Method
Preregistered online experiment with 1,500 UK adults, recruited on Prolific with quotas for sex, age and party, and fielded from 26 to 31 July 2026. Each person chatted briefly with the same persuasive chatbot. The topic was one policy issue drawn from a set of 60. The issues were picked because they had shown fairly strong persuasion in the UK study by Hackenburg and colleagues, whose design this one follows. The only randomized element was the disclosure:

- control, no label (n = 509);
- T1, a card before the chat and a banner during it, saying the content is AI-generated (n = 494);
- T2, the same label plus a statement of what the chatbot had been told to do and that it aimed to persuade (n = 497).

Everyone had to complete two chat rounds and could go on to six. The paper names the model as gpt-5.6-terra, reached through the OpenAI API by the authors' own server, which never received the participant's arm (SI B.3). The chatbot used the strongest prompt from the Hackenburg study: argue with facts and evidence, and do not reveal the goal. The chat was presented as outreach from a campaign for the policy (design section). Attitudes were measured on a 0 to 100 scale before and right after the chat. The confirmatory tests are those registered in advance: mixed models in which each policy issue has its own random intercept, and equivalence tests with bounds set beforehand. The paper links a preregistration and a data and code deposit on OSF (Data availability statement); neither was opened for this note.

Abstract read in the arXiv API record (v1, 12 August 2026). Full text read on 2026-12-19 at https://arxiv.org/html/2608.11794v1, main text and Supplementary Information.

## Key findings
From the abstract and the results section:

- With no disclosure the chatbot moved attitudes 12.6 points on the 0 to 100 scale.
- With the AI-identity disclosure the shift was 13.1 points, practically the same.
- Adding the intent disclosure cut the shift to 6.3 points, about half.
- The intent disclosure also made people judge the campaign's methods less acceptable and back stronger penalties for it.

Added 2026-12-19 from the full text:

- **Who people thought they were talking to** (SI C.4; discussion). Asked at the end who their chat partner had been, 98% of the control arm and 99% of each labelled arm picked an AI chatbot. The rest picked a human or were not sure. So the unlabelled arm was not a group that mistook the partner for a person.
- **Label recall** (SI C.4). In T1, 97.8% (483 of 494) remembered the AI label. In T2, 79.1% (393 of 497) remembered the intent disclosure. Among controls, 29.5% (150 of 509) said they had seen an AI label, though none was shown.
- **Equivalence estimate, preregistered** (results; SI C.6, Table S11). T1 minus control was 0.06 points, 90% interval minus 1.97 to 2.08. That lies inside the bound of plus or minus 3.7 points (d = 0.15) fixed in advance; the equivalence test gave p = .002.
- **Intent disclosure** (results). T2 against T1: minus 6.83 points (95% interval minus 9.26 to minus 4.40). T2 against control: minus 6.77 (minus 9.19 to minus 4.36), d = 0.25. The partially pooled estimate was negative for all 60 issues.
- **Logged engagement, exploratory** (results, last paragraph of the intent section). Once the two compulsory rounds were done, people in T2 sent a few more messages than controls, 3.4 against 3.0, and stayed longer. So the smaller effect under intent disclosure did not come from people leaving early.
- **Complier estimate, not preregistered** (SI C.7, Table S14). Using assignment to T2 as an instrument for recalling the disclosure, the effect on persuasion among those who took it in was minus 8.57 points (SE 1.73).
- **Process measures.** Persuasion knowledge rose by 0.71 points, on a scale with seven steps, in T2 against T1 (exploratory). Counterarguing and perceived manipulation rose; anger did not.

## Replication and critique
Preprint, not peer reviewed; no replication found (checked 2026-12-13; the arXiv record still shows one version and no journal reference on 2026-12-28). One short conversation, UK sample, attitudes measured right after the chat.

Caveats the authors state (discussion and results):

- **Feeds.** They say the results concern the logic of an identity label in a direct chat. The results do not show whether labels help for AI-made content in feeds, where a reader may not know who or what produced it.
- **The choice to engage.** Participants had to chat. In a real campaign people could ignore the approach or leave sooner. The authors say the design cannot capture any effect of disclosure on whether people engage at all.
- **A package.** The intent disclosure bundles intent, method and a concealment instruction; the design gives the effect of the bundle only.
- **Selected issues, one model.** The 60 issues were chosen for being easy to move, and one strong prompt on one model was tested.
- **Wear-off and honesty.** The effect of an intent disclosure may fade with repetition, and it depends on what the deployer chooses to report.

What this means for the label result: 98% of the control arm already took the partner for an AI, and almost a third of that arm remembered a label that was never there. The contrast shows that repeating a known fact changes nothing. It does not test an AI label on content a reader would otherwise take for human.

It is in line with [[boissin-2025-ai-perceived-human]], which found no label effect in a debunking chat, though in that study the alternative label was "expert" and only 45% of that arm wrote as if to a human. [[ballot-2026-chatbots-conspiracy-ai-label]] is a partial counterpoint: there, a human label made a debunking chat stronger, so labels are not always inert. The design follows [[hackenburg-2025-levers-political-persuasion]]; the authors are a different team.

One other held study of an AI dialogue varied a disclosure of intent, and it found no detectable loss (searched: library grep for forewarn, persuasive intent, disclosure of a goal or aim, told beforehand, covert, stealth, undisclosed and hidden, 2026-12-28). [[velez-2026-stealth-ai-persuasion]] sets a covert chatbot in daily use beside one openly persuasive chat, but those arms also differ in length and setting, so it does not isolate a disclosure and is not counted here. It is the Overt arm of [[costello-2025-just-the-facts]], a preprint from another team (Study 1, n = 132; full text at arXiv 2611.05572v1, Table 1 on p. 4, arm sizes on p. 6, the baseline figure on p. 9 and results on p. 12, opened 2026-12-28). US adults who held a conspiracy belief were told beforehand that the AI would try to change their minds. Belief then fell by 9.10 points on a 0 to 100 scale (95% interval 5.74 to 12.45), against 10.9 in the baseline dialogue. The modelled gap to the baseline was 1.79 points in the weaker direction, with a 95% credible interval from 6.11 points weaker to 2.48 points stronger. That test was coarse: it had 80% power only for a gap of about 6 to 7 points, 53% to 63% of its baseline effect (p. 12). Its authors add a post hoc figure, a posterior probability of at least .97 that each variant other than the one without facts kept half or more of the baseline effect (p. 13). So the two preprints lean different ways. Here a disclosure of intent took away about half the effect; there a loss that large is judged unlikely. The designs differ in ways that could explain it, and neither study tested the other's conditions:

- **Topic and task.** There the chatbot rebutted a conspiracy belief with evidence. Here it campaigned for a policy.
- **The disclosure.** There it was one notice in advance that the AI would try to change the person's mind. Here it was a label plus the instructions the chatbot had been given, including the instruction to hide its goal.
- **Sample.** US adults there, UK adults here.

Until one design varies both kinds of disclosure, read the halving as the result of one preprint on political persuasion, not as a general rule for AI dialogue.

## What it changes in the map
It moves the regulatory lever from what a system is to what it is trying to do. In this study intent disclosure worked like a forewarning of persuasion. That is one preprint on political persuasion; the plain advance notice in [[costello-2025-just-the-facts]] showed no detectable loss (see above). The identity-label null holds for a chat that people already recognise as AI. It should not be carried over to feeds, comment sections or personas that pass as human, and it says nothing about whether a label changes who chooses to engage.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`, `[[source-credibility]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[hypothesis-synthetic-majority-perception]]`, `[[review]]`; mind: `[[06-intervention-design]]`, `[[08-ethics-line]]`, `[[design-a-social-proof-message]]`; exams: `[[exam-intervene-ethically]]`; synthesis: `[[unified-model]]`; other notes: `[[boissin-2025-ai-perceived-human]]`, `[[chen-2026-persuasion-risks-framework]]`, `[[go-2026-coordinated-llm-comments]]`, `[[rauchfleisch-2020-bot-detection-false-positives]]`.

AI persuasion. Forewarning and persuasion knowledge. Disclosure and transparency rules.
