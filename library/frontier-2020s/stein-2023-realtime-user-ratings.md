---
id: stein-2023-realtime-user-ratings
type: source-note
title: "Realtime user ratings as a strategy for combatting misinformation: an experimental study"
authors: ["Stein, Jonas", "Frey, Vincenz", "van de Rijt, Arnout"]
year: 2023
venue: "Scientific Reports, 13, article 1626"
doi_or_url: 10.1038/s41598-023-28597-x
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41598-023-28597-x
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: van-de-rijt-lab
shares_authors_with: [frey-2021-sequential-wisdom]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read: one sentence on the frontmatter labels. The frey-2021 and van-de-rijt-2019 notes both carry van-de-rijt-lab today, and the validator's functions put all three in one unit: match. This paper's record at OpenAlex: not retracted. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5 reopen"
      checks:
        - "Crossref (https://api.crossref.org/works/10.1038/s41598-023-28597-x) and OpenAlex re-fetched: three authors, Scientific Reports 13, article 1626, CC BY 4.0, no update-to; OpenAlex is_retracted false, 11 citing works, all titles read, none a comment, reanalysis or replication."
        - "Publisher PDF (https://www.nature.com/articles/s41598-023-28597-x.pdf) opened: 4,000 participants, 80 groups of 50, 25 per side, 80,000 decisions, MTurk and Prolific (pp. 2, 5); conditions with 20 groups each (p. 5); H1 68.5% against 64.0%, ATE 4.4; true 71.6 against 66.7, false 65.0 against 61.1, ATE 3.9, p = 0.049; H2 75.7 against 69.5, ATE 6.2; H3 42.1 against 50.1 and 55.7 against 60.6, ATE 4.8, p = 0.033 (p. 5); no accuracy incentives (p. 7); OSF p5byq and data dates August to December 2021 (p. 8); ideal types on a continuum (p. 2). All match."
        - "The note's flag on two cells is correct: p. 5 prints 'independent 72.9% versus conservative-first 62.9%' beside a positive ATE of 9.0, and 50.1 to 42.1 beside an ATE of 8.9. Keeping those cells as not verified is right."
        - "Grade-relevant: evidence_type large-preregistered is justified (preregistered on OSF, 4,000 people); independence_group frey-van-de-rijt is correct (Frey and van de Rijt are both authors of frey-2021)."
        - "No 7-word run shared with the abstract or full text other than the title and one marked numeric quote under 15 words. No trading advice."
