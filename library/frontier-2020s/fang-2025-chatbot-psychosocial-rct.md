---
id: fang-2025-chatbot-psychosocial-rct
type: source-note
title: "How AI and Human Behaviors Shape Psychosocial Effects of Extended Chatbot Use"
authors: ["Fang, Cathy Mengying", "Liu, Auren R.", "Danry, Valdemar", "Lee, Eunhae", "Chan, Samantha W. T.", "Pataranutaporn, Pat", "Maes, Pattie", "Phang, Jason", "Lampe, Michael", "Ahmad, Lama", "Agarwal, Sandhini"]
year: 2025
venue: "arXiv preprint 2503.17473 (version 3, 23 December 2026; versions 1 and 2 carried the subtitle A Longitudinal Randomized Controlled Study). Accepted at Nature Communications Psychology per the arXiv comment field; not yet published on 2026-12-26"
doi_or_url: https://arxiv.org/abs/2503.17473
verified: true
verified_via: https://export.arxiv.org/api/query?id_list=2503.17473
verified_on: 2026-12-26
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: mit-openai-chatbot-wellbeing-2025
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  redteam:
    - "red-team 2026-12-13: arXiv record, abstract and full text re-fetched; numbers, preregistration and competing interests confirmed; removed an unsupported 'largest to date' claim and made the exploratory caveat precise"
redteam_fix_r1: {date: 2026-12-26, changed: "Updated to arXiv version 3 from the arXiv API, abstract page and HTML opened today: new title, version dates, accepted-not-yet-published status with the search behind it, milder heavy-use wording with its coefficients, the equivalence-test result, and where version 3 states the OpenAI ties; dependents line regenerated."}
---
## Thesis
How a chatbot talks matters less for wellbeing than how much a person chooses to use it. Heavy voluntary use goes with worse social and emotional outcomes.

## Method
A four-week randomized controlled experiment with n = 981 and more than 300,000 messages. Each participant was randomly given one interaction mode (text, neutral voice or engaging voice) and one conversation type; the three modes were crossed with three conversation types (open-ended, non-personal, personal). Four outcomes: loneliness, socializing with real people, emotional dependence on the AI, and problematic use. Abstract read at arXiv. Checked by the skeptic in the full text of version 2 (https://arxiv.org/html/2503.17473v2): the study was preregistered at AsPredicted, the chatbot was OpenAI's ChatGPT, and the authors list deviations from the preregistered analysis. The analyses of user traits and of usage duration as a mediator are exploratory; the mediation analysis was not preregistered.

Version 3 (https://arxiv.org/html/2503.17473v3, opened 2026-12-26) keeps the design and n = 981. It dates the AsPredicted registration to 5 November 2024 and enrolment and randomization to 6 to 23 November 2024, and it still lists the deviations and calls the mediation analysis exploratory. It adds equivalence tests: two one-sided tests on all 24 pairwise contrasts (6 contrasts by 4 outcomes), with a bound of d = 0.20.

## Key findings
- The assigned conditions did not differ significantly on any of the four outcomes (version 3 abstract).
- Equivalence tests (version 3): 19 of the 24 contrasts met the equivalence bound, among them all six contrasts for loneliness and all six for socializing. Five were inconclusive, all on emotional dependence or problematic use, and the authors say the study lacked the power to rule out effects at the bound for those. So "no effect of condition" is shown for loneliness and socializing and is only not rejected for the other two outcomes.
- Participants who used the chatbot more, whatever their condition, reported slightly worse outcomes on all four measures. Version 3 gives coefficients of 0.04 to 0.12 for daily use (Discussion). Version 2 of the abstract was worded more strongly; the note now follows version 3.
- People who saw the chatbot as a friend (higher social attraction) and people with higher trust in it, mainly emotional trust, showed more emotional dependence and more problematic use. The version 3 abstract ties these two outcomes to seeing the chatbot as more empathetic, friendly and human-like, and ties loneliness to traits people brought with them, such as lower self-esteem and higher attachment anxiety.

## Replication and critique
Publication status, checked 2026-12-26: preprint, accepted and not yet published. arXiv lists version 1 on 21 March 2025, version 2 on 2 October 2025 and version 3 on 23 December 2026 (https://arxiv.org/abs/2503.17473). Version 3 has a new title, without the old subtitle, and its arXiv comment field says it is the revised version accepted at Nature Communications Psychology (arXiv API, the verified_via record). An OpenAlex title search on 2026-12-26 found no journal DOI yet: it returned the Research Square copy under the old title (10.21203/rs.3.rs-8148142/v1) and a Zenodo record of data and code (10.5281/zenodo.24873973). No finding in this note is reversed by version 3; the wording on heavier use is milder and the equivalence tests are new. The use finding is correlational: usage was not randomized, so lonely people may simply use the chatbot more. There was no arm without a chatbot. Four authors are OpenAI employees and OpenAI's product was studied. In version 3 the funding statement says OpenAI paid for the research and names the four employees; the competing-interests line of that version declares none. A companion preprint from the same team (arXiv 2504.03888, seen at OpenAlex) reports the same trial plus platform data, so it is not independent. Short-term relief in [[de-freitas-2025-ai-companions-loneliness]] does not conflict with it: the time scales differ.

## What it changes in the map
It is a large randomized test of extended chatbot use (n = 981). Whether it is the largest was not checked. It moves the question from "does the bot help" to "who becomes a heavy user and why".

## Cards that depend on it
Cited by, as of 2026-12-26 (grep of `map`, `cases`, `ledger`, `frontier`, `mind`): cards [[companion-bots]]; frontier files [[frontier-generative-ai-and-synthetic-crowds]], [[review]].
