---
id: bradley-2024-wallstreetbets-research
type: source-note
title: "Place Your Bets? The Value of Investment Research on Reddit's Wallstreetbets"
authors: ["Bradley, Daniel", "Hanousek, Jan", "Jame, Russell", "Xiao, Zicheng"]
year: 2024
venue: "The Review of Financial Studies, 37(5), 1409-1459"
doi_or_url: 10.1093/rfs/hhad098
verified: true
verified_via: https://api.crossref.org/works/10.1093/rfs/hhad098
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
previous_review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
  librarian_change: "2026-12-13: Table IA.6 new-versus-existing contributor test added from the October 2023 working paper and appendix; status lowered from verified to reviewed until the skeptic re-checks the added text."
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Re-check of the librarian's 2026-12-13 addition. Internet appendix (russelljame.com, April 2023 file) re-opened: 93.5% of post-squeeze reports from contributors with no earlier report; Table IA.6 Net DD x Post Existing Contributor 4.99% (t = 0.94) with GME and AMC, 0.13% (t = 0.08) without, Ret [1,21]; Net DD x Post t = -2.64 and -2.35; appendix text blames the small sample. Working paper of October 2023 footnote 22 re-read; matches. Crossref record (RFS 37(5), 1409-1459) re-opened. Wording is the note's own."
librarian_fix:
  date: 2026-12-14
  agent: librarian
  reason: "Added sample counts from the October 2023 working paper (russelljame.com/wsb_10_19_23.pdf, re-opened 2026-12-14) with printed pages: forum users p. 8, Pushshift scrape and footnote 11 gap p. 9, Table 1 counts p. 50. Corrected the brief: 23,659 is the Seeking Alpha comparison sample, not WSB. Status set to draft for skeptic re-check."
review_gate5_recheck:
  verdict: pass
  date: 2026-12-19
  reviewer: skeptic
  scope: "Full skeptic check from scratch on the version of this note that carries the sample counts. The 2026-12-13 review blocks above do not cover those counts."
  checks:
    - "Sources opened 2026-12-19: Crossref (verified_via: four authors, RFS 37(5), 1409-1459, no update-to, updated-by or relation); OpenAlex W4390043602 (is_retracted false; abstract read); the October 2023 working paper at https://www.russelljame.com/wsb_10_19_23.pdf (65 pages; printed page = PDF page minus 1) and the internet appendix at https://www.russelljame.com/wsb_appendix_4_14_23.pdf (24 pages), both read as text."
    - "p. 8: about 500,000 users in July 2018 and 10.7 million in June 2021. pp. 8-9: the two periods and the dropped event day, 13 January 2021. p. 9: Pushshift scrape; footnote 11 says reports are missing from 13 April to 4 August 2020, with a Reddit API problem as the likely cause. All confirmed."
    - "p. 10 and Table 1 Panel A (p. 50): 5,015 reports on 906 firms (3,782 firm-days); 2,443 before and 2,572 after; buys 81% and 95%; GameStop or AMC 4.18% and 19.60%; 1.32 reports per contributor. Confirmed."
    - "Table 1 Panel C (p. 50) and p. 12: 23,659 Seeking Alpha reports, 19,902 before and 3,757 after, 85% buys, 10.98 per contributor. Confirmed: 23,659 is the Seeking Alpha comparison sample, not a Wallstreetbets count."
    - "Footnote 22 (p. 24) and appendix Table IA.6: 93.5%; 4.99% (t = 0.94) and 0.13% (t = 0.08); -2.64 and -2.35; 21-day returns; small-sample remark. Confirmed."
    - "Abstract statements in Key findings re-checked against the OpenAlex abstract: supported."
    - "Critique search: titles of all 140 OpenAlex citing works (cites:W4390043602) screened for comment, reply, correction, replication and critique; none found."
    - "evidence_type primary-study is right. independence_group empty is right: no other library note uses this report sample."
    - "Copying: the only run of seven words shared with the working paper was a table label naming the appendix table; reworded. No quotation."
    - "Not checked: the published article's own tables. All counts are working-paper figures, and the note says so."
  fixes:
    - "One table label shared seven words with the working paper; reworded. No change to any number or finding."
---
## Thesis
The forum was not always a mob. Research posts on Wallstreetbets predicted returns before the GameStop squeeze and stopped doing so after it.

## Method
Archival study of "due diligence" recommendation posts on Reddit's Wallstreetbets, split into the periods before and after the GameStop squeeze. The authors test whether recommendations predict stock returns and cash-flow news, classify what the reports emphasise, and measure how informative retail trades are after a report. Bibliographic record opened on Crossref; abstract opened via OpenAlex. Published online in December 2023, in print in 2024.

