---
id: flash-crash-2010
type: case
title: "Flash Crash, 6 May 2010"
domain: markets
event_date: 2010-05-06
mechanisms: [liquidity-cascades, feedback-loops, limits-to-arbitrage]
sources: [cftc-sec-2010-flash-crash-findings, menkveld-2019-flash-crash-fragmented, andersen-2014-vpin-dispute, cftc-2015-sarao-spoofing-complaint, kirilenko-2017-flash-crash, brogaard-2018-hft-extreme-price-movements, brunnermeier-2009-market-funding-liquidity]
procedure: 2
status: draft
author_agent: analyst
reviewer_agent:
last_checked: 2026-12-13
review:
  verdict: fail
  date: 2026-12-13
  reasons:
    - "Rule 7: three located citations to [[cftc-2015-sarao-spoofing-complaint]] at 'para 5' could not be re-opened. The release page at cftc.gov returned a bot challenge to this audit, so the paragraph numbering and the content at para 5 are unconfirmed. Affected: Timeline bullet 'For over two hours before the drop. Per CFTC release 7156-15, the complaint alleges that a layering program ...'; Who moved first 'The 2015 CFTC release alleges that a layering program had already run for over two hours before the drop ...' and 'In the two accounts that name a first actor ... [[cftc-2015-sarao-spoofing-complaint]], para 5'; and the counter-account paragraph on the 2015 release. The figures (over two hours, close to 200 million US dollars, most orders cancelled, contributed to conditions) match the verified library note, which was read on the release page, but the note does not record paragraph numbers."
    - "Counter-account: 'The release agrees that the crash itself was a sharp E-mini fall followed by a quick rebound ([[cftc-2015-sarao-spoofing-complaint]], para 5)' is not in the library note and could not be checked at the release. Untraceable attribution; it cannot pass until confirmed at the page or removed."
  checks:
    - "Re-opened the CFTC and SEC joint report PDF at sec.gov and checked every report-cited bullet at its printed page: p. 1 (European debt news, 1 p.m. euro fall, 2.5%, VIX 22.5%, nearly 6 billion to 2.65 billion, 55%, over 4% before the plunge, close about 3% down), p. 2 (SPY 20%, 2:32 p.m., 75,000 contracts, 4.1 billion dollars, 9%, 20 minutes, more than 5 hours), p. 3 (3,300 and 2,000 contracts, about 3% in four minutes, volume-driven sell rate, 27,000 contracts, 49%, about 200 net), p. 4 (1.7% in 15 seconds to 1056, more than 5% and over 6%, 2:45:28 five-second pause, 2:45:33 restart, about 2:51 p.m., system pauses and risk checks), p. 5 (feared a cataclysmic event, withdrawal, equity HFTs net sellers), p. 6 (over 20,000 trades, more than 300 securities, 60% or more, cancelled after the close), p. 17 (cross-market firms had ceased by 2:45 p.m.). All match."
    - "Re-fetched OpenAlex abstracts of Menkveld and Yueshen, Kirilenko and colleagues, Andersen and Bondarenko, and Brunnermeier and Pedersen; all match their uses. The Brogaard record at Crossref carries no abstract; the case's Brogaard statements were checked against the verified library note only."
    - "Card grades match: liquidity-cascades, feedback-loops, limits-to-arbitrage and panic-myth are verified cards graded contested; ledger claim limits-to-arbitrage-let-mispricing-persist is verified and contested. Rivals include common signal and selection. No retraction flags at OpenAlex. No trading advice. The named trader appears only through a regulator's public charge, described as an allegation."
    - "Counts: 12 timeline entries and 6 who-moved-first claims checked; 11 timeline entries and 4 who-moved-first claims confirmed at their locations; the rest depend on the release paragraph that could not be opened."
  fixes:
    - "Who moved first: 'a past program of the same size had taken more than 5 hours' corrected to the report's wording on p. 2: an earlier program of equal or larger size took more than 5 hours for its first 75,000 contracts."
    - "What was foreseeable: same correction, and the earlier methods now include volume, as on p. 2."
    - "Liquidity-cascades: 'The funding form has none in what was read' narrowed to the sources searched."
    - "Rival 'Manipulation': the Aldrich, Grundfest and Laughlin pointer now names the library note it comes from, and uses the note's wording (address the question; no view recorded)."
  open:
    - "To librarian: re-open CFTC release 7156-15 and record in the note, by paragraph, where the two-hours, 200-million-dollar and contributed-to-conditions statements sit, and whether the release describes the crash as a sharp fall followed by a quick rebound. Also add the outcome of the Sarao case and the Aldrich, Grundfest and Laughlin paper if they can be opened."
    - "To analyst: after the librarian's note update, correct the para locators and keep or remove the 'release agrees' sentence to match. Then resubmit for audit."
  notes:
    - "2026-12-13 converted to case procedure 2 by analyst: re-opened the CFTC and SEC joint report PDF at sec.gov and read the executive summary (printed pp. 1-8) plus section I.4 to I.5 (printed pp. 15-17); re-opened CFTC release 7156-15 (paragraphs counted from the Washington, DC paragraph); re-read the OpenAlex abstracts of Menkveld and Yueshen, Kirilenko and colleagues, Andersen and Bondarenko, and Brunnermeier and Pedersen, and the Crossref abstract of the Brogaard working paper. Every Timeline bullet and Who-moved-first claim now carries a printed page or paragraph locator. Added from the report: the European debt-crisis news and the 1 p.m. euro fall (p. 1), the 20-minute execution against more than 5 hours for a past program (p. 2), HFT selling of about 2,000 contracts from 2:41 to 2:44 p.m. (p. 3), the 1.7% fall to 1056 in 15 seconds (p. 4), the 2:45:33 restart and the program running to about 2:51 p.m. (p. 4), participants' reported fear of an unknown event (pp. 4-5), and cross-market firms ceasing their strategies by 2:45 p.m. (p. 17). The feedback-loop link is no longer the analyst's inference: the report states it (p. 3). 'The library does not record what that news was' removed: the report names it. 'No cited source measures fear' replaced: the report records self-reported fear, acting through pauses and withdrawal. The limits-to-arbitrage paragraph now shows the report partly agreeing with Menkveld (pp. 4, 17). 'In every account the first movers were programs' narrowed to the two accounts that name a first actor for the afternoon drop. Absence claims narrowed with searched lists. Added Strongest counter-account: the joint report itself where it departs from the case (HFT selling, fear, arbitrageurs), and CFTC release 7156-15 as the strongest primary dissent on who moved first."
    - "2026-12-13 procedure 2 strict audit: 12 timeline entries and 6 who-moved-first claims checked at their locations; 4 fixed in place; verdict fail"
    - "2026-12-13 analyst fix: re-opened CFTC release 7156-15 at https://www.cftc.gov/PressRoom/PressReleases/7156-15 (fetched through the web-fetch tool, which got past the bot challenge; a direct script request was refused by the permission system). Counted 12 body paragraphs from the Washington, DC paragraph; para 5 begins with the words As alleged in the Complaint and is the only paragraph on 6 May 2010. Para 5 carries the over-two-hours statement, the close-to-200-million-dollar downward pressure, the order-book imbalance that contributed to the conditions for the crash (contributed, not caused), and the statement that markets rebounded to near previous prices after a few minutes. All four para 5 locators kept as correct. The release-agrees sentence in Strongest counter-account rewritten to match para 5 exactly (sharp E-mini fall, other indices and stocks followed, rebound to near earlier prices within minutes). Asked the librarian to record the paragraph locators and the rebound statement in the source note so the skeptic can check them without the page."
