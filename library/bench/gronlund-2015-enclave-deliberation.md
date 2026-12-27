---
id: gronlund-2015-enclave-deliberation
type: source-note
title: "Does Enclave Deliberation Polarize Opinions?"
authors: ["Grönlund, Kimmo", "Herne, Kaisa", "Setälä, Maija"]
year: 2015
venue: "Political Behavior, 37(4), 995-1020"
doi_or_url: 10.1007/s11109-015-9304-x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1007/s11109-015-9304-x
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
    - "added to Replication and critique: Strandberg, Himmelroos and Gronlund 2017 (abstract opened at OpenAlex), the direct test of rules versus free discussion"
    - "red-team 2 2026-12-13: the 2017 follow-up was called 'from the same university'; the three 2015 authors sit at three universities (OpenAlex). Reworded to the shared author and marked as not independent"
    - "red-team 2026-12-13: volume, issue and pages added to venue; one sentence with an unclear pronoun reworded"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "A population-based experiment that used a pre-test and a post-test."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 L-A twin of X0047; Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1177/0192512117692136 (200): Strandberg and colleagues, abstract read.'
  changed:
  - 'Replication and critique: the Strandberg 2017 follow-up is now linked to its note; the stale no-note sentence is cut. No fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; link-only change: Each DOI in the old sentence equals the doi_or_url of the linked note (script, then read). No number dropped or added (script).", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Like-minded discussion does not have to polarize. With deliberative norms and procedures in place, people in a like-minded group can move toward moderation.

## Method
A population-based experiment that used a pre-test and a post-test. A survey identified people with permissive or restrictive attitudes to immigration. They were randomly assigned to like-minded small groups or to mixed groups of four permissive and four restrictive members. Discussions followed deliberative rules. Record and abstract were read via OpenAlex; volume 37, issue 4, pages 995 to 1020 via Crossref. The abstract gives no total sample size.

## Key findings
- People with anti-immigrant attitudes became more tolerant even in like-minded groups.
- Mixed groups and like-minded groups learned about as much as each other.
- The authors conclude that deliberative norms can soften the harmful effects of like-minded discussion.
- No effect sizes are given in the abstract.

## Replication and critique
No retraction found. This is one experiment on one issue. The abstract does not name the country or report what happened in the permissive like-minded groups. It does not refute group polarization in unstructured talk. A follow-up that shares the author Kimmo Grönlund, [[strandberg-2017-like-minded-deliberation-norms]], tested this directly on a different issue, attitudes toward a linguistic minority: like-minded groups polarized under free discussion and did not under deliberative norms. It is not an independent replication. Together the two studies mark a boundary: deliberative norms and procedures can cancel group polarization. It directly contradicts the general reading of [[schkade-2010-deliberation-extremism]] and [[sunstein-2009-going-to-extremes]] that like-minded deliberation produces extremism.

## What it changes in the map
The best independent opposing evidence for the group polarization claim. The claim holds for free discussion among the like-minded. It fails under structured deliberation.

## Cards that depend on it
Group polarization. Enclave deliberation. Deliberative norms and procedures.
