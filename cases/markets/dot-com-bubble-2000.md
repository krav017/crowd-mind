---
id: dot-com-bubble-2000
type: case
title: "Dot-com bubble, 1995-2000"
domain: markets
event_date: 2000
mechanisms: [limits-to-arbitrage, market-reflexivity, institutional-herding, positioning-and-crowding, noise-traders]
sources: [griffin-2011-tech-bubble, brunnermeier-2004-hedge-funds-bubble, ofek-2003-dotcom-mania, lamont-2003-carve-outs, battalio-2006-options-bubble, pastor-2006-nasdaq-bubble, phillips-2011-explosive-behavior, greenwood-2019-bubbles-for-fama, shiller-2015-irrational-exuberance, shleifer-1997-limits-of-arbitrage, delong-1990-positive-feedback-trading, fama-2014-two-pillars, sec-2003-global-research-settlement, goetzmann-2026-bubbles-booms-crashes]
procedure: 2
status: verified
author_agent: analyst
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read in full: no Timeline bullet and no who-moved-first claim changed; the changes are the third foreseeable bullet, the wide searched list and the source list. The bullet, sentence by sentence, against the goetzmann-2026 note and the abstract opened today at api.openalex.org/works/doi:10.3386/w34903: the 2019 findings repeated out of sample on 1871 to 1938 industry data without being named; booms no reliable predictor of crashes, higher volatility with large gains and large losses both likelier; how the two fit is not stated; no count or rate; working paper, abstract only, both halves given, neither a confirmation nor a refutation of the 2019 crash finding. The 2019 abstracts re-opened (OpenAlex w23191 and the journal abstract at EconPapers): substantially higher crash probability after sharp industry run-ups. Both papers postdate 2000 (2019 and 2026). Wide list: the 2026 abstract gives no Nasdaq level or day, fall size, offering count, first-day return, failure count, margin debt or analyst-research measure; the list now names all 14 sources. Procedure 2, although the bullets are unchanged: 13 timeline entries and 7 who-moved-first claims checked at their locations, 0 fixed. Re-opened today at OpenAlex: Griffin, Brunnermeier and Nagel, Ofek and Richardson, Lamont and Thaler, Battalio and Schultz, Phillips, Shleifer and Vishny, De Long and the Pastor and Veronesi working-paper abstract, none retracted; the Nobel Foundation PDF of Fama, pp. 375-377 (1518, 3191 on 1 September 2000, 1739 on 11 March 2003, about 15 percent, 648 against 618, the five largest declines); the Shiller record at Crossref. NOT re-opened by me: the sec.gov release returned 403 to one request; the 28 April 2003 bullet is unchanged and matches the library note. One outside test of the 2019 study: library grep finds only the 2026 note. Grade labels equal today's cards and claims. No stale no-note line about any of the 14 papers. wording_check --offline --cross: 0 prose hits; by eye against the 2026 abstract, no run of 7 words.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [goetzmann-2026-bubbles-booms-crashes], changed: "the foreseeable line on run-ups cites the 2026 working paper at its abstract, with both of its statements, its weight and the fact that neither paper existed in 2000; the wide searched list gains that abstract; the source list names it"}
carryback_p8: {date: 2026-12-27, added: [sec-2003-global-research-settlement], thin_lines_changed: 3, changed: "two lines corrected: an official record of the episode is held (research settlement, 2003), and the 2026 working paper on run-ups is given with both halves."}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7. Ofek and Richardson and Goetzmann, Manninen and Tyler abstracts opened today and match. The sec.gov settlement release returned 403: NOT re-opened by me; the 28 April 2003 bullet, rival 5 and the official-record paragraph match the library note sec-2003-global-research-settlement, whose own review read the page. Fixed in place: the release does not say which investors bought, so 'it agrees that professionals were at the centre' now says what the two accounts share.", verdict: minor}
skeptic_recheck_p8: {date: 2026-12-26, checked: "Diff against ebc3b01 read in full: 1 Timeline sentence and 2 who-moved-first sentences changed. Each compared with the old sentence and with the cached OpenAlex abstracts. Griffin: 1997 to March 2000, the rise of more than five-fold, institutions buying more of the new supply than individuals, hedge funds as the most aggressive, mutual funds and independent advisors as the largest source of capital once flows are netted out, and the broad institutional sell-off at the March 2000 reversal. Brunnermeier and Nagel: hedge funds cut positions in stocks about to fall. The order of who moved is unchanged, both abstract locators stay in order, and the own-wording row adds no detail (the triage's in price is left out). Grade labels equal the linked files today. wording_check --offline --cross: 1 hit, a return figure with its statistical name in an unchanged sentence, classed fact-string in the triage.", verdict: pass}
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Re-fetched at OpenAlex the abstracts of Griffin, Brunnermeier and Nagel, Ofek and Richardson, Lamont and Thaler, Battalio and Schultz, Phillips and colleagues, Shleifer and Vishny, De Long and colleagues, and the NBER working-paper abstract of Pastor and Veronesi (OpenAlex W3124955548). Re-opened the Greenwood abstract at EconPapers and the Shiller record at Open Library (first publication year 2000; the month is not in the record, and the case says it comes from the note). Re-opened Fama's Nobel Foundation PDF: 1518, 3191, 1739, about 15%, 648 against 618 and the 3 December 1996 lunch are on printed pp. 376-377; the five largest declines and the August 2000 to September 2002 exception are on p. 376; no reliable evidence that declines are predictable and the selection point are on p. 375."
    - "Card grades match: limits-to-arbitrage, market-reflexivity, institutional-herding, positioning-and-crowding and noise-traders are verified cards graded contested; ledger claims bubbles-are-identifiable-in-advance, institutional-herding-is-modest and limits-to-arbitrage-let-mispricing-persist are verified and graded contested."
    - "Rivals include common signal and selection. No retraction flag at OpenAlex for any of the ten DOIs fetched. Counter-evidence (Battalio against the short-sale story; Fama and Pastor against the bubble reading) is stated fairly. No wording close to a source; no trading advice; no private individuals profiled."
  fixes:
    - "Header: Shiller's book is checked at the record only, not the abstract."
    - "Timeline absence paragraph: 'a measured size of the decline' narrowed to the Nasdaq or technology-sector fall, because Fama p. 377 gives whole-market index values."
    - "Who moved first: 'the library notes record no paper that does' now names the three notes searched in its searched list."
    - "Positioning-and-crowding: 'The abstracts read for this case' narrowed to the three abstracts in its searched list."
    - "Noise-traders: 'so optimists set the price' marked as the model's logic, not a finding in the Ofek abstract."
    - "Rival 1: 'institutions supplied most of the buying' corrected to the abstract's statement that institutions bought more of the new technology supply than individuals."
    - "Rival 2: 'a young firm's future profit growth' corrected to the abstract's 'average future profitability'."
    - "Unpredictable: 'more than three years of gains' now attributed to Fama's dates on p. 377."
    - "Unpredictable: 'None of the sources read for this case' narrowed to the sources in its searched list."
  notes:
    - "2026-12-13 converted to case procedure 2 by analyst: re-opened the OpenAlex abstracts of Griffin, Brunnermeier and Nagel, Ofek and Richardson, Lamont and Thaler, Battalio and Schultz, Phillips and colleagues, Shleifer and Vishny, and De Long and colleagues; re-opened the bubble section of Fama's lecture in the Nobel Foundation copy (pp. 375-377 of that copy); checked the Shiller book at Crossref (2015 edition) and Open Library (first publication year 2000). Every Timeline bullet and Who-moved-first claim now carries a locator. The December 1996 rows now say who reports what: the Phillips abstract names Greenspan's remark; Fama reports that Shiller's own website says he warned Greenspan at a 3 December 1996 lunch, two days before the speech. Fama's index is now named as the CRSP value-weight wealth index with dividends, with its dates (3 December 1996, 1 September 2000, 11 March 2003). The March 2000 book row is narrowed: the month comes from the library note, not an opened record; the book's text was not opened. Added Fama's dating of the 2000-2002 fall as one of the five largest declines. Who moved first: the motive sentence now reports the authors' own model reading instead of saying the motive is unsourced; 'individuals moved last' narrowed to what the Griffin abstract says. Five absence claims narrowed with searched lists, and the Phillips abstract's epigraph quoting Krueger on 8 trillion dollars is reported as a quotation, not a measurement. Added Strongest counter-account: Fama's lecture as the strongest scholarly rival, with Pastor and Veronesi on valuation. No official inquiry account exists in the library; a primary record of Greenspan's December 1996 speech is requested from the librarian."
    - "2026-12-13 procedure 2 strict audit: 12 timeline entries and 8 who-moved-first claims checked at their locations; 9 fixed in place; verdict minor"
