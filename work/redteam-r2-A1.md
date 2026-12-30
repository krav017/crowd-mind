# Red-team round 2, part A1 (application rows)

Date: 2026-12-28. Auditor: skeptic. Seed 20261225. No repo file edited.

**Counts: 18 units, 16 pass, 1 minor, 1 fail. Fail rate 5.6% (1 of 18). Fails by firmness: 0 firm, 1 JC.**

Method per row: grade label beside every link compared with the linked file's `grade` (script); Move, How it fails and Seen-in cells read sentence by sentence against the Claim, Boundary conditions, Best counter-evidence, How to use it and How it fails sections of each linked card as they stand today; cited notes opened (Thesis to Replication and critique) and, where an abstract exists, re-fetched at OpenAlex today; the cited case opened at its mechanism paragraph and lessons; `tools/carryback.py --unit` at score 0 and 3 for the three manuals; `tools/absence_check.py`; every "one / only / no case / not tested" line tried by grep of `library/`, `map/` and `cases/`; card sections diffed against commit a193277 (the sweep that last rewrote the rows) to find rows left behind; `tools/wording_check.py --offline --cross --paths` on the three files (2 hits, both in frontmatter review records, none in a row).

| # | Unit | Verdict | Class | Finding |
|---|---|---|---|---|
| 1 | `applications/marketing/crowd-patterns-in-marketing.md` t01-r01 | fail | W49 (and W48) | Row still says the lift is "often no larger than a plain request"; the social-proof card dropped that sentence on 2026-12-27 and now says the comparison is not settled. Seen-in says the giving "is not tested" though a held note reports a causal estimate. |
| 2 | `applications/marketing/crowd-patterns-in-marketing.md` t02-r06 | pass | | |
| 3 | `applications/marketing/crowd-patterns-in-marketing.md` t03-r01 | pass | | |
| 4 | `applications/marketing/crowd-patterns-in-marketing.md` t05-r02 | pass | | |
| 5 | `applications/marketing/crowd-patterns-in-marketing.md` t06-r01 | pass | | |
| 6 | `applications/sales/crowd-patterns-in-sales.md` t01-r02 | pass | | |
| 7 | `applications/sales/crowd-patterns-in-sales.md` t01-r03 | pass | | |
| 8 | `applications/sales/crowd-patterns-in-sales.md` t01-r04 | pass | | |
| 9 | `applications/sales/crowd-patterns-in-sales.md` t02-r05 | pass | | |
| 10 | `applications/sales/crowd-patterns-in-sales.md` t04-r01 | pass | | |
| 11 | `applications/sales/crowd-patterns-in-sales.md` t05-r01 | pass | | |
| 12 | `applications/sales/crowd-patterns-in-sales.md` t05-r03 | pass | | |
| 13 | `applications/sales/crowd-patterns-in-sales.md` t05-r04 | pass | | |
| 14 | `applications/sales/crowd-patterns-in-sales.md` t06-r03 | minor | unlabelled inference | "A sound offer survives both" is on no linked card and is not marked as the analyst's inference, as the file's other inferences are. |
| 15 | `applications/trading/crowd-patterns-in-markets.md` t03-r03 | pass | | |
| 16 | `applications/trading/crowd-patterns-in-markets.md` t03-r04 | pass | | |
| 17 | `applications/trading/crowd-patterns-in-markets.md` t04-r04 | pass | | |
| 18 | `applications/trading/crowd-patterns-in-markets.md` t04-r05 | pass | | |

## Failed and minor units

### 1. marketing t01-r01 (file line 78): fail, JC

**Finding A, W49, a row behind its card.** The How-it-fails cell reads: "The lift is usually small and often no larger than a plain request."

