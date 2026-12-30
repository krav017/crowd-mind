---
id: costello-2025-just-the-facts
type: source-note
title: "Just the facts: How dialogues with AI reduce conspiracy beliefs"
authors: ["Costello, Thomas H.", "Pennycook, Gordon", "Rand, David G."]
year: 2025
venue: "PsyArXiv (preprint, version 4)"
doi_or_url: 10.31234/osf.io/h7n8u_v4
verified: true
verified_via: https://api.crossref.org/works/10.31234/osf.io/h7n8u_v4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: pennycook-rand-ai-dialogues
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Full text opened at arXiv, 2611.05572 version 1, pages 2 to 9, 12 to 14 and 22 to 25: sizes per arm, sample, the lack of a later belief measure, the power statement and the limits all match, and each page locator is right. Deps line equals a fresh grep. wording_check offline and a 7-word run test against the full text: 0 hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
    - "red-team 2026-12-13: added that the expression of concern on the 2024 paper was later rescinded"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "Method, Key findings and Replication and critique extended from the abstract to the open full text (arXiv 2611.05572, version 1): sizes per arm, no later belief measure, power only for large gaps between arms, limits; deps line lists the citing files"}
r6t_p8: {date: 2026-12-27, changed: "Method: the disclosure and debate variants are described as additions for the participant, as in Table 1 (p. 4), not as removals; Key findings: a row for the disclosure arm with its size, intervals and Bayes factor (pp. 6, 12) and the post hoc half-effect probability (p. 13), all read in the arXiv PDF 2611.05572 version 1"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. arXiv PDF 2611.05572 version 1 opened and its text read at the printed pages: Table 1, p. 4 (Overt: told beforehand; Adversarial: debate; both framing changes shown to participants); p. 6 Overt n = 132; p. 11 last lines, a positive gap is a larger drop than baseline; p. 12 Overt gap -1.79 (95% CrI -6.11 to 2.48), BF01 6.52, raw drop 9.10 (95% CI 5.74 to 12.45); p. 13 post hoc probability of at least .97 for every variant but No Facts. Every number, sign and locator matches. Both leads cured. wording_check offline cross: 0 prose hits; 7-word run test against the full text: 0 hits", verdict: pass}
---
## Thesis
The follow-up asks why AI debunking works. The answer offered: the model supplies relevant, well-reasoned counterevidence. Rapport, storytelling and empathy add little.

## Method
A preprint, not peer reviewed in the record opened. The Crossref abstract for version 4 (dated November 2026) describes two experiments, total N = 2,193, run with adults in the US who were recruited online. The baseline dialogue was changed one feature at a time, and each change was meant to take away one possible cause. Two changes added something for the participant: a warning beforehand that the AI would try to change their minds, which took away its look of neutrality, and a framing of the exchange as a debate (Table 1, p. 4 of the full text below). The other changes: an instruction to inform instead of persuade, half-length replies, a different belief measure, and a single tailored message in place of a dialogue. One arm told the model to persuade without facts or arguments. The OpenAlex record holds an earlier version describing one experiment with eight arms and N = 1,297. OpenAlex dates the work 2025.

The full text is open at arXiv (2611.05572, version 1, 3 November 2026, https://arxiv.org/pdf/2611.05572). Its main text was read on 2026-12-27; page numbers below are the printed ones. Study 1 (N = 1,290, GPT-4) set seven variants against the baseline dialogue. Study 2 (N = 903, GPT-5.2) set the baseline dialogue against a single message and against a chat on an unrelated topic (pp. 3 to 6). People rated the belief from 0 to 100 just before the chat and again directly after it (p. 7). Neither study measured the belief at a later date. The regressions were preregistered; every other analysis was post hoc, the Bayesian contrasts below included (pp. 8, 12).

## Key findings
- Study 1, baseline dialogue: belief fell by 10.9 points out of 100 (95% interval 8.65 to 13.11, p. 9).
- Six of the seven variants did not differ detectably from it. The seventh, without facts or arguments, did: belief fell by only 3.81 points (1.36 to 6.27, p. 12). The modelled gap to the baseline was 7.17 points (2.83 to 11.39). So the effect was cut sharply but was not zero (the earlier version called it a null).
- The disclosure arm (Overt, n = 132, p. 6): belief fell by 9.10 points (95% interval 5.74 to 12.45), against 10.9 at baseline. The modelled gap to the baseline was -1.79 points (95% credible interval -6.11 to 2.48); a negative gap means a smaller drop. The Bayes factor was 6.52 in favour of no difference (p. 12). The interval still allows a loss of about 6 points.
- Study 2: belief fell by 14.6 points on average in the baseline dialogue and by 1.4 points in the unrelated chat. The modelled gap was 13.11 points (9.71 to 16.52, p. 13).
- The null results are coarse. In Study 1 each one had 80% power only for a gap of about 6 to 7 points, which is 53% to 63% of the baseline effect (p. 12). In Study 2 the figure was about 4.6 points, or 35% (p. 13). A post hoc figure sets a floor: for every variant except the one without facts, the posterior probability that it kept at least half of the baseline effect was .97 or more (p. 13). The authors say single features may still add smaller amounts (p. 23).
- Content analysis and participants' own accounts tied larger belief drops to factual argument.
- A single tailored message also worked: 11.76 points, an estimated 79% of the dialogue's effect (58% to 101%, p. 13). Back-and-forth dialogue is not essential, though it may add something.

## Replication and critique
Same lab as [[costello-2024-ai-conspiracy-dialogues]], so it is not independent. The sample size and design description changed between versions; cite the version. The original paper received an editorial expression of concern in June 2026, which Crossref now titles as rescinded, and an erratum in October 2026 (see that note; Crossref records 10.1126/science.aej2383 and 10.1126/science.aem1178 opened). No independent replication of the mechanism test was found in OpenAlex searches on 2026-12-13. This paper does not test how long the change lasts; for that the authors point to the two-month follow-up in the 2024 paper (p. 23). They name two limits that matter here (p. 24). The arm without facts lost several things at once, such as sources and precise claims, so "facts" stands for a bundle. And the participants chose to join online studies, so the most committed believers may be missing.

## What it changes in the map
It supports an information account of belief change over a relationship account. It also implies a human with the same evidence at hand could do as well, which the authors state as a suggestion, not a result.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`, `[[conspiracy-belief]]`, `[[epistemic-vigilance]]`, `[[source-credibility]]`; claims: `[[ai-dialogue-reduces-conspiracy-belief]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[review]]`; mind: `[[06-intervention-design]]`, `[[08-ethics-line]]`, `[[design-a-social-proof-message]]`; exams: `[[exam-intervene-ethically]]`; synthesis: `[[unified-model]]`; other notes: `[[costello-2024-ai-conspiracy-dialogues]]`, `[[costello-2026-unfolding-conspiracies]]`, `[[hackenburg-2025-levers-political-persuasion]]`, `[[meyer-2024-street-epistemologist-chatbot]]`, `[[rauchfleisch-2026-persuasive-intent-disclosure]]`.
