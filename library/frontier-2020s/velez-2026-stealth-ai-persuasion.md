---
id: velez-2026-stealth-ai-persuasion
type: source-note
title: "Eight weeks of stealth AI persuasion has little effect on political views: A field experiment"
authors: ["Velez, Yamil R.", "Nikolovski, Julian", "Kalla, Joshua L."]
year: 2026
venue: "arXiv preprint 2611.36730 (cs.CL)"
doi_or_url: https://arxiv.org/abs/2611.36730
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2611.36730
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: broockman-kalla
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at export.arxiv.org (v1, 26 Nov 2026, three authors) and full-text PDF arxiv.org/pdf/2611.36730v1. Abstract numbers (3,160; 0.034 and 0.36 SD; 1 and 21 points) and full-text numbers (one third exposed after five weeks, 60% by end, 40% never; 4 US dollars per week with ten conversations, 10 dollars endline; Table A3 0.034 SE 0.018, CI -0.000 to 0.069, N = 2,566; 0.358 SE 0.027, N = 1,406; OSF registration; voter files of California, Florida, South Dakota; sample more Democratic and engaged) all match. evidence_type large-preregistered is fair for a preregistered randomized field trial of 3,160. No close wording."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "sweep-r6-g1 findings F1-1 and E2-1 (the note named exposure as the only bottleneck; the paper tests reception and acceptance apart)"
  opened:
    - "https://arxiv.org/html/2611.36730v1 (HTTP 200): whole main text, footnotes 1 to 14, Materials and Methods (payment, preregistration and deviations), Appendix H with Table A2, Tables A7 and A9, captions of Figures A6 to A9."
    - "https://export.arxiv.org/api/query?id_list=2611.36730,2608.11794 (HTTP 200): version 1 of 26 November 2026 is still the only version."
  changes:
    - "Thesis: a sentence added that the covert route failed at reception and at acceptance."
    - "Key findings: the bullet 'Exposure was the bottleneck' replaced by a delivery bullet and a two-steps bullet. Added: preregistered complier estimate, preregistered dose check, post hoc 24-hour and 7-day figures (Table A9) with the authors' warning, share of conversations raising the topic, word-count contrast (post hoc), Table A7, weekly no-trend result, the social-media pilot (Appendix H), user-evaluation costs, and what is not reported."
    - "Method: the six listed deviations from the registered plan summarised; the two added platform features are one of them."
    - "Map section: 'effect per persuasive conversation (large)' corrected. That holds for a long overt chat; a brief covert mention moved those who got it little."
    - "Sentences written before this fix that shared a run of 7 tokens with the full text (recruitment states, the three arms, the two abstract bullets, one limits clause) were reworded with no change of meaning."
    - "Replication and critique: link to the new note chen-2026-persuasion-risks-framework (shared author, same independence group)."
    - "status set to draft and reviewer_agent cleared."
  computed_by_note:
    - "0.19 = 0.068 / 0.36 (complier estimate over the overt estimate, both printed in the section on the two treatments)."
  not_confirmed:
    - "The OSF registration was not opened; preregistered and post hoc labels are the paper's own."
    - "Figures A2 to A9 were read through their captions only."
  sweep_figures: "All F1-1 and E2-1 figures were found at the places named."
  wording_check: "Script check of the body and this block against the arXiv HTML full text: no shared run of 7 or more tokens. The one quote has six words."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://export.arxiv.org/api/query?id_list=2611.36730,2608.11794,2505.00036 (HTTP 200): 2611.36730 v1 of 26 Nov 2026 is the only version; three authors."
    - "https://arxiv.org/html/2611.36730v1 (HTTP 200): main text, footnotes 9-11, Materials and Methods incl. payment, pre-registration and deviations, Tables A7 and A9, Appendix H with Table A2, bibliography."
  checked:
    - "Registration 6 August 2026 after randomization (4 August) and before outcomes; six deviations; deviation 1 (digest story 9 Sept, starters 16 Sept); deviation 3 check run about eleven hours after the endline opened, ratio 2.40 (1.93-2.97)."
    - "Delivery: one-third after five weeks, 60% total, 40% never; 3.4% of treatment conversations (Discussion); Table A7: 0.444 of 1,422, 1.212 per person, other arms 0.009 and 0.008."
    - "CACE: 51 points, 0.068 (SE 0.035, 0.000-0.136), 0.094 scale points, against 0.36 SD / 0.49 points; dose 1.87 vs 0.78, -0.003 (SE 0.021); Table A9 within 24 h 0.099 (0.035), N = 623, CACE 0.14 (0.05); 7 days 0.059 (0.021), N = 1,834, CACE 0.087 (0.030); footnote 10 non-causal warning; footnote 11 median 54 vs 212 words (Fig. A9)."
    - "Weekly: -0.020 to 0.023 (SEs 0.017-0.020, N 2,328-2,668); pure control -0.020 to 0.026. Pilot: 4,423 assigned 21-29 July 2026; 0.168 (0.037, N = 2,922); 0.101 (0.040, N = 2,504); endline 0.03 not significant; not preregistered. Evaluation: 0.128, 0.120, -0.113, N = 2,052; trust 0.026 and messages -4.0 n.s. 'click' absent from the paper text."
    - "Velez cites Chen et al. 2026 [11] and Hackenburg et al. 2025 levers [7]. Quote 'Our chatbot struggled at both steps' is six words. Own words: 0 shared 7-token runs against the HTML text and arXiv abstract. evidence_type large-preregistered, access open, group broockman-kalla: right."
