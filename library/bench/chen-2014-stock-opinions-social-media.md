---
id: chen-2014-stock-opinions-social-media
type: source-note
title: "Wisdom of Crowds: The Value of Stock Opinions Transmitted Through Social Media"
authors: ["Chen, Hailiang", "De, Prabuddha", "Hu, Yu Jeffrey", "Hwang, Byoung-Hyoun"]
year: 2014
venue: "The Review of Financial Studies, 27(5), 1367-1403"
doi_or_url: 10.1093/rfs/hhu001
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhu001
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: minor
  date: 2026-12-14
  scope: "re-sign after the librarian recast of the kakhbod-2023 sentence (gate 5 red-team round 2)"
  checked:
    - "OpenAlex W3124798136 (verified_via) and Crossref 10.1093/rfs/hhu001 re-opened: title, four authors, Review of Financial Studies 27(5) 1367-1403, 2014, is_retracted false, no update-to; OpenAlex marks it closed access, matching access paywalled."
    - "Every statement checked against the abstract; the abstract names no platform, sample size or period, as the note says."
    - "Recast kakhbod sentence checked: 'most unskilled or negatively skilled' is in both versions; the 56% share is correctly labelled as March 2023 (EconPapers SFI 23-30). bradley-2024 and cookson-2023 statements match their notes. Resolves the round 2 request."
    - "evidence_type primary-study is right. No retraction or correction found."
  fixes:
    - "Key findings bullet 1 shared a 7-word run with the abstract ('predict future stock returns and earnings surprises'); reworded. 7-word scan of the body now finds no shared run."
  history:
    - verdict: pass
      date: 2026-12-13
      checks:
        - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
librarian_fix:
  date: 2026-12-14
  agent: librarian
  reason: "kakhbod-2023 red-team round 2: 'most had negative skill' rests on the 56% share, which only the March 2023 version reports; the 2025 revision says most are unskilled or antiskilled."
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: dim-2025-social-media-analysts-skill added as later evidence that fits the result; deps line lists citing files"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: the dim-2025 result corrected from its abstract (a small majority of authors has some skill, 56%; a high-skill 13% earns most of the short-run return)"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. Dim 2025 abstract opened today: 56% of authors skilled, a high-skill 13% at 61 basis points against 6 for the other 87%. Chen abstract re-opened on OpenAlex. Platform of the Dim study compared with its held note. No run of 7 words shared with either abstract.", verdict: pass}
---
## Thesis
Amateur stock opinions posted online carry real information. What users write, and what readers reply, predicts later returns and earnings surprises.

## Method
Archival study using textual analysis. The authors measure the tone of articles on a leading US social media site for investors, and of the comments readers post under them. They test whether that tone predicts future stock returns and earnings surprises. Record and abstract opened via OpenAlex. The abstract does not name the platform, the sample size or the period.

## Key findings
- The tone of the articles forecasts later returns and earnings surprises.
- Views expressed in reader comments predict them as well.
The abstract reports no effect sizes; none are recorded here.

## Replication and critique
No retraction (OpenAlex). The study predates the influencer era. Its platform hosted long-form written analysis, a different product from short videos or posts by personalities with large followings. Predicting earnings surprises suggests information, not just price pressure, but the design is correlational. Later evidence splits. [[dim-2025-social-media-analysts-skill]], on Seeking Alpha articles up to 2019, fits this result (that note records this study's platform as the same site): on this edited long-form platform just over half of the amateur authors (56%) show some skill, and a high-skill 13% earn most of the short-run return (61 basis points in a week against 6 for the rest). [[bradley-2024-wallstreetbets-research]] found forum research informative until early 2021 and uninformative afterwards. [[kakhbod-2023-finfluencers]] found most influencers unskilled or negatively skilled; the 56% negatively skilled share is from its March 2023 version. [[cookson-2023-echo-chambers]] found investors select confirming voices and earn less. Together these suggest the result holds for some platforms and periods, not for social media in general.

## What it changes in the map
It is the strongest counter-evidence to the claim that online financial opinion is noise or worse. A finfluencer card must state the boundary: aggregated text from many analytical contributors can be informative; advice from popular individuals often is not. Descriptive; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[finfluencers]]`, `[[sentiment-measures]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-finfluencer-audience-ignores-accuracy]]`, `[[hypothesis-forum-fame-dilutes-signal]]`; other notes: `[[bradley-2024-wallstreetbets-research]]`, `[[dim-2025-social-media-analysts-skill]]`, `[[kakhbod-2023-finfluencers]]`.
