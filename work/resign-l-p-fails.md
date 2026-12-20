# Phase 8 step 2: library re-sign, part l-p. Failed notes

Skeptic, 2026-12-20. 94 notes checked against `git diff ebc3b01`. 92 pass, 1 minor, 1 fail.

## Fail

### library/bench/lakonishok-1992-institutional-trading.md

- Where: `## Replication and critique`, last bullet, the sentence "That note does not hold the direction of the bias."
- Why it fails: the linked note [[frey-2014-measuring-fund-herding]] was also edited today and now holds the direction. Its Key findings record a downward bias from the authors' 2012 working paper (section 2.2.1, p. 7). The skeptic opened that PDF today at the University of Stirling repository (HTTP 200, 37 pages) and read p. 7: the expected value of the traditional measure lies below the true herding parameter unless the number of trades in a stock-quarter is very large, because the adjustment term corrects too much. The sentence is a false absence claim about the repository.
- What passes: the sentence before it (structural alternative; bias shown under a simple model of trading; bias depends on the data set) matches the EconPapers abstract fetched today.
- Exact correction (librarian): replace the failed sentence with the direction, taken from the opened page and worded as in the frey-2014 note, for example: "Its working-paper version says the traditional measure understates herding unless a stock has very many trades in the quarter (section 2.2.1, p. 7; see that note). The size of the shortfall in real samples was not read." Or cut the sentence. Do this only after frey-2014 itself is re-signed; if its direction line fails there, cut the sentence here.
- Twin check (W27): the same absence may sit in the card [[institutional-herding]] and the ledger claim [[institutional-herding-is-modest]]; both cite frey-2014.

## Minor, fixed in place

### library/bench/perry-2019-credibility-incredulity.md

- Method, second sentence. Today's rewording said Murata "ran" the unpublished study. The abstract says only that the study is by him and unpublished. Now: "The source is a study by Taketo Murata, who was Milgram's assistant; it was not published." No number or finding changed.

## Advisories (no action required for the pass)

- mclean-2016-academic-research-predictability: the new sentences give hou-2020 as support for the artefact reading. The hou note also records two papers on the other side (Chen and Zimmermann; Jensen, Kelly and Pedersen), neither with a note. Under the no-new-notes rule the sentence stands; a later pass could add one clause pointing to the hou note's counter-evidence.
- lucchini-2022-reddit-committed-minorities: the Cards line names three cards and one case. Two frontier files also cite the note (frontier-retail-investors-and-social-finance, review). Not cards, so not an error.
