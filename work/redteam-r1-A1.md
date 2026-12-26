# Red-team round 1, part A1: 18 application rows and 20 exam questions

Skeptic, 2026-12-26. Each unit re-audited from scratch against the cards, claims, cases and notes it links, as those files stand today. No repo file edited except this one. No git.

## Counts

- Units: 38 (18 application rows, 20 exam questions)
- Pass: 31
- Minor: 4 (all four are judgement calls)
- Fail: 3
  - 1 clear on its own evidence (Q67)
  - 1 clear only under this round's ruling on the "one clear success" line; a judgement call without that ruling (Q64)
  - 1 judgement call (Q58)
- Fail rate: 3 of 38 = 7.9%. Without the pure judgement call: 2 of 38 = 5.3%. Counting only the fail that stands with no ruling and no judgement: 1 of 38 = 2.6%.
- By unit type: application rows 0 fails in 18 (2 minor). Exam questions 3 fails in 20 = 15% (2 minor).
- Fails by class: W49 twin drift, a line struck from the case and still taught in the exam: 1 (Q67). W48/W49 stale count line that a held note answers: 1 (Q64). W30 number carried without the qualifier the note added from the full text, plus a held study left out: 1 (Q58).
- No grade label is wrong. All 35 grade labels in the 18 rows (script count, each compared with the linked file's `grade` field) and all grade labels in the 20 answers equal the linked file's grade today. Every linked card, claim, case and playbook exists and is `status: verified`. No sampled row gives a buy or sell instruction, and no sampled row uses fabricated proof outside the detection table.

"Clear" means a repo file shows the sentence false on its face. "Judgement" means the sentence can be defended on a narrow reading and the verdict rests on my reading of how wide it is.

## Table

| unit | verdict | class | finding |
|---|---|---|---|
| marketing t01-r01 (buyers ask what others chose) | pass | | Cells match social-proof (Claim, How it fails) and conformist-transmission (How to use). Seen-in equals case lesson 5: proof available, cause not tested. |
| marketing t01-r04 (minority choice, share growing) | pass | | Matches dynamic-norms Claim, How to use and How it fails. The replication repeated the online survey study, not the cafe count; the card says so and the row does not claim more. |
| marketing t02-r06 (feed rewards another behaviour) | pass | | Matches engagement-ranking How to use and How it fails. Seen-in equals the Meta case: exposure and time moved, polarization did not change significantly over 3 months; the "small, short-run effect on feelings" is piccardi-2025 as the case gives it. |
| marketing t03-r04 (adoption clusters among friends) | pass | | Four failure clauses trace to homophily, diffusion-of-innovations and clustering-and-weak-ties. Freedom Summer rival 1 is "the strongest rival". |
| marketing t05-r02 (loud fans, understated complaints) | pass | | Matches spiral-of-silence-model and preference-falsification. Leipzig line equals case lesson 1 and the Opp survey result (note re-read). |
| marketing t06-r02 (bought followers) | pass | | Detection only. "Cue detaches from skill" and "no attention changes nothing" are in prestige-bias and synthetic-consensus (`hypothesis`). |
| marketing t06-r05 (impersonation, hidden sponsorship) | pass | | Detection only. Bernays card is `dead` and labelled so. IRA line equals the case: attitudes measured on Twitter, no meaningful change; Facebook and Instagram not tested at the individual level. |
| sales t02-r01 (committee leans one way) | pass | | Matches group-polarization How to use and How it fails; the untested step is marked as inference. |
| sales t02-r04 (public yes, then a stall) | pass | | Matches preference-falsification and normative-conformity. Leipzig line as in the case. |
| sales t02-r05 (challenger with one backer) | pass | | All four failure clauses are in minority-influence-and-conversion (How it fails; Boundary conditions). |
| sales t03-r01 (group defers to an expert) | pass | | Matches source-credibility and prestige-bias. WTC line equals the case's source-credibility paragraph and lesson 2. |
| sales t05-r01 (risk of switching over gain) | minor (judgement) | wording | "small or absent ... for knowledgeable buyers": the card and mrkva-2020 say knowledge lowers loss aversion; it was present at every level of knowledge. |
| trading t01-r04 (price rise cited as proof of adoption) | pass | | Matches crypto-cycles Boundary conditions, Best counter-evidence and Diagnostic questions. Seen-in equals the two cases. No instruction. |
| trading t02-r01 (many assets fall, depth vanishes) | minor (judgement) | W52 wording | Seen-in says the 1929 case has no "margin data"; the case holds the 10 percent margin level. The single-seller line is not asserted in this row. |
| trading t02-r06 (public buying or reassurance) | pass | | Failure clauses are in source-credibility and reflexivity; the 1929 line equals the case's liquidity-cascades paragraph. |
| trading t04-r01 (attention spike, no new facts) | pass | | -4.7% over 20 days re-opened on Crossref (abstract of 10.1111/jofi.13183); note is `verified: true`. Failure cell equals the card's "fair reading". GameStop line: announcement 11 January, jump 12 to 13 January, per the case. |
| trading t06-r01 (one story quoted everywhere) | pass | | Matches narrative-economics. Absence line tried; see note 1 below. Housing case does rank the mechanism weakest of four. |
| trading t06-r03 (assurance outsiders cannot audit) | pass | | Tether finding (2021 order) and FTX allegation (2022 complaint) as in the two cases. "No card covers false assurance" tried by grep of map/: none found. |
| evidence Q81 (group mind) | pass | | Grades, the "no test" weak point and the one-network limit match the-group-mind and crowds-follow-shared-identity-and-norms. |
| evidence Q84 (War of the Worlds) | pass | | 5,000 households, about 2 percent, six hospitals, six-week poll and the calls rival all match the case and claim. |
| evidence Q91 (mass panic is rare) | pass | | Eight supporting sources, seed solid then contested, the definition problem, the 18 disasters and over 15,000 people, and the up-to-solid test match the claim and changelog. |
| evidence Q95 (ego depletion) | pass | | 83 studies d = 0.62; 23 labs, 2,141, d = 0.04; 36 labs, 3,531, d = 0.06; 12 labs d = 0.10; 21 labs, -0.37 against 8.6 points: all match the claim and the dual-process card. |
| markets Q22 (South Sea) | pass | | Matches the case's market-reflexivity and limits-to-arbitrage paragraphs and rivals 3 and 4. |
| markets Q27 (SVB) | pass | | Matches the case: over 40 billion dollars on 9 March, fundamentals pick victims in part, "strong for 9 March", exposure not speed. |
| markets Q30 (Bitcoin 2017) | pass | | Matches the case: 2,390 token sales, peak on the CME opening day, one coincidence on thin volume, Tether rival and its counter. |
| markets Q36 (IRA reach) | minor (judgement) | W49 wording | "both studies are observational": the answer names no two studies, and the case now holds three individual-level studies (two on attitudes, one on posting). |
| markets Q40 (tic-like behaviours) | pass | | Almost 60% of 294, about 40%, the 30-patient follow-up, the CDC visits and 66% anxiety all match the case and claim. |
| physical Q1 (Love Parade) | pass | | Waves 16:45 to 16:50, 8 plus or minus 1 per square metre, 136 statements, under half the expected entrants, cordon and the expert's simulation all match the case. |
| physical Q11 (BLM 2020) | minor (judgement) | W49 wording | "this case adds one inquiry and no test of sequence": case lesson 3 also counts one state-level before-and-after comparison (Oregon). |
| intervene Q64 (hall drinking) | fail (clear by the round's ruling) | W48, W49 | "the card's one clear success was a one-off choice": the andre-2024 note and the ledger claim hold a second positive test of correction. |
| intervene Q67 (charity challenge) | fail (clear) | W49 | "Real people and real videos were enough proof": the case struck that claim; lesson 5 says proof was available and cause is not tested. |
| intervene Q72 (smoke in a tower) | pass | | Matches panic-myth How to use and How it fails, and the WTC case on the stay-put announcement. |
| intervene Q78 (election prebunk) | pass | | Days to weeks, two days for a single exposure, boosters, games fade faster, debunking `solid`: all match the prebunking card and the durability claim. |
| predict Q48 (five analysts) | pass | | Mean is 0.62. 144 participants, the two routes of the exchange claim and extremizing as a hypothesis all match. |
| predict Q50 (Leipzig, September 1989) | pass | | Matches the card, claim and case. Absence line tried; see note 2 below. |
| predict Q53 (another squeeze) | pass | | Matches short-squeezes (Claim, Boundary conditions, definition caveat) and the GameStop case. States it is not a trading instruction. |
| predict Q55 (campaign video) | pass | | 9.6 million followers, the scaled-back April action, turnout not established and the hindsight guard match the Kony case. |
| predict Q58 (25% tipping) | fail (judgement) | W30, W49 | "into 20 groups, and 16 flipped" drops the note's own caution that 3 of the 16 switches did not last, and the answer leaves out the held 56-group test at exactly 25%. |

## Failed units

### exams/exam-intervene-ethically.md Q67: fail (clear), W49

Sentence: "Real people and real videos were enough proof."

Evidence in the repo:
- `cases/digital/ice-bucket-challenge-2014.md`, lesson 5: "Real proof was available: real people, real videos, a real cause. ... Whether the visible videos caused the giving is not tested."
- Same case, frontmatter review: "lessons 1 and 5 no longer claim spread without organization or that real proof was sufficient".
- `applications/marketing/crowd-patterns-in-marketing.md`, frontmatter: the twin sentence was removed from row 1 on 2026-12-13 for the same reason. The exam twin was not carried.

The rest of the answer holds: 99 celebrities and net worth (Ni abstract, via the case), existing fundraising networks, one study where ordinary seeds cost less (hubs card), two clocks, features of a hit.

Exact correction: replace the sentence with "Real proof was available: real people, real videos, a real cause. Whether the visible videos caused the giving is not tested."

### exams/exam-intervene-ethically.md Q64: fail, W48 and W49

Sentence (common wrong answer line): "the card's one clear success was a one-off choice."

Evidence in the repo and on an opened page:
- `library/frontier-2020s/andre-2024-climate-action-support.md`, Replication and critique: the same team reports that correcting norm misperceptions in a United States experiment raised willingness to act (Review of Economics and Statistics, DOI 10.1162/rest_a_01468, no note yet).
- `ledger/claims/pluralistic-ignorance-is-common-and-correctable.md`: "One positive test also has no note yet, so it adds no weight to the grade."
- Abstract re-opened today at https://api.openalex.org/works/doi:10.1162/rest_a_01468 (Andre, Boneva, Chopra, Falk; not retracted): correcting the misperceptions "causally raises" willingness to act against climate change and support for climate policies; norm beliefs predict pro-climate donations.
- The card also lists a second positive correction result in its own Evidence: schroeder-1998, less self-reported drinking four to six months later, with no untreated control.

Why this is marked as it is. The answer quotes the card, and the card (Boundary conditions) still says "the one clear success of correction was a one-off choice, in a single study". So the answer agrees with the card as it stands. It fails because this round ruled that line stale. Without that ruling it is a judgement call: the second test comes from one team, has no note, and its outcome is willingness to act in one sitting.

The substance of the answer survives: both positive tests are one-off choices, and correction has done little for a repeated habit such as drinking (Cochrane review on the card).

Exact correction: "Promising that the published survey will cut drinking; the positive tests of correction in the library are one-off choices (a job-service sign-up in one field experiment, and a same-team United States experiment on willingness to act that has no note yet), and correction has worked poorly for a repeated habit."

Twins of the same line, outside this sample: `map/2-social-influence/norms/pluralistic-ignorance.md` Boundary conditions; `applications/sales/crowd-patterns-in-sales.md` table 2 row 3.

### exams/exam-predict-and-forecast.md Q58: fail (judgement), W30 and W49

Sentence: "One independent test with real money put committed bot minorities of 17%, 25% or 33% into 20 groups, and 16 flipped."

Evidence in the repo:
- `library/frontier-2020s/ye-2021-inertia-trend-seeking.md`, Key findings: in 16 of 20 groups the regular players all moved to the alternative at some point, and "This is not the same as the group ending on the alternative". In 3 two-bot groups one human never moved; in two of them the others switched back and the third ended about half and half. The table still codes all three as diffusion. These lines were added from the full text on 2026-12-19.
- `ledger/claims/committed-minorities-flip-conventions.md` and the committed-minorities card both carry the qualifier ("Some of those switches did not last").
- The same card and claim give the direct measurement at the question's own share: mlakar-2026, 25% held fixed, 37 of 56 groups tipped, 30 of 56 on the preregistered full-conversion outcome. The answer does not use it. Ye at 25% alone is 4 of 6.

Why judgement. "16" is the paper's own diffusion count and is in the note. The fail rests on reading "flipped" as "ended on the new convention", which is what the question asks ("a full switch"). The answer's 50% to 75% range agrees with the held figures, so the number a student logs is not wrong; the evidence sentence is.

Exact correction: "One independent test with real money put committed bot minorities of 17%, 25% or 33% into 20 groups. In 16 the regular players all chose the alternative at some round, but 3 of those switches did not last. The same group then held 25% fixed: 37 of 56 groups tipped, 30 of 56 in full."

## Minor units (all judgement calls)

### applications/sales/crowd-patterns-in-sales.md t05-r01

Cell: "The edge is small or absent for low stakes and for knowledgeable buyers."
Evidence: loss-aversion-model, Boundary conditions ("Knowledge and experience lower it") and Evidence (mrkva-2020: "Loss aversion appeared at every level of knowledge and experience"); the mrkva-2020 note, Key findings, says the same. The card's "may be absent" is for small stakes only.
Correction: "The edge is small for knowledgeable buyers and may be absent for low stakes."
Twin outside the sample, worded more strongly: marketing table 4 row 3, "On small stakes and with expert buyers the loss effect may be absent."

### applications/trading/crowd-patterns-in-markets.md t02-r01

Cell (seen in): "[[wall-street-crash-1929]] shows the index falls only: the case has no volume, depth or margin data."
Evidence: the case Timeline gives the margin level (buyers typically put down 10 percent, Richardson para 3), and the next row of the same table says forced selling there "is inferred from margin arithmetic". What the case lacks is margin calls, brokers' loan totals and any sign of margins tightening (its own searched lists).
Correction: "the case has no volume or depth data and no record of margin calls or of margins tightening."
The known Flash Crash line is not in this row: the move asks the reader to look for one large order and does not say one seller caused the 2010 fall. It is in the linked liquidity-cascades card (Evidence, Rival explanations, Real example), which does not cite menkveld-2019-flash-crash-fragmented; the case does.

### exams/exam-explain-markets-and-digital.md Q36

Sentence: "It leads for Twitter, but is not proven: both studies are observational."
Evidence: the answer describes one study. The case, rival 2, now reads: two individual-level studies measured attitudes (Eady, Bail) and a third measured posting only and found a before-and-after rise with no control for the election calendar (dutta-2021).
Correction: "the two studies that measured attitudes are observational, and a third measured posting only."
Checked and kept: "division and distrust, not votes, were the main target". The Senate report was re-opened today (Report_Volume2.pdf, PDF pp. 4-6): finding 1 says the agency sought to help one candidate; finding 2 says the preponderance of its operational focus was on socially divisive issues and that the election was "just an additional feature". "Main" is supported; the case's wording ("beside the aim of helping one candidate") is the more complete one.

### exams/exam-explain-physical-and-movements.md Q11

Sentence: "this case adds one inquiry and no test of sequence."
Evidence: case lesson 3: "this case adds one official inquiry in its favour, one state-level before-and-after comparison, and no test of sequence inside events." The Oregon comparison is in the Timeline (July 2020) and under riot-escalation.
Correction: "this case adds one inquiry, one state-level before-and-after comparison (Oregon) and no test of sequence inside events."

## Notes on absence lines that were tried and held

1. Trading t06-r01, "The step from story to price has no direct test in the library." The nearest held study is tetlock-2007-media-sentiment: the pessimism score of one newspaper column goes with a short market fall that reverses. That is news tone, not a story with a cause and an implied action, which is the card's own definition. The line holds on that definition. A reader could fairly want the row or the card to name the tone study as the nearest test. Reported, not failed.
2. Predict Q50, "The library holds no counted base rate of such breakouts." A grep of the library for campaign counts found the Chenoweth notes, which count campaigns that already reached scale, not small marches that did or did not grow. No held note answers the line.

## Not re-opened

Numbers in these units were checked against the linked case, claim, card or note only, not against the source page, except the three pages named above (Crossref for Barber 2022, OpenAlex for Andre and colleagues, the Senate report pp. 3-7). Not re-opened at source: the Hooper and hospital figures (Q84); the maritime counts (Q91); the ego depletion and time-pressure figures (Q95); the SVB, Bitcoin, IRA exposure, tic registry, Love Parade, ACLED and Kony figures (Q27, Q30, Q36, Q40, Q1, Q11, Q55); the Ye supplement counts and the 10% to 43% band (Q58); the 144 participants (Q48).

## Finds outside the sample (not counted)

- `ledger/claims/war-of-the-worlds-mass-panic.md` (cited by Q84): says the socolow-2008 and hayes-2011 notes "failed review for wording and are not cited" and asks for a source note on Schwartz 2015. All three notes exist today with `verified: true` and `status: verified`, and the case cites all three. Stale lines (W48).
- `map/6-markets/microstructure/liquidity-cascades.md`: gives the single-seller account of the Flash Crash three times and does not cite the held menkveld-2019 note.
- Twins of the Q64 and sales t05-r01 lines, listed in their blocks above.
