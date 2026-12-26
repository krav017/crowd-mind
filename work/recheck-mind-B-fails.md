# Mind final pass, second key, part B: fails

Date: 2026-12-26. Reviewer: skeptic. Diff base: `6cdd6ba`. Owner record: `mind_final_p8`. My record: `skeptic_mind_final_p8`.

Eight playbooks checked. Six pass. Two fail, both in the rewritten worked example. No other changed sentence in the two files failed.

Line numbers are those of each file today, after the `skeptic_mind_final_p8` line was added to its frontmatter.

## 1. mind/playbooks/assess-a-claim-of-mass-panic.md: fail

### F1. Fail. A statement attributed to the wrong document (line 100)

- **Text now.** "So the strongest dissent is the police force's own submission to the first inquiry, as the panel records it: large numbers of drunk fans without tickets forcing their way in. It agrees with the case on the physical route, through the gate, down the tunnel and into the pens."
- **What the case says.** [[hillsborough-1989]], Strongest counter-account, "Where it agrees", gives two things from two documents. The submission also named structural defects in the ground and its management by the club (panel, p. 16, para 77). The route through Gate C and down the tunnel was stated in a police presentation to the 1989 Police Federation meeting (panel, p. 360, paras 2.12.152-2.12.153).
- **What the page says.** Panel report PDF opened today from GOV.UK. Para 76 gives the submission's stress on crowd behaviour. Para 77 says the submission also noted structural deficiencies and the club's management. Neither names the gate, the tunnel or the pens. Para 2.12.153, in the minutes of the Federation meeting, gives the route.
- **Exact correction.** Replace the last sentence with:

  "Per the panel, the submission also named structural defects in the ground and its management by the club. A police presentation to a 1989 Police Federation meeting, in minutes the panel records, agrees with the case on the physical route: through the gate, down the tunnel and into the pens (case, Strongest counter-account)."

### Should-fix in the same edit (wording and locators; none would fail the file alone)

- **S1, line 84.** "That case cites the page of its report for every fact used below." The survivor-account facts and the first-blame line are cited in the case by abstract ([[cocking-2013-talking-hillsborough]], [[scraton-2013-legacy-hillsborough]]). Replace with: "That case cites its source and the place read, a report page or an abstract, for every fact used below."
- **S2, line 84.** The line on the count of 97 is an absence line with no search. Replace "and the pages the case read do not give the reason for the change." with "and the pages the case searched do not give the reason for the change (searched: the panel and Jones pages listed in the case's Timeline, in the paragraph on the two counts)."
- **S3, line 86.** "(case, Who moved first)" covers the origin of the blame story. The press date is in the Timeline bullet "16 to 19 April 1989". Replace the locator with "(case, Timeline, 16 to 19 April 1989, and Who moved first)".
- **S4, line 90.** "Per the panel, density in the pen where most people died was well above the safety guide's maximum." The finding is the Health and Safety Executive's, reported by the panel (p. 17, para 81; case, crowd-crush). Replace with: "Per the panel, the Health and Safety Executive found that density in the pen where most people died was well above the safety guide's maximum."
- **S5, line 94.** "Fans carried the dead and the injured on advertising hoardings". The case and the panel (p. 3) say the dead and dying. Replace "the dead and the injured" with "the dead and the dying".

### Confirmed, no change

96 dead (panel p. 3 and p. 27; panel note). 97 on the 2023 page (jones note). Four survivor accounts, the word and the conduct (cocking note). The blame story's source and the press within days (panel p. 16, paras 74-76; p. 25, para 142). The Federation minutes on "no rush" (p. 360, para 2.12.158). Tunnel, fenced pens, turnstiles, no count per pen, gate opened on police authority, no instruction to steer the incoming crowd, 1981 and 1988 crushes (pp. 6-9). Most fans on the pitch helped (p. 26, para 153). Alcohol finding (p. 15, para 72). The jury's answer (jones note). The five-source search under panic-myth. The four rivals and the independence caution match the case. Step 8 and the new Checks bullet match procedure 2. The graded answer is unchanged.

## 2. mind/playbooks/explain-a-market-move.md: fail

### F1. Fail. An order of trading stated wider than the case, and an agreement on order attributed to the SEC report (lines 96 and 102)

- **Text now, line 96.** "In trading, the report's account data show individual accounts surging first, on 13 January."
- **Text now, line 102.** "It agrees on the order of trading and on the small share of short covering."
- **What the case says.** [[gamestop-2021]], Who moved first, second paragraph: accounts surged on 13 January and heavy buying by large short holders is dated from about 22 January. It then states the limit: that measure covers buying from 19 January to 5 February only and misses positions built before 24 December 2020, so the report does not show what those holders did on 13 January. The strict audit of 2026-12-13 added that limit (case review block, fixes). The case's list of where the SEC report agrees has four items and none is the order of trading.
- **What the page says.** SEC staff report opened today (web-fetch copy, 45 PDF pages, printed page = PDF page minus 1; curl to sec.gov returned 403). P. 18: price and volume began to rise noticeably on 13 January. P. 20, note 60: unique accounts rose more than six fold that day. P. 26: buy volume, including that of holders of large short positions, rose from around 22 January and was a small fraction of the total. P. 28, note 78: the short-holder buy trades are those of 19 January to 5 February, and the account data begin on 24 December 2020. The report states no order between individual accounts and short holders.
- **Exact correction, line 96.** Replace the sentence with:

  "In trading, the report's account data show individual accounts surging on 13 January, and its measure of buying by large short holders rises from about 22 January. That measure starts on 19 January, so the report does not show what those holders did on 13 January (case, Who moved first)."

