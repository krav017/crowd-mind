# Librarian part C (R1 follow-ups): handoffs, phase 8 step 2

Date: 2026-12-26. Author: librarian. Eight library notes changed and set to `status: draft`; one note second-keyed and left verified. Twins were listed with `python3 tools/twins.py --slug <slug>` for each note. Only lines outside `library/` that are now stale or thin are listed, each with a corrected sentence written from the source note.

## Notes changed

| note | status now | what changed |
|---|---|---|
| `lakonishok-1992-institutional-trading` | draft | Failed absence sentence replaced by the direction of the bias. Overall measure 0.027 added as a secondary report. |
| `frey-2014-measuring-fund-herding` | draft | Two sizes added to Key findings, with the data period. |
| `wermers-1999-mutual-fund-herding` | draft | Second key on the cut: pass. Direction of the bias added. |
| `bikhchandani-1992-informational-cascades` | draft | Two studies linked to their notes; stale batch line replaced. |
| `ardia-2025-revisiting-retail-order-imbalance` | draft | Two sentences from the published abstract. |
| `bernays-1928-propaganda` | draft | Subject of the 1929 march no longer credited to the Murphree abstract. |
| `murphree-2015-torches-of-freedom` | draft | Same; Topic 2021 marked as an outside find with its reading recorded. |
| `abrams-1990-self-categorization-influence` | draft | Kept note of the duplicate pair; content merged in; `independence_group` set. |
| `schkade-2010-deliberation-extremism` | verified | `librarian_second_key_p8`: pass. Body unchanged. |

## For the skeptic

Countersign the eight draft notes (two-key rule).

### 1. `ledger/claims/institutional-herding-is-modest.md` (material; grade is the skeptic's call)

Source for all three: note `frey-2014-measuring-fund-herding`, Key findings. The figures are from the authors' 2012 working paper (University of Stirling repository), not from the published article.

- Line 60, last sentence, stale: "The direction and size of the bias were not read on an opened page, and the correction holds only if the trading model is right."
  Corrected: "Under the authors' model the measure reads below the true level when herding is present, unless a stock has a very large number of trades in the quarter (working-paper version, section 2.2.1, pp. 6-7). Two sizes are recorded, both from the working paper: with true herding set at 0.1, the measure is still expected to read 0.0874 at 1,000 trades (footnote 9, p. 7), and in German fund data the corrected measure averages 2.8 times the old one, 0.1526 against 0.0545 (p. 13; table 5, p. 31). The correction holds only if the trading model is right."
- Line 60, third sentence: "(note, Key findings; abstract only)" is now too narrow. Corrected: "(note, Key findings; published abstract, with sizes from the 2012 working paper)".
- Line 70, stale: "It does not show, on any page opened, that the bias runs toward zero in the samples behind this claim. So the test is not met on 2026-12-20."
  Corrected: "Its working-paper version shows that, under the authors' model, the bias runs toward zero whenever herding is present and trades per stock are not very many. In German data the corrected measure averages 2.8 times the old one. The paper does not re-run the United States samples behind this claim, and the size of the shortfall there is not on any page opened. So the direction is settled under one model and the size for these samples is not."
- New in the `lakonishok-1992` note: the working paper quotes that study's overall measure as 0.027, read by its authors as 52.7% of managers on one side and 47.3% on the other when an even split is expected (section 2.1, p. 4). A secondary report, not checked against the primary text. Line 51 can carry it with that label.

### 2. `ledger/claims/retail-attention-herds-predict-poor-returns.md`, line 41 (optional; first listed in `work/fix-librarian-A-handoffs.md`)

- Thin, not wrong: "...the two ways of flagging retail trades led to different conclusions for those years".
  Add: "The quote-midpoint method backed the original results more strongly than the original rule did, and the authors trace most of the gap to bid-ask spreads, which were wider in those years (note, Key findings; published abstract)."

## For the theorist (map)

### 1. `map/6-markets/herding/institutional-herding.md`, line 75

- Stale clause: "the size of the shortfall in real samples was not read".
  Corrected: "the size of the shortfall in the United States samples was not read; in the German data the corrected measure averages 2.8 times the old one, and under the model the old measure reads 0.0874 at 1,000 trades when true herding is 0.1 (note, Key findings; working-paper figures, p. 13 and footnote 9, p. 7)".