---
## Timeline

Thing to explain: on one afternoon, United States stock index futures fell more than 5% in about four and a half minutes, the fall stopped, and hundreds of securities traded at prices far from their level minutes earlier. Times are US Eastern. Page numbers for [[cftc-sec-2010-flash-crash-findings]] (the joint report) are the printed page numbers of the PDF at sec.gov; printed p. 1 is the first page of the executive summary. Paragraph numbers for [[cftc-2015-sarao-spoofing-complaint]] count the body paragraphs of the release page from the "Washington, DC" paragraph.

- Morning to 1 p.m. Per the joint report, US trading opened to unsettling news about the European debt crisis, premiums for protection against a Greek default rose, and at about 1 p.m. the euro began a sharp fall against the dollar and the yen ([[cftc-sec-2010-flash-crash-findings]], p. 1).
- For over two hours before the drop. Per CFTC release 7156-15, the complaint alleges that a layering program placed large sell orders in E-mini S&P 500 futures, most later cancelled, applying close to 200 million US dollars of downward pressure. This is an allegation made in 2015 ([[cftc-2015-sarao-spoofing-complaint]], para 5).
- By 2:30 p.m. Per the joint report, the Dow was down about 2.5%, the VIX was up 22.5% from the open, and buy-side depth in the E-mini had fallen from nearly 6 billion US dollars in the early morning to 2.65 billion, a 55% decline ([[cftc-sec-2010-flash-crash-findings]], p. 1). SPY depth fell 20% over the same span, per the same report ([[cftc-sec-2010-flash-crash-findings]], p. 2).
- 2:32 p.m. Per the joint report, a mutual fund complex began selling 75,000 E-mini contracts, about 4.1 billion US dollars, as a hedge. Its algorithm targeted 9% of the previous minute's volume, without regard to price or time ([[cftc-sec-2010-flash-crash-findings]], p. 2).
- 2:41 to 2:44 p.m. Per the joint report, high-frequency traders, who had built a net long position of about 3,300 contracts, sold about 2,000 contracts to cut it; the combined selling took the E-mini down about 3% in four minutes ([[cftc-sec-2010-flash-crash-findings]], p. 3). The report says the sell algorithm raised its selling rate as volume rose ([[cftc-sec-2010-flash-crash-findings]], p. 3).
- 2:45:13 to 2:45:27 p.m. Per the joint report, high-frequency traders traded over 27,000 contracts, about 49% of volume, while buying only about 200 net, and the E-mini fell a further 1.7% in these 15 seconds to its low of 1056 ([[cftc-sec-2010-flash-crash-findings]], pp. 3-4).
- 2:41 to 2:45:27 p.m. Per the joint report, the E-mini fell more than 5% and SPY more than 6% in four and a half minutes ([[cftc-sec-2010-flash-crash-findings]], p. 4).
- About 2:45 p.m. Per the joint report, many cross-market trading firms had stopped running their cross-market strategies because of the abnormal price changes ([[cftc-sec-2010-flash-crash-findings]], p. 17).
- 2:45:28 p.m. Per the joint report, the exchange's Stop Logic paused E-mini trading for five seconds; trading resumed at 2:45:33 p.m. and prices stabilised ([[cftc-sec-2010-flash-crash-findings]], p. 4).
- To about 2:51 p.m. Per the joint report, the sell algorithm kept selling as prices rose ([[cftc-sec-2010-flash-crash-findings]], p. 4).
- 2:40 to 3:00 p.m. Per the joint report, over 20,000 trades in more than 300 securities printed 60% or more away from their 2:40 p.m. prices; the exchanges and FINRA cancelled them after the close ([[cftc-sec-2010-flash-crash-findings]], p. 6).
- Close. Per the joint report, major indices closed about 3% down on the day ([[cftc-sec-2010-flash-crash-findings]], p. 1).

