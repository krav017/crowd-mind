---
id: bhargavan-2026-cctv-early-warning
type: source-note
title: "A CCTV based early warning framework for crowd safety in high density religious events"
authors: ["Bhargavan, Aswana", "Verma, Ashish"]
year: 2026
venue: "Safety Science, 205, 107438 (issue January 2027)"
doi_or_url: 10.1016/j.ssci.2026.107438
verified: true
verified_via: https://api.crossref.org/works/10.1016/j.ssci.2026.107438
verified_on: 2026-12-14
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
librarian_fix:
  date: 2026-12-14
  agent: librarian
  reason: "Retried the abstract by allowed routes. None served it, so design and results stay unread. Method now lists each route and its answer."
  tried:
    - "Crossref https://api.crossref.org/works/10.1016/j.ssci.2026.107438: record only, no abstract field. Links point to Elsevier text-mining URLs."
    - "OpenAlex https://api.openalex.org/works/doi:10.1016/j.ssci.2026.107438 (W7204764237): no abstract_inverted_index, oa_status closed, no repository copy, 0 citing works, not retracted. Both authors at the Indian Institute of Science, Bangalore. Title search found no preprint or conference version; the first author's OpenAlex profile has 1 work."
    - "Semantic Scholar Graph API (DOI lookup): abstract null, tldr null, openAccessPdf status CLOSED."
    - "ScienceDirect page https://www.sciencedirect.com/science/article/pii/S0925753526003292: HTTP 403. Not retried with other headers."
    - "Elsevier Article Retrieval API (doi, JSON and XML) answered 200 but returned core metadata only: no abstract, no text; openaccess 0, cover date 2027-01-31. Scopus Abstract Retrieval API returned an identifier (2-s2.0-105048742950) and no abstract."
    - "ORCID public API for the second author (0000-0002-2350-9681): one entry for this paper, sourced from Crossref, DOI link only."
    - "IISc ePrints repository search: HTTP 403. Not pursued further."
review:
  verdict: pass
  date: 2026-12-14
  auditor: skeptic
  scope: "bibliographic record only; checked that the retry log is true and that the note bars use as support"
  checks:
    - "Crossref https://api.crossref.org/works/10.1016/j.ssci.2026.107438 re-fetched: title, Bhargavan and Verma (Verma ORCID 0000-0002-2350-9681), Safety Science volume 205, article 107438, issued January 2027, no abstract field, no updated-by or update-to; links point to Elsevier text-mining URLs. Matches the log."
    - "OpenAlex W7204764237: publication date 2026-09-01, no abstract_inverted_index, oa_status closed, no repository full text, 0 citing works, is_retracted false, both authors at the Indian Institute of Science Bangalore. OpenAlex title search finds no preprint or conference version. Matches."
    - "Semantic Scholar Graph API by DOI: abstract null, tldr null, openAccessPdf CLOSED. Elsevier Article Retrieval API (plain request, JSON): HTTP 200, core metadata only, openaccess 0, cover date 2027-01-31, no abstract. ORCID public API for the second author: this paper listed, source Crossref. All match the log."
    - "ScienceDirect and IISc ePrints not retried: the log records HTTP 403 and no header changes, and no bot challenge was attempted here either."
    - "Honesty: Thesis, Method and Key findings claim nothing beyond the title and the record. What it changes in the map bars citing it as support for any claim. frontier/hypothesis-oscillation-onset-warning.md line 109 describes it the same way (no abstract, signal unknown)."
    - "evidence_type primary-study is a guess from the title ('framework'); it cannot be confirmed until the text is read. Harmless while the note is barred from use as support; re-check on reading."
    - "Copying: the body holds only the title's own wording and bibliographic data. No quotes."
  fixes: []
  prior:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Signed as a bibliographic record only. Crossref re-fetched: title, two authors, Safety Science volume 205, article 107438, issue January 2027, no abstract. OpenAlex: same, date 2026-09-01, no abstract, not retracted, no citing works."
        - "ScienceDirect page (PII S0925753526003292) retried by web fetch on 2026-12-13: HTTP 403. Nothing about method or findings could be read, and the note claims none."
      fixes:
        - "What it changes in the map: made the no-support rule explicit for any claim, not only for oscillation-based warning."
---
## Thesis
Not verified beyond the title. The title says the paper proposes a framework that uses CCTV video to give early warning of crowd danger at dense religious gatherings.

## Method
Not read. The record exists on Crossref and OpenAlex (title, two authors, Safety Science volume 205, article 107438; Crossref issue date January 2027, OpenAlex year 2026). OpenAlex places both authors at the Indian Institute of Science, Bangalore. Retried on 2026-12-14: Crossref, OpenAlex, the Semantic Scholar API, the Elsevier article and Scopus abstract APIs, and the second author's ORCID record all lack an abstract. The ScienceDirect page and the IISc ePrints search both returned HTTP 403. No preprint, conference version or open copy was found. Details are in the librarian_fix block.

## Key findings
Not verified. Whether the framework uses a density-oscillation or periodic-motion signal could not be determined: no abstract or text was opened.

## Replication and critique
No retraction flag on OpenAlex. No citing works yet. Nothing can be said about its relation to [[gu-2025-collective-oscillations]] until the abstract is read.

## What it changes in the map
Nothing until the abstract is read. This note is a verified bibliographic record only. It must not be cited as support for any claim, including as a test of oscillation-based warning.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[hypothesis-oscillation-onset-warning]]`, `[[review]]`.

Earlier plan: Candidate for the frontier file hypothesis-oscillation-onset-warning once read.