- The locator in the same line, "section 2.2.1, p. 7", is "pp. 6-7" in the note after the skeptic's re-sign.
- Line 61 can add the 0.027 figure for `lakonishok-1992` with its label (secondary report through the Frey working paper, section 2.1, p. 4).

### 2. `map/1-foundations-history/mass-society-propaganda/bernays-engineering-consent.md`, line 85

- Not supported by the cited note: "Women smoked in public as a staged protest arranged by Bernays."
  The Murphree abstract names the march and does not say what it was about. Corrected: "A staged event arranged by Bernays. The abstract behind the note does not say what the march was about; an outside find with no library note, Topic 2021 (doi 10.1108/jhrm-05-2021-0019, abstract only), ties the campaign to women smoking. That is context, not support."
- Same line, last sentence: "The study measured coverage, not smoking, so it cannot say how many women changed their habit."
  Corrected: "The study measured press coverage, not behaviour, so it cannot say what anyone did because of the march."

### 3. Abrams 1990, after the orchestrator repoints the links

- `map/1-foundations-history/modern-turn/self-categorization-theory.md` (lines 7, 46, 58) and `map/3-emotion-identity/needs/uncertainty-identity.md` (lines 7, 36) cite the dropped slug. Their sentences agree with the kept note; only the slug changes.
- `uncertainty-identity` cites this paper next to four other notes with Hogg as an author (`hogg-2007-uncertainty-identity`, `choi-2019-self-uncertainty-meta`, `hogg-2001-social-identity-leadership`, `barreto-2017-prototypical-leaders`). The single group field cannot hold that overlap. The card is contested, so no grade moves; count them by hand if the grade is ever raised.

## For the orchestrator

### Abrams 1990 duplicate (PROGRESS R7)

Kept: `abrams-1990-self-categorization-influence`. Not edited, not deleted: `library/bench/abrams-1990-knowing-what-to-think.md`.

Files that link or name the dropped slug `abrams-1990-knowing-what-to-think`:

- `map/1-foundations-history/modern-turn/self-categorization-theory.md`: `sources` (line 7), lines 46 and 58.
- `map/3-emotion-identity/needs/uncertainty-identity.md`: `sources` (line 7), line 36.
- `library/bench/turner-1987-rediscovering-social-group.md`: lines 31 and 38.
- `ledger/claims/conformity-under-ambiguity-and-unanimity.md`: line 36 (text inside a frontmatter record, not a link) and line 60 (names "a draft second note").
- `library/bench/abrams-1990-self-categorization-influence.md`: frontmatter record only (plain text, not a link).
- `PROGRESS.md` line 39. Generated: `INDEX.md`, `library/BIBLIOGRAPHY.md`.
- `work/`: absence-report.json, absence-report.md, absence-triage-T3.md, fix-librarian-A-handoffs.md, fix-skeptic-ledger-2-handoffs.md, resign-a-b-fails.md, resign-q-z-fails.md, wording-batch-1.txt, wording-cross-report.json, wording-report.json, wording-report.md, and this file.

`independence_group: social-identity-crowd-network` is now on the kept note. The dropped note already carried it, so no unit count changes. Reason is in the kept note's `librarian_fix_p8.independence`.

Correction found while merging: the dropped note says two authors are shared with the 1987 book. The author lists show three (Wetherell, Hogg, Turner). The kept note says three.

### A library note outside this brief

- `library/bench/bernays-1947-engineering-consent.md`, line 41: "the 1929 cigarette march". No held abstract says the march was about cigarettes; the Topic 2021 abstract (no note) does. Not edited: the note is not in this brief. Suggested wording: "the 1929 Torches of Freedom march".

## Not read

- The published Frey, Herbst and Walter article (paywalled): only its abstract. The two sizes are working-paper figures.
- The Lakonishok, Shleifer and Vishny article: the 0.027 figure is a secondary report.
- Murphree 2015 and Topic 2021 full texts: abstracts only.
- No 403 or captcha was met in this pass.