## Who moved first

It is contested. The joint report names one seller for the afternoon drop: a mutual fund complex that started an automated sell program at 2:32 p.m., with no price limit, which executed in about 20 minutes, where the same trader's earlier program, one of equal or larger size, had taken more than 5 hours for its first 75,000 contracts ([[cftc-sec-2010-flash-crash-findings]], p. 2). The 2015 CFTC release alleges that a layering program had already run for over two hours before the drop; it says the conduct contributed to an order-book imbalance that contributed to the conditions for the crash, not that it caused the crash ([[cftc-2015-sarao-spoofing-complaint]], para 5). The release does not give the case outcome, and no other library source does (searched: [[cftc-2015-sarao-spoofing-complaint]], press release, full page; [[cftc-sec-2010-flash-crash-findings]], pp. 1-8 and 15-17; [[kirilenko-2017-flash-crash]], abstract; [[menkveld-2019-flash-crash-fragmented]], abstract). A third reading asks why buyers elsewhere did not arrive: a breakdown of cross-market arbitrage left the large seller with local liquidity only ([[menkveld-2019-flash-crash-fragmented]], abstract).

Before any of these, the market had already fallen on European debt news: the Dow was down about 2.5% by 2:30 p.m., per the joint report ([[cftc-sec-2010-flash-crash-findings]], p. 1). In the two accounts that name a first actor for the afternoon drop, that actor ran an automated program ([[cftc-sec-2010-flash-crash-findings]], p. 2; [[cftc-2015-sarao-spoofing-complaint]], para 5).

## Mechanisms that fired

