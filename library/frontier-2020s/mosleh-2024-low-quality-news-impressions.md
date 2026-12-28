---
id: mosleh-2024-low-quality-news-impressions
type: source-note
title: "Low-quality news posts receive higher engagement but not more impressions on Twitter"
authors: ["Mosleh, Mohsen", "Allen, Jennifer Nancy Lee", "Rand, David Gertler"]
year: 2024
venue: "PsyArXiv preprint (withdrawn 12 August 2024)"
doi_or_url: 10.31234/osf.io/g2ewb
verified: true
verified_via: https://api.osf.io/v2/preprints/g2ewb/
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: mosleh-rand-news-quality
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched: Crossref (posted content, Center for Open Science, 19 March 2024, CC0) and OpenAlex (is_retracted false). OSF API re-opened: reviews_state withdrawn, date_withdrawn 2024-08-12, version 1 only, justification recorded in the note. https://osf.io/g2ewb/download returns HTTP 410 (content deleted) on 2026-12-13, so the full text cannot be read; the note limits findings to the abstract."
    - "Abstract findings match the OpenAlex and OSF abstract: 23,885 users, over 2 million posts, all news URLs over a 9-day window; more shares and likes; no significant difference in viewers; far more total engagement and views for higher-quality news; insular networks and bot followers as a possible reason."
    - "PNAS successor checked at PMC12595477: X impressions b = -0.003 within user, a fifth of the engagement slope. The PNAS reference list does not cite this preprint."
    - "Withdrawal is recorded in venue, Thesis, Method and Replication and critique. Close wording: no 7-word run shared with the abstract. One quote, under 15 words."
  fixes:
    - "Thesis and Use line now state plainly that the withdrawn preprint must not be cited as support for any claim (before, the ban covered only the no-extra-views claim)."
    - "'The replacement is' narrowed to 'the likely successor', with the reason: the withdrawal notice names no successor and the PNAS paper does not cite the preprint."
---
## Thesis
On Twitter, posts linking to lower-quality news sites drew more shares and likes than posts linking to higher-quality sites, but they were not seen by more users. The authors withdrew this preprint on 12 August 2024. It must not be cited as support for any claim. A later paper by the same authors reports a different view result.

## Method
Two samples, as described in the abstract. First, 23,885 Twitter users drawn at random, with more than 2 million of their posts. Second, every news URL posted on Twitter during a 9-day window. News quality was measured by domain. Outcomes were shares, likes and the number of users who viewed each post.

Sources opened on 2026-12-13. Record: Crossref, https://api.crossref.org/works/10.31234/osf.io/g2ewb (posted content, Center for Open Science, 19 March 2024, CC0). Abstract: OpenAlex, https://api.openalex.org/works/doi:10.31234/osf.io/g2ewb (is_retracted false). Status: the OSF API record (verified_via) shows the preprint was withdrawn on 12 August 2024, version 1 only, with the justification that "a completely new version will be written". The file download (https://osf.io/g2ewb/download) now returns an HTTP 410 message saying the content was deleted. The full text could not be read. All findings below come from the abstract.

## Key findings
From the abstract only.
- Lower-quality links drew significantly more shares and likes than higher-quality links.
- How many users saw a post did not differ significantly between lower- and higher-quality links.
- Higher-quality news received far more total engagement and views across all posts.
- The authors suggested the gap between engagement and views might arise because the people sharing lower-quality links sit in closed networks and have more bot followers.

## Replication and critique
Withdrawn by the authors on 12 August 2024 (OSF API). OpenAlex does not flag it as retracted, because a preprint withdrawal is not a journal retraction. The likely successor is [[mosleh-2025-news-quality-seven-platforms]], same three authors, published in PNAS in October 2025. This link is inferred from authors, topic and timing: the withdrawal notice names no successor, and the PNAS paper does not cite this preprint. That paper reports, within user on X, that lower-quality posts did get more impressions, with a slope about a fifth of the engagement slope (b = -0.003, p < 0.001). So the headline claim here, that views did not rise, was not carried forward; the later paper finds more views, but far fewer than the engagement gap would suggest. The two analyses differ (the later one uses user fixed effects and a January 2024 sample), so the two results are not a like-for-like contradiction, but only the later one is peer reviewed and still stands.

Use: this is a withdrawn preprint. Do not cite it as support for any claim, including the claim of more engagement without more views. Mention it only as history of the later paper. Count it with the PNAS paper as one source (independence_group mosleh-rand-news-quality).

## What it changes in the map
Little, on its own. Its value is as a warning: the engagement-versus-reach distinction matters, and the reach result moved when the analysis changed. Any frontier file that leans on the no-extra-viewers result should switch to the weaker, peer-reviewed statement in the PNAS paper.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[hypothesis-fact-check-selection-spread-gap]]`; other notes: `[[mosleh-2025-news-quality-seven-platforms]]`.

[[misinformation-spread]]. Cite [[mosleh-2025-news-quality-seven-platforms]] instead.
