# Phase 8, step 2: library re-sign, notes c to f (skeptic, 2026-12-26)

85 notes re-signed against `git diff ebc3b01`. 82 pass, 3 minor. Fails: none.

## Minor fixes made in place (3)

Each is recorded in the note's `skeptic_resign_p8`.

| note | fix |
|---|---|
| `frey-2014-measuring-fund-herding` | Page count of the working paper 37 to 36, in the Method and in the `opened` record (pdfinfo on the file fetched today gives 36; a split on form feeds gives 37 because of the trailing one). Locators widened to where the sentences sit: "p. 7" to "pp. 6-7" for the no-herding line (it is the last sentence of p. 6) and "p. 8" to "pp. 7-8" for the two-samples line. "it comes out below" became "its expected value lies below", as the paper states the bias for the expected value. No direction, number or finding changed. |
| `centola-2018-how-behavior-spreads` | The link-only change dropped the locator for the Eckles abstract (read at arXiv). The sentence says abstracts were opened through OpenAlex unless stated, so the locator is restored from the old wording. |
| `centola-2018-tipping-points` | New bullet: "shares two authors with it" could be read as this paper. Now "with the Efferson paper" (Efferson and Vogt, both Crossref author lists opened). |

## New note, full source check: `dutta-2021-ira-contact-behavior` (pass)

- Record: Crossref 10.1145/3449164 and OpenAlex W3047455070 opened today. Title, seven authors, volume 5, issue CSCW1, pages 1-24, issued 2021-04-13, no update-to, not retracted.
- Full text: arXiv 2008.01273v2 fetched (5,933,487 bytes, 24 pages) and read from the title to the Conclusions. Every count, mean, percentage, P value and page locator in Method and Key findings matches. The three sums the note marks as its own arithmetic were recomputed and hold.
- Baseline: the paper says baseline users have no before-and-after values (p. 90:9) and tests each contacted group against them by Kolmogorov-Smirnov test over January 2009 to December 2016 and over 2014 to 2016 (p. 90:17). No comparison of change around a contact date is run. No step that checks the baseline for IRA contact is described.
- Causality: disclaimed at p. 90:4 and in Limitations, p. 90:21. The quote is exact, 13 words, and the only one.
- Later items: Crossref updates filter 0 results; OpenAlex 27 citing works, titles screened; none is a replication, critique or correction. The Wang 2021 abstract says what the note reports.

## `frey-2014-measuring-fund-herding`: what the opened working paper states

Working paper of 27 June 2012, Stirling repository, section 2.2.1, pp. 6-8, read today.

- Model: a simple structural model in which every fund trading a stock in a quarter buys with the quarter's overall buy probability plus or minus a herding parameter (equations 1 and 2, p. 5).
- No herding: the traditional measure has expected value zero (p. 6).
- Herding: the expected value of the traditional measure is biased downwards relative to the true herding parameter unless the number of trades in a stock-quarter is extremely large, because the adjustment factor overcorrects (p. 7). The result comes from numerical evaluation, not a closed form (p. 7; appendix A).
- The bias falls as trades per stock rise and rises with true herding (p. 7, figure 2), so differences between samples can reflect trading activity alone (pp. 7-8).
- Size: the paper does give sizes. The note does not hold them; it says the size was not read, which is true of the librarian's reading. Footnote 9 (p. 7): at 1,000 trades the expected statistic is 0.0874, with figure 1 set at a true parameter of 0.1 (appendix A). Section 3.2.1 (p. 13): in the German fund data the new measure is on average 2.8 times the traditional one. Both are from the 2012 working paper and may differ in the published article.
- Limit the paper itself names (pp. 3-4): Wylie 2005 argues that manager heterogeneity can make the traditional measure find herding where there is none. The downward bias holds under the authors' model only.

## For the librarian (not blocking)

- `frey-2014-measuring-fund-herding`: the two size statements above could be added with their locators, labelled as working-paper figures. The skeptic did not add them (W34).
- `lakonishok-1992-institutional-trading` (failed in part l-p): its condition is now met. The frey-2014 direction line is re-signed, so the failed sentence can be replaced as that fails file describes.
- `work/resign-l-p-fails.md` gives the working paper as 37 pages. The file has 36.
- `chenoweth-2011-why-civil-resistance-works`: the `lehoucq-2016-does-nonviolence-work` note records Dworschak 2023 (reproduces the book's result, then shows it is fragile; no note). The chenoweth-2011 note does not mention it. One clause pointing to the lehoucq note would close the gap without a new source.
- `chenoweth-2011-why-civil-resistance-works`: the new sentence says the Lehoucq essay "argues"; the abstract's own verb is "suggests". Passed as a fair verb for a review essay.

## Not checked

- Stored old wording replaced by a pointer (the brief exempts it): `chen-2023-youtube-subscriptions`.
- Crossref returned 429 for two author lists (10.1038/s42005-022-00845-y, 10.1098/rsos.211488). Both were read at OpenAlex instead.
- The published 2014 Frey article is paywalled. Only its abstract (EconPapers) was read; the direction rests on the 2012 working paper.
