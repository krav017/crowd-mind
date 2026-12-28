---
id: barber-2022-attention-induced-trading
type: source-note
title: "Attention-Induced Trading and Returns: Evidence from Robinhood Users"
authors: ["Barber, Brad M.", "Huang, Xing", "Odean, Terrance", "Schwarz, Christopher"]
year: 2022
venue: "The Journal of Finance, 77(6), 3141-3190"
doi_or_url: 10.1111/jofi.13183
verified: true
verified_via: https://api.crossref.org/works/10.1111/jofi.13183
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: F
evidence_type: primary-study
independence_group: robinhood-holdings-2018-2020
shares_authors_with: [barber-2009-retail-trades-move-markets]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. OpenAlex author lists of the five Barber papers and of Welch: Barber and Odean are on the 2008, 2009, 2022 and 2024 papers, so the link joins one team; Welch shares no author and joins only through the data group, as the text now says, which makes the count cautious by one where Welch is cited beside the team. Units recomputed (retail-attention-herds supporting 4 to 3; four cards down by one), all contested. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; link-only change: each DOI in the old sentence equals the doi_or_url of the note now linked; every number in the sentence is the same before and after; wording_check offline: 0 prose hits, 0 quote-rule hits. Linked: welch-2022-robinhood-crowd.", verdict: pass}
librarian_twin_r5: {date: 2026-12-27, changed: "link set to barber-2009 after the author lists were opened: Barber and Odean are on both; stated in the text with its side effect on Welch; deps line lists the citing files"}
---
## Thesis
A trading app that makes buying effortless and shows users what is moving concentrates retail buying on the stocks that grab attention. That herd buying pushes prices up briefly, and the buyers then lose as prices fall back.

## Method
An observational study using data on how many Robinhood users held each stock. The authors compare Robinhood users with other retail investors, use Robinhood outages as natural experiments, and track abnormal returns after days of intense buying. The abstract was read in the Crossref record. A free preprint is on SSRN (doi 10.2139/ssrn.3715077). The full text was not opened, so sample dates and sizes are not given here.

## Key findings
- Robinhood users trade on attention more than other retail investors do.
- When the app goes down, trading falls most in high-attention stocks.
- The authors attribute this partly to inexperienced users and partly to the design of the app itself.
- Heavy buying by Robinhood users is followed by poor returns.
- For each day's most-bought stocks, the abnormal return over the next 20 days averages -4.7%.

## Replication and critique
No retraction is flagged in OpenAlex. The main counterweight is [[welch-2022-robinhood-crowd]]. Using Robinhood holdings from mid-2018 to mid-2020, Welch finds that the pooled Robinhood portfolio was well timed and beat its benchmark, and that users added to holdings in the March 2020 fall instead of panicking. The two results can both hold. Barber and co-authors look at extreme herding days; Welch looks at the whole crowd portfolio. Both rest on the same kind of holdings data from one broker and one short period, so they are not independent samples. Barber and Odean also wrote [[barber-2008-all-that-glitters]], [[barber-2009-retail-trades-move-markets]] and [[barber-2024-resolving-paradox]] (author lists opened at OpenAlex, 2026-12-27). This paper therefore counts with them as one team, through a link in the frontmatter. One side effect: Welch shares this paper's data group, so the count now joins him to that team as well, although he shares no author with it. The data count holders, not money, and the samples in these papers stop in mid-2020. Whether the effect holds for other apps, countries or periods is open. A 2026 SSRN working paper (Venkatesan, doi 10.2139/ssrn.6921699) uses 57 stocks from May 2018 to August 2020. A stock's change in popularity against its own history does not predict next-week returns. Stocks in the top 5% of daily popularity change lag the rest by about 0.95 percentage points over the next week. The sample is small and the paper is not peer reviewed.

## What it changes in the map
It is direct modern evidence that interface design steers crowd attention in markets and that concentrated attention buying is followed by reversal. It also sets a boundary: the retail crowd as a whole was not foolish in this period. Hold as a single strong study.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[attention-driven-trading]]`, `[[meme-stocks]]`, `[[noise-traders]]`, `[[retail-herding]]`, `[[trading-apps]]`; claims: `[[retail-attention-herds-predict-poor-returns]]`; cases: `[[crypto-cycle-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[review]]`; applications: `[[crowd-patterns-in-markets]]`; other notes: `[[barber-2008-all-that-glitters]]`, `[[barber-2009-retail-trades-move-markets]]`, `[[barber-2024-resolving-paradox]]`, `[[ben-rephael-2017-institutional-attention]]`, `[[chapkovski-2025-gamified-risk-taking]]`, `[[da-2011-in-search-of-attention]]`, `[[eaton-2022-brokerage-outages]]`, `[[gargano-2018-pay-attention]]`, `[[welch-2022-robinhood-crowd]]`.

Related notes: [[delong-1990-noise-trader-risk]], [[baker-2006-investor-sentiment]].
