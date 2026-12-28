---
id: griffin-2020-bitcoin-untethered
type: source-note
title: "Is Bitcoin Really Untethered?"
authors: ["Griffin, John M.", "Shams, Amin"]
year: 2020
venue: "The Journal of Finance, 75(4), 1913-1964"
doi_or_url: 10.1111/jofi.12903
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.12903
verified_on: 2026-12-13
unverified_reason:
access: open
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
  checks:
    - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
  fixes:
    - "Replaced the unopened mentions of Wei 2018 and Lyons and Viswanath-Natraj with their results from abstracts I opened; Lyons year kept as 2023 (print, volume 131, per Crossref)."
  redteam:
    - "2026-12-13 red-team re-audit: minor; the limited role of issuance in Lyons and Viswanath-Natraj concerns peg stability, not the Bitcoin price; clarified from the two opened abstracts"
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the sentence on indirect counter-evidence now applies to the Lyons paper only and Wei's test is called direct, as the abstract quoted above it shows; the held regulator's order on reserves is linked with its figure from the held note; dependents line regenerated."}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: the statement that both rival papers use aggregate time series is replaced by what each one uses (Wei a vector autoregression, Lyons and Viswanath-Natraj trades and order books); the working-paper abstract is credited to OpenAlex, where it was read"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Full diff against ebc3b01, note read whole. Opened today: Wei 2018 abstract on Crossref (vector autoregression; no effect on returns, an effect on volume), Lyons and Viswanath-Natraj journal and working-paper abstracts and the Griffin and Shams abstract on OpenAlex. The regulator's 27.6% of days compared with the held cftc-2021 note. No run of 7 words.", verdict: pass}
---
## Thesis
Part of the 2017 Bitcoin boom was pushed, not pulled. Purchases made with the stablecoin Tether propped up prices, and the pattern fits unbacked issuance better than fresh investor demand.

## Method
Forensic study of blockchain records. The authors use algorithms to trace flows of Tether and Bitcoin during the 2017 boom, link the flows to entities, and test the timing of purchases against price moves, round-number price levels and month-end dates. Record and abstract opened via OpenAlex.

## Key findings
- Purchases with Tether were timed after market falls and were followed by sizable rises in the Bitcoin price.
- The flow traced to one entity.
- Buying clustered just below round-number prices.
- The pattern suggested thin Tether reserves before month-ends.
- The authors conclude the evidence fits a supply-driven account, in which unbacked digital money inflated prices, better than demand from cash investors.
The abstract gives no magnitudes; none are recorded here.

## Replication and critique
No retraction (OpenAlex). The conclusion is contested. Entity attribution on a blockchain rests on clustering heuristics, and timing patterns cannot fully rule out a large customer buying dips with real money. Skeptic addition: two papers by other teams point against a simple issuance-drives-price story. Wei (Economics Letters, 2018, DOI 10.1016/j.econlet.2018.07.001; abstract of the SSRN version, DOI 10.2139/ssrn.3175876, opened on Crossref) ran a vector autoregression and found that Tether issuance did not move later Bitcoin returns, though it did move trading volume. Lyons and Viswanath-Natraj (Journal of International Money and Finance 131, 2023, online December 2022, DOI 10.1016/j.jimonfin.2022.102777; both this abstract and the working-paper abstract opened on OpenAlex, 2026-12-27) study the peg itself and read Tether flows as arbitrage between the issuer and investors. The working-paper abstract (DOI 10.3386/w27136) says issuance plays only a limited role in stabilising the peg. Neither Lyons abstract tests the effect of issuance on the Bitcoin price, so that paper is indirect counter-evidence. Wei's test is direct. On the reserve finding, the library holds a regulator's record: [[cftc-2021-tether-bitfinex-order]] reports that fiat reserves covered the tokens in circulation on only 27.6% of days in a 26-month sample from 2016 through 2018. That bears on backing, not on whether issuance moved the Bitcoin price. The methods differ. Wei fits one model to series of Tether issuance, Bitcoin returns and trading volume. Lyons and Viswanath-Natraj work with trades: those between the issuer's treasury and investors in the journal version, and signed trades with order books from several exchanges in the working paper. Both versions set out to explain why the price strays from the peg. Griffin and Shams trace flows on the blockchain to one entity. Neither the Wei paper nor the Lyons paper has a note yet. The paper covers one boom only.

## What it changes in the map
It is the strongest rival to a pure crowd-psychology account of crypto cycles. Before reading a rally as herding, check for concentrated supply-side support. It also supplies markers of manipulation that can be detected: dip-timed flows and round-number clustering. Descriptive; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[crypto-cycles]]`; cases: `[[bitcoin-bubble-2017]]`, `[[crypto-cycle-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-run-chatter-follows-large-exits]]`; other notes: `[[cftc-2021-tether-bitfinex-order]]`, `[[hale-2018-futures-bitcoin-prices]]`, `[[kogan-2024-cryptos-different]]`, `[[liu-2021-risks-returns-cryptocurrency]]`.
