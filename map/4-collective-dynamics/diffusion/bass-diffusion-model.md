---
id: bass-diffusion-model
type: model-card
title: Bass diffusion model
branch: 4
grade: contested
sources: [bass-1969-new-product-growth, sultan-1990-meta-analysis-diffusion-models, van-den-bulte-2004-contagion-income-heterogeneity, van-den-bulte-1997-bass-estimation-bias, rogers-2003-diffusion-innovations, van-den-bulte-2001-medical-innovation-revisited, aral-2009-influence-homophily, centola-2010-online-network-experiment, shalizi-2011-homophily-contagion]
related: [diffusion-of-innovations, cumulative-advantage, threshold-models, critical-mass, feedback-loops, agent-based-models, social-proof, homophily]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: van-den-bulte-2004 (inequality fits heterogeneity; culture and competing standards fit imitation; both readings now stated), van-den-bulte-1997 (all five figures), van-den-bulte-2001, aral-2009 (27.4 million users, 300% to 700%, some influence left), shalizi-2011, centola-2010, sultan-1990, bass-1969. Absence lines tried by library and ledger grep for the Bass model and new-product forecasts: they hold. Replication and critique sections and carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [van-den-bulte-2001-medical-innovation-revisited], thin_lines_changed: 0, r2_sign34: {date: 2026-12-27, added: [aral-2009-influence-homophily, centola-2010-online-network-experiment, shalizi-2011-homophily-contagion], thin_lines_changed: 0, changed: "the 2004 meta-analysis supports both readings, not only the one without imitation"}}
glossary: {innovation coefficient: "the Bass parameter for adoption that does not depend on earlier adopters", imitation coefficient: "the Bass parameter for adoption that grows with the number of earlier adopters", market ceiling: "the total number of eventual first-time buyers assumed by the model", right censoring: "a data series that stops before the process it tracks has finished", installed base: "the number of buyers who have already adopted"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "softened three statements about the Sultan meta-analysis to what its opened abstract states"
    - "removed 'in the United States', not in the opened abstract"
---
## Claim
First purchases of a new product over time can be described by two forces, a push that is independent of earlier buyers and a pull that grows with their number, but the fitted parameters are unstable and do not prove imitation.

## Mechanism
1. Fix a market ceiling: the number of households that will ever buy.
2. In each period some remaining households buy for reasons unrelated to earlier buyers. The innovation coefficient sets this rate.
3. Others buy at a rate that rises with the installed base. The imitation coefficient sets this rate.
4. Early on, the installed base is small. The independent push carries sales.
5. As the base grows, the pull grows. Sales accelerate. This is a positive loop; see [[feedback-loops]].
6. The pool of non-buyers empties. Sales peak, then fall.
7. Period sales trace a bell. Cumulative sales trace an S-curve.

This turns the adopter story in [[rogers-2003-diffusion-innovations]] into three estimable numbers ([[bass-1969-new-product-growth]]).

## Boundary conditions
- It models first purchases. Repeat and replacement sales are outside it.
- It assumes a fixed ceiling. Price cuts and product changes move the ceiling in real markets.
- Fits made before the peak are biased. Bias grows with noise, with fewer data points and with heavier right censoring ([[van-den-bulte-1997-bass-estimation-bias]]).
- Parameters are not constants. A meta-analysis relates them to product, country, model form and estimation method ([[sultan-1990-meta-analysis-diffusion-models]]); its opened abstract gives no directions or sizes.

## Evidence
- [[bass-1969-new-product-growth]]: the founding paper. The model was tested on 11 consumer durables. On historical data it gave good predictions of the size and timing of the sales peak. These were fits to past series, with one forward forecast.
- [[sultan-1990-meta-analysis-diffusion-models]]: a meta-analysis of 213 applications from 15 articles. The authors relate reported parameters to study design as well as to product and market. The opened abstract does not give the direction or size of these relations. Pooled estimates can serve as a prior for a new product and be updated with early sales.
- [[van-den-bulte-2004-contagion-income-heterogeneity]]: a second meta-analysis by a different team. The ratio of imitation to innovation coefficients varies by country and product in patterned ways.

Two meta-analyses with different first authors confirm that the model has been fitted many times, and the second shows that the ratio of its two coefficients varies in a patterned way. That would support a narrow descriptive claim. The grade is contested for three reasons. The opened abstracts report no pooled measure of fit. The causal reading of the imitation coefficient is disputed. No source on out-of-sample forecast accuracy is in the library. No ledger claim on the Bass model exists. No typical coefficient values appear in the verified notes, so none are given.

## Best counter-evidence
- [[van-den-bulte-1997-bass-estimation-bias]] tracked 12 innovations as observations were added. A 10% rise in observed penetration went with roughly 5% more estimated market size, 10% less imitation and 15% more innovation. The same drift appeared in simulated data where the Bass model was true by construction. In typical marketing settings, market size can be underestimated by 20% and imitation overestimated by 30%. The estimated ceiling often sits close to the last observed count.
- [[van-den-bulte-2004-contagion-income-heterogeneity]] found that where income inequality is greater, the imitation-to-innovation ratio is higher. That fits a reading with no imitation at all. The same study also found patterns that fit imitation: the ratio moved with national culture, on three of four dimensions in the predicted direction, and was higher for products with competing standards. Both readings got support. Its inputs are published fits, which carry the bias described above.
- Published fits are likely to be the successful ones.

## Rival explanations
- Heterogeneity. Households differ in income or readiness. As price falls, they buy in order of readiness. The curve is the same S, with no copying.
- Independent people responding to the same signal. Advertising, distribution and price change over the product's life. Sales rise because supply-side effort rises. In the classic data on doctors adopting tetracycline, the contagion effect disappeared once drug makers' advertising was controlled; that is one team's reanalysis of one observational data set ([[van-den-bulte-2001-medical-innovation-revisited]]).
- Selection, not influence. Buyers resemble their contacts. Clusters of buyers then look like imitation in aggregate data. See [[homophily]].

Aggregate sales data cannot separate these. Individual-level or experimental data are needed. Where they exist, for other goods, both sides show. In data on 27.4 million users of a messaging network, earlier methods had overstated peer influence on adopting an app by 300% to 700%, yet some influence remained ([[aral-2009-influence-homophily]]). Matching on observed traits cannot fully separate influence from likeness ([[shalizi-2011-homophily-contagion]]). In an online experiment that set who was linked to whom, people were much more likely to adopt after signals from several contacts than after one ([[centola-2010-online-network-experiment]]).

## Real example
Bass fitted the model to historical sales of 11 consumer durables and then used it to make a long-range forecast of color television sales ([[bass-1969-new-product-growth]]). The verified note does not record how that forecast performed, so no accuracy figure is given here.

## How to use it
- Marketing: use it to frame scenarios for peak timing and ceiling. Give ranges, not a single number.
- Marketing: for a new product with little data, start from pooled estimates for similar products and update as sales arrive ([[sultan-1990-meta-analysis-diffusion-models]]).
- Sales: a rising installed base is real proof that can be shown to later buyers. Use the true count ([[social-proof]]).
- Trading: an adoption curve fitted before the peak tends to understate the ceiling and overstate imitation. Treat any early "total market" figure as a wide probability range. Adoption is not price.

## How it fails or backfires
- Fitting three parameters to a short, smooth series. Many parameter sets fit equally well.
- Reading a high imitation coefficient as proof of word of mouth, then paying for referral schemes that add nothing.
- Treating the ceiling as fixed when price or product is changing.
- Adding free parameters to improve fit. In the 1997 study this made the drift larger.

## Diagnostic questions
1. Has the sales series passed its peak, or is the ceiling being guessed from early data?
2. Does the estimated ceiling sit just above the latest cumulative count?
3. Did price, distribution or advertising change over the series?
4. Is there individual-level evidence that buyers were moved by earlier buyers?
5. Do the estimates move each time a new data point is added?