redteam_fix_r1: {date: 2026-12-26, changed: "Independence label aligned with the senior author's 2019 note and an author link added to the 2021 note, so the validator joins all three as the prose says; dependents line corrected: only frontier files cite the note."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Crossref author lists opened for this paper, van de Rijt 2019 (10.1086/702899) and Frey and van de Rijt 2021 (10.1287/mnsc.2020.3713): the group label and the author link are right, and the validator joins notes by a group or by a link in either direction. The same label is also on van-de-rijt-2014-success-breeds-success and bol-2018-matthew-effect-funding, so the joined unit is wider than the three named in the prose. No card or ledger claim cites the note (grep), so no grade moves. No library note exists for the 2026 follow-up. Dependents line compared with grep. No shared run of 7 words with the abstracts or the full text.", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "Replication and critique: the line on the label of the 2021 note brought up to date; it carries the group now; deps line re-checked"}
---
## Thesis
Showing people how earlier raters judged a message's truth can make later raters more accurate, but only when the early raters are a political mix. When a message is first rated by people whose politics it flatters, and it is false, the visible tally pulls later raters toward the wrong verdict.

## Method
Record opened at Crossref (title, three authors, Scientific Reports volume 13, article 1626, published 28 January 2023, CC BY 4.0 licence, no update-to or retraction notice) and OpenAlex (W4318353732, is_retracted false). Abstract read at OpenAlex. Full text read on the publisher page (https://www.nature.com/articles/s41598-023-28597-x) and its PDF; page numbers below are PDF pages.

- Simulation model first (pp. 3-4): each agent's chance of rating correctly depends on item difficulty, an ideological bias term and the running share of correct prior ratings. Five hypotheses derived from it (H1 to H5).
- Online experiment (p. 5 and Methods, p. 8): 4,000 participants from Amazon Mechanical Turk and Prolific, half self-identified liberals and half conservatives, in 80 groups of 50 (25 of each side). Each person rated the same 20 tweet-length statements as true or false, one person at a time, giving 80,000 decisions.
- Statements (p. 8): 5 per cell of liberal or conservative leaning by true or false. True items summarised a published post-2015 finding; false items inverted one.
- Three conditions (p. 5): independent (no tally shown, 20 groups); integrated (tally shown, liberals and conservatives alternate, 20 groups); segregated (tally shown, all raters whose side the message favours go first, then the other side; 20 groups liberal-first and 20 conservative-first).
- Preregistered on OSF (osf.io/p5byq), with data and code there (p. 8). Data collected 18 August to 31 December 2021. Tests: permutation tests for H1-H3, multilevel logistic regressions for H4-H5. Analyses kept only items with average independent error below 0.5 (p. 8).
- No pay for accuracy, and raters' politics were hidden from one another (Discussion, p. 7).

## Key findings
- **Mixed order helps (H1, p. 5).** With the tally shown and sides alternating, 68.5% of ratings were correct against 64.0% in independent groups (ATE 4.4 points, p < 0.001). The gain held for true items (71.6% vs 66.7%) and for false items (65.0% vs 61.1%, p = 0.049).
- **Aligned-first helps for true items (H2, p. 5).** Liberal-first groups rating liberal-leaning true items: 75.7% vs 69.5% independent (ATE 6.2 points). Conservative-first on conservative-leaning true items: reported ATE 9.0 points.
- **Aligned-first backfires for false items (H3, p. 5).** Liberal-first groups on liberal-leaning false items: 42.1% correct vs 50.1% independent. Conservative-first on conservative-leaning false items: 55.7% vs 60.6% (ATE 4.8 points, p = 0.033).
- **No clear individual-level trend (H4, H5, p. 5).** Position-in-sequence effects predicted by the model were mostly absent or mixed. The authors suggest people may react only to lopsided tallies, not to small shifts.
- The authors conclude that real-time ratings can work on well-mixed platforms and are likely to do harm on highly segregated ones (p. 7).

## Replication and critique
- Crossref shows no correction or retraction; OpenAlex is_retracted false (checked 2026-12-13).
- Two reported pairs on p. 5 do not reconcile with their effect sizes. Conservative-first true items read "independent 72.9% versus conservative-first 62.9%" next to a positive ATE of 9.0 points. Liberal-first false items read 50.1% to 42.1%, an 8.0-point gap, next to an ATE of 8.9. The direction stated in the text and figure is clear; the exact percentages for those two cells should be treated as not verified until the OSF data are checked.
- The segregated condition is an extreme ideal type: every aligned rater goes first. The authors say real platforms sit somewhere between their two orders (p. 2).
- Not incentivised, and raters' identities were hidden, which removes the partisan signalling seen on real platforms (p. 7).
- Same authors as [[frey-2021-sequential-wisdom]] (Frey, van de Rijt) and same senior author as [[van-de-rijt-2019-self-correcting]], so it is not independent of that line. The frontmatter now joins the three: all of them carry the group `van-de-rijt-lab`, and this note also has a `shares_authors_with` link to the 2021 note. Count the three as one source.
- OpenAlex lists 11 citing works (searched 2026-12-13, all titles read). None is a comment, reply, reanalysis or replication. The nearest follow-up is a model by the first author: Stein and colleagues 2026, PNAS, doi 10.1073/pnas.2518472123 (abstract read at OpenAlex), where unconstrained exchange harmed even ideal Bayesian agents. No note yet.

## What it changes in the map
It is counter-evidence to the broad claim that seeing others' answers before your own harms the crowd. In this test, a visible running tally raised accuracy in mixed groups for both true and false items. Harm appeared only under a specific order: a false message rated first by the side it flatters. The boundary condition is ideological sorting of who answers first, not visibility as such. It also bears on crowd fact-checking tools such as Community Notes (see [[drolsbach-2023-community-fact-checked]]).

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`, `[[social-influence-makes-hits-unpredictable]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-blind-first-forecast-gain]]`, `[[hypothesis-exchange-helps-mean-hurts-vote]]`, `[[review]]`; methods: `[[forecasting]]`; other notes: `[[frey-2021-sequential-wisdom]]`.
