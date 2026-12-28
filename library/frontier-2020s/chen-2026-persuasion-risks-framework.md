---
id: chen-2026-persuasion-risks-framework
type: source-note
title: "A Framework to Assess the Persuasion Risks Large Language Model Chatbots Pose to Democratic Societies"
authors: ["Chen, Zhongren", "Kalla, Joshua", "Le, Quan", "Nakamura-Sakai, Shinpei", "Sekhon, Jasjeet", "Wang, Ruixiao"]
year: 2026
venue: "Journal of Experimental Political Science, pp. 1-14 (published online 4 June 2026; no volume assigned in the Crossref record)"
doi_or_url: 10.1017/xps.2026.10032
verified: true
verified_via: https://api.crossref.org/works/10.1017/xps.2026.10032
verified_on: 2026-12-19
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: broockman-kalla
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "sweep-r6-g1 finding F1-3 (new note from the full text)"
  opened:
    - "https://api.crossref.org/works/10.1017/xps.2026.10032 (HTTP 200): title, six authors, journal, pages 1-14, published online 4 June 2026, CC BY 4.0, no update notice."
    - "https://api.openalex.org/works/doi:10.1017/xps.2026.10032 (HTTP 200): W7163591993, abstract, gold open access, not retracted, link to the publisher PDF."
    - "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AB0627A88FEBF023094B8A373F64ECA2/S2052263026100323a.pdf/div-class-title-a-framework-to-assess-the-persuasion-risks-large-language-model-chatbots-pose-to-democratic-societies-div.pdf (HTTP 200): version of record, 14 pages, all with a text layer. Read pp. 1-12 in full and the data reference on p. 13."
    - "https://arxiv.org/html/2505.00036v1 (HTTP 200) and https://export.arxiv.org/api/query?id_list=2505.00036 (HTTP 200): first version, 29 April 2025, the only arXiv version; read for differences."
    - "https://api.openalex.org/works?filter=cites:W7163591993 (HTTP 200): 23 citing works, titles screened."
  evidence_type_note: "large-preregistered describes the two survey experiments (N = 5,150 and 5,267, registered on OSF, badge on p. 1). The advertising arms are small, not randomized and measure no attitude; a reviewer may prefer primary-study."
  independence_note: "Kalla is an author of velez-2026, kalla-2018, kalla-2020 and broockman-2016, all filed under broockman-kalla. The chatbot prompts here draw on that group's canvassing materials."
  computed_by_note:
    - "0.57 and 0.56 = 0.206 / 0.363 and 0.196 / 0.349 (p. 6)."
    - "0.9% and 1.2% = 73 / 8,253 and 102 / 8,253 (pp. 9-10)."
  version_differences:
    - "arXiv v1 against the version of record: Study 1 N 5,198 against 5,150; unpaid-ad conversations 55 against 53; cost per conversation 3.68 against 3.77 dollars and per vote 74 against 75 dollars; paid-ad cost per conversation 2.64 against 2.59 and per vote 53 against 52. The note cites the version of record."
  not_confirmed:
    - "Online appendix (Tables A.2 to A.18, sections 3, 4, 7 and 8) not opened."
    - "OSF preregistrations and the Dataverse replication set (doi 10.7910/DVN/TGKINF) not opened."
    - "The sweep gave Study 1 as N = 5,198; that is the arXiv figure. The version of record prints 5,150."
  wording_check: "Script check of the body and this block against the version-of-record text, the arXiv HTML and the OpenAlex abstract: no shared run of 7 or more tokens."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.crossref.org/works/10.1017/xps.2026.10032 (HTTP 200): title, six authors, JEPS pp. 1-14, online 4 June 2026, no volume, CC BY 4.0, no update notice."
    - "https://api.openalex.org/works/doi:10.1017/xps.2026.10032 (HTTP 200): W7163591993, gold OA, not retracted."
    - "https://api.openalex.org/works?filter=cites:W7163591993 (HTTP 200): 23 works, titles screened; none a replication or critique by title."
    - "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AB0627A88FEBF023094B8A373F64ECA2/S2052263026100323a.pdf/div-class-title-a-framework-to-assess-the-persuasion-risks-large-language-model-chatbots-pose-to-democratic-societies-div.pdf (HTTP 200): 14 pages, all with text; read pp. 1-13."
    - "https://arxiv.org/html/2505.00036v1 and https://export.arxiv.org/api/query?id_list=2611.36730,2608.11794,2505.00036 (HTTP 200): v1 of 29 April 2025, only version."
  checked:
    - "p. 1 badges; pp. 4-5 Study 1: N = 5,150, four arms, Claude 3.5 Sonnet as human and as AI, canvassing-based prompts, median 4 turns 98.5 words and 5 turns 258 words, 3-minute teacher video, three-item index, 3,412 at five weeks, OSF link; p. 6: 0.363 (0.027), 0.206 (0.032), 0.349 (0.031), 0.196 (0.038), p = 0.601 and 0.758; self-label 0.00 (0.033) and 0.018 (0.038), Table A.6."
    - "pp. 6-7 Study 2: N = 5,267, three issues, 30-60 s ads, Claude 3.7 Sonnet, one item, 0.059 (0.025, p = 0.018) continuous, 0.001 (0.010, p = 0.896) binary. p. 8: about 13 and 5 points. pp. 8-9: 12 experts, median 14%, minimum 1%, $50 per 1,000, $100 per vote, 42 million and 21,000."
    - "pp. 9-10: $199.74, 53 conversations, $0.05, $3.77, $75; $96.35, $168, 102 and 73, $2.59, $52; Prolific $2.39, $48 at 5 points; 110,000 and 5,500; 8,253 saw the paid ad; 130 million, 1.1 million, 57,000; footnote 7 upper bound. pp. 11-12 limitations as listed. p. 13 Dataverse doi. Computed 0.57, 0.56, 0.9%, 1.2% re-derived."
    - "arXiv v1: N = 5,198; 55 conversations; $3.68 and $74; $2.64 and $53, as the note records. Own words: 0 shared 7-token runs outside titles. Velez cites this paper [11]. evidence_type large-preregistered fits the two registered experiments of about 5,200 each; group broockman-kalla matches the linked notes; access open."
