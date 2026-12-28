---
id: iida-2026-rescue-breathing-non-cardiac-arrest
type: source-note
title: "Rescue-breathing versus chest compression-only bystander cardiopulmonary resuscitation in non-cardiac out-of-hospital cardiac arrest: a nationwide retrospective cohort study"
authors: ["Iida, Yukino", "Obara, Takafumi", "Nojima, Tsuyoshi", "Yamamura, Yuka", "Naito, Hiromichi", "Yorifuji, Takashi"]
year: 2026
venue: "Resuscitation, 228, article 111332"
doi_or_url: 10.1016/j.resuscitation.2026.111332
verified: true
verified_via: https://api.crossref.org/works/10.1016/j.resuscitation.2026.111332
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Crossref re-fetched: title, six authors, Resuscitation 228, article 111332, issue November 2026, no update-to. OpenAlex re-fetched: publication date 25 September 2026, is_retracted false, 0 citations, hybrid OA. Europe PMC search on the DOI: PMID 42790858, licence cc by, no PMC full text."
    - "Abstract re-read on OpenAlex; every number checked: 154,137 patients; 20,124 (13.1%) and 134,013 (86.9%); adjusted RR 0.98 (0.98-0.99) and 0.99 (0.99-0.99); children, no clear difference in adults or elderly; strongest in children and drowning, modest in asphyxia; exclusions of cardiac, traumatic and not-started cases; 2012-2023 All-Japan Utstein Registry. All match."
    - "Scope correction checked: the abstract does not mention mass gatherings or crushes. The note cites it as a nearest find only."
    - "Full text not opened: the publisher PDF and full-text pages returned a Cloudflare bot check (403), not bypassed."
    - "Critique search: OpenAlex 0 citing works; no retraction or correction. Close wording: shared 6-word runs with the abstract are numbers only."
  fixes:
    - "access paywalled to open: Crossref lists a CC BY 4.0 licence for the version of record from 23 September 2026, and Europe PMC gives licence cc by. The Method paragraph said Crossref gave only the publisher's user licence; corrected."
    - "Key findings: 'The benefit was seen in children' became 'lower risks were seen in children', since the design is observational."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "- 154,137 patients. 20,124 (13.1%) received CPR with rescue breaths; 134,013 (86.9%) received compression-only CPR."
      after: "- 154,137 patients. CPR with rescue breaths went to 20,124 of them (13.1%); 134,013 (86.9%) received compression-only CPR."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.openalex.org/works/doi:10.1016/j.resuscitation.2026.111332 (200)"
    - "https://api.crossref.org/works/10.1016/j.resuscitation.2026.111332 (200)"
  checked:
    - "Record: Crossref (verified_via) and OpenAlex match title, six authors, Resuscitation 228, article 111332, issue November 2026, online 25 September 2026; is_retracted false; no update-to; CC BY 4.0 licence listed, so access open is right."
    - "Reworded line (librarian_wording_r6b): same numbers (154,137; 20,124, 13.1%; 134,013, 86.9%), same scope and meaning as the before-line and the abstract's Results."
    - "7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: no run of 7 or more; longest shared runs are the two risk-ratio strings (6 tokens)."
    - "evidence_type primary-study, access open, no independence_group: right."
---
## Thesis
When the heart stops for a reason other than heart disease, bystander CPR that includes rescue breaths goes with slightly better 30-day outcomes than chest compressions alone. The gap is largest in children and in drowning, and smaller in asphyxia.

Scope correction. The brief described this work as resuscitation at mass gatherings. The record is a national registry study of non-cardiac arrests in Japan. Neither the abstract nor the record mentions mass gatherings or crowd crushes. Its link to crowd safety is an inference by the librarian: the authors of [[choi-2025-itaewon-bystander-cpr]] say a crush can cause respiratory arrest, and asphyxia is one of the subgroups here. The paper does not study crushes.

## Method
Retrospective cohort from the All-Japan Utstein Registry, 2012 to 2023. Included: out-of-hospital cardiac arrests of non-cardiac cause in which a bystander gave CPR with recorded chest compressions and known rescue-breathing status. Excluded: cardiac causes, traumatic causes, and cases where resuscitation was not started. Adjusted risk ratios came from modified Poisson regression, with prespecified subgroup and sensitivity analyses (abstract, Methods).

Sources opened on 2026-12-13. Record: Crossref (above): Resuscitation volume 228, article 111332, issue dated November 2026, six authors as listed. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.1016/j.resuscitation.2026.111332 (publication date 25 September 2026, is_retracted false). OpenAlex flags it as hybrid open access, and Crossref lists a CC BY 4.0 licence for the version of record (from 23 September 2026), so access is set to open. The full text was not opened: the publisher pages returned a bot check. All findings below are from the abstract.

## Key findings
From the abstract, Results:
- 154,137 patients. CPR with rescue breaths went to 20,124 of them (13.1%); 134,013 (86.9%) received compression-only CPR.
- Rescue breaths went with slightly lower 30-day mortality (adjusted risk ratio 0.98, 95% CI 0.98 to 0.99) and slightly lower risk of poor neurological outcome at 30 days (adjusted risk ratio 0.99, 95% CI 0.99 to 0.99).
- Lower risks were seen in children. No clear difference was seen in adults or older people.
- By cause, associations were strongest for drowning and modest for asphyxia.
- The authors conclude that compression-only CPR stays important, but rescue breaths may still help, especially in children and in drowning or asphyxia.

## Replication and critique
- No retraction, correction or comment found (Crossref record with no update notice, OpenAlex record with 0 citations, 2026-12-13).
- Observational design. Who gave rescue breaths was not random. Bystanders who give breaths may differ in training or speed, which could bias the comparison. The abstract reports adjustment but not which confounders were measured.
- The effect sizes are small: risk ratios of 0.98 and 0.99 are very close to no difference, even if precise in a sample this large.
- Traumatic arrests are excluded. Whether crush victims would be coded as traumatic or asphyxial in a registry is not stated in the abstract. So the result cannot be carried over to crowd crushes without that check.
- Related evidence in the library: [[choi-2025-itaewon-bystander-cpr]] found that 95.2% of bystander attempts seen in videos from the Itaewon crush were compression-only. That study measured what bystanders did, not whether breaths would have helped.

## What it changes in the map
It is a nearest find, not support. It gives a large-sample basis for the idea that rescue breaths matter more when an arrest starts from lack of oxygen. That fits the call in [[choi-2025-itaewon-bystander-cpr]] for a crush-specific resuscitation protocol. It does not test that protocol, and it says nothing about crowds.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[itaewon-crush-2022]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[review]]`.

Earlier plan: Candidate: the resuscitation bullet in [[frontier-crowd-safety-and-dynamics]], as a nearest find and not as support; [[crowd-crush]] if a card discusses on-scene care.
