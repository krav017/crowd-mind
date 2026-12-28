---
id: anisin-2020-debunking-nonviolent-myths
type: source-note
title: "Debunking the Myths Behind Nonviolent Civil Resistance"
authors: ["Anisin, Alexei"]
year: 2020
venue: "Critical Sociology"
doi_or_url: 10.1177/0896920520913982
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/0896920520913982
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
redteam_r7:
  verdict: minor
  date: '2026-12-20'
  reviewer: skeptic
  opened:
  - 'https://api.openalex.org/works/doi:10.1177/0896920520913982 (200): Critical Sociology 46(7-8) 1121-1139, one author, is_retracted false, closed access; abstract rebuilt; 48%, 61%, 60%, 30% and 1800-99 match.'
  - 'https://api.crossref.org/works/10.1177/0896920520913982 (200): no update-to or relation; updates filter empty.'
  - OpenAlex abstracts of the Onken reply (doi 10.1177/08969205211025819) and of Anisin's 2021 response (doi 10.1177/08969205211028279), both opened.
  - 'Title screen of the 61 works citing it on OpenAlex: the two replies above and chenoweth-2023-role-of-violence (in the library); no replication of his coding.'
  fixes:
  - 'Method: ''unarmed violence, such as rioting,'' named an example that neither the abstract nor the reply abstract gives; ''such as rioting'' removed.'
  - 'Replication and critique: ''accepts some data points and disputes others'' was not traceable to the Onken abstract or note; now says Onken grants his questioning of the dataset is fair, says both he and the dataset neglect other factors, and calls his picture of science idealised.'
  - 'What it changes in the map: ''how riots and mixed campaigns are coded'' now ''how unarmed violence and mixed campaigns are coded'', the abstract''s category.'
  - No 6-word run shared with either abstract after the edits. evidence_type critique and access paywalled are right.
o3_p8: {date: 2026-12-27, added: [dworschak-2023-civil-resistance-streetlight], changed: "Replication and critique: the Dworschak re-analysis added. It takes up the missing-cases point, cites this paper for it and tests it by simulation on the 2011 book's Model 7; it is not a replication of this paper's coding, so the line that the coding is unreplicated stays. Cards that depend on it left as it stands."}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read, note read whole. The added sentences against the Dworschak note and the accepted manuscript of Dworschak 2023, fetched again today from White Rose Research Online (eprint 196441, 34 PDF pages) and read at pp. 2-13 and appendix A.1 to A.5, with Table 1 rendered and read by eye: this paper is cited for limited coverage and overlooked campaigns (p. 6) and quoted on missing failed nonviolent revolutions (p. 7); the stress test is on Model 7 with NAVCO 1.1; one added failure puts most simulated p-values above 0.1 (p. 10, Figure 3); the cases are simulated; his coding is not re-run. The not-independently-replicated line tried by grep over library/ for Anisin: onken-2021 replies, kadivar-2018 uses other data, dworschak-2023 does not recode; it stands. The impact bullet is cured and not over-corrected. Stale-phrase and absence lines of the whole body tried by grep over library/. wording_check offline and cross: 0 hits; a 7-word run test of the added lines against the manuscript and both abstracts: 0 prose runs. One fix in place, outside the diff: the map line called this the strongest published attack on the dataset; it now limits that to coding and coverage and points to the Dworschak note for the attack on the regression evidence, since the library holds that note since today. Advisory: the Cards that depend on it line still names topics, not files.", verdict: minor}
---
## Thesis
The finding that nonviolence works better than other strategies rests on weak coding, a selective sample and loose interpretation. Fix those and the nonviolent advantage shrinks or reverses.

## Method
A re-analysis of the civil resistance campaign data, in volume 46, issue 7-8, pages 1121 to 1139. Anisin adds nineteenth-century cases (1800 to 1899) and twentieth-century cases that earlier work left out. He separates unarmed violence and reactive unarmed violence from pure nonviolence. Record and abstract were read via OpenAlex.

## Key findings
- Nonviolent campaigns: 48% success.
- Campaigns using unarmed violence: 61%.
- Campaigns using reactive unarmed violence: 60%.
- Fully violent campaigns: 30%.
- He concludes nonviolence does not cause political change and does worse than a coin toss.
- He also alleges the field leans toward elite interests.

## Replication and critique
[[onken-2021-criticisms-civil-resistance]] grants that his questioning of the dataset is fair, says that both he and the dataset neglect other factors, and calls his picture of science idealised. Anisin answered in the same journal in 2021 (doi 10.1177/08969205211028279, record opened via OpenAlex), defending unarmed violence as its own category. [[dworschak-2023-civil-resistance-streetlight]] takes up his missing-cases point and cites this paper for it (pp. 6-7). It does not re-run his coding. It tests, on the 2011 book's Model 7 and the same NAVCO 1.1 data, what added failed nonviolent campaigns would do: one is enough to push most p-values above 0.1. The added cases are simulated; no overlooked campaign is found or coded. So his own coding has still not been independently replicated. Armed struggle still does worst in his numbers.

## What it changes in the map
The strongest published attack on the coding and coverage of the dataset behind the 3.5% rule. The regression evidence built on that dataset is attacked in [[dworschak-2023-civil-resistance-streetlight]]. It does not test the threshold itself. It shows that success rates depend heavily on how unarmed violence and mixed campaigns are coded.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[critical-mass]]`, `[[political-opportunity]]`; claims: `[[nonviolent-campaigns-succeed-more-often]]`, `[[the-3-5-percent-rule]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[review]]`; methods: `[[forecasting]]`; other notes: `[[chenoweth-2011-why-civil-resistance-works]]`, `[[chenoweth-2015-violent-flanks]]`, `[[chenoweth-2020-future-nonviolent-resistance]]`, `[[chenoweth-2020-three-point-five-rule]]`, `[[chenoweth-2023-role-of-violence]]`, `[[chenoweth-2026-evidence-surprisingly-strong]]`, `[[crabtree-2026-peaceful-resistance-evidence]]`, `[[dworschak-2023-civil-resistance-streetlight]]`, `[[kadivar-2018-unarmed-collective-violence]]`, `[[lehoucq-2016-does-nonviolence-work]]`, `[[onken-2021-criticisms-civil-resistance]]`, `[[stephan-2008-why-civil-resistance-works]]`.

Nonviolent versus violent campaigns. Radical flank effects. The 3.5% rule. Coding choices in event data.
