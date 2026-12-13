---
id: hypothesis-stockpiling-follows-announcements
type: note
title: "Hypothesis: stockpiling spikes followed official announcements, not the sight of other people buying"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
previous_review:
  verdict: fail
  date: 2026-12-13
  checked:
    - "Cited notes fletcher-2024, drury-2020 and haghani-2019, the three cards and the ledger claim opened; grades beside links match; what each source is said to argue matches its note."
  reasons:
    - "Already partly tested, and the file does not say so. 'The question is open' rests only on the library. Keane and Neal (2021, doi 10.1016/j.jeconom.2020.07.045; abstract read on PubMed, PMID 32863535) built a daily Google-search panic index for 54 countries, January to April 2020, and found that internal movement restrictions caused short-run panic that largely faded within a week to ten days; travel restrictions did not. That is a direct cross-country test of announcement timing, with searches as the outcome. O'Connell, de Paula and Smith (2021, doi 10.1111/1475-5890.12271; abstract read on OpenAlex) used UK household scanner data and found the spike came in the days before lockdown, in storable goods, and mostly from more households buying rather than larger baskets. The hypothesis must be re-scoped to what these leave open (the share of purchase excess inside announcement windows, and the added weight of shortage coverage), and Why it is plausible must report both."
    - "The strongest counter-evidence is missing. Nagy and colleagues (2025, doi 10.1080/10696679.2025.2449923; abstract read on OpenAlex) found, with hourly fuel transaction data from a period of fixed prices in Hungary, that forum and Twitter volume did more to start panic buying than online news portals. Different good and setting, but it is the closest test of the media channel and points against the hypothesis."
    - "No absence claim names what was searched. Add the searched list once the re-scope is done."
    - "Decision gap: an announcement-window share between one half and two thirds is neither confirmed nor refuted. Make one rule decide every result."
    - "The title says 'the sight of other people buying', but the test measures media coverage of empty shelves. Say that coverage is a proxy and name what it misses, such as what people saw in their own shop."
  fixes:
    - "The nearest ledger claim was said to concern only flight from physical danger; its supporting list includes the COVID-19 paper by Drury. Reworded to 'disasters, mostly flight from physical danger'."
  librarian_requests:
    - "Add source notes for doi 10.1016/j.jeconom.2020.07.045 (Keane and Neal 2021), doi 10.1111/1475-5890.12271 (O'Connell, de Paula and Smith 2021) and doi 10.1080/10696679.2025.2449923 (Nagy and colleagues 2025). Optional: doi 10.1371/journal.pone.0246339 (Bentall and colleagues 2021, UK and Ireland surveys of over-purchasing)."
  notes:
    - "2026-12-13 theorist rewrite: added What is already tested (Keane 2021, O'Connell 2021, Nagy 2025 as strongest counter-evidence, Bentall 2021 as context); re-scoped to the share of purchase excess in storable goods inside 10-day windows after internal movement restrictions or advance guidance, window length taken from Keane; one decision rule (S >= 0.67 and delta R-squared < 0.10 confirms, everything else refutes); stated that shortage coverage is a proxy for seeing others buy and what it misses; travel restrictions added as a placebo; searched list added. UK dates from the Institute for Government lockdown timeline, opened 2026-12-13."
    - "2026-12-13 theorist update: UK dates (16 March 2020 guidance, 23 March 2020 lockdown announced, 26 March 2020 in force) now cite the source note institute-for-government-2021-lockdown-timeline instead of an uncited page; the 26 March in-force date added; no change to the hypothesis, test or rules."
