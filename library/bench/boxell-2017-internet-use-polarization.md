---
id: boxell-2017-internet-use-polarization
type: source-note
title: "Greater Internet use is not associated with faster growth in political polarization among US demographic groups"
authors: ["Boxell, Levi", "Gentzkow, Matthew", "Shapiro, Jesse M."]
year: 2017
venue: "Proceedings of the National Academy of Sciences, 114(40), 10612-10617"
doi_or_url: 10.1073/pnas.1706588114
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.1706588114
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: boxell-gentzkow-shapiro
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: added the published correction (doi 10.1073/pnas.1721401115) that the note had omitted; reworded the first finding, which tracked the abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- The overall index, and all but one of the eight measures,"
      after: "- The overall index rose more among people older than 65 than"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
If the internet and social media drove US polarization, the groups that use them most should have polarized fastest. They did not.

## Method
An observational comparison across US demographic groups. The authors combine eight published measures of polarization into one index for US adults, then compare its growth across groups that differ in internet and social media use, mainly age groups. A linear model at the age-group level estimates the share of growth the internet could explain. Record read at Crossref; abstract read at OpenAlex.

## Key findings
- The groups with the lowest internet and social media use were the ones whose polarization grew fastest.
- The overall index rose more among people older than 65 than among those aged 18 to 39, and so did all but one of the eight measures.
- The model implies the internet explains only a small share of recent growth in polarization.

## Replication and critique
No retraction on the OpenAlex record. Crossref lists a published correction (PNAS 115(3), E556, doi 10.1073/pnas.1721401115, record opened at https://api.openalex.org/works/doi:10.1073/pnas.1721401115). Its opening states that sex was coded the wrong way round in the pre-2016 data. Only the first sentence of the correction was readable, so its effect on the results is not verified; treat any split by sex with care. The design is correlational and uses broad groups. It cannot rule out indirect paths: online content can reach older people through cable television, family or elite behaviour. The paper appeared in 2017, so it says nothing about later years. The same team's cross-country study, [[boxell-2024-cross-country-affective-polarization]], adds a second timing argument and shares authors, so the two are not independent. Experimental evidence is mixed: [[allcott-2020-welfare-effects-social-media]] found deactivation lowered polarization; [[allcott-2024-deactivation-2020-election]] found no effect.

## What it changes in the map
It is a core opposing source for the claim that feeds drive polarization. It shows the US trend is strongest where exposure is lowest, so any algorithm effect has to be partial or indirect.

## Cards that depend on it
Echo chambers and polarization; algorithmic amplification; rival explanations for polarization (cable news, party sorting).
