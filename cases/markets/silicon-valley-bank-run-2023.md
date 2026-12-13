---
id: silicon-valley-bank-run-2023
type: case
title: "Silicon Valley Bank run, March 2023"
domain: markets
event_date: 2023-03-10
mechanisms: [reflexivity, threshold-models, network-degree-and-hubs, homophily, liquidity-cascades, panic-myth]
sources: [federal-reserve-2023-svb-review, jiang-2024-bank-fragility-2023, cookson-2026-social-media-bank-run, cipriani-2024-tracing-bank-runs, brunnermeier-2009-market-funding-liquidity]
status: verified
author_agent: analyst
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "full check: every date and dollar figure re-traced to the Federal Reserve review PDF; the Cipriani abstract re-opened for the 22 banks"
    - "all six mechanism cards exist, are graded contested and are labelled contested, each with event evidence and a stated limit"
    - "five rivals fairly stated; the retail-stampede and bad-bond-bet accounts are tested; working-paper figures are labelled; hindsight is flagged"
    - "fix: 'transfers were fast' and 'professional treasurers' are in no verified note; removed or replaced with the sourced description"
    - "no trading instruction; no fund or person named; no text close to a source"
---
## Timeline

Dates and dollar figures for the bank come from [[federal-reserve-2023-svb-review]].

- First quarter of 2022 to first quarter of 2023. Interest rates rise. US bank assets lose about 10% of market value on average ([[jiang-2024-bank-fragility-2023]]).
- End of 2022. About 94% of the bank's deposits are uninsured.
- 8 March 2023. The bank announces the sale of $21 billion of securities at a $1.8 billion after-tax loss, and a plan to raise $2.25 billion in capital.
- 9 March 2023. Depositors withdraw over $40 billion.
- 10 March 2023. Management expects over $100 billion more to leave. California's regulator closes the bank.
- March 2023. Twenty-two US banks suffer a run ([[cipriani-2024-tracing-bank-runs]]).
- 28 April 2023. The Federal Reserve publishes its review.

Not established in the library: everything after 10 March. That covers the receivership, the deposit guarantee, the emergency lending programme, the other bank failures, the sale of the bank and the cost to the insurance fund.

## Who moved first

- The bank itself. Its 8 March announcement was the public signal. Withdrawals followed the next day.
- Large depositors. The review describes a concentrated network of venture investors and technology firms. The payments study finds that large institutional depositors drove the March runs and that many small retail depositors did not. They had reason to move because their balances were uninsured.

Which depositors withdrew first is not in any opened source. No fund or person is named here.

## Mechanisms that fired

**[[reflexivity]]** (`contested`). The card's own example is a bank: the belief that it is unsafe causes withdrawals, and withdrawals make it unsafe. Evidence here: the fragility study says a bank with large losses, thin capital and many uninsured depositors can suffer a self-fulfilling run even with liquid assets. If the loop operated, fundamentals alone should not pick the victims. That was seen: many banks with similarly weak fundamentals were not run on. Limit: the bank had real losses, so the belief was not simply false.

**[[threshold-models]]** (`contested`). Withdrawing is a binary act, and it pays more as more others withdraw. If thresholds operated, withdrawals should rise in steps that follow earlier withdrawals. Seen: over $40 billion in one day, then over $100 billion expected the next. Two days of totals cannot separate a chain from a simultaneous response. No threshold was measured beforehand. The card warns against fitting thresholds in hindsight.

**[[network-degree-and-hubs]]** (`contested`). The card separates reach from influence. Evidence: the depositor base was concentrated and connected, and the run was carried by few, large accounts. If hubs operated, attention should precede losses. Banks with high prior Twitter exposure lost 4.3 percentage points more market value, and heavy attention over four hours predicted stock losses ([[cookson-2026-social-media-bank-run]]). Not seen: a direct link from posts to withdrawals. Deposit data are quarterly, and the design is correlational.

**[[homophily]]** (`contested`). Depositors were similar firms, sorted into one bank by sector. Similar firms with the same uninsured exposure act alike with no influence at all. This card is evidence and rival at once. It explains why one bank was exposed. It does not explain the speed.

**[[liquidity-cascades]]** (`contested`). [[brunnermeier-2009-market-funding-liquidity]] models a loop in which lost funding forces sales at a loss. Partial fit: the bank sold $21 billion of securities at a loss, and the loss became the signal for the run. Against a wider spiral: banks that survived borrowed new funds and raised deposit rates; they did not sell liquid securities. The loop ran inside one bank, not across the market.

**[[panic-myth]]** (`contested`). The card says its claim is weaker for bank runs, where early withdrawal can be individually sensible. Evidence fits that limit. The movers were large institutional depositors with uninsured balances, and negative sentiment in tweets did not amplify run risk. Speed is not proof of blind flight.

## Rival explanations

1. **Official account: mismanagement and slow supervision, with social media as fuel.** The review blames the bank's handling of interest-rate and liquidity risk and its own supervisors. It says the run was "fueled by social media" and does not measure that. It is a self-assessment. Verdict: alive on the fundamentals; the social-media part rests on one later study.
2. **Unusually bad bond bets.** The working-paper abstract reports that 10% of banks had larger unrecognised losses and 10% had lower capital, but only 1% had higher uninsured leverage. The published figures may differ. Verdict: weakened. The funding was unusual, not the losses.
3. **Independent people responding to the same signal.** Every depositor saw the 8 March announcement. Each uninsured firm could decide alone to leave. Run banks were disproportionately publicly traded, which the authors read as coordination on a public signal. Verdict: alive, and strong for 9 March. See [[tell-herding-from-common-information]].
4. **Selection, not influence.** Banks much discussed on Twitter had client bases that differ in other ways. The 4.3 point gap may reflect who banked there. Verdict: alive.
5. **Popular account: a retail stampede online.** Contradicted by the payments data on who moved the money. Verdict: weakened. See [[assess-a-claim-of-mass-panic]].

## What was foreseeable

- The exposure. The 94% uninsured share was known at the end of 2022. Supervisors saw the weaknesses, too late, by the review's own account.
- The rate losses. Asset values across banks fell by about 10% over the year before.
- Which kind of bank was fragile: one that combined losses, thin capital and uninsured funding.

## What stayed unpredictable

- The date and the trigger.
- The speed. The review's own benchmarks were about $10 billion over 8 days and $19 billion over 16 days in two 2008 runs.
- The victims. Twenty-two banks were run on; many equally weak banks were not.
- The fragility ranking was published after the run. It is hindsight evidence.

## Lessons

1. Fundamentals set the risk; coordination picks the victim. Ties to [[reflexivity]].
2. A fast run needs few, large, similar, connected depositors, not a mass public. Ties to [[network-degree-and-hubs]] and [[homophily]].
3. Do not call a run panic. Early exit can be rational for each depositor. Ties to [[panic-myth]] and [[mass-panic-in-disasters-is-rare]] (`contested`).
4. A public loss announcement is a common signal. Test it before claiming contagion. Ties to [[rational-herding-and-fragile-cascades]].
5. Social media was a measured catalyst of modest size, shown mainly in stock prices. Ties to [[threshold-models]].

## Sources

- [[federal-reserve-2023-svb-review]]: the dated timeline, dollar figures and the official account.
- [[jiang-2024-bank-fragility-2023]]: losses were common; uninsured leverage was rare.
- [[cookson-2026-social-media-bank-run]]: the measured Twitter effect.
- [[cipriani-2024-tracing-bank-runs]]: 22 run banks, driven by large depositors. Staff report, not peer reviewed.
- [[brunnermeier-2009-market-funding-liquidity]]: the model of a funding spiral.