review:
  verdict: minor
  date: 2026-12-13
  notes:
    - "Re-review of the 2026-12-13 rewrite, verdict minor. All five earlier fail reasons fixed: What is already tested reports Keane, O'Connell and Nagy; the hypothesis is re-scoped to the share of storable-goods excess inside 10-day windows and to the added weight of shortage coverage; Nagy is stated as the strongest counter-evidence with its limits; a searched list is present; one decision rule decides every outcome; the proxy is named and what it misses (own shop, street queues, friends and family, private messages) is stated, with proxy failure listed as a rival."
    - "Abstracts re-opened: Keane at Europe PMC (PMID 32863535: 54 countries, 1 January to 30 April 2020, internal movement restrictions at home or abroad, panic fading in a week to ten days, early ones more, travel restrictions none); O'Connell, Nagy and Bentall at OpenAlex. Every statement in the file matches. Institute for Government timeline PDF re-opened (16, 23 and 26 March 2020 as written; creation date 18 February 2021). The three searched-list finds (Hall 2021, Lwin 2023, Ntontis 2022) re-opened at OpenAlex and match their descriptions; none is used as support."
    - "Fixed in place (wording): Bentall context said 'several anxiety and trait measures'; the abstract lists depression and death anxiety as distress, plus authoritarianism and paranoia, so now 'several distress and trait measures'. Confirms said S of 0.67 or more while the Hypothesis says at least two thirds; a share between 0.667 and 0.67 fell in neither reading. Both rules now say two thirds, so the hypothesis and the rule agree."
    - "Grades beside links match (threshold-models, informational-cascades, panic-myth and mass-panic-in-disasters-is-rare all contested). Library grep for panic buying, stockpiling and over-purchasing confirms the five notes listed, plus the dates-only timeline note."
    - "Not blocking, for the theorist: the sample floor (100 regions, two countries) is a design target, not a stated precondition; say what happens if fewer regions are available."
---
Part of [[frontier-pandemic-collective-behaviour]].

## Hypothesis

In the March to April 2020 grocery spikes, at least two thirds of the excess purchases of storable goods in a region fell within the 10 days that start on the day an internal movement restriction, or official advance guidance about one, was announced for that region; and local coverage of empty shelves in the three preceding days raises the explained share of daily excess (R-squared) by less than 0.10 once announcements are in the model.

The title's "sight of other people buying" is measured here by a proxy: dated coverage of empty shelves in local news and public social posts. The proxy misses what people saw in their own shop, queues in their street, what friends and family told them, and private messages. A confirmation would show that public shortage coverage added little; it would not rule out face-to-face imitation.

## What is already tested

Three studies bear on this directly. None measures the share of purchase excess inside announcement windows across regions with staggered timing, which is what remains open.

- **Search data, 54 countries.** [[keane-2021-consumer-panic-covid]] built a daily panic index from Google searches, 1 January to 30 April 2020. Announced internal movement restrictions, at home or abroad, caused substantial short-run panic that largely faded within a week to ten days. Early restrictions caused more panic than later ones. Travel restrictions did not appear to cause panic. Limits: the outcome is search interest, not purchases, and the abstract gives no effect sizes. This study supports the hypothesis on timing and narrows its trigger to internal movement restrictions. The 10-day window above is taken from its fade time.
- **Purchase data, United Kingdom.** [[oconnell-2021-pandemic-panic-buying-uk]] used household scanner data. Demand for storable products rose sharply in the days before lockdown. Most of the extra demand came from more households than usual choosing to buy, not from larger baskets. Every socio-economic group bought more, wealthier households most. One country, one wave, no percentages in the abstract. The spike before lockdown matters for the design. The United Kingdom lockdown was announced on 23 March 2020 and came into force in law on 26 March, but the Prime Minister had told people to stop non-essential contact and travel on 16 March ([[institute-for-government-2021-lockdown-timeline]]). Whether the spike follows the hypothesis depends on counting that advance guidance as an announcement. The hypothesis counts it, and the announcement list must be frozen before sales data are opened.
- **Strongest counter-evidence: hourly fuel data, Hungary.** [[nagy-2025-online-media-fuel-panic-buying]] joined hourly fuel transactions from one company with counts of online media impressions during a shortage under fixed prices. Forums and Twitter did more to start panic buying than online news portals, and keyword volume helped predict buying. Peer chatter is the channel most likely to carry reports of other people buying and of empty pumps. Limits: Granger tests show which series leads, not cause; a common shock could drive both; one good, one country, one company. The comparison is social media against news portals, not against official announcements, so it does not test the hypothesis head on. It is still the closest test of the media channel, and it points against it.

Context: [[bentall-2021-pandemic-buying]] found in UK and Irish surveys that about three quarters of people reported minimal over-purchasing, and that over-purchasing rose with income, children at home and several distress and trait measures. That fits many households shifting a little, as O'Connell found, and says nothing about timing.

## Why it is plausible

Two readings exist. [[fletcher-2024-understanding-mass-panic]] treats panic buying as contagious panic: people cross a personal threshold and then copy each other under uncertainty. That matches [[threshold-models]] (contested) and [[informational-cascades]] (contested). The paper chose cases already labelled panics and ran no test.