**[[liquidity-cascades]]** (`contested`). The card says a fall feeds on itself when the traders who absorb selling lose the capital or the will to do so. Evidence here: per the joint report, E-mini depth was already down 55% before the large order began, and fast traders passed contracts among themselves while buying about 200 net (pp. 1, 3). If the card operated, stress should be broad, and the fall should end when trading stops. Both were seen: more than 300 securities were hit (p. 6), and a five-second pause ended the futures fall (p. 4). The report also records the will to supply liquidity failing: firms' automated systems paused, and firms weighed risk and position limits, intraday profit and loss, and possible trade breaks before resuming; some widened quotes and a significant number withdrew completely (pp. 4-5). [[brogaard-2018-hft-extreme-price-movements]] fits: per its abstract, fast traders supply liquidity in single-stock moves and take it when many stocks move together. [[kirilenko-2017-flash-crash]] finds, per its abstract, that the most active intermediaries traded during the fall as they had before it. The margin loop of [[brunnermeier-2009-market-funding-liquidity]] (abstract) is not shown: the report pages read do not describe margin calls forcing sales (searched: [[cftc-sec-2010-flash-crash-findings]], pp. 1-8 and 15-17; [[kirilenko-2017-flash-crash]], abstract). The capacity and risk-limit form of the card has a trace. The funding form has none in the sources searched.

**[[feedback-loops]]** (`contested`). The card says a positive loop enlarges a small push until a brake engages. Evidence here: the joint report states that the sell algorithm responded to rising volume by feeding orders faster, even though earlier orders were arguably not yet absorbed by fundamental buyers or arbitrageurs (p. 3). Fast traders' churn raised volume without adding net buying (p. 3). Higher volume then called for more selling. If a positive loop ran, the fall should accelerate and then stop at a brake, not at a price level. Per the report, the market took the day until 2:30 p.m. to lose about 2.5%, then the E-mini fell more than 5% in four and a half minutes (pp. 1, 4). The pause was the brake (p. 4). The card's market evidence is one laboratory experiment.

**[[limits-to-arbitrage]]** (`contested`). The card says traders who see a mispricing often cannot trade enough to remove it. Evidence here: per its abstract, [[menkveld-2019-flash-crash-fragmented]] gives what the authors call suggestive evidence that a breakdown of cross-market arbitrage left the large seller dependent on one venue's buyers. The joint report partly agrees. It says cross-market arbitrageurs first carried the selling into stocks by buying the E-mini and selling SPY and baskets (p. 3), but that at the low, fundamental buyers and arbitrageurs were unable or unwilling to supply enough buying (p. 4), and that many cross-market firms had stopped those strategies by 2:45 p.m. (p. 17). If the card operated, prices should drift far from value and snap back once capital returns. Trades 60% or more away from 2:40 p.m. prices, later cancelled, match that (p. 6).

## Strongest counter-account

The official account is the joint CFTC and SEC staff report ([[cftc-sec-2010-flash-crash-findings]], executive summary, pp. 1-8). It is also this case's base timeline, so most of it agrees. Where it agrees: one large automated sell program that ignored price, a market already thin, fast traders churning without net buying, a pause that stopped the fall, and the lesson that high volume is not liquidity (pp. 1-4, 6).

Where it departs from this case's reading:
- Fast traders as sellers. The report counts high-frequency traders among the sellers who drove the E-mini down about 3% from 2:41 to 2:44 p.m. (p. 3), and says equity high-frequency traders were net sellers overall in the falling market (p. 5). This case leans on the audit-trail finding that their pattern did not change ([[kirilenko-2017-flash-crash]], abstract). The two fit together only if unchanged behaviour includes selling inventory into a fall.
- Fear. The report records that a number of participants said they feared a cataclysmic event they did not yet know about, because prices fell across many kinds of securities at once (pp. 4-5). That is self-reported fear, and it weakens this case's earlier line that the crash needed no fear. It agrees with this case that the fear acted through pauses, risk checks and withdrawal, not through a stampede of sellers (pp. 4-5).
- Arbitrageurs. The report's main story has arbitrageurs carrying the selling into stocks (p. 3), where Menkveld and Yueshen stress their failure ([[menkveld-2019-flash-crash-fragmented]], abstract). The report's own later pages narrow the gap (pp. 4, 17).

