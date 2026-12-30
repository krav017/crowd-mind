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
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  redteam:
    - "red-team 2026-12-13: arXiv record, abstract and full text re-fetched; numbers, preregistration and competing interests confirmed; removed an unsupported 'largest to date' claim and made the exploratory caveat precise"
redteam_fix_r1: {date: 2026-12-26, changed: "Updated to arXiv version 3 from the arXiv API, abstract page and HTML opened today: new title, version dates, accepted-not-yet-published status with the search behind it, milder heavy-use wording with its coefficients, the equivalence-test result, and where version 3 states the OpenAI ties; dependents line regenerated."}
redteam_refix_r1: {date: 2026-12-27, changed: "Six runs shared with the version 3 text reworded; the equivalence sentence now says the bound is ruled out in 7 of 12 contrasts and open in 5 for emotional dependence and problematic use, not only not rejected; retention by mode added; thesis cut back to what the trial shows (version 3 HTML re-opened today)"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. arXiv API, version 2 abstract and version 3 HTML opened today: 19 of 24 contrasts equivalent, the five open ones and their d values (-0.085, -0.150, -0.121, -0.162, -0.165), coefficients 0.04 to 0.12, retention 45.5, 35.1 and 36.6%, 2,539 enrolled and 981 analysed, registration and enrolment dates, funding and competing-interest lines, accepted status. OpenAlex title search shows no journal record yet. No run of 7 words shared with version 3.", verdict: pass}
---
## Thesis
In this trial, how the chatbot talked and what people were asked to talk about made no detectable difference to wellbeing. People who chose to use it more had slightly worse social and emotional outcomes.

## Method
A four-week randomized controlled experiment with n = 981 and more than 300,000 messages. Each participant was randomly given one interaction mode (text, neutral voice or engaging voice) and one conversation type; the three modes were crossed with three kinds of talk: personal topics, topics that are not personal, or any topic the person liked. Four outcomes: loneliness, socializing with real people, emotional dependence on the AI, and problematic use. Abstract read at arXiv. Checked by the skeptic in the full text of version 2 (https://arxiv.org/html/2503.17473v2): the study was preregistered at AsPredicted, the chatbot was OpenAI's ChatGPT, and the authors list deviations from the preregistered analysis. The analyses of user traits and of usage duration as a mediator are exploratory; the mediation analysis was not preregistered.

Version 3 (https://arxiv.org/html/2503.17473v3, opened 2026-12-26) keeps the design and n = 981. It dates the AsPredicted registration to 5 November 2024 and enrolment and randomization to 6 to 23 November 2024, and it still lists the deviations and calls the mediation analysis exploratory. It adds equivalence tests: two one-sided tests on all 24 pairwise contrasts (6 contrasts by 4 outcomes), with a bound of d = 0.20.

## Key findings
- No significant difference between the assigned conditions was found, on any of the four outcomes (version 3 abstract).
- Equivalence tests (version 3): 19 of the 24 contrasts met the equivalence bound, among them all six contrasts for loneliness and all six for socializing. Five were inconclusive, all on emotional dependence or problematic use, and the authors say the study was too small to exclude an effect as large as the bound there. So an effect of condition as large as d = 0.20 is ruled out for loneliness and socializing. For the other two outcomes it is ruled out in 7 of the 12 contrasts and open in 5: engaging voice against text for emotional dependence, and personal talk against each of the other two kinds of talk for both outcomes. In all four of the contrasts with personal talk, the estimate leans towards lower scores for personal talk (d = -0.12 to -0.17).
- Heavier users, whatever their condition, scored slightly worse on each outcome. Version 3 gives coefficients of 0.04 to 0.12 for daily use (Discussion). Version 2 of the abstract was worded more strongly; the note now follows version 3.
- People who saw the chatbot as a friend (higher social attraction) and people with higher trust in it, mainly emotional trust, scored higher on emotional dependence and on problematic use. The version 3 abstract ties these two outcomes to seeing the chatbot as more empathetic, friendly and human-like, and ties loneliness to traits people brought with them, for example low self-esteem or an anxious attachment style.

## Replication and critique
Publication status, checked 2026-12-26: preprint, accepted and not yet published. arXiv lists version 1 on 21 March 2025, version 2 on 2 October 2025 and version 3 on 23 December 2026 (https://arxiv.org/abs/2503.17473). Version 3 has a new title, without the old subtitle, and its arXiv comment field says it is the revised version accepted at Nature Communications Psychology (arXiv API, the verified_via record). An OpenAlex title search on 2026-12-26 found no journal DOI yet: it returned the Research Square copy under the old title (10.21203/rs.3.rs-8148142/v1) and a Zenodo record of data and code (10.5281/zenodo.24873973). No finding in this note is reversed by version 3; the wording on heavier use is milder and the equivalence tests are new. The use finding is correlational: usage was not randomized, so lonely people may simply use the chatbot more. There was no arm without a chatbot. Many people were lost: 2,539 were enrolled and 981 analysed, and the share kept differed by mode (45.5% with text, 35.1% with the neutral voice, 36.6% with the engaging voice; version 3 supplement). So random assignment protects the comparison between modes only in part. Four authors are OpenAI employees and OpenAI's product was studied. In version 3 the funding statement says OpenAI paid for the research and names the four employees; the competing-interests line of that version declares none. A companion preprint from the same team (arXiv 2504.03888, seen at OpenAlex) reports the same trial plus platform data, so it is not independent. Short-term relief in [[de-freitas-2025-ai-companions-loneliness]] does not conflict with it: the time scales differ.

## What it changes in the map
It is a large randomized test of extended chatbot use (n = 981). Whether it is the largest was not checked. It moves the question from "does the bot help" to "who becomes a heavy user and why".

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[companion-bots]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[carrillo-2026-talk2ai-llm-persuasion]]`, `[[de-freitas-2025-ai-companions-loneliness]]`, `[[laestadius-2022-replika-emotional-dependence]]`.