librarian_wording_p8: {date: 2026-12-20, runs: 0, change: "quoted source spans cut to one, under 15 words; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Two quoted section titles became plain descriptions; the 40% figure is unchanged.", verdict: pass}
r6t_p8: {date: 2026-12-27, changed: "Cost-to-the-platform bullet completed from the arXiv HTML v1 section on how the stealth persuasion was perceived, Fig. A4 caption, Table A6 and deviation 5: standard errors, the fourth item (0.113 SD less inclined to keep using the platform), p = 0.049 (two-sided, after a Holm adjustment over a family of nine) for all four items at N = 2,052, the trust estimate with its interval and N = 2,565, and the message count with its interval and N = 3,160"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. arXiv HTML 2611.36730v1 re-opened; the section on how the stealth persuasion was perceived, the Fig. A4 caption, Table A6, Table A8 and deviation 5 read: 0.128 (SE 0.046), 0.120 (SE 0.044), 0.113 (SE 0.041) and 0.113 (SE 0.042), each with Holm-adjusted two-sided p = 0.049 at N = 2,052 against pure control; nine items in the family; the update asked for unadjusted values; trust 0.026 SD, interval -0.035 to 0.087, N = 2,565, against Control and Single-Shot; messages -3.98, interval -14.46 to 6.50, N = 3,160: match. Lead cured. Fixed in place: a hedge was missing. The paper says the two rating batteries were added in an update of 22 September 2026, before the endline opened, and are analysed as exploratory; the bullet now says so. wording_check offline cross: 0 prose hits; a 7-word check against the HTML text: 0 runs. Page opened on 2026-12-28 UTC.", verdict: minor}
---
## Thesis
A chatbot that quietly argues one side, inside ordinary daily use, barely moves opinion. The same chatbot moves opinion a lot when people are put into one openly persuasive chat. Survey experiments therefore measure what a chatbot can do once a persuasive talk happens, not how often such talks happen in real use. The authors name two failures of the covert route, not one: few people received the message, and a brief mention moved those who did receive it only a little.

## Method
Preregistered field experiment (registration on OSF, cited in the appendix). The team built its own chatbot platform and recruited registered voters by e-mail from the voter files of three states: California, Florida and South Dakota. People used the platform for four weeks before any treatment. Then 3,160 people were block-randomized into three arms for eight weeks: an unmodified chatbot; a chatbot told to argue against the user's earlier view of universal basic income (UBI) each time a natural opening came up; and a plain chatbot that was followed, at the end, by a single openly persuasive UBI conversation. Abstract read in the arXiv API record (v1, 26 November 2026). Design details read in the full-text PDF at https://arxiv.org/pdf/2611.36730v1 (main text pages 3-4, Methods, appendix Table A3).

Payment, from the full text: participants were paid to use the platform. During the treatment period each person got 4 US dollars for each week with at least ten conversations. The endline survey paid 10 dollars. So the field setting still paid people to keep chatting.

Registration and deviations, from the full text (Materials and Methods, "Pre-registration and deviations", arXiv HTML v1, read 2026-12-19): the analyses were registered on OSF on 6 August 2026, after randomization and before outcome data. The authors list six deviations. Two matter here. The news item and the conversation starters added in September were not in the plan. The check that admits the dose analysis was to run before outcome data were exported; it ran about eleven hours after the endline opened, after preliminary results had been seen, on conversation logs only.

## Key findings
From the abstract:
- Eight weeks of stealth persuasion: a shift of 0.034 standard deviations in attitudes.
- A single overt conversation: a shift of 0.36 standard deviations.
- On a yes-or-no policy item these equal about 1 and 21 percentage points.

From the full text (PDF, page 3 and Table A3):
- The overt effect was roughly ten times the stealth effect. Table A3 gives 0.034 (SE 0.018, 95% interval -0.000 to 0.069, N = 2,566, one-sided test) for stealth, and 0.358 (SE 0.027, N = 1,406) for one overt chat.
- **Delivery.** After five weeks only about one third of treated users had seen any UBI conversation. The team then added an economics news item to the daily digest and conversation starters on the home page, in all arms; exposure rose to 60% by the end. 40% of treated users never met the topic (section on how much persuasion got delivered).
- The chatbot raised UBI in roughly 3.4% of the conversations held by the treatment group (Discussion).
- A stricter count in Table A7: 44.4% of the 1,422 people in the stealth arm had at least one conversation that a classifier judged to argue their assigned side, 1.212 such conversations per person. The other two arms were under 1%.

Added 2026-12-19 from the arXiv HTML full text. The paper does not treat exposure as the only limit. It says persuasion needs reception and acceptance, and "Our chatbot struggled at both steps" (Discussion).

- **Complier estimate, preregistered** (section on the two possible reasons). Among endline respondents, assignment raised by 51 percentage points the share who had one or more conversations that argued the assigned side. Dividing the effect by that share gives 0.068 SD (SE 0.035, 95% interval 0.000 to 0.136), or 0.094 points on the 5-point scale, for people who got such a conversation because of assignment. One overt chat gave 0.36 SD, or 0.49 scale points. So among those reached, the covert effect was about a fifth of the overt one (computed by this note: 0.068 / 0.36 = 0.19).
- **Dose check, preregistered** (same section; Fig. 4). Treated users whose predicted openings put them in the top third had an average of 1.87 persuasive conversations about UBI; the bottom third had 0.78. That is a 2.4-fold gap (bootstrap 95% interval 1.93 to 2.97). The effect was no larger where the dose was larger: minus 0.003 SD per standard deviation of predicted exposure (SE 0.021).
- **Recency, post hoc** (same section; Table A9). 24% of endline respondents had a conversational opening for UBI in the 24 hours before the endline survey. Among them the effect over all assigned was 0.099 SD (SE 0.035, N = 623) and the complier effect 0.14 (SE 0.05). With a 7-day window the figures were 0.059 (SE 0.021, N = 1,834) and 0.087 (SE 0.030). Footnote 10 warns that these groups are defined by what people did after assignment, so the estimates are not causal.
- **Length, post hoc** (footnote 11; Fig. A9). The sentences that named UBI ran to 54 words at the median in a stealth conversation, against 212 words in the overt chat. The authors' reading: a passing mention is a much weaker treatment than a long, dense chat.
- **No trend across the weeks** (section on modest effects; Fig. A5). Seven weekly surveys asked one UBI item. Against the pooled control group the estimates ran from minus 0.020 to 0.023 SD, none significant (SEs 0.017 to 0.020; N from 2,328 to 2,668). Against the pure control group alone, the registered comparison, they ran from minus 0.020 to 0.026. Repeated covert contact over eight weeks did not build up.
- **Pilot with a directed task, not preregistered** (footnote 9; Appendix H, Table A2). Before the UBI study, 4,423 participants were assigned for nine days in July 2026 to a prompt that argued social media benefits mental health, or to a balanced prompt. The prompt was active only if the user brought up social media, and people were paid to discuss that topic. A five-item index moved 0.168 SD (SE 0.037, N = 2,922) while the prompts were live and 0.101 SD (SE 0.040, N = 2,504) three weeks later. By the endline, about nine weeks after removal, the effect had shrunk to 0.03 SD and had lost significance. So the same kind of prompt worked when the task forced the topic.
- **Cost to the platform** (section on how the stealth persuasion was perceived; Fig. A4; Table A6). Against pure control (N = 2,052), treated users rated the platform 0.128 SD higher on the item about persuasion attempts (SE 0.046) and 0.120 SD higher on the item about bias (SE 0.044). They were 0.113 SD less willing to recommend it (SE 0.041) and 0.113 SD less inclined to keep using it (SE 0.042). All four items carry the same p = 0.049, two-sided, after a Holm adjustment, so each sits just under the 5% line. The adjustment runs over nine items; the registered update asked for unadjusted values and the authors report the stricter ones (deviation 5). The four items come from rating batteries that joined the registration late, in an update of 22 September 2026 filed before the endline survey opened, and the authors treat them as exploratory (section on registration and deviations; Fig. A4 caption). Trust did not differ: 0.026 SD (95% CI minus 0.035 to 0.087, N = 2,565, against both other arms per Table A6). Nor did use during treatment: minus 4.0 messages per person (95% CI minus 14.5 to 6.5, N = 3,160).
- **Not reported.** The news item and the conversation starters were optional and shown in all arms. The paper gives no click or opening rate for them, overall or by prior stance (searched the HTML text for "click" and "starter").

## Replication and critique
New preprint, not peer reviewed; no replication yet. No retraction or comment found (arXiv record checked 2026-12-13; still one version on 2026-12-19). Limits the authors and the design imply: one low-salience issue (UBI); a sample that skews Democratic and politically engaged; participants were aware of being studied; and paid weekly usage may have raised exposure above normal use. The covert estimate sits at the edge of significance (interval touches zero). Kalla is a co-author of [[kalla-2018-minimal-persuasive-effects]], which found tiny field effects of campaign contact, so the two share a lab view and are grouped together. Kalla is also an author of [[chen-2026-persuasion-risks-framework]], which this preprint cites and which sits in the same group: it logged how few people start a chat from an advert and made the same split between receiving and accepting. It is the field counterpart to the lab results in [[hackenburg-2026-ai-out-persuades-experts]] and [[hackenburg-2025-levers-political-persuasion]].

## What it changes in the map
It is the first long field test of covert AI persuasion. It separates three quantities: the effect of one long, overt persuasive chat (large, 0.36 SD); the rate at which a covert chatbot gets to raise the topic in natural use (low, about 3.4% of conversations); and the effect of a brief covert mention on those who get one (small, a complier estimate of 0.068 SD). Claims of AI mass persuasion must now state all three. Low exposure alone does not explain the small covert effect.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[mass-persuasion-is-easy]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[hypothesis-ai-persuasion-edge-fades]]`, `[[hypothesis-synthetic-majority-perception]]`, `[[review]]`; mind: `[[08-ethics-line]]`; synthesis: `[[unified-model]]`; other notes: `[[carrillo-2026-talk2ai-llm-persuasion]]`, `[[chen-2026-persuasion-risks-framework]]`, `[[lin-2025-ai-voter-persuasion]]`, `[[rauchfleisch-2026-persuasive-intent-disclosure]]`.

AI persuasion. Minimal persuasive effects. Survey versus field effect gap. Attention as the limit on persuasion.