The strongest primary dissent is the CFTC's own 2015 release. It alleges that a layering program had applied close to 200 million US dollars of downward pressure for over two hours before the drop and contributed to the conditions for the crash ([[cftc-2015-sarao-spoofing-complaint]], para 5). The 2010 report pages read do not mention spoofing (searched: [[cftc-sec-2010-flash-crash-findings]], pp. 1-8 and 15-17). The release agrees with the 2010 report on the shape of the event: the E-mini price fell sharply, other indices and stocks followed, and within a few minutes markets rebounded to near their earlier prices ([[cftc-2015-sarao-spoofing-complaint]], para 5). It is an allegation; its outcome is not in the library.

## Rival explanations

- **Independent people responding to the same signal.** Per the joint report, the news was the European debt crisis, and the Dow was down about 2.5% by 2:30 p.m. before the sell program began (p. 1). Holders may each have sold and quoted wider on the same news. Test: a fall on news does not revert. Per the same report, indices were already down over 4% from the prior close just before the plunge and closed about 3% down (p. 1), so the 5-6% plunge reverted. Common information can account for the day's loss, not for the spike.
- **Selection, not influence.** This day is studied because it was extreme. Absorbed shocks are not written up, and absorption is the usual result for isolated moves. One day gives no base rate.
- **One large order.** The official account. A big order in a thin market needs no cascade. Alive. It does not by itself explain broken trades in more than 300 securities.
- **Manipulation.** The spoofing allegation. Alive, untested in this library. Per the [[cftc-2015-sarao-spoofing-complaint]] library note, Aldrich, Grundfest and Laughlin (2016) address the question, but their text could not be opened, so no view is recorded.
- **The popular accounts: panic, or fast traders caused it.** Panic as a mass flight of frightened sellers does not fit: the selling programs followed fixed rules, and the fear the report records worked through system pauses and withdrawal of liquidity (pp. 4-5); [[panic-myth]] warns against the label. Fast traders sold inventory during the fall (p. 3), but the audit-trail study finds they did not change behaviour ([[kirilenko-2017-flash-crash]], abstract), and a broader study finds little evidence that they cause extreme moves ([[brogaard-2018-hft-extreme-price-movements]], abstract). Both popular accounts weakened, not dead.

## What was foreseeable

- By 2:30 p.m. the fall in depth and the weak market were in the order book. The joint report measures them after the event (p. 1).
- That liquidity can vanish suddenly was in the published theory by 2009 ([[brunnermeier-2009-market-funding-liquidity]], abstract).
- The sell program's rule ignored price by design, and per the joint report the same trader's earlier program, one of equal or larger size, had used price-, time- and volume-aware methods and taken more than 5 hours for its first 75,000 contracts (p. 2).

## What stayed unpredictable

- The minute, the depth of the fall and its spread to single stocks.
- The claim that an order-flow toxicity gauge warned in advance. Per its abstract, [[andersen-2014-vpin-dispute]] finds the gauge reached no unusual extreme before the crash. The dispute is unresolved.
- That a five-second pause would be enough to stop it.
- The alleged spoofing, which became public five years later.

## Lessons

1. High volume is not liquidity. Watch depth and breadth, not speed ([[liquidity-cascades]]).
2. A rule that reacts to an outcome others also produce can form a positive loop; look for the brake before the event ([[feedback-loops]]).
3. Extreme prices can persist for minutes when the links between pools of buyers fail ([[limits-to-arbitrage-let-mispricing-persist]], `contested`).
4. Do not name a culprit from simultaneity. Sort common information from interaction first ([[tell-herding-from-common-information]]).
5. Fear can be present without a stampede. Here it acted through automated pauses and risk checks, which removed buyers rather than adding sellers ([[panic-myth]], `contested`).

No instruction to buy or sell follows from this case.

## Sources

- [[cftc-sec-2010-flash-crash-findings]]: timeline and figures. Executive summary (printed pp. 1-8) and section I.4 to I.5 (printed pp. 15-17) read.
- [[kirilenko-2017-flash-crash]]: audit-trail data; fast traders did not change pattern. Abstract only.
- [[menkveld-2019-flash-crash-fragmented]]: arbitrage breakdown. Abstract only.
- [[cftc-2015-sarao-spoofing-complaint]]: the spoofing allegation. Full release page; allegations only.
- [[andersen-2014-vpin-dispute]]: contests the early-warning claim. Abstract only.
- [[brogaard-2018-hft-extreme-price-movements]]: fast traders absorb isolated moves, not broad ones. Working-paper abstract only.
- [[brunnermeier-2009-market-funding-liquidity]]: theory. Abstract only.
