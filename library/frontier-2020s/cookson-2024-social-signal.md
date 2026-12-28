---
id: cookson-2024-social-signal
type: source-note
title: "The social signal"
authors: ["Cookson, J. Anthony", "Lu, Runjing", "Mullins, William", "Niessner, Marina"]
year: 2024
venue: "Journal of Financial Economics, 158, 103870"
doi_or_url: 10.1016/j.jfineco.2024.103870
verified: true
verified_via: https://api.crossref.org/works/10.1016/j.jfineco.2024.103870
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref record re-opened (JFE 158, 103870, August 2024, four authors, preprint link). Working paper of 10 May 2023 re-opened in full at runi.ac.il and the published-layout copy at the GitHub URL: section 4.2.2, Tables 8 and 9, Appendix A12 and A16, footnotes 7 and 22; 12.5, 11.1 and 10.3 bps, 6,200, 13,000, 4,300, 17,000, 8,040, 8,180 and -0.096 at the 10% level all match. IDEAS abstract statements match. The footnote-7 conflict is stated fairly. Wording is the note's own."
redteam_round3:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 3, part A (seed 20261219), from scratch"
  checked:
    - "Crossref re-opened: JFE 158, article 103870, issued August 2024, four authors, has-preprint SSRN 10.2139/ssrn.4241505, no update-to or updated-by. OpenAlex W4399316383: is_retracted false, 182 citing works."
    - "Working paper of May 2023 (runi.ac.il PDF) and the published-layout copy re-opened and searched: section 4.2.2, Table 8 (WP) and Table 9 (published) columns 1, 3 and 4; 12.5, 11.1 and 10.3 bps; 6,200, 13,000, 4,300, 17,000, 8,040 and 8,180; -0.096 in Appendix Table A12 at the 10% level against footnote 7; Appendix A16 and footnote 22 in the published version; WP Table 9 short-squeeze split. All match. Published abstract claims match the article's first page."
    - "Critique and replication search: OpenAlex cites:W4399316383 with comment, reply, critique, replication, GameStop, newcomer, new users, informativeness and meme stock in the title. Nearest finds are other return-predictability papers (anonymity natural experiment 2026, meme-stock sentiment 2026, REIT sentiment 2025); none re-tests the new-user split. Akimitsu and Hounyo 2026 confirmed at Crossref."
  fixes:
    - "Key findings shared a 7-word run with the published abstract, in the sentence on the first principal component of sentiment; reworded."
    - "Replication and critique gave the Bradley et al. horizon as 20-day returns; the Bradley working paper (russelljame.com, opened) uses 5 and 21 trading days, as the bradley-2024 note records. Corrected."
