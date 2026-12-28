---
id: caffier-2026-llm-donation-appeals
type: source-note
title: "Prosocial Persuasion at Scale? Large Language Models Outperform Humans in Donation Appeals Across Levels of Personalization"
authors: ["Caffier, John", "Stavrova, Olga", "Kleinberg, Bennett"]
year: 2026
venue: "arXiv preprint 2604.03202 (cs.CY), version 2 of 18 July 2026"
doi_or_url: https://arxiv.org/abs/2604.03202
verified: true
verified_via: https://export.arxiv.org/api/query?id_list=2604.03202
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
redteam_r6:
  date: 2026-12-19
  verdict: minor
  auditor: skeptic
  opened:
    - "arXiv API record for 2604.03202 re-fetched over https: title, three authors, first posted 3 April 2026, version 2 of 18 July 2026, not withdrawn. OpenAlex W7151080741: is_retracted false, no journal version listed."
    - "Version 2 PDF (45 pages; pages 14, 21, 41, 42, 44 and 45 are figures with captions only, and no number in the note rests on them) searched with line breaks removed. Every Key findings number sits at the stated page: 14.2% against 12.7% and d = 0.11 (p. 15); 13.3% against 10.5% (p. 22); d = 0.09 (p. 15); 13.7%, 11.1%, 11.0% (p. 22); d = 0.23 (p. 17); 89.8% and 77.3% (pp. 13, 19). Method numbers: 658 analysed, 642, 16 graduate writers, 164 lay writers, 10-dollar prize, 0.10-dollar bonus."
    - "Citing works at OpenAlex on 2026-12-19: three (White, Allen and Caviola 2026, PsyArXiv version 4; Wei, Desai and Henderson 2026, arXiv 2610.16070; Nyilasy 2026, Current Opinion in Psychology). None is a reply, critique or replication by its title and record."
    - "Own words: no 7-word run shared with the abstract (script check). No quote."
    - "Citing files checked: frontier/review.md section 5 and frontier/frontier-generative-ai-and-synthetic-crowds.md (two places) carry N = 658 and 642, 14.2% against 12.7%, 13.3% against 10.5%, d = 0.09 and the 10-cent bonus. All agree with the note."
  fixes:
    - "Method, outcome line: the bonus was split between the participant and the six charities (p. 10), not among the charities only. The keep option is now stated. No finding changes: the shares in Key findings already imply it."
    - "Replication and critique: the line that no citing works were found was out of date. Now names the count on 2026-12-19 and says none is a critique."
    - "verified_via changed from http to https: the http address answers only through a redirect; the https address returned the record."
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Re-opened 2026-12-14: arXiv abstract page (v1 3 April 2026, v2 18 July 2026, three authors, two preregistered experiments, N = 658 and 642, small absolute differences) and the v2 PDF at the stated pages: p. 15 (14.2% vs 12.7%, d = .11; falsely personalized below personalized, d = .09; neither differs from generic), p. 22 (13.3% vs 10.5%; 13.7%, 11.1%, 11.0%), p. 19 (10-dollar prize for lay writers), gpt-4.5-preview, within-subjects design, 0.10-dollar bonus. Independent of the Rand-lab donation studies, as stated. No critique found. No 7-word run shared with the abstract."
---
## Thesis
Charity appeals written by a language model drew slightly more money than appeals written by people, were rated more persuasive and got more engagement. Tailoring to the reader helped a little in one study; tailoring to the wrong reader hurt in the other.

Record: the arXiv API (verified_via) gives the title, three authors, first posting 3 April 2026 and version 2 of 18 July 2026, with the abstract. OpenAlex lists it as a 2026 preprint (search at https://api.openalex.org/works?search=Prosocial%20Persuasion%20at%20Scale). No journal version found. Full text of version 2 read (https://arxiv.org/pdf/2604.03202v2). Page numbers are pages of that PDF. Not peer reviewed.

## Method
- Two preregistered online experiments on OSF, U.S. Prolific samples quota-matched on demographics: Study 1 N = 658 analysed of 750 recruited; Study 2 N = 642 (abstract; pp. 8-9, 18).
- Within-subjects 2 x 3 design: author (human vs GPT-4.5-preview) by tailoring (generic, tailored to the reader's demographic group, tailored to a different group). Each person saw six charity posts styled as social media posts on one page (p. 8, p. 10).
- Human authors: in Study 1, 16 graduate students trained in behavioural science; in Study 2, 164 lay Prolific users paid a $10 prize for the ten best posts (pp. 8, 10, 19).
- Outcome: how each person split a $0.10 bonus between themselves and the six charities, so keeping all of it was allowed (p. 10), with the researchers carrying out the donations; also likes and dislikes and persuasiveness ratings (pp. 8, 10).

## Key findings
- Study 1: AI posts got 14.2% of the bonus on average vs 12.7% for human posts, d = 0.11 (p. 15).
- Study 2: AI posts got 13.3% vs 10.5% for human posts (p. 22).
- The authors call the absolute differences small (abstract).
- Study 1: wrongly tailored posts drew less than correctly tailored ones, d = 0.09; neither differed from generic (p. 15).
- Study 2: correctly tailored posts drew the most (13.7%) vs generic (11.1%) and wrongly tailored (11.0%) (p. 22).
- AI posts were rated more persuasive than human posts in Study 1, d = 0.23 (p. 17).
- Most people gave something: 89.8% in Study 1, 77.3% in Study 2 (pp. 13, 19).

## Replication and critique
- Not retracted (arXiv record shows no withdrawal; checked 2026-12-13). OpenAlex listed three citing works on 2026-12-19; by title and record none is a reply, critique or replication.
- Stakes are tiny: ten cents of researcher money, not the person's own. The authors list this as a limit (p. 30).
- All six posts appeared on one page, inviting side-by-side comparison; a feed shows appeals one at a time among other content (p. 30).
- U.S. samples, English, one model; the authors warn the AI edge may shrink in languages with less training data (p. 29).
- Two human baselines (trained writers, incentivized lay writers), which is a strength; neither is a professional fundraiser.
- Independent of the Rand-lab donation studies ([[white-2025-ai-effective-giving]], [[white-2026-ai-moral-persuasion]]): different authors, platform and design. It tests static AI text against human text, not dialogue.

## What it changes in the map
- Adds a second, independent lab showing AI-written appeals move a small real allocation slightly more than human-written ones.
- The size is small: about 1.5 to 3 percentage points of a tiny bonus. It supports "at least as good as people", not "far better".
- Tailoring errors carry a cost, which bears on claims that AI microtargeting is cheap and safe to scale.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[llms-persuade-as-well-as-humans]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[hackenburg-2026-ai-out-persuades-experts]]`.

- [[ai-persuasion]]
- Ledger claim that may cite it after review: [[llms-persuade-as-well-as-humans]].
- Frontier file that may cite it after review: [[frontier-generative-ai-and-synthetic-crowds]].