- **Exact correction, line 102.** Replace the sentence with:

  "It agrees on a buying wave of individual accounts and on the small share of short covering."

### F2. Fail. Two absence lines wider than the case's search, with no search stated (lines 98 and 100)

- **Line 98, text now.** "The case marks the tipping reading untested: no source it read measures the committed share." The case's line covers three sources and ends in that list (Mechanisms that fired, committed-minorities). The case read ten sources.
  **Exact correction.** "The case marks the tipping reading untested: the three sources it read on this point do not measure the committed share (searched: the three sources listed in the case under [[committed-minorities]])."
- **Line 100, text now.** "No source the case read reports whether accounts with no forum exposure bought at the same time, so this rival is alive and untested." The case's line lists five sources (Rival explanations, first bullet).
  **Exact correction.** "The sources the case searched do not report whether accounts with no forum exposure bought at the same time (searched: the five sources listed in the case under Rival explanations), so this rival is alive and untested."

The file's own new Checks bullet (line 81) asks that each "no source shows" line end with what was searched. Lines 98 and 100 do not meet it.

### Should-fix in the same edit

- **S1, line 90.** "That case cites the page of its report for each fact below." The forum facts are cited in the case by abstract (Lucchini, Bradley, Mancini, Desiderio). Replace with: "That case cites its source and the place read, a report page or an abstract, for each fact below."
- **S2, line 90.** "The share price surged in the second half of January and then fell back." The next paragraph dates the first jump to 13 January, and the case gives the closes of 12, 13 and 27 January. Replace with: "The share price surged from 13 January to late January and then fell back."

### Confirmed, no change

No figure from the 13 recorded as not opened is stated. The three dates were read on the page today: 11 January announcement and media attention (p. 18), 13 January (p. 18; p. 20, note 60), about 22 January (p. 26). Short interest above the float (p. 21; note). Covering likely added to the price in discrete periods (pp. 25-26). No evidence of a gamma squeeze (p. 29). Social causes outside the report's scope (p. 15). Fundamentals named beside a wish to squeeze (p. 26). Margin calls on clearing members and broker limits (p. 31; note). The six-source search under Who moved first and the report pages under liquidity-cascades match the case. The Reddit studies' frame matches the case. The answer no longer makes forced buying a joint lead, which matches the synthesis, section 3.

Steps 4 and 8 outside the example match the cards [[forced-selling]] and [[institutional-herding]] and the synthesis, sections 6 and 9. The absence line in step 4 holds (library grep for margin call, fire sale, forced sale, liquidation, deleveraging: 18 notes, none a data study of margin calls forcing sales by leveraged holders). No buy or sell instruction.

Noted, no change asked: step 8 says "One team's model says that measure reads low". That is true of the model. The claim [[institutional-herding-is-modest]] now records that a second analysis is reported to confirm the direction and is unread. The same words sit in `mind/07-failure-modes.md`, failure mode 9.

## Passed, with one note each where useful

- `audit-a-pop-science-claim`: the three tool bullets match `tools/README.md` and each tool's `--help`.
- `detect-a-late-stage-mania`: steps 1 and 4 and the worked example match the two notes, the claim and the card. No number added.
- `detect-capitulation`: steps 3 and 6 match the cards. The capitulation absence line holds (no hit in `map/`, `ledger/`, `cases/`, `frontier/` or the library notes).
- `detect-synthetic-consensus`: the three sentences match the card's Evidence and review section 6, Unknown. Note: "raised readers' estimate" is against opposing threads, with no cell without comments. The review's Suspected list also holds bot-minority convention games, which did vary the number of bots; the playbook's "neither varied" is scoped to the two experiments it names.
- `explain-a-viral-event`: one Checks bullet, matches procedure 2.
- `seed-adoption-of-a-costly-behaviour`: both changes match the two claim files and the Aral and Mlakar notes. No share or count added.

## To re-sign

Fix F1 in the first file and F1 and F2 in the second, with the should-fix lines. The skeptic then rechecks the two worked examples only.

## Second pass

Date: 2026-12-26. Diff base: `f7afa23`. Owner record: `mind_final_fix_p8`. My record: `skeptic_mind_final_2_p8`. Both files are now `verified`. No open fail remains in this file.

- `assess-a-claim-of-mass-panic`: pass. F1 and S1 to S5 are in and right against the case and the panel pages (p. 16, paras 76-77; p. 17, para 81; p. 27, para 1.5; p. 360, paras 2.12.152-2.12.153). The further narrowed lines (physical-constraint rival, jury answer named to the Jones report) say no more than the case.
- `explain-a-market-move`: minor. F1, F2, S1 and S2 are in and right against the case and the SEC pages (p. 18; p. 20, note 60; p. 26; p. 28, note 78). One wording fix in place: in the opening sentence the fall by 19 February had "the closing price" as its subject; the report gives a price low there, not a close (p. 21). It now reads "and the price had fallen far back by 19 February". No figure recorded as not opened is stated.