The other reading comes from [[panic-myth]] (contested) and [[drury-2020-covid-emergencies]]: public over-reaction explains little, and blaming it hides system causes. A household told to stay home for weeks needs more food at home. Each household can reach that conclusion alone. [[haghani-2019-panic-irrationality-herding]] adds that "panic" has no agreed definition, so the label settles nothing.

The partial tests lean to the second reading on timing: panic searches rose after internal movement announcements and faded within about ten days, and UK buying spread across many households in the days before lockdown. Neither separates an announcement from the shortage reports that followed it. Nagy's fuel case leans the other way on channel.

## What would count against it

- Excess purchases that begin before any internal movement announcement or advance guidance in the region, and follow shortage coverage.
- Shortage coverage that leads purchases within announcement windows, as social media led fuel buying in [[nagy-2025-online-media-fuel-panic-buying]].
- Spikes in goods that restrictions do not make more useful at home, at the same size as in storable staples.

## Proposed test

- **Design:** event study on archived 2020 data, using the staggered timing of regional announcements.
- **Data:** daily retail scanner sales by region and product category for 2019 and 2020 from a commercial panel. A dated list of regional internal movement restrictions and official advance guidance, compiled from government sources and frozen before sales data are opened. Travel restrictions are listed separately as a placebo, since [[keane-2021-consumer-panic-covid]] found they did not cause panic. A dated daily count of local news items and public social posts showing empty shelves, coded by two coders. Stock-out records where available.
- **Sample:** at least 100 regions in two or more countries, 20 product categories.
- **Measure:** excess sales against the same day of week in the matched 2019 week. Share S of total excess in storable goods, 1 March to 30 April 2020, that falls in the 10-day announcement windows. Increase in R-squared, call it delta, when shortage coverage in the preceding three days is added to a model of daily excess that already contains the announcement windows.
- **Confirms:** S is two thirds (0.667) or more, and delta is below 0.10.
- **Refutes:** every other result, that is, S below two thirds, or delta of 0.10 or more. One rule decides every outcome.
- **Reported, not decisive:** S for travel-restriction windows, which should be near what chance placement predicts; the within-window shape of excess, to look for a second surge after shortage coverage; S by household income group.
- **Feasible within a year:** all data already exist.

## Rival explanations

- **Independent people responding to the same signal.** This is the hypothesis. Its rival is imitation.
- **Imitation with a common trigger.** The announcement starts the buying and copying then amplifies it. A second surge after shortage coverage, inside the window, would show this. The within-window shape is reported for that reason.
- **Selection, not influence.** Scanner panels over-represent large chains, where stock runs out later. Shortage coverage may come from small shops outside the panel. Household scanner panels, as in [[oconnell-2021-pandemic-panic-buying-uk]], reduce this bias.
- **Supply.** Sales are capped by stock. Flat sales can mean empty shelves, not calm buyers. Stock-out records are used where they exist.
- **Proxy failure.** If people copied what they saw in their own shop and that never reached news or public posts, the coverage measure misses the imitation channel and delta understates it.

## Searched

Searched 2026-12-13 for tests of announcement timing against peer or media signals in 2020 buying.

- Library grep for panic buying, stockpiling and over-purchasing. Found five notes: [[keane-2021-consumer-panic-covid]], [[oconnell-2021-pandemic-panic-buying-uk]], [[nagy-2025-online-media-fuel-panic-buying]], [[bentall-2021-pandemic-buying]] and [[fletcher-2024-understanding-mass-panic]]. None computes the share of excess purchases inside announcement windows.
- OpenAlex: "panic buying lockdown announcement scanner data event study", "panic buying empty shelves media coverage social contagion", "stockpiling COVID-19 regional announcements retail sales difference-in-differences", all 2020 onward. Relevant finds with abstracts opened at OpenAlex and no note, so not cited as support: Hall and colleagues 2021, Economies, doi 10.3390/economies9020046 (Christchurch transaction data, spending rose sharply in anticipation of lockdowns); Lwin and colleagues 2023, Computers in Human Behavior Reports, doi 10.1016/j.chbr.2023.100361 (Singapore daily supermarket sales correlated with online discourse for staples and canned food, not for appliances); Ntontis and colleagues 2022, PLOS ONE, doi 10.1371/journal.pone.0264618 (23 interviews; some people said they bought more in response to others stockpiling). None tests staggered regional windows against shortage coverage.

## Current grade

hypothesis. No ledger claim grades panic buying. The nearest is [[mass-panic-in-disasters-is-rare]] (contested), which concerns disasters, mostly flight from physical danger.