analyst_fix_p8:
  date: '2026-12-26'
  agent: analyst
  triage: 'work/cross-triage-cases.md, rows classed reword (phase 8, step 2, item R5).'
  changes:
  - 'Frontmatter: status verified to draft; reviewer_agent cleared; last_checked 2026-12-26.'
  - 'R5 line 42, Timeline, 1997 to March 2000: reworded; more than five-fold and the abstract locator kept.'
  - 'R5 line 56, Who moved first, way up: reworded; dates, the three investor types, net of flows and the abstract locator kept.'
  - 'R5 line 58, Who moved first, way down, first candidate: reworded; both abstract locators kept in order.'
  run_check: 'tools/wording_check.py --offline --cross --paths cases applications run after the edits; see work/fix-analyst-2-handoffs.md for what remains.'
---
## Timeline

Page numbers for [[fama-2014-two-pillars]] are those printed in the Nobel Foundation copy of the lecture (the copy the library note records as read), not the journal pages. All other sources were read at the abstract only, with two exceptions: [[shiller-2015-irrational-exuberance]] was checked at the catalogue record only, and [[sec-2003-global-research-settlement]] is a press release read by the librarian. The page refused this case's own request on 2026-12-27 (HTTP 403), so it is cited from the library note.

- Mid-1995. A recursive test for explosive prices, run years later, dates the start of explosive behaviour in the Nasdaq index to mid-1995 ([[phillips-2011-explosive-behavior]], abstract).
- 3 to 5 December 1996. The Phillips abstract places Alan Greenspan's irrational-exuberance remark in December 1996 ([[phillips-2011-explosive-behavior]], abstract). Fama reports that Shiller's own website says Shiller warned Greenspan at a lunch on 3 December 1996 that stock prices were irrationally high, and that the speech followed two days later ([[fama-2014-two-pillars]], pp. 376-377).
- 3 December 1996. Per Fama, the CRSP index of US stock market wealth, with dividends reinvested, stood at 1518 ([[fama-2014-two-pillars]], p. 377).
- 1997 to March 2000. Per the Griffin abstract, technology stocks went up more than five-fold, and institutions took up more of the new supply of technology shares than individuals did ([[griffin-2011-tech-bubble]], abstract).
- 1998 to 2000. In the Lamont and Thaler sample of US technology carve-outs, the parent's share price was below the value of the subsidiary shares each parent share was due to receive; 3Com and Palm is the named example ([[lamont-2003-carve-outs]], abstract).
- 1999 to 2000. Per the Battalio and Schultz abstract, at the peak of the internet boom, prices implied by options almost never diverged from stock prices, and the public could short internet stocks cheaply through options ([[battalio-2006-options-bubble]], abstract).
- 2000. The first edition of Shiller's Irrational Exuberance appears ([[shiller-2015-irrational-exuberance]], record). The library note gives March 2000 and says the book argued US stocks were overvalued; the month and the summary come from the note, not from an opened copy of the book.
- March 2000. Per the Griffin abstract, technology stocks reverse; institutions sell broadly while individuals, above all discount brokerage clients, speed up their buying ([[griffin-2011-tech-bubble]], abstract).
- 1 September 2000. Per Fama, the CRSP wealth index peaks at 3191 ([[fama-2014-two-pillars]], p. 377).
- August 2000 to September 2002. Fama lists this as one of the five largest declines in his month-end chart of US stock market wealth since 1925 ([[fama-2014-two-pillars]], p. 376).
- 11 March 2003. Per Fama, the CRSP wealth index bottoms at 1739, about 15% above its 3 December 1996 level; on prices alone, without dividends, it was also higher (648 against 618) ([[fama-2014-two-pillars]], p. 377).
- After the lockups. Per the Ofek and Richardson abstract, once lockups expired, long-run excess returns on internet stocks fell to an average of minus 33% at the lowest ([[ofek-2003-dotcom-mania]], abstract).
- 28 April 2003. The US Securities and Exchange Commission announces that ten large investment firms settle charges over research swayed by their banking business, without admitting or denying them. Per the release, the conduct ran from about mid-1999 to mid-2001 or later, three firms were charged with fraudulent research reports, and the payments total about 1.4 billion US dollars ([[sec-2003-global-research-settlement]], press release, as recorded in the library note).

