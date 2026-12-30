# Red-team round 2, part S2: 2 cases

Date: 2026-12-28. Agent: skeptic. Round: 2. No repo file edited except this one.

## Counts

- Units: 2. Pass: 0. Minor: 1. Fail: 1. Fail rate: 50% (1 of 2).
- Fails by class: procedure 2, rule 11 (a Timeline date and a who-moved-first act that the cited location does not hold): 1.
- Firm: 1. JC: 0.
- Could not audit: none.

Both cases were re-audited from scratch under case procedure 2. Earlier review records were not used as evidence.

What was opened today:

- 1721 report: the Internet Archive OCR text (orders of the House and Report No. 1, pp. 1 to 6, read in full) and the scanned page images of leaves n6 to n9 (heads of pp. 3, 4, 5, 6; foot of p. 4; top of p. 5).
- Federal Reserve History essay: the whole page (21 body paragraphs, chart 1 caption, endnotes 1 to 9).
- Nobel Foundation PDF of Fama's lecture: section E, pp. 374 to 376.
- OpenAlex records and abstracts: Temin and Voth 2004, Dale and others 2005, Hoppit 2002, Garber 2000, Sornette 2003, Shea 2007 (Economic History Review), Shea 2007 (Oxford Economic Papers), Chang and Feigenbaum 2006, White 1990, Rappoport and White 1993, McGrattan and Prescott 2004, Goetzmann 2015, Goetzmann and others 2026, Greenwood and others (NBER w23191).
- EconPapers abstract of Bree and Joseph 2013. Crossref records of Temin, Dale and the Dale reply. Open Library and Gutenberg records of Mackay; the Mackay preface in `library/open-texts/`.
- Federal Reserve Bulletin, February 1929 (FRASER PDF), Review of the Month, pp. 93 to 94.
- All 21 source notes, the 7 cards and 2 claims linked, `tools/carryback.py --min-score 3` on both units, grep of `library/` for South Sea, 1720, 1929, margin call and the siblings of each line, `tools/wording_check.py --cross` on both files (0 prose hits each), and a 6-word run check of the 1929 case against the essay and the Fama text (no prose run of 7 or more).

## Table

| # | case | verdict | class | finding |
|---|---|---|---|---|
| 1 | `cases/markets/south-sea-bubble-1720.md` | minor | W49, W44, P2 rule 4 | All 9 Timeline bullets and 7 who-moved-first claims stand at their locations (pp. 4 and 5 confirmed on the page images). Five wording slips, none on a date, number, order or locator. |
| 2 | `cases/markets/wall-street-crash-1929.md` | **fail (firm)** | P2 rule 11 (date and act not held at the location) | Line 49 dates the Board's public warning to 2 February 1929; para 8 gives the warning no date and n. 4 dates only the letter to the reserve banks. Line 72 says the Board "denied credit"; para 8 says it asked the reserve banks to deny it. |

## Block: fail

### 2. wall-street-crash-1929: fail, firm, procedure 2 rule 11

Checked: 17 Timeline bullets and 5 who-moved-first claims, each at its paragraph, note or caption. 16 bullets and 4 claims hold exactly. Every price, percentage and date other than the one below matches: 63 and 381 (para 1); 10 percent (para 3); 6 percent in August (para 9); 381.17 on 3 September 1929, 41.22 on 8 July 1932, 23 November 1954 (chart 1); nearly 13 and nearly 12 percent, almost half by mid-November, 89 percent (para 2); summer 1929 (para 15); fall 1930 (para 16); Babson on 5 September, Fisher on 16 and 23 October (n. 1); split votes (n. 5); Meltzer (n. 7); the bubble lesson (para 18). Fama section E, p. 376, holds the three statements of rival 3 and the selection line. All eight abstracts match. Absence lines hold against the pages read. The counter-account is the only official account held and is told fairly.

Finding 1 (Timeline, line 49). The bullet reads: "2 February 1929. The Federal Reserve Board asks reserve banks to refuse credit to member banks that lend to speculators, and warns the public about speculation (para 8; n. 4)."

