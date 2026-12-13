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
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at export.arxiv.org (v1, 26 Nov 2026, three authors) and full-text PDF arxiv.org/pdf/2611.36730v1. Abstract numbers (3,160; 0.034 and 0.36 SD; 1 and 21 points) and full-text numbers (one third exposed after five weeks, 60% by end, 40% never; 4 US dollars per week with ten conversations, 10 dollars endline; Table A3 0.034 SE 0.018, CI -0.000 to 0.069, N = 2,566; 0.358 SE 0.027, N = 1,406; OSF registration; voter files of California, Florida, South Dakota; sample more Democratic and engaged) all match. evidence_type large-preregistered is fair for a preregistered randomized field trial of 3,160. No close wording."
---
## Thesis
A chatbot that quietly argues one side, inside ordinary daily use, barely moves opinion. The same chatbot moves opinion a lot when people are put into one openly persuasive chat. Survey experiments therefore measure what a chatbot can do once a persuasive talk happens, not how often such talks happen in real use.

## Method
Preregistered field experiment (registration on OSF, cited in the appendix). The team built its own chatbot platform and recruited registered voters by e-mail from state voter files in California, Florida and South Dakota. People used the platform for four weeks before any treatment. Then 3,160 people were block-randomized into three arms for eight weeks: an unmodified chatbot; a chatbot told to argue against the user's prior view on universal basic income (UBI) whenever a natural opening came up; and an unmodified chatbot followed by one overtly persuasive UBI conversation at the end. Abstract read in the arXiv API record (v1, 26 November 2026). Design details read in the full-text PDF at https://arxiv.org/pdf/2611.36730v1 (main text pages 3-4, Methods, appendix Table A3).

Payment, from the full text: participants were paid to use the platform. During the treatment period each person got 4 US dollars for each week with at least ten conversations. The endline survey paid 10 dollars. So the field setting still paid people to keep chatting.

## Key findings
From the abstract:
- Eight weeks of stealth persuasion moved attitudes by 0.034 standard deviations.
- One overt conversation moved them by 0.36 standard deviations.
- On a yes-or-no policy item these equal about 1 and 21 percentage points.

From the full text (PDF, page 3 and Table A3):
- The overt effect was roughly ten times the stealth effect. Table A3 gives 0.034 (SE 0.018, 95% interval -0.000 to 0.069, N = 2,566, one-sided test) for stealth, and 0.358 (SE 0.027, N = 1,406) for one overt chat.
- Exposure was the bottleneck. After five weeks only about one third of treated users had seen any UBI conversation. The team then added economics news items and conversation starters for all arms; exposure rose to 60% by the end. 40% of treated users never met the topic.

## Replication and critique
New preprint, not peer reviewed; no replication yet. No retraction or comment found (arXiv record checked 2026-12-13). Limits the authors and the design imply: one low-salience issue (UBI); a sample that skews Democratic and politically engaged; participants knew they were in a study; and paid weekly usage may have raised exposure above normal use. The covert estimate sits at the edge of significance (interval touches zero). Kalla is a co-author of [[kalla-2018-minimal-persuasive-effects]], which found tiny field effects of campaign contact, so the two share a lab view and are grouped together. It is the field counterpart to the lab results in [[hackenburg-2026-ai-out-persuades-experts]] and [[hackenburg-2025-levers-political-persuasion]].

## What it changes in the map
It is the first long field test of covert AI persuasion. It separates two quantities: effect per persuasive conversation (large) and the rate at which such conversations happen in natural use (low). Claims of AI mass persuasion must now state both.

## Cards that depend on it
AI persuasion. Minimal persuasive effects. Survey versus field effect gap. Attention as the limit on persuasion.