The sources read for this case do not give the Nasdaq peak level and day, a measured size of the Nasdaq or technology-sector fall (Fama's index values on p. 377 are for the whole US market), counts of public offerings, first-day returns, firm failures, margin debt, or any measure of how far conflicted analyst research moved prices. The Phillips abstract field carries an epigraph quoting Alan Krueger (2005) that internet stocks created and destroyed 8 trillion US dollars of wealth; that is a quotation, not a measurement by the authors, and this case does not use it as one (searched: [[griffin-2011-tech-bubble]], abstract; [[brunnermeier-2004-hedge-funds-bubble]], abstract; [[ofek-2003-dotcom-mania]], abstract; [[lamont-2003-carve-outs]], abstract; [[battalio-2006-options-bubble]], abstract; [[pastor-2006-nasdaq-bubble]], NBER working-paper abstract; [[phillips-2011-explosive-behavior]], abstract; [[greenwood-2019-bubbles-for-fama]], abstract; [[goetzmann-2026-bubbles-booms-crashes]], abstract; [[fama-2014-two-pillars]], pp. 375-377; [[shiller-2015-irrational-exuberance]], record only; [[shleifer-1997-limits-of-arbitrage]], abstract; [[delong-1990-positive-feedback-trading]], abstract; [[sec-2003-global-research-settlement]], press release, as recorded in the library note).

## Who moved first

On the way up, institutions. Per the Griffin abstract, from 1997 to March 2000 institutions took up more of the new supply of technology shares than individuals did; among institutions hedge funds bought hardest, while the most capital, net of flows, came from mutual funds and independent investment advisors ([[griffin-2011-tech-bubble]], abstract). Per the Brunnermeier and Nagel abstract, hedge funds were heavily invested in technology stocks rather than leaning against them ([[brunnermeier-2004-hedge-funds-bubble]], abstract). The motive is the authors' reading, not an observation: both abstracts read their data as rational traders riding a bubble ([[griffin-2011-tech-bubble]], abstract; [[brunnermeier-2004-hedge-funds-bubble]], abstract).

On the way down, two candidates. First, hedge funds, which sold down their holdings of stocks shortly before those stocks fell ([[brunnermeier-2004-hedge-funds-bubble]], abstract), within a broad institutional sell-off at the March 2000 reversal ([[griffin-2011-tech-bubble]], abstract). Second, insiders freed by an unprecedented level of lockup expirations ([[ofek-2003-dotcom-mania]], abstract). The two accounts name different sellers. The three abstracts read do not reconcile them, and the Replication and critique sections of their three library notes record no paper that does (searched: [[griffin-2011-tech-bubble]], abstract and library note; [[brunnermeier-2004-hedge-funds-bubble]], abstract and library note; [[ofek-2003-dotcom-mania]], abstract and library note).

Individuals went the other way. Per the Griffin abstract, they accelerated their buying as the reversal came, especially discount brokerage clients ([[griffin-2011-tech-bubble]], abstract).

## Mechanisms that fired

**[[limits-to-arbitrage]]** (`contested`). The card says traders who see a gap often cannot close it. Trace: per the Lamont and Thaler abstract, parents traded below the value of their own stakes in subsidiaries, and options prices implied shorting costs high enough to remove any exploitable profit. The theory is in [[shleifer-1997-limits-of-arbitrage]]: arbitrage uses capital and is risky, so it can fail when prices are far from value (abstract). If short-sale limits held prices up across internet stocks, option-implied prices should split from stock prices. Per its abstract, [[battalio-2006-options-bubble]] looked and found almost no split, and cheap shorting through options. The Ofek and Richardson abstract says the opposite, that shorting internet stocks was substantially restricted ([[ofek-2003-dotcom-mania]], abstract). So the short-sale version is disputed. Risk and capital limits remain as the surviving form.

**[[market-reflexivity]]** (`contested`). The card's step 5 says informed traders buy ahead of trend-followers instead of leaning against them. The model is [[delong-1990-positive-feedback-trading]] (abstract). Trace: per the Brunnermeier and Nagel abstract, hedge funds were heavily invested, captured the upturn and avoided much of the downturn. If the card operated, skilled money should exit near the turn. That was seen. Limit, from the library note on that paper: funds that timed it badly and closed may be missing from the data.

**[[institutional-herding]]** (`contested`). Trace: per the Griffin abstract, several classes of institution bought through the rise, and the reversal came with a broad institutional sell-off. If herding operated, they should move in the same direction at the same time. They did. The card's own warning applies: common mandates and common news produce the same pattern without imitation. Neither abstract that covers institutions observes one fund copying another (searched: [[griffin-2011-tech-bubble]], abstract; [[brunnermeier-2004-hedge-funds-bubble]], abstract).

**[[positioning-and-crowding]]** (`contested`). The card says many similar holders carry a hidden exit risk. Trace: a broad, simultaneous institutional exit in March 2000, which the Griffin abstract reads as rational arbitrageurs failing to trade against a bubble until a coordinated sell-off. The card needs a second condition, such as leverage or a shared lender. The three abstracts searched do not report either (searched: [[griffin-2011-tech-bubble]], abstract; [[brunnermeier-2004-hedge-funds-bubble]], abstract; [[ofek-2003-dotcom-mania]], abstract).

**[[noise-traders]]** (`contested`). Trace: per the Griffin abstract, individuals, above all discount brokerage clients, bought faster as prices fell. Per its abstract, [[ofek-2003-dotcom-mania]] links disagreement among investors, under short-sale limits, to high prices. In that kind of model the most optimistic holders set the price; that step is the model's logic, not a measurement in the abstract. This contests the popular account. Small investors did not lead the rise. They absorbed the institutions' selling.

## Strongest counter-account

One official record is in the library, the 2003 research settlement ([[sec-2003-global-research-settlement]], press release, as recorded in the library note). It disagrees with this case on one point. The case explains the boom by who bought and what stopped the sellers; the regulators found that banking interests swayed the stock research the buyers read. It does not say which investors bought. What the two accounts share is that both put the conduct of professionals, not small investors, at the centre. It settles charges without a court finding, and it gives no measure of the effect on prices.

The strongest scholarly rival is Fama's Nobel lecture ([[fama-2014-two-pillars]], pp. 375-377), backed on valuation by [[pastor-2006-nasdaq-bubble]] (NBER working-paper abstract).

Where Fama disagrees with this case:
- He says the available research gives no reliable evidence that stock market declines are ever predictable, so confident talk of bubbles rests on belief ([[fama-2014-two-pillars]], p. 375).
- He reads the largest declines in his chart, including August 2000 to September 2002, as prices forecasting recessions, not as corrections of irrational rises ([[fama-2014-two-pillars]], p. 376).
- On Shiller's 3 December 1996 warning, he finds the wealth index at its 11 March 2003 low still about 15% above the warning level, so he sees little evidence that prices were irrationally high in 1996 ([[fama-2014-two-pillars]], p. 377).
- He warns that judging forecasters by those proved right is selection after the event ([[fama-2014-two-pillars]], p. 375).
- Pastor and Veronesi add that peak Nasdaq valuations can be matched by a high but, in their judgement, plausible level of uncertainty about firms' future profitability ([[pastor-2006-nasdaq-bubble]], NBER working-paper abstract).

Where Fama agrees, or concedes ground:
- Prices rose steeply and then fell: the index more than doubled from 1518 to 3191 before falling ([[fama-2014-two-pillars]], p. 377).
- He says that, except for August 2000 to September 2002, the size of each large decline seems to match the severity of its recession ([[fama-2014-two-pillars]], p. 376). So by his own account the 2000-2002 fall is the one that does not fit his recession reading.

What his account does not address: the carve-out gaps, where the same claim traded at two prices in live markets ([[lamont-2003-carve-outs]], abstract), and the record of who bought and sold ([[griffin-2011-tech-bubble]], abstract). His index is the whole US market with dividends, not the technology sector, so it is a weak test of a sector bubble.

## Rival explanations

1. **Popular account: naive day traders inflated a mania.** Trading records point the other way: per the Griffin abstract, institutions bought more of the new technology supply than individuals did. Verdict: weakened, not dead. One study of trading records contradicts it. The hedge fund holdings study fits that result but does not measure retail buying.
2. **Prices were defensible.** [[pastor-2006-nasdaq-bubble]] argues that high uncertainty about a firm's average future profitability raises its value, and judges the uncertainty needed for peak valuations plausible (NBER working-paper abstract). It is a calibration fitted afterwards. It does not explain the carve-out gaps. Verdict: alive.
3. **Independent people responding to the same signal.** Each investor saw the same new technology and the same rising earnings hopes. This explains shared buying with no influence. It struggles with identical claims at different prices. Verdict: alive for the rise, weakened by the carve-outs.
4. **Selection, not influence.** The episode is studied because it fell. In Fama's check, the index at its 2003 low was still above the 1996 warning level. Hedge funds that "knew" are the ones that survived to report. Verdict: alive.
5. **Paid signals.** Research that investors took as independent was swayed by banking interests at ten large firms, by the charges they settled in 2003 ([[sec-2003-global-research-settlement]], press release, as recorded in the library note). The card [[analyst-herding]] (`contested`) lists this incentive as a rival to copying among analysts. It could lift demand from every group at once. No held source sizes it (searched: grep of library/ for "investment banking" and "research settlement", 2026-12-27). Verdict: alive as a contributing cause.

## What was foreseeable

- Elevated risk. Two warnings came in December 1996, and Shiller's book appeared in 2000. See [[bubbles-are-identifiable-in-advance]] (`contested`).
- Mispricing in specific pairs. The carve-out gaps were visible in live prices.
- Higher crash odds after sharp industry run-ups, per the 2019 study ([[greenwood-2019-bubbles-for-fama]], abstract). One outside team has tested that study, in a 2026 working paper that is not peer reviewed and was read in abstract only. Its abstract says two things. The authors repeated the 2019 findings on industry data from 1871 to 1938, which they call out of sample, without saying which findings. And booms do not reliably predict crashes, only higher volatility afterwards, so that large gains and large losses both become more likely ([[goetzmann-2026-bubbles-booms-crashes]], abstract). The abstract leaves open how the two statements fit together, and it gives no count or rate (searched: [[goetzmann-2026-bubbles-booms-crashes]], abstract). So the 2026 paper neither confirms nor refutes the 2019 crash-probability finding. Both papers came long after the event: neither was there to consult in 2000.

## What stayed unpredictable

- The date. The 1996 warning preceded more than three years of gains: per [[fama-2014-two-pillars]] (p. 377), the index rose from 3 December 1996 to its peak on 1 September 2000. The explosive-price test dated the start only after the event, and its abstract gives no end date. A 2016 paper recorded in its library note shows that this kind of test can also signal a bubble that is not there when volatility shifts for good ([[phillips-2011-explosive-behavior]], section Replication and critique (library note)).
- The trigger. Lockup expirations and institutional exit are both proposed after the event. None of the sources searched shows either one named in advance as the trigger (searched: [[griffin-2011-tech-bubble]], abstract; [[brunnermeier-2004-hedge-funds-bubble]], abstract; [[ofek-2003-dotcom-mania]], abstract; [[phillips-2011-explosive-behavior]], abstract; [[fama-2014-two-pillars]], pp. 375-377; [[shiller-2015-irrational-exuberance]], record only).

## Lessons

1. Professionals can inflate a boom. Do not assume the crowd is retail. Ties to [[institutional-herding-is-modest]] (`contested`).
2. Seeing a gap is not the same as being able to close it. Ties to [[limits-to-arbitrage-let-mispricing-persist]] (`contested`).
3. An early warning can be right on level and useless on timing. Ties to [[bubbles-are-identifiable-in-advance]].
4. Check who is on the other side of a fall. Here individuals bought it. Ties to [[noise-traders]].

No instruction to buy or sell follows from this case.

## Sources

- [[griffin-2011-tech-bubble]]: who bought and sold, and the five-fold rise. Abstract only.
- [[brunnermeier-2004-hedge-funds-bubble]]: hedge funds rode the rise and cut before falls. Abstract only.
- [[ofek-2003-dotcom-mania]]: short-sale limits and lockup expirations. Abstract only.
- [[lamont-2003-carve-outs]]: parent and subsidiary mispricing, 1998 to 2000. Abstract only.
- [[battalio-2006-options-bubble]]: options evidence against binding short-sale limits. Abstract only.
- [[pastor-2006-nasdaq-bubble]]: the rational-valuation rival. NBER working-paper abstract only.
- [[phillips-2011-explosive-behavior]]: explosive start dated to mid-1995, and the chairman's December 1996 remark. Abstract only.
- [[greenwood-2019-bubbles-for-fama]]: run-ups and crash odds. Abstract only.
- [[goetzmann-2026-bubbles-booms-crashes]]: booms, crashes and volatility in United States shares, 1792 to 2024, with an outside test of the 2019 industry study. Working paper, abstract only.
- [[shiller-2015-irrational-exuberance]]: the 2000 valuation book. Record only; the text was not opened.
- [[shleifer-1997-limits-of-arbitrage]]: theory of limited arbitrage. Abstract only.
- [[delong-1990-positive-feedback-trading]]: theory of riding a trend. Abstract only.
- [[sec-2003-global-research-settlement]]: the official record of conflicted stock research, mid-1999 to mid-2001 or later. Press release, from the library note.
- [[fama-2014-two-pillars]]: the index check from Shiller's December 1996 warning, the 2000-2002 decline, and the selection point. Bubble section, pp. 375-377 of the Nobel Foundation copy.