- Essay para 8: the Board asked reserve banks to deny requests for credit from member banks that loaned to stock speculators, with endnote 4; then a separate sentence says the Board also warned the public. That sentence has no endnote and no date.
- Endnote 4: the requests appear in the Board's letter of 2 February 1929. It says nothing of the public warning.
- So the location holds the warning but not its date. The case uses the opposite standard six lines later (line 55: Mitchell's urging is given "with no date attached").
- Corroboration, opened today: Federal Reserve Bulletin, February 1929, pp. 93 to 94 (https://fraser.stlouisfed.org/files/docs/publications/FRB/1920s/frb_021929.pdf). The Board's public statement there refers to the letter as already sent "under date of February 2". The public warning is a second, later text. Its own day is not printed on those pages. A web search returned 7 February as the date most often given; I did not open a page that states it (one was refused with 403 and left alone), so that day is "not re-opened".

Finding 2 (Who moved first, line 72). "It denied credit to banks lending to speculators and warned the public (para 8; n. 4)." Para 8 says the Board asked the reserve banks to deny such requests. The essay does not say the Board denied credit or that any request was in fact refused. The Timeline bullet has the act right ("asks reserve banks to refuse credit"); this line does not.

Why fail and not minor: a Timeline date and a who-moved-first act are the two things procedure 2 rule 11 names. The defect is narrow: one clause in each of two lines, both at the same passage. No other line depends on it, and no twin exists in other files (grep for "warned the public", "warns the public", "February 1929").

Exact correction:

- Line 49: "2 February 1929. In a letter of this date the Federal Reserve Board asks reserve banks to refuse credit to member banks that lend to speculators ([[richardson-2013-stock-market-crash-1929]], para 8; [[richardson-2013-stock-market-crash-1929]], n. 4). The essay adds that the Board also warned the public about speculation, and gives that warning no date ([[richardson-2013-stock-market-crash-1929]], para 8)."
- Line 72: "The Federal Reserve Board, from 2 February 1929. It asked reserve banks to deny credit to member banks lending to speculators, and it warned the public; the essay does not date the warning ([[richardson-2013-stock-market-crash-1929]], para 8; [[richardson-2013-stock-market-crash-1929]], n. 4)."

Smaller points in the same file (would be minor alone):

- Line 83: "The card itself holds no data study of sales forced by margin calls." An absence line with no `(searched: ...)` list (rule 4). The fact is right: the forced-selling card says the same, with its own searched list, and a grep of `library/` for "margin call" finds no data study. Correction: add "(searched: [[forced-selling]], Evidence and Best counter-evidence)".
- Line 93: "which the Fed tried to curb (paras 3-4)". The attempt to curb is in paras 8 and 9; paras 3 and 4 hold the borrowed money and the Fed's view. Correction: "(paras 3-4 and 8-9)".

## Block: minor

### 1. south-sea-bubble-1720: minor

Checked: 9 Timeline bullets and 7 who-moved-first claims, each at its page or abstract. All hold.

- Orders of the House: committee of 13, by ballot, January 1720 old style; named a Committee of Secrecy on 16 January.
- p. 1: 574,500 pounds of stock for 1,259,325 pounds; no name from 4 February 1719 to 12 April 1720; false entries, blanks, erasures, torn leaves, books destroyed or hidden; the five-word quote.
- p. 2: 2 February 1719 old style and Royal Assent 7 April 1720; 25,000 or 30,000 pounds held; 150 to 325 per cent; no money, deposit or security; the one-way payoff; who had the power to dispose; Janssen on the blanks.
- p. 4 (page image n7, number printed): Aislabie, James Craggs and Stanhope in the green book; Sunderland through Blunt; Gibbon's 170 to 180 in February; the Craggs denial at the foot of the page.
- p. 5 (page image n8, number printed): the Duchess of Kendal, her two nieces and the Countess of Platen; Secretary Craggs; 150 per cent; Fellowes on the first application.
- p. 6: Blunt on Stanhope at about 250 while the Bill was pending.
- Abstracts of Temin and Voth, Dale and others, Hoppit, Garber, both Shea papers, Bree and Chang match the lines that cite them. Mackay: first edition 1841 (Open Library); the two-word quote is in the preface of the 1852 text.
- The absence lines are scoped to the pages and abstracts read and nothing on those pages contradicts them. The five cards and two claims are `contested`, as labelled. One quote per source, each under 15 words.

Slips (wording only):

1. Line 78 (counter-account): "The Shea rebuttal recorded in the Dale note says the receipts were correctly priced options". The rebuttal in the Dale note (Economic History Review) says the contracts carried default options set in law and that contemporaries understood them. Pricing that fits option theory is the finding of the other Shea paper (Oxford Economic Papers), recorded in the Temin note. Rival 5 on line 86 has the split right. Correction: "The two Shea papers of 2007 say the receipts were options: the rebuttal recorded in the Dale note says the contracts carried default options set in law, and the paper recorded in the Temin note says their prices fit simple option theory. Together they remove the main evidence for noise traders."
2. Line 115 (Sources): "Two outside tests on other markets do not back its method". The Bree abstract says the mechanism is not supported and the fit is supported "only partially" (7 of 11 crashes), and that the fit could have predicted one later fall. The twin lines say "partial support at best" (`wall-street-crash-1929` line 123, `minsky-kindleberger-anatomy` line 47). Correction: "Two outside tests on other markets give its method partial support at best".
3. Line 83 (rival 2): "The report was written amid public anger." No page of the report read says so; the sentence comes from the library note's own critique line, which cites nothing. Correction: cut the sentence, or write "The library note calls it a political document ([[house-of-commons-1721-committee-of-secrecy]], section Replication and critique (library note))."
4. Line 92 (What was foreseeable): the searched list omits two items that the opening absence list (line 44) says were read: [[sornette-2003-stock-markets-crash]], abstract (publisher), and [[mackay-1841-delusions]], contents and preface. Neither contains the thing said to be absent. Correction: add both to the list.
5. Line 58: "and were not substitutes" is given as Shea's argument. The Shea abstract does not use the word; it says the contracts had default options and that the Dale analysis is flawed beyond repair. The inference is fair (Dale's abstract calls the two instruments substitutable). Correction, optional: "and so, on his reading, were not the substitutes the price study took them for".

## Not re-opened

- South Sea: the 1721 report after p. 6, its later reports and annexes (the case says it did not read them). The full texts of Temin and Voth, Dale and others, Hoppit, Garber, Sornette, both Shea papers, Bree and Chang (abstracts only, as the case states). The Dale authors' 2007 reply (doi 10.1111/j.1468-0289.2007.00378.x): Crossref and OpenAlex hold no abstract; the text was not opened. The Princeton University Press page for Sornette: the abstract was read in the OpenAlex copy, which speaks of cooperative speculation; the word "imitation" on line 115 was not seen on a page opened today. The South Sea chapter of the Mackay text held in `library/open-texts/` (the case cites only contents and preface).
- 1929: the full texts of White, Rappoport and White, McGrattan and Prescott, both Goetzmann papers and Greenwood and others (abstracts only, as the case states). The Greenwood journal abstract (the NBER version was read). The Aliber chapter list. The exact day of the Board's public warning in February 1929 (see the fail block).

## Outside finds (no note; never fails)

South Sea, each seen in an OpenAlex search today:

- Frehen, Goetzmann and Rouwenhorst, "New evidence on the first financial bubble", doi 10.1016/j.jfineco.2012.12.008. Bears on the lines that say no price series and no cross-investor data were read.
- Odlyzko 2018, "Newton's financial misadventures in the South Sea Bubble", doi 10.1098/rsnr.2018.0018. One outside investor's trades; bears on "who moved first, ordinary investors".
- Acheson, Aldous and Quinn 2023, "The anatomy of a bubble company: The London Assurance in 1720", doi 10.1111/ehr.13256.
- Carlos, Moyen and Hill 2002, "Royal African Company Share Prices during the South Sea Bubble", doi 10.1006/exeh.2001.0776.
- Dale 2005, The First Crash (book), doi 10.1515/9781400851645.

1929, each seen in an OpenAlex search today:

- De Long and Shleifer 1991, "The stock market bubble of 1929: evidence from closed-end mutual funds", doi 10.1017/s0022050700039619. A bubble test from outside the White group; bears on rival 1 ("one source") and lesson 4 ("two verified sources disagree").
- Donaldson and Kamstra 1996, a dividend-forecasting test that rejects a bubble in 1929, doi 10.1093/rfs/9.2.333. A second source on the McGrattan side.
- White 2006, "Anticipating the Stock Market Crash of 1929: The View from the Floor of the Stock Exchange", NBER w12661, doi 10.3386/w12661. Bears on "What was foreseeable".
- Federal Reserve Bulletin, February 1929 (FRASER): the Board's public statement and the text of the 2 February letter. Would settle the date of the public warning.

## Notes for owners, outside the two units

- `library/bench/house-of-commons-1721-committee-of-secrecy.md`, Method (line 36): "the scan prints no clear number on pp. 4 and 5, so those two are counted by position". The page images n7 and n8 print "(4)" and "(5)" clearly, and the case (line 32) now says so. The note is behind the case (W49).
- `library/bench/rappoport-1993-bubble-1929.md`: the Thesis ("priced their loans as if they expected share prices to fall") and "What it changes in the map" ("appear to have priced crash risk") say more than the abstract, which speaks only of lenders' perceptions of the future course of prices. The note's own Key findings admit the abstract says no more. The case does not repeat the stronger wording (W44, in the note).
- On p. 5 of the 1721 report the OCR reads Holditch's figure as "zo,ooo l."; the page image shows 50,000 l. No repo file uses it.
- `python3 tools/validate.py` today prints one error, in another auditor's results file (`work/redteam-r2-L3.md`: broken link). Not in my part.
