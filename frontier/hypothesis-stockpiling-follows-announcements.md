---
id: hypothesis-stockpiling-follows-announcements
type: note
title: "Hypothesis: stockpiling spikes followed official announcements, not the sight of other people buying"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
review:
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
---
Part of [[frontier-pandemic-collective-behaviour]].

## Hypothesis

In the 2020 grocery spikes, more than two thirds of the excess purchases in a region occurred within seven days after a restriction announcement that applied to that region, and local media coverage of empty shelves adds less than one tenth to the explained variance once announcements are counted.

## Why it is plausible

Two readings exist. [[fletcher-2024-understanding-mass-panic]] treats panic buying as contagious panic: people cross a personal threshold and then copy each other under uncertainty. That matches [[threshold-models]] (contested) and [[informational-cascades]] (contested). The paper chose cases already labelled panics and ran no test.

The other reading comes from [[panic-myth]] (contested) and [[drury-2020-covid-emergencies]]: public over-reaction explains little, and blaming it hides system causes. A household told to stay home for weeks needs more food at home. Each household can reach that conclusion alone. [[haghani-2019-panic-irrationality-herding]] adds that "panic" has no agreed definition, so the label settles nothing.

The library holds no purchase data on this. The question is open.

## What would count against it

- Spikes begin before any announcement in the region and follow shelf-shortage coverage.
- Spikes occur in goods that restrictions do not make more useful at home, at the same size as in staple goods.

## Proposed test

Design: event study on archived 2020 data, using the staggered timing of regional announcements.

Data: weekly retail scanner sales by region and product category for 2019 and 2020 from a commercial panel; dated regional restriction announcements; a dated count of local news items and social posts showing empty shelves.

Sample: at least 100 regions in two or more countries, 20 product categories.

Measure: excess sales against the same week of 2019. Share of excess that falls in the seven days after an announcement. Added explained variance from shortage coverage in the preceding three days.

Confirms: more than two thirds of excess sales fall in the announcement windows, shortage coverage adds under 10% of explained variance, and spikes are concentrated in staples.

Refutes: under half of excess sales fall in announcement windows, or shortage coverage explains more than announcements do.

Feasible within a year: all data already exist.

## Rival explanations

- Independent people responding to the same signal. This is the hypothesis. Its rival is imitation.
- Imitation with a common trigger: the announcement starts the buying and copying then amplifies it. A second surge after shortage coverage, inside the window, would show this. Report the within-window shape.
- Selection, not influence: scanner panels over-represent large chains, where stock runs out later. Shortage coverage may come from small shops outside the panel.
- Supply: sales are capped by stock. Flat sales can mean empty shelves, not calm buyers. Use stock-out records where available.

## Current grade

hypothesis. No ledger claim grades panic buying. The nearest is [[mass-panic-in-disasters-is-rare]] (contested), which concerns disasters, mostly flight from physical danger.
