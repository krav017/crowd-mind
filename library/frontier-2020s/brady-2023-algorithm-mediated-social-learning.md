---
id: brady-2023-algorithm-mediated-social-learning
type: source-note
title: "Algorithm-mediated social learning in online social networks"
authors: ["Brady, William J.", "Jackson, Joshua Conrad", "Lindström, Björn", "Crockett, Molly J."]
year: 2023
venue: "Trends in Cognitive Sciences"
doi_or_url: 10.1016/j.tics.2023.06.008
verified: true
verified_via: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016/j.tics.2023.06.008%22&resultType=core&format=json
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: theory
independence_group: 
shares_authors_with: [brady-2021-social-learning-outrage]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team: abstract re-fetched on PubMed (PMID 37543440); 27(10), 947-960 and all findings match"
    - "red-team: marked the definition of functional misalignment as a gloss that is not in the abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to the outrage papers with the same first author and Crockett, and the shared authorship stated; author lists and author IDs opened today at OpenAlex; deps line lists the citing files"}
skeptic_twin_r8: {date: 2026-12-27, checked: "Six Brady author lists opened at OpenAlex: one first author, one unit, Crockett also on the 2021 paper. Dependents list checked by script. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
People learn from others with built-in biases toward information that is prestigious, comes from the in-group, or is moral or emotional. The authors shorten this to PRIME information. Their claim is that engagement algorithms exploit these biases, so PRIME content gets amplified beyond its usefulness.

## Method
A review and framework paper in volume 27, issue 10, pages 947 to 960. It reports no new data. It joins work on social learning with work on ranking systems and proposes the idea of functional misalignment. The abstract does not define the term. Read here as: biases that helped learning in small groups mislead in an algorithmic feed. That gloss is not from the opened page. Abstract read on Europe PMC and PubMed (PMID 37543440).

## Key findings
- Algorithms sustain attention by feeding existing social-learning biases.
- Human and algorithm reinforce each other, which amplifies PRIME information.
- Predicted results are false beliefs about what others think, more conflict and more misinformation.
- Proposed remedies are bounded diversification of feeds and transparency about amplification.
- No effect sizes are given in the abstract. Not verified.

## Replication and critique
- No retraction on the OpenAlex record.
- It is a theory paper. The loop it describes is an argument, not a measured effect.
- Supporting audit: [[milli-2025-engagement-divisive-content]]. Supporting engagement data: [[rathje-2021-outgroup-animosity]] and [[brady-2017-moral-contagion]].
- Brady is first author of the 2017 paper and of four more notes here ([[brady-2021-social-learning-outrage]], [[brady-2023-overperception-outrage]], [[brady-2025-moral-contagion-replication]], [[brady-2026-redesigning-algorithms-norms]]). All six count as one independent unit, so the 2017 paper is not outside support for this review.
- Opposing field evidence: the Meta 2020 experiments found little attitude change when ranking or like-minded content was reduced, see [[guess-2023-feed-algorithms]] and [[nyhan-2023-like-minded-sources]].

## What it changes in the map
It gives the identity-first hypothesis a mechanism: in-group cues are one of four signals that ranking rewards before accuracy. It also names the testable link, misperception of group norms. Use it as theory, never as proof.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): card [[engagement-ranking]]; claims [[identity-first-sorting-by-feeds]], [[outrage-is-socially-reinforced-online]].
