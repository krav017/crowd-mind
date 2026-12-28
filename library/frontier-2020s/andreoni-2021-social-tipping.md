---
id: andreoni-2021-social-tipping
type: source-note
title: "Predicting social tipping and norm change in controlled experiments"
authors: ["Andreoni, James", "Nikiforakis, Nikos", "Siegenthaler, Simon"]
year: 2021
venue: "Proceedings of the National Academy of Sciences, 118(16), e2014893118"
doi_or_url: 10.1073/pnas.2014893118
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.2014893118
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: OpenAlex record and abstract re-fetched, metadata and 96% confirmed; one finding sat close to the abstract and was rewritten; real payoffs and no confederates were stated as fact but are not in the abstract, now hedged"
librarian_fix:
  - date: 2026-12-14
    reason: "Payment rules and sample size were marked not verified because they are not in the abstract. Full text re-opened at Europe PMC (REST fullTextXML for PMC8072257) on 2026-12-14 and each number read at its location."
    checked:
      - "Materials and Methods: subjects paid privately in cash at the end of the session; all 31 periods paid; $0.03 per experimental point; mean payment $36.10 per subject, which includes a $10 show-up fee; sessions under 75 min; 54 sessions with 1,020 subjects, UCSD students, mean age 20, 54% female."
      - "Experimental Conditions: 1,020 participants in 54 experimental societies across nine conditions."
      - "Fig. 1 legend: societies of 20 in all but one condition; 31 periods of random pairwise matching."
      - "Full-text search for 'confederate' and 'deception' returned no hits; recorded as a search result, not as a stated design feature."
    changes:
      - "Method: sample, society size, conditions and payment rules added with section locations."
      - "Replication and critique: the sentence marking payment rules as unverified is replaced with the confirmed rules; the confederate point now cites the full-text search."
      - "Status set to draft and reviewer_agent cleared for skeptic re-check; verified stays true."
    resolved: "2026-12-14, skeptic: pass, verified. Full text re-opened through the Europe PMC REST fullTextXML service for PMC8072257 (first call returned HTTP 500, second returned the JATS article). Each new fact read at its location: Materials and Methods (paid privately in cash at session end; all 31 periods paid; $0.03 per point; $36.10 mean per subject including a $10 show-up fee; under 75 min; 54 sessions, 1,020 UCSD students, mean age 20, 54% female); Experimental Conditions (1,020 participants in 54 societies, nine conditions); Fig. 1 legend (societies of 20 in all but one condition; 31 periods, random pairing). Full-text search for 'confederate' and 'deception' re-run: no hits, as recorded. OpenAlex record W3033920440 re-opened (three authors, 2021-04-15, is_retracted false). No 7-word run shared with the abstract or the full text. Not blocking, for the librarian: the Results section gives the 96% as 23 of the 24 societies compared with the model's prediction (Fig. 4 discussion) and reports a sharp drop in the chance of change beyond a 35% tipping threshold; neither is in the note yet."
---
## Thesis
A threshold model predicts when a group will abandon a harmful norm. Tipping is real, but groups often stay stuck in a bad norm because the cost of deviating first is too high.

## Method
Laboratory experiment. The full text (Europe PMC, PMC8072257) gives the sample in two places: 1,020 participants in 54 experimental societies (section Experimental Conditions), and 54 sessions with 1,020 UCSD students, mean age 20, 54% female (section Materials and Methods). Each society had 20 members in all but one condition, and play ran for 31 periods with random pairing each period (Fig. 1 legend). There were nine conditions, and each person took part in one. Groups played a coordination game in which preferences shifted gradually, so that the old norm became harmful. Each person weighed the gain from switching against the cost of not matching others. Further treatments let participants set the cost of nonconformity themselves, or added interventions that built a shared understanding of the benefits of change. Record and abstract opened via OpenAlex; full text opened via the Europe PMC REST service (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8072257/fullTextXML).

## Key findings
- The threshold model correctly predicted success or failure in abandoning the norm in 96% of instances.
- Harmful norms persisted widely, even when people set the nonconformity cost themselves, because they set it too high.
- Interventions creating common understanding of the benefits helped most groups change.
- The first movers scored higher on risk tolerance and lower on taste for conformity than the rest.

## Replication and critique
No retraction (OpenAlex). The authors do not overlap with the lab behind [[centola-2018-tipping-points]]. It confirms tipping thresholds in general. It is not a replication of the committed-minority result: the abstract describes no planted confederates and no test of a 25% share. Stakes were real. Materials and Methods states that every one of the 31 periods counted, that each point was worth $0.03, and that people were paid privately in cash at the end; the mean payout was $36.10 per person, a $10 show-up fee included, for a session under 75 min. A search of the full text for "confederate" and "deception" found no hits (searched: Europe PMC fullTextXML, 2026-12-14); the paper does not state a no-confederate rule in those words. Its persistence finding cuts against any reading that a fixed minority share reliably flips a norm; the threshold depends on payoffs. It fits [[granovetter-1978-threshold]].

## What it changes in the map
Independent experimental support for threshold-driven norm change, plus the strongest caution: the tipping share is set by costs and benefits, and many groups never reach it.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[critical-mass]]`, `[[dynamic-norms]]`, `[[preference-falsification]]`, `[[synthetic-consensus]]`, `[[threshold-models]]`; claims: `[[committed-minorities-flip-conventions]]`, `[[preference-falsification-and-sudden-cascades]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[hypothesis-identity-tags-block-tipping]]`; methods: `[[simulation]]`; synthesis: `[[unified-model]]`; other notes: `[[ashery-2025-llm-conventions]]`, `[[centola-2018-tipping-points]]`, `[[efferson-2019-harmful-traditions]]`, `[[ehret-2022-group-identities-tipping]]`, `[[everall-2025-pareto-tipping]]`, `[[oliver-1985-critical-mass]]`, `[[ye-2021-inertia-trend-seeking]]`.

Committed minorities. Threshold models. Norm persistence. First movers. Common knowledge interventions.