librarian_twin_r4: {date: 2026-12-27, changed: "deps line now lists the files that cite the note; body unchanged"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Diff against HEAD: only the deps line and the status fields changed. The line equals a grep of map, ledger, cases, mind, frontier, synthesis, exams, methods and applications for links to the note and its slug in source lists. OpenAlex record opened: title, authors, volume and article number match, not retracted. Findings not re-read; no finding changed.", verdict: pass}
---
## Thesis
Attention to a stock looks much the same on Twitter, StockTwits and Seeking Alpha, but sentiment does not. The platforms differ because their users and their design differ. After the January 2021 GameStop episode, the next-day return signal in social media sentiment vanished, and on StockTwits the loss sat in users who had joined since January 2020.

## Method
Firm-day panel, 2012 to 2021, of message counts (attention) and message tone (sentiment) from the three platforms. The authors extract principal components of attention and sentiment across platforms and relate them to next-day abnormal returns, with controls for firm disclosures and news. They use two events to separate user mix from platform design: a StockTwits character-limit change, and the GameStop short squeeze. For the squeeze they compare 11 months before and after, leaving out January 2021, and split StockTwits messages by the date each user joined.

Sources opened:
- Crossref record (above): title, four authors, volume 158, article 103870, August 2024; it links the SSRN working paper 10.2139/ssrn.4241505 as the preprint.
- Published abstract: IDEAS/RePEc, https://ideas.repec.org/a/eee/jfinec/v158y2024ics0304405x2400093x.html
- Working paper, version of 10 May 2023, full text: https://runi.ac.il/media/bolmq0ci/the-social-signal.pdf (SSRN itself returned 403 to this client).
- Published article text, journal layout: https://tony91782.github.io/hkust-ai-and-workflows/demos/Social%20Signal%20Demo/the_social_signal.pdf (a copy on a personal GitHub page; used only to check where the result sits in the published version).

## Key findings
From the abstract (IDEAS):
- Attention is highly correlated across the three platforms; sentiment is not. The leading common component of sentiment adds little beyond what each platform's own sentiment explains.
- Differences across platforms trace to who posts (professionals versus novices) and to design, such as character limits.
- Sentiment predicts higher next-day returns; attention predicts lower next-day returns.

GameStop and new users. The published abstract does not mention this result. It is in the body of both versions.
- Working paper (May 2023), section 4.2.2, Table 8: after the squeeze, the next-day return linked to one standard deviation of cross-platform sentiment fell by 12.5 basis points. That cancels the 11.1 basis points the same shift in sentiment carried before the squeeze.
- Same section, StockTwits split at 1 January 2020: for users who joined after that date, the signal fell by 10.3 basis points per standard deviation of sentiment (Table 8, column 3). For established users it did not change (column 4). The introduction says the same.
- Same section: monthly posts mentioning a short squeeze rose from about 6,200 to nearly 13,000. Among new users they rose from about 4,300 to over 17,000; among established users from 8,040 to 8,180.
- Same section, difference-in-differences with new users as the treated group (Appendix Table A12): the triple interaction is -0.096 and significant only at the 10% level. Footnote 7 of the same version calls the new-versus-established difference statistically significant. The two statements in the working paper do not agree.
- Same section, Table 9: the loss of signal is concentrated in heavily shorted stocks and in stocks with many short-squeeze mentions.
- Published version: the same split is in section 4.2.2, Table 9 columns 3 and 4, with the 12.5, 11.1 and 10.3 basis-point figures unchanged. Footnote 22 adds that the established users' post-squeeze sentiment coefficient is not significant on its own but in line with earlier years. The difference-in-differences moves to Appendix Table A16 and is again described as significant only at the 10% level.

## Replication and critique
- No retraction (OpenAlex is_retracted false; no update notice on Crossref). No independent replication found in an OpenAlex search of citing works (182 citing records, 2026-12-13).
- The split by join date is a sample split, not an experiment. New users differ from established users in more than tenure, for example in interest in short squeezes, which the authors show.
- The formal test that new and established users changed by different amounts is weak: 10% level in both versions.
- Next-day sentiment on one platform is not the same outcome as 5-day and 21-day returns after Wallstreetbets research posts in [[bradley-2024-wallstreetbets-research]]. Both papers point to newcomers, from different teams and data.
- On Seeking Alpha outside any surge, [[jin-2026-learning-digital-crowd]] finds the return signal comes from newer users, which runs the other way on tenure.
- Lead for later work, not read beyond the abstract: Akimitsu and Hounyo 2026 (SSRN doi 10.2139/ssrn.7682885) model sentiment reliability as a function of contributor mix.

## What it changes in the map
It is a direct test of the idea that a surge of newcomers dilutes a forum's signal. On StockTwits after GameStop, the answer is yes for daily sentiment, with a weak formal difference test. It also warns that platform results on sentiment may not transfer across platforms, while attention results may. Describes evidence; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[attention-driven-trading]]`, `[[finfluencers]]`, `[[meme-stocks]]`, `[[sentiment-measures]]`; claims: `[[investor-sentiment-predicts-returns]]`, `[[retail-attention-herds-predict-poor-returns]]`; cases: `[[gamestop-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-forum-fame-dilutes-signal]]`, `[[review]]`; other notes: `[[bradley-2024-wallstreetbets-research]]`, `[[jin-2026-learning-digital-crowd]]`.