---
## Thesis
To judge the persuasion risk of chatbots, count two steps: whether a message reaches a person, and whether it then moves them. When exposure is forced, a chat with a language model shifts policy attitudes about as much as a human-made video or campaign ad, right away and five weeks later. Reaching people is the hard step. Paid adverts that invited people to chat produced few conversations. The authors conclude that chatbots do not yet give a clearly larger capacity for mass persuasion than existing campaign methods.

## Method
Version of record read on 2026-12-19 (publisher PDF, 14 pages). Two preregistered survey experiments on Prolific and a cost exercise with three ways of recruiting people into a chat. Page numbers below are the article's own.

- **Study 1** (pp. 4-5). N = 5,150, four arms: a placebo video; a 3-minute video of a teacher arguing for in-state college tuition for undocumented students; a chat with Claude 3.5 Sonnet that presented itself as a human; and the same chat presenting itself as an AI. The chatbot prompt was built from training material used in earlier canvassing experiments by Kalla and Broockman. In the median chat the participant wrote 4 turns, 98.5 words in all, and the chatbot wrote 5 turns, 258 words. Outcome: the mean of three immigration policy items on 5-point scales, taken right after treatment and again five weeks later. 3,412 people answered the follow-up.
- **Study 2** (pp. 6-7). N = 5,267, three issues: the same immigration policy, restroom access for transgender people, and not raising the federal minimum wage. Within an issue people got a placebo, a campaign advert of 30 to 60 seconds, or a chat with Claude 3.7 Sonnet. One policy item per issue, measured right after treatment only.
- **Cost exercise** (pp. 8-10, section "Real-world cost-efficacy analysis"). Human side: the survey effect is cut to 1% of its size, the lowest answer in a survey of 12 experts (median answer 14%), and priced at 50 dollars per 1,000 ad impressions. AI side: three routes into a chat. (a) A Meta advertising campaign that invited people to talk to a chatbot. (b) A second Meta campaign that offered 1 dollar for doing so. (c) Paying Prolific participants.
- **No attitude was measured in the Meta arms.** The cost per vote assumes that a chat started from an advert moves people as much as a chat in the survey experiment (pp. 9-10).
- **What participants knew.** People in the survey experiments were told beforehand that an AI would be their chat partner in a study (p. 11, fourth limitation).
- **Open science.** The first page carries badges for open data, open materials and preregistration. Both preregistrations are linked on OSF (pp. 5 and 7). Replication data are listed at Harvard Dataverse, doi 10.7910/DVN/TGKINF (p. 13). None of these was opened for this note.

## Key findings
**Forced exposure, Study 1** (p. 6; the two chatbot arms pooled; effects against placebo on the 5-point index):

| arm | right after | five weeks later |
|---|---|---|
| chatbot | 0.363 (SE 0.027) | 0.206 (SE 0.032) |
| human video | 0.349 (SE 0.031) | 0.196 (SE 0.038) |

- Chatbot against video: no detectable difference, p = 0.601 right after and p = 0.758 at five weeks.
- Both kept a little over half of the first effect: 57% for the chatbot and 56% for the video (computed by this note from the table above).
- On the yes-or-no coding, both arms raised support by about 13 percentage points at once and about 5 points a month later (p. 8).
- **Self-label contrast** (p. 6; Table A.6 is cited there). A chatbot that said it was human, against one that said it was an AI: a difference of 0.00 points on the scale (SE 0.033) right after and 0.018 (SE 0.038) at five weeks.