- The card it cites, `map/2-social-influence/persuasion/social-proof.md` line 34 (Claim), now reads: the amount "is usually small; whether it beats a plain request is not settled, since the original hotel towel test says yes, the one held replication says no, and a pooling of seven such studies is disputed."
- The card carried the row's exact wording until commit ff13b4b (2026-12-27, R6t), which replaced it. `git log -L` on the Claim line shows the old sentence removed and the new one added. The row was last rewritten before that and was not carried.
- Held evidence, re-opened today at OpenAlex: 10.1086/586910 (norm signs "proved superior to a traditional appeal") and 10.1371/journal.pone.0104086 (norm messages "were not more effective than the standard message"). One direct test each way. "Often" has one held study behind it.
- The ledger claim `social-proof-messaging-effects` agrees with the card: "One is held, the German towel study."

**Finding B, W48, an absence line wider than the held sources.** The Seen-in cell reads: "Whether the visible videos caused the giving is not tested."

- `library/frontier-2020s/fazio-2023-ice-bucket-prosocial.md` (a source of the cited case) reports a causal estimate. Abstract re-opened today at OpenAlex (10.1016/j.joep.2023.102624): the authors use UK longitudinal data "to investigate the causal impact" of the challenge and find that exposure raised the probability of donating money, for under a year.
- Limits that keep this a judgement call: the outcome is general giving in the United Kingdom, not gifts to the cause; the abstract does not define exposure; the note says the design was not read. So the study does not isolate the videos. But a reader of the row is told nothing was tested, and one held study did test exposure against giving.
- The line is copied from lesson 5 of the case (`cases/digital/ice-bucket-challenge-2014.md` line 127), which has the same defect and lists the Fazio abstract in its own searched list.

**Exact correction, How-it-fails cell.** Replace the second sentence with: "The lift is usually small. Whether it beats a plain request is not settled: the original hotel towel test says yes, the one held replication says no, and a pooling of seven such studies is disputed."

**Exact correction, Seen-in cell.** Replace the last sentence with: "One UK study reports that exposure to the campaign raised the probability of donating, for under a year ([[fazio-2023-ice-bucket-prosocial]], abstract: general giving, exposure not defined there, design not read). No held source separates the visible videos from the rest of the campaign."

Firmness: JC for both. Neither sentence is flatly false; each is wider than what is held, and the first disagrees with the card's own Claim as it stands today.

### 14. sales t06-r03 (How to detect it cell): minor

The cell ends "A sound offer survives both." No linked card (`normative-conformity`, `engaged-followership`, `cialdini-principles`) carries it. It echoes the disclosure test in `mind/08-ethics-line.md` line 67, which is a design test and not a finding. The same file marks its other inferences in words ("the analyst's inference; no card tests it", rows t02-r01 and t06-r02). The other three sentences of the row are on the cards: stacked cues read as pressure (cialdini-principles, How it fails), compliance without belief reverses when the audience leaves (normative-conformity, How it fails), commands and rank reduce following on the model's own evidence (engaged-followership, How it fails; the row's "may" is the fair hedge).

**Exact correction.** "A sound offer survives both; that is the analyst's inference, and no card tests it."

## Passed units: what was checked and held

