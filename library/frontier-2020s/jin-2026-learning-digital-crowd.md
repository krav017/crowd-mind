---
id: jin-2026-learning-digital-crowd
type: source-note
title: "Learning in the Digital Crowd? The Evolution of User Behavior on Financial Social Media"
authors: ["Jin, Hengda", "Kartapanis, Antonis", "Twedt, Brady J."]
year: 2026
venue: "SSRN working paper"
doi_or_url: 10.2139/ssrn.6804820
verified: true
verified_via: https://api.crossref.org/works/10.2139/ssrn.6804820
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
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref record re-opened: title, three authors, 2026, SSRN; abstract read in the record. Every finding matches the abstract; no numbers claimed beyond it, and the note says so. Survivorship caveat fair."
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "work/gate5/sweep-r6-g4.md F4-1 twin (Requests): one line pointing to the Dim tenure result."
  opened:
    - "The open Cambridge PDF of dim-2025-social-media-analysts-skill (HTTP 200): Table 4 Panel B, p. 3094; p. 3095; Table A1, p. 3112. The Jin full text was not re-tried (SSRN returned 403 on 2026-12-13 and to sweep g4)."
  changes:
    - "Replication and critique: the Dim bullet now adds Dim's tenure result and its limits. Nothing about Jin itself changed."
    - "status verified to draft; reviewer_agent cleared."
  not_confirmed:
    - "Whether Jin's engagement measure is comparable to Dim's activity span: the Jin full text is unread."
  wording_check: "Script check of the new sentence against the Dim PDF text: no run of 7 or more words shared."
review_r6sign:
  date: '2026-12-20'
  verdict: pass
  reviewer: skeptic
  scope: librarian_fix_l5 (one sentence on the Dim tenure result)
  opened:
  - 'https://api.crossref.org/works/10.2139/ssrn.6804820 (HTTP 200): title, Jin, Kartapanis, Twedt, 2026, abstract present.'
  - 'https://api.openalex.org/works/doi:10.2139/ssrn.6804820 (HTTP 200): same title, authors and year; is_retracted false.'
  - 'The open Cambridge PDF of dim-2025-social-media-analysts-skill (HTTP 200): Table 4 Panel B p. 3094, p. 3095, Table A1 p. 3112.'
  checked:
  - 'New sentence: above-median SA Experience authors high type 8.37% against 20.23% below (rounded to 8% and 20%), Table 4 p. 3094; measure is years between first and last publication (Table A1); computed over the whole sample. Direction agrees with the Jin abstract (return signal in newer users). The sentence limits the match to direction.'
  - Jin full text not opened (SSRN not retried); nothing about Jin changed.
  - 'Own words: no run of 7 or more words shared with the Dim PDF or the Jin abstract.'
  - 'evidence_type primary-study, access open, independence_group empty: right.'
---
## Thesis
On a financial forum, staying longer does not make users better contributors. On Seeking Alpha, users who engage more write more negative, more confrontational and less informative comments, and the return signal in comment sentiment comes from the newer users.

## Method
Panel of millions of Seeking Alpha comments over two decades, following each user over time and relating behaviour to cumulative engagement with the platform. Outcomes include tone, confrontation, informativeness, the participation of new users, and whether aggregate comment sentiment predicts future returns. Only the abstract was read, in the Crossref record above; OpenAlex (https://api.openalex.org/works/doi:10.2139/ssrn.6804820) confirms title, authors and year. The SSRN page returned 403 to this client, so the full text, sample counts and effect sizes were not read.

## Key findings
From the abstract only:
- A small subset of users writes most of the content.
- More sustained engagement goes with more negative, more confrontational and less informative comments.
- The pattern is weaker for more sophisticated users and for users who engage with higher-quality content.
- Disruptive behaviour discourages new users from taking part.
- Aggregate comment sentiment predicts future returns, but the relation comes entirely from relatively newer users and declines steadily as engagement rises.
- Counts, horizons and effect sizes: not verified.

## Replication and critique
- Working paper, not peer reviewed. No retraction notice; no citing works in OpenAlex as of 2026-12-13.
- Observational. Users who stay long may differ from those who leave (survivorship), so "engagement changes behaviour" and "a certain kind of user stays" are both open readings from the abstract alone.
- It covers comments, not the long-form articles studied in [[dim-2025-social-media-analysts-skill]] on the same platform. Dim reports a result in the same direction for article authors: those above the median for years active on Seeking Alpha were less often in the high-skill group (8% against 20%; Table 4, p. 3094). That is a whole-sample association with a different measure (span between first and last article), so it agrees with this paper in direction only.
- It runs against a simple tenure reading of [[cookson-2024-social-signal]] and [[bradley-2024-wallstreetbets-research]], where the post-GameStop loss of signal was linked to newcomers. The settings differ: no single surge of new users here, comments rather than posts or research reports.

## What it changes in the map
Newcomers are not always the noise. Outside a surge, veterans' commentary can be the weaker signal. Any claim that forum fame dilutes signal through newcomers must explain this result. Describes evidence; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[finfluencers]]`, `[[meme-stocks]]`; cases: `[[gamestop-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-forum-fame-dilutes-signal]]`, `[[review]]`; other notes: `[[bradley-2024-wallstreetbets-research]]`, `[[cookson-2024-social-signal]]`.

Earlier plan: Counter-evidence for frontier file hypothesis-forum-fame-dilutes-signal.