## Key findings
- Before the squeeze, recommendations significantly predicted returns and cash-flow news.
- After the squeeze, that predictive power disappeared.
- After the squeeze, a much larger share of reports pushed price pressure or attention-grabbing stocks. The loss of information value was concentrated in those reports.
- Retail trades following a report were informative before the squeeze and not after.
The abstract gives no effect sizes.

New versus existing contributors (added 2026-12-13). Source: working paper dated October 2023, footnote 22, at https://www.russelljame.com/wsb_10_19_23.pdf, and the internet appendix's Table IA.6, on the same site, https://www.russelljame.com/wsb_appendix_4_14_23.pdf (file name dated April 2023; it carries the paper's earlier title). Both opened 2026-12-13.
- The appendix text says 93.5% of post-squeeze reports came from contributors with no report before the squeeze.
- Table IA.6 adds a term for post-squeeze reports by existing contributors. The point estimates favour existing contributors: 4.99% (t = 0.94) with GameStop and AMC included, and 0.13% (t = 0.08) without them, on 21-day returns. The second is close to zero. Neither is statistically significant. The general post-squeeze decline stays significant (t = -2.64 and -2.35). These are working-paper tables; whether the published article keeps them was not checked.
- Footnote 22 sums it up: existing contributors look more informative after the squeeze, but the difference is not reliable. The appendix text points to the small number of post-squeeze reports by existing contributors.
- Footnote 22 also cites the StockTwits result now in [[cookson-2024-social-signal]].

Sample counts (added 2026-12-14). Source: the same October 2023 working paper, https://www.russelljame.com/wsb_10_19_23.pdf (65 PDF pages), re-opened 2026-12-14. Pages are the printed page numbers. These are working-paper figures; whether the published article keeps them was not checked.
- Forum size: Wallstreetbets grew from about 500,000 users in July 2018 to 10.7 million in June 2021, with a jump during the GameStop squeeze (p. 8, describing Figure 1).
- Window: all posts from July 2018 to June 2021, scraped with the Pushshift API (p. 9). Pre-squeeze runs from July 2018 to 12 January 2021; post-squeeze from 14 January 2021 to June 2021; the event day, 13 January 2021, is dropped (pp. 8-9; Table 1 caption, p. 50).
- Due-diligence reports (Table 1 Panel A, p. 50): 5,015 in all, on 906 firms; 2,443 before the squeeze and 2,572 after. Buy calls were 81% of reports before and 95% after. Reports on GameStop or AMC were 4.18% before and 19.60% after. The average contributor wrote 1.32 reports (p. 10).
- Seeking Alpha comparison (Table 1 Panel C, p. 50; p. 12): 23,659 reports over the same window, 19,902 before and 3,757 after; 85% buys; 10.98 reports per contributor. This 23,659 is the comparison sample, not a Wallstreetbets count.
- Gap: footnote 11 (p. 9) says due-diligence reports are missing from 13 April to 4 August 2020, which the authors put down to a likely problem with Reddit's API. About four months of the pre-squeeze window therefore have no reports.

## Replication and critique
No retraction (OpenAlex; no update notice on Crossref). No independent replication was found. The before-and-after split is not an experiment. The forum grew enormously around the event, so a change in who posts, and a change in market conditions, are both live alternatives to a change in culture. The paper's own test of who posts (Table IA.6, above) is inconclusive: the point estimates lean toward newcomers carrying the decline, with too few veteran reports to tell. On StockTwits, [[cookson-2024-social-signal]] found the loss sat in new users; on Seeking Alpha outside a surge, [[jin-2026-learning-digital-crowd]] found newer users carried the signal. The study covers one forum and one post type. The pre-squeeze sample has a data hole of about four months in 2020 (footnote 11, above), and the post-squeeze period is only about five months long, so the two periods differ in length and in market conditions. It fits the broader mixed record on social-media stock opinions: [[chen-2014-stock-opinions-social-media]] found such opinions informative, while [[kakhbod-2023-finfluencers]] found most influencer advice harmful.

## What it changes in the map
It cuts against both simple stories. Crowd research can carry real information, and a viral episode can destroy it by pulling in attention-seekers. For the meme-stock card it marks a regime change in forum quality at the moment of fame. Descriptive; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[finfluencers]]`, `[[meme-stocks]]`; cases: `[[gamestop-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-finfluencer-audience-ignores-accuracy]]`, `[[hypothesis-forum-fame-dilutes-signal]]`, `[[review]]`; other notes: `[[chen-2014-stock-opinions-social-media]]`, `[[cookson-2024-social-signal]]`, `[[desiderio-2025-gamestop-collective-action]]`, `[[jin-2026-learning-digital-crowd]]`, `[[kakhbod-2023-finfluencers]]`, `[[lucchini-2022-reddit-committed-minorities]]`, `[[pedersen-2022-game-on]]`.

Meme stocks. Finfluencers. Wisdom of crowds in markets.