- **marketing t02-r06.** Milli abstract-level claim (users did not prefer the political posts the ranker chose) is in the note and the card's How to use it. Guess 2023 abstract re-opened: less time on platform, exposure changed, no significant change in issue or affective polarization over 3 months. Piccardi abstract re-opened: about 2 points on a 100-point thermometer, 10-day experiment. Gauthier note: combined index of policy and current-event views up 0.12 s.d. when the ranked feed was switched on; affective polarization unmoved. All three Seen-in sentences match the case (line 106 and the rival paragraph, line 122).
- **marketing t03-r01.** Ugander and Aral abstracts re-opened; both sentences match in design, direction and hedge. "One experiment from one lab" equals the card's Claim and the claim `complex-contagion`; grep of `library/` for clustered, lattice and random network finds no second human test of clustered against random networks. Held seeding trials (beaman-2021, kim-2015, alexander-2022) compare seeding rules, not network shape, so "Neither is a seeding trial" and the one-lab line both stand.
- **marketing t05-r02.** Tannenberg abstract re-opened: 37 African countries, over 228,000 respondents, "substantial and significant", trust, approval and corruption perceptions, more autocratic and not more democratic countries, no size. Blair abstract re-opened: typically under 10 percentage points. Matthes abstract: r = .10. Opp and Gern abstract: expectation of repression irrelevant. No note exists for the eight-country study (ls of `library/`), so the no-note line is true.
- **marketing t06-r01.** Salganik and Watts abstract re-opened: the distortion "led to fewer overall downloads". Detection lines are on the cumulative-advantage and synthetic-consensus cards. No case lists fake reviews; the IRA case, which files fabricated peers under social-proof, is cited by the astroturf row two rows down.
- **sales t01-r02, t01-r03, t01-r04, t02-r05, t04-r01, t05-r01, t05-r03, t05-r04.** Every Move and How-it-fails sentence found on the linked card, same direction and hedge. Roider abstract re-opened (reputational concerns "do not seem to create substantial herd behavior"); it is the only laboratory test on the card and in `library/` (grep for reputational). McAdam 1986 abstract re-opened for the Freedom Summer line. Mlakar note read for the confidence and uncompromising paths (indirect effects 0.07 and -0.06).
- **trading t03-r03.** Chen and Jiang abstract re-opened: overweighting of private information on average, more on the favourable side, less and possibly reversed on the unfavourable side. Kim 2023 abstract re-opened: strategic herding incentive. "Two of the three held tests" equals the card's count for sell-side analysts (bernhardt, chen, kim); the platform study is kept apart there too. The exchange claim is `contested` and says what the row uses it for.
- **trading t03-r04.** Weizsacker and Ziegelmeyer abstracts re-opened: 2:1 odds against 1:1; one third of cascades broken, 15% after five or more matching guesses. Claim label `solid` equals the file.
- **trading t04-r04.** All four labels equal the files. Row matches the meme-stocks card (three checks; posts are not trades; fame ends the signal) and the committed-minorities Claim (no fixed percentage).
- **trading t04-r05.** Schultz abstract re-opened: very low probability for most stocks, not unusual for the hardest to borrow. Allen and colleagues 2025 abstract re-opened: 9.9% of US stocks with a price-driven squeeze in a quarter, 8.7% lender squeezes, so "higher when price-driven squeezes are counted" holds. Short covering as a small share of buy volume is in the SEC note (line 33) and the case (p. 26).

## Not re-opened

- Welch 2000 (10.1016/s0304-405x(00)00076-3) and Bernhardt 2006 (10.1016/j.jfineco.2005.07.006): OpenAlex returns no abstract. Trading row t03-r03 was checked against the two library notes for these two papers.
- Full texts behind figures that sit in notes and cases, not in my rows: Gauthier 2026 (0.12 s.d.), Mlakar 2026, the SEC staff report (p. 26), Aral 2017 Fig. 3b, the Tannenberg supplement, Sohn 2017.
- Crossref direct record for 10.1177/019027250807100404 returned a non-JSON body once; the abstract was read at OpenAlex instead and the call was not retried through another route.
- Martin 2003, experiment 2 (the majority message gets the careful scrutiny under personal stakes): no page opened; sales row t02-r05 was checked against the card.

## Outside finds and sibling defects (not in this part, no verdict given)

- `mind/playbooks/design-a-social-proof-message.md` line 29 still carries "The usual effect is small and often no larger than a plain request", the sentence the social-proof card dropped. Its own step 10 already states the unsettled version. Same W49 as unit 1. The playbook is not in the round 2 sample.
- `cases/digital/ice-bucket-challenge-2014.md` line 127 (lesson 5): "Whether the visible videos caused the giving is not tested", with the Fazio abstract in the case's sources. Same W48 as unit 1, finding B.
- No study without a note was found that bears on these 18 rows beyond those the cited notes already record (Calvo 2019, Isani 2022, Guan 2026, Kobayashi 2022, Allen 2025, Stice-Lawrence 2025).
