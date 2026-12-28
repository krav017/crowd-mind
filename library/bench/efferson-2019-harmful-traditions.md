---
id: efferson-2019-harmful-traditions
type: source-note
title: "The promise and the peril of using social influence to reverse harmful traditions"
authors: ["Efferson, Charles", "Vogt, Sonja", "Fehr, Ernst"]
year: 2019
venue: "Nature Human Behaviour, 4(1), 55-68"
doi_or_url: 10.1038/s41562-019-0768-2
verified: true
verified_via: https://api.semanticscholar.org/graph/v1/paper/DOI:10.1038/s41562-019-0768-2?fields=title,abstract,tldr
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group: efferson-vogt-lab
shares_authors_with: [efferson-2008-conformists-mavericks]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_fix:
  - date: 2026-12-14
    changes:
      - "independence_group set to efferson-vogt-lab. OpenAlex (https://api.openalex.org/works/doi:10.1038/s41562-019-0768-2, W2990577472, and https://api.openalex.org/works/doi:10.1038/s41562-022-01440-5, W4296689017) shows the same author IDs on both papers: Charles M. Efferson A5076982741 and Sonja Vogt A5067605351. ehret-2022-group-identities-tipping already carries this group. Record re-checked: title, three authors, online 2019-12-02, not retracted."
      - "Replication and critique: added that ehret-2022 is a same-lab experiment, not independent confirmation."
    resolved: "2026-12-14, skeptic, verdict minor. OpenAlex re-opened for W2990577472 and W4296689017: Charles M. Efferson A5076982741 and Sonja Vogt A5067605351 are on both; efferson-vogt-lab is right and ehret-2022 carries it. Record re-checked: Crossref title, three authors, 4(1) 55-68, online 2019-12-02, no update notice (updates filter 0); OpenAlex is_retracted false. Semantic Scholar abstract re-read; Thesis, Method and Key findings match; no 7-word run shared with it. Fixed in place: the absence claim 'not tested in a field experiment found in this search' had no search record and was too wide. A scan of the 143 OpenAlex works citing it found Cassidy and colleagues 2024, a cluster-randomized trial on whom to target against child marriage. The sentence is narrowed to the representative-seed claim and the adjacent trial is recorded. Side note for the librarian: Efferson is also an author of mcelreath-2008-payoff-frequency-strategies, which carries a different group (efferson-richerson-lab); no claim or card cites it together with this note or ehret-2022 today."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at https://api.crossref.org/works/10.1038/s41562-019-0768-2; abstract opened at https://www.nature.com/articles/s41562-019-0768-2 and the Semantic Scholar record; metadata and findings match; no retraction flag"
    - "one Key findings sentence sat close to the abstract's wording and was reworded"
    - "year 2019 is the online date (2019-12-02); the print issue 4(1) is dated 2020, so citations elsewhere may show 2020"
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to the earlier Efferson papers and stated in the text; author lists and author IDs opened today at OpenAlex; deps line lists the citing files"}
skeptic_twin_r8: {date: 2026-12-27, checked: "Author lists opened at OpenAlex: Efferson first on two, on mcelreath-2008 and ehret-2022 as well; four notes, one unit. Citing files name no wrong count. Dependents list checked by script. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
Converting a seed group does not reliably tip a population out of a harmful tradition. Even when conformity drives every choice, the spillover from an intervention can be anything from negligible to decisive. Who gets converted matters as much as how many.

## Method
Analytical and simulation models, described by the authors as empirically informed. Female genital cutting is the motivating example. The models let people differ in how much they value the tradition and track what happens after an intervention persuades part of the population to drop it. No new human data were collected. Abstract opened via the Semantic Scholar record; bibliographic data cross-checked at https://api.crossref.org/works/10.1038/s41562-019-0768-2. Crossref dates online publication to December 2019; the journal issue is volume 4, issue 1.

## Key findings
- Ordinary differences between individuals can sharply limit spillovers.
- Interventions often reach people already inclined to quit. A seed group that mirrors the whole population spreads change more dependably.
- When the tradition is part of group identity, success can hinge on breaking the link between identity and practice.
- The abstract gives no tipping share, so no number is recorded here.

## Replication and critique
No retraction is flagged in Crossref. This is a model, so it cannot confirm or refute an experiment. It challenges the reading of [[centola-2018-tipping-points]] as a fixed share that flips any convention, and it agrees with the payoff-dependent thresholds in [[andreoni-2021-social-tipping]]. It extends [[granovetter-1978-threshold]]: the shape of the threshold distribution decides the outcome. No field test of its specific claim, a representative seed sample against one biased toward easy converts, is recorded in this library. Adjacent field evidence exists: Cassidy and colleagues 2024 (IFS working paper, doi 10.1920/wp.ifs.2024.2324; abstract read on OpenAlex W4399105855, no note yet) ran a cluster-randomized trial in Pakistan and report that which spouse was targeted changed whether reductions in child marriage spread to the village level. The closest experiment, [[ehret-2022-group-identities-tipping]], comes from the same lab (Efferson and Vogt are authors of both), so it does not count as independent support for the identity point. Efferson is also first author of [[efferson-2008-conformists-mavericks]] and an author of [[mcelreath-2008-payoff-frequency-strategies]]; the four notes are linked and count as one unit.

## What it changes in the map
It adds a selection warning to the committed-minority card. A minority recruited from the easiest converts can leave the resistant majority untouched. Count the committed share, then ask who they are and whether the practice marks identity.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[critical-mass]]`; claims: `[[committed-minorities-flip-conventions]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[hypothesis-identity-tags-block-tipping]]`; other notes: `[[centola-2018-tipping-points]]`, `[[ehret-2022-group-identities-tipping]]`.
