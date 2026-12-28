---
id: hirshleifer-2026-ai-opinion-ecosystems
type: source-note
title: "AI, Opinion Ecosystems, and Finance"
authors: ["Hirshleifer, David", "Peng, Lin", "Wang, Qiguang", "Zhang, Weichen", "Zhang, Xiaoyan"]
year: 2026
venue: "NBER Working Paper 34807, National Bureau of Economic Research"
doi_or_url: 10.3386/w34807
verified: true
verified_via: https://api.crossref.org/works/10.3386/w34807
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: minor
  date: 2026-12-14
  auditor: skeptic
  scope: "gate 5 round 4, new note, checked from scratch"
  checks:
    - "Crossref https://api.crossref.org/works/10.3386/w34807 re-opened: title, five authors in order, NBER, type report, issued February 2026, no update-to or updated-by."
    - "OpenAlex https://api.openalex.org/works/W7128497740 re-opened: same title and authors, 2026-02-01, is_retracted false, green open access, second location doi 10.2139/ssrn.6200400. Abstract rebuilt from the inverted index; every Key findings bullet is in it; no number is claimed."
    - "NBER page https://www.nber.org/papers/w34807 re-opened: Working Paper 34807, issue date February 2026. The Acknowledgements and Disclosures paragraph thanks GPTZero for access to its AI detection API and says the paper previously circulated as 'Social Finance in the Age of AI: A Tale of Two Platforms'. Both points match the note."
    - "Version check re-run: Crossref 10.2139/ssrn.6200400 carries the current title and the same five authors; OpenAlex title search 'tale of two platforms' (61 hits) and full-text search 'Social Finance in the Age of AI' (4 hits) show no work by these authors under the old title; Crossref bibliographic query finds none; OpenAlex works of A5067662277 from 2024 list only W7128497740 for this paper. The note's statement is right and correctly hedged on SSRN drafts."
    - "Citing works re-run: OpenAlex cites:W7128497740 returns 15; titles screened, none a replication or critique. Hu and Leung abstract re-read (AI moderator on r/WallStreetBets, October 2024) and Nadeem and Kamran abstract re-read (investor attitudes survey): both described correctly. Wang and Yang 2026 Crossref record re-opened: no abstract, as stated."
    - "No 7-word run shared with the abstract. evidence_type primary-study is right for an observational working paper."
  fixes:
    - "Thesis: 'it goes with better information in prices' went beyond the abstract, which reports three things: sentiment that predicts returns, retail order flow that is more informative, and lower spreads. Reworded to those three items."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Text written with help from generative AI does not push investor crowds in one direction. Its link to market outcomes depends on the platform. On a site built around long-form analysis it goes with post sentiment that predicts returns, more informative retail order flow and narrower bid-ask spreads. On a meme-trading forum it goes with emotional, self-reinforcing sentiment and more speculative trading.

## Method
Observational study of two financial social media platforms, Seeking Alpha and the WallStreetBets forum on Reddit. Posts are classed as AI-assisted or not, and that use is linked to the tone and content of posts, to later stock returns, to retail order flow, to bid-ask spreads, to trading volume and to volatility. The NBER page thanks GPTZero for access to its AI-detection API, so the AI label appears to come from a detection tool, not from author disclosure. Nothing is randomized; the abstract describes associations and timing (what comes before what).

Records opened on 2026-12-14:
- Crossref, https://api.crossref.org/works/10.3386/w34807: title, the five authors, NBER as publisher, report type, issued February 2026.
- OpenAlex, https://api.openalex.org/works/W7128497740: same title and authors, publication date 2026-02-01, not retracted, abstract in the inverted index. OpenAlex lists a second location, SSRN 6200400 (doi 10.2139/ssrn.6200400, same title and authors on Crossref), and marks the work green open access.
- NBER landing page, https://www.nber.org/papers/w34807: Working Paper 34807, issue date February 2026, abstract and acknowledgements read.

The full-text PDF was not read. The NBER PDF URL returned HTTP 403 and the SSRN page returned an automated-access block. Sample periods, numbers of posts, the detection threshold, effect sizes and controls are therefore not recorded here.

## Key findings
From the abstract (OpenAlex and NBER page). No numbers are given there and none are recorded.
- The authors frame the split as reasoning gains on Seeking Alpha against belief distortion on WallStreetBets.
- Seeking Alpha: uptake of AI is linked to information frictions. Posts written with AI lean toward analysis and credibility cues. The sentiment of those posts forecasts later stock returns in the positive direction. AI use goes with retail order flow that carries more information and with narrower bid-ask spreads.
- WallStreetBets: AI uptake comes after jumps in retail buying, not before. AI-assisted posts carry more emotion, and their sentiment passes from user to user. These posts come before higher trading volume, higher volatility and return distributions that look more like lottery tickets.

## Replication and critique
- Retraction: OpenAlex marks the work as not retracted; Crossref shows no update-to notice (checked 2026-12-14).
- Version check: the NBER page says the paper first circulated as "Social Finance in the Age of AI: A Tale of Two Platforms". No record under that title was found on OpenAlex (title search "tale of two platforms"; full-text search "Social Finance in the Age of AI") or on Crossref (title query). The only other version found is SSRN 6200400, which carries the current title. A list of Hirshleifer's OpenAlex works from 2024 onward (author A5067662277) shows no other version. Earlier SSRN drafts may exist but SSRN blocks scripted access, so this was not confirmed.
- Citing works: OpenAlex filter cites:W7128497740 returned 15 works (2026-12-14). Titles screened for replication, reanalysis, comment or critique: none is one. Abstracts were opened for the three closest. Hu and Leung, "AI Moderation as an Accommodating Force", studies an AI moderator launched on WallStreetBets in October 2024; it is a different question (AI as moderator, not as post author) and neither confirms nor disputes this paper. Nadeem and Kamran 2026 is a survey of investor attitudes toward AI-driven narratives, not a test of AI-written posts. Wang and Yang 2026, "Masking the crowd: AI-generated content, return predictability, and market liquidity" (Journal of Financial Markets, doi 10.1016/j.finmar.2026.101098), is the nearest independent study by title, but no abstract was available on Crossref, OpenAlex or Semantic Scholar, so whether it agrees was not read.
- Limits visible from the abstract: the design is observational, so AI use and market outcomes may share a cause, such as attention to a hot stock. The WallStreetBets timing (AI use follows buying surges) fits AI being drawn in by the frenzy as well as feeding it. The AI label depends on a detector, and detector error could differ between long analytic posts and short forum posts. It is a working paper, not yet peer-reviewed.

## What it changes in the map
It removes the claim that AI-written posts have never been examined in investor crowds. There is now one observational working paper on the question. It suggests the same tool can sharpen a crowd that rewards analysis and inflame a crowd that rewards excitement, so the venue's norms matter more than the tool. It does not show that AI posts cause trading; there is still no randomized or natural-experiment test.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-forum-fame-dilutes-signal]]`, `[[review]]`.

Earlier plan: The frontier retail-investor theme and [[review]] (frontier/review.md, section 4 Unknown) will cite it. Candidate cards: synthetic consensus, sentiment contagion in investor forums.