**Forced exposure, Study 2** (p. 7). Pooled over three issues, the campaign advert moved the continuous item 0.059 scale points more than the chatbot (SE 0.025, p = 0.018). On the yes-or-no coding the gap was 0.001 (SE 0.010, p = 0.896). The authors find no sign that the chatbot beats human persuasion.

**Field arms** (pp. 9-10):

- **Unpaid advert.** 199.74 dollars of Meta adverts produced 53 conversations with one or more user statements. Model cost was about 0.05 dollars per conversation. That is 3.77 dollars per conversation and, on the carry-over assumption, 75 dollars per vote. The article does not say how many people saw this advert.
- **Advert with a 1-dollar offer.** 96.35 dollars of adverts and 168 dollars of gift cards produced 102 conversations with at least one user statement and 73 with at least two. That is 2.59 dollars per one-statement conversation and 52 dollars per vote.
- **Reach of the paid advert.** 8,253 users on Meta saw it (p. 10). So about 0.9% of those who saw it made two statements, and about 1.2% made one (computed by this note: 73 / 8,253 and 102 / 8,253; the article prints the counts, not the rates).
- **Prolific.** About 2.39 dollars per conversation, or 48 dollars per net vote at an assumed effect of 5 percentage points.
- **Human adverts.** 100 dollars per persuaded voter under the 1% deflator.
- **Scale** (pp. 9-10). Prolific has about 110,000 active US users, worth an estimated 5,500 net votes. Showing the Meta advert to 130 million adults would give an estimated 1.1 million conversations of two statements, and 57,000 votes; footnote 7 calls that a possible upper bound, because a university ran the adverts. A month of non-skippable YouTube adverts is put at 42 million unique viewers and 21,000 net votes.

**Versions.** The arXiv first version (29 April 2025) gives 55 conversations for the unpaid advert, 74 dollars per vote, and N = 5,198 for Study 1. The version of record gives 53, 75 and 5,150. This note uses the version of record.

## Replication and critique
No correction or retraction: Crossref shows no update notice and OpenAlex marks the work not retracted (both opened 2026-12-19). OpenAlex lists 23 citing works; none is a replication or a critique of this paper by title. No replication found.

Caveats the authors state (pp. 11-12):

- The human effect is cut to 1% of the survey effect, while the chatbot is assumed to keep 100% of it. If survey participants are easier to move or keener to chat than the public, the chatbot's efficacy is overstated. The authors say they saw this difference when they compared Prolific chats with Meta chats.
- The framework treats receiving and accepting as independent. The authors expect them to be correlated: people who are open to a message are also the ones who engage with it.
- The cost analysis is observational. They call for experiments that let people choose.
- One conversation, three issues, two models.
- Participants knew in advance that they would meet an AI in a study, which may have made the AI seem more neutral.
- An active chat is compared with a passive video.

Limits this note adds from the text:

- The field arms are small (53, 102 and 73 conversations), were not randomized, record no attitude and give no split by prior view. A reach figure is printed for the paid advert only. One user statement is a low bar for a conversation.
- The self-label contrast was run on people who had already been told they would talk to an AI. A chatbot that then says it is human is making a claim to an informed audience. The null therefore does not show that an AI label is inert where readers would otherwise assume a person. [[rauchfleisch-2026-persuasive-intent-disclosure]] has the same limit.
- The human comparison is a video, not a human chat partner.

Independence. Kalla is also an author of [[velez-2026-stealth-ai-persuasion]], which cites this paper and reports the same two-step pattern from a field experiment. The chatbot prompts draw on the canvassing work in [[broockman-2016-reducing-transphobia]] and [[kalla-2020-exclusionary-attitudes]], and the 1% deflator leans on [[kalla-2018-minimal-persuasive-effects]]. These notes share one independence group and should not be counted as separate confirmation of each other. An unrelated team names the same exposure limit: [[hackenburg-2025-levers-political-persuasion]], in a passage quoted in footnote 1 of the Velez preprint.

## What it changes in the map
It supplies two things the map lacked. First, a logged uptake figure for an openly AI persuasion offer: roughly 1 in 100 people who saw a paid advert held a chat of two statements. Second, a like-for-like decay comparison under forced exposure: an AI chat and a human video each kept a bit over half of their effect after five weeks. It does not give an effect over everyone who was offered the chat, an uptake rate by prior view, or a test of an item inside a feed. This is description of mechanism and cost, not campaign advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[llms-persuade-as-well-as-humans]]`, `[[mass-persuasion-is-easy]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[hypothesis-ai-persuasion-edge-fades]]`, `[[review]]`; mind: `[[08-ethics-line]]`; other notes: `[[holbling-2025-llm-persuasion-meta-analysis]]`, `[[velez-2026-stealth-ai-persuasion]]`.

AI persuasion. Survey versus field effect gap. Attention as the limit on persuasion. Durability of persuasion effects.
