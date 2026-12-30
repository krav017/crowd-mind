# Red-team round 2, part F1 (skeptic, 2026-12-28)

Counts: units 1, pass 0, minor 1, fail 0, fail rate 0%.

No repo file was edited. Scratch files are in the auditor's own scratch folder (`rt2-F1/`).

| unit | verdict | class | finding |
|---|---|---|---|
| `synthesis/unified-model.md` | minor | completeness (near W50, not a fail) | No wrong fact, number, grade, bin or absence line found in the eleven checks. Two places list less than the library and the cases hold: the depletion row (line 184) leaves out the held 2021 multi-laboratory study, and the Movements first-mover cell (line 161) accounts for six of ten cases. Neither changes a conclusion. |

## What was checked (the eleven checks, whole file)

1. **Grade labels.** Script over all links: 437 links, 288 unique targets, all exist and all have status `verified`; 102 source notes, all `verified: true`; 198 grade labels beside links, 0 differ from the linked file's frontmatter. Line 23 counts equal `tools/stats.py` (136 cards, 5 solid; 84 claims: 7 solid, 57 contested, 14 dead, 6 hypothesis). The 14 rows of section 4 are the 14 dead claims.
2. **Glosses after a grade.** Every gloss in section 1 and in the Cards lines of links 1 to 11 was read against the card's Boundary conditions, Evidence or Best counter-evidence. All found, for example `emotional-contagion-mimicry` body line 28, `engagement-ranking` line 17, `limits-to-arbitrage` lines 16 and 34, `forced-selling` line 29, `networked-protest` lines 40 and 41, `political-opportunity` line 39, `bass-diffusion-model` line 18, `threshold-models` lines 15 and 28.
3. **Claims about what a card says.** Sections 6 and 7 against `forced-selling`, `short-squeezes`, `liquidity-cascades`, `network-degree-and-hubs`, `prebunking`, `policing-legitimacy`, `minsky-kindleberger-anatomy`: all match. "No card uses either" and "no card uses it" (lines 184, 185): grep of `map/` for both claim slugs and for depletion and power posing gives 0 hits.
4. **Numbers.** About 150 figures traced to the linked verified note. A script that looks for every number beside a source link in the linked note left only parsing artefacts (a spelled-out "Twenty-three", years in neighbouring sentences). Re-fetched today: 12 OpenAlex abstracts, the arXiv API records of the two disclosure preprints, and the OpenAlex citing list of the 2025 depletion study (see below).
5. **Case tests.** Each Case test line and the regime table against the Timeline, Who moved first and Strongest counter-account of the 34 cases the file names. All match. The GameStop margin dates match case lines 98 and 99 (27 January, SEC staff report p. 31; 28 January 5:11 a.m., House report p. 51).
6. **Dead, contested, hypothesis.** No dead claim is used as a mechanism. Each hypothesis named comes with its test or its hypothesis file.
7. **Absence lines.** Each tried by grep over `library/`, `map/`, `cases/`, `frontier/`, and against `tools/absence_check.py` (39 statements for this file, candidates read) and `tools/carryback.py --unit unified-model --min-score 3` (95 candidates, 25 thin lines read). All hold: no card on endings, on risk compensation or on the step from attitude to behaviour; no case names the 15 cards of line 284 (script: none appears in any case); 64 of 136 cards in no case's mechanisms list (script: 64); four of five solid cards in no case; no threshold measured beforehand in any case; no data study of margin calls forcing sales; no randomised or matched test of policing inside crowds; no study that orders posts against withdrawals; every feed experiment treats individuals; one held towel replication (7 towel notes, one typed replication); no independent confirmation of the dissenting-ally drop; no outside repeat of the 2025 depletion task pair. Every "no note of its own" line was tried: none of the studies it names has a note, and none is one of the 14 papers added on 2026-12-27.
8. **Frontier bins.** Section 8 against `frontier/review.md` lines 676, 730, 751, 761, 766, 788, 792, 806, 862, 886 and the Unknown bullets at 696 and 780: all ten items sit in the bin the review gives them, and the large-holders line of the regime table is Shown and contested there (line 730).
9. **Rules.** No buy or sell instruction. Section 7 keeps fabricated proof out of scope. `wording_check.py --offline --cross --paths synthesis`: 0 prose hits, 0 long quotes.
10. **Stale state.** `forecasts/log.csv`: 12 rows, all dated 2026-12-13, resolve dates 2027-06-30 to 2027-12-31, no outcome. All 40 cases verified. `08-ethics-line` is now verified. Round 1 counts equal DECISIONS line 109; the 18 and 206 figures equal DECISIONS lines 96 and 97, and none of the 18 figures listed in `work/twins-triage-TW3.md` is quoted in this file. `validate.py`: 0 errors.
11. **Missing or misleading.** Two completeness points, below.

## Minor: `synthesis/unified-model.md`

**(a) Line 184, depletion row.** The evidence cell gives, for short first tasks, the two multi-laboratory projects (d = 0.04 and d = 0.06, one unit) and then the 2025 study. The library also holds `dang-2021-ego-depletion-multilab`: preregistered, 12 laboratories, 1,775 participants, a Stroop first task that the paper itself counts as brief, d = 0.10, small and significant (note, Key findings). It is in the `supporting` list of both claims the row links, and the `ego-depletion` claim gives the short-task range as 0.04 to 0.16. The row's "Say instead" cell ("near zero to very small") covers that value, so no sentence is false and the conclusion stands; the evidence cell alone reads as if every short-task multi-laboratory test was null. Not failed: the omitted study is the same unit as the 2025 study the row does cite, its size is inside the range the row states, and the grade does not turn on it.

Correction: after the sentence on the two projects add "The 2025 team's earlier preregistered study, 12 laboratories and 1,775 participants with a brief first task, found d = 0.10, small and significant ([[dang-2021-ego-depletion-multilab]]); it is one unit with the 2025 study."

**(b) Line 161, Movements cell.** It reads "An organised core where a case names one (freedom-summer-1964, capitol-january-6-2021, tahrir-square-2011); none named in three of ten cases". Three plus three leaves four cases unaccounted. Their Who moved first sections also name organisers: coordinating platforms including Taksim Solidarity before the sit-in (`gezi-park-2013`), CHRF for the June marches (`hong-kong-protests-2019`), the church circle that set the time and place (`leipzig-monday-demonstrations-1989`), and the Adbusters call, the planners and "a core, on one reading" (`occupy-wall-street-2011`). The three with none named are `black-lives-matter-2020`, `gilets-jaunes-2018` and `tea-party-2009`; that count is right.

Correction: "An organised core where a case names one ([[freedom-summer-1964]], [[capitol-january-6-2021]], [[tahrir-square-2011]]); organisers who set the call, the time or the place without steering the crowd in four ([[gezi-park-2013]], [[hong-kong-protests-2019]], [[leipzig-monday-demonstrations-1989]], [[occupy-wall-street-2011]]); none named in three of ten ([[black-lives-matter-2020]], [[gilets-jaunes-2018]], [[tea-party-2009]])."

**(c) Line 237, wording only.** "Outside observational studies compare towns or city-days": the held studies also use eight divisions by day (`siddiqui-2025-bangladesh-repression-backfire`) and countries (`onursal-2026-arrests-delay-protest`). Correction: "compare towns, city-days, divisions or countries".

Leads read and found already handled or not bearing: `franzen-2023-asch-replication` and `bond-2005-group-size-conformity` (no dissenter test), `cipriani-2009-herding-professionals` (same laboratory as the 2005 study, so "two teams" holds), `stray-2026-prosocial-ranking-challenge` (0.03 s.d., consistent with "small or undetected"; its ranker is not a deployed one), `freiling-2025-industry-control-reply` and `kelly-2025-rushing-to-judgment` (do not touch the figures used), `barrie-2025-llm-data-leakage` (does not test the tipping range), `sun-2025-prebunking-ipd-network-meta` and `modirrousta-galian-2023-gamified-inoculation` (same direction as the blanket-doubt line, which follows the card's own sentence), `hackenburg-2026-ai-out-persuades-experts` (the Shown line is scoped to ordinary people), the 2026 working paper logged in `barber-2022-attention-induced-trading` (narrows the loss to the top 5% of popularity jumps; the card keeps the main result and so does the gloss).

## Opened today

- OpenAlex abstracts, all `is_retracted` false: Hagger 2016 (k = 23, N = 2,141, d = 0.04, interval -0.07 to 0.15); Vohs 2021 (k = 36, N = 3,531, d = 0.06 not significant, exploratory 0.08); Kalla and Broockman 2018 (40 field experiments, nine new, zero); Hölbling 2025 (7 studies, 17,422 participants, no significant difference, substantial heterogeneity); Foxcroft 2015 (70 studies, 44,958 participants, SMDs -0.06 to -0.21 at four months or more, judged too small for policy or practice); Gauthier 2026 (affective polarization unchanged in both directions); Centola 2018; Balliet 2014 (d = 0.19 with no interdependence); Bailey 2022 (129 datasets; 32%, 37%, 48%); Grinberg 2019 (1% and 80%); Madestam 2013; Goetzmann 2015 (about 10%).
- `https://export.arxiv.org/api/query?id_list=2611.05572,2608.11794`: one version each, no journal reference (line 231 holds).
- `https://api.openalex.org/works?filter=cites:W4415250348`: 8 citing works; none repeats the task pair of the 2025 depletion study (line 184 holds).

## Not re-opened

Figures that rest on the verified source note or the case only, because the abstract opened today does not print them or the page was not fetched:

- Gauthier 2026: 0.12 s.d. on the issue index (not in the abstract).
- Madestam 2013: rain cut rally size by 51% to 58%; 1.55 percentage points (not in the abstract).
- Centola 2018: five groups at 25% to 31% tipped and five below did not (not in the abstract).
- Hölbling 2025: g = 0.02 (the OpenAlex abstract shows a formula placeholder); 15,443 participants in the five held studies (the note's sum from the full-text table).
- Greenwood 2019 and Goetzmann 2026: sample periods and the replication sentence (notes written from abstracts; not re-fetched).
- Joint staff report on 6 May 2010 (55% depth, more than 5%, five-second pause), the Federal Reserve review (94%, 21 billion dollars), the SEC and House GameStop reports (27 and 28 January margin dates): read in the notes and cases only; sec.gov and federalreserve.gov were not fetched.
- Dang 2025 (d = 0.35, five of 14 samples registered), Costello 2025 (132, 9.10, 10.9, .97), Rauchfleisch 2026 (1,500, about half), Velez 2026 (0.034, 0.36, 0.168, 0.101, 0.03), Lewandowsky 2019 (about 16 points), Ye 2021, Mlakar 2026, Ashery 2025 (2% to 67%), Piccardi 2025, Jaidka 2026, Bergeron-Boutin 2026 (23%, 11%), Andre 2024, Blair 2020, Tannenberg 2021, Andreoni 2021 (96%), Lee 2025, Kim 2015, Beaman 2021, Goel 2016, Alexander 2022, Tiratelli 2021 (414), Agostini 2021, Barreto 2017 (.60, .35), Coppock 2020 (59, 49), Capewell 2024 (503, 0.416, 0.010), Himmelstein 2021 (0.29 to 0.66), Becker 2019 (24 networks), Fox 2021 (215), Macy 2019 (4,581), Drehmann 2005 (more than 6,400), Ziegelmeyer 2010 (one in three), Pooley and Socolow 2013 (5,000 households, 2 percent), Chenoweth 2020 (more than 6%, about 4%), the two 2025 squeeze studies (9.9%, 8.7%, 15%): each read in its source note or card today, not on the publisher's page.

## Outside finds

None new. The file already names, as studies without notes and without weight: the willingness-to-act study by the 125-country survey team, the eight-country survey study recorded in the Tannenberg note, the two concert studies in the parasocial claim, the two re-tests of the anomaly count, the 2012 priced laboratory experiment, and the two 2025 squeeze studies. None of them has a note today, and none is one of the 14 papers added on 2026-12-27.

## Second look

Second skeptic, 2026-12-28. This skeptic did not audit part F1. No repo file was edited; scratch files are in its own scratch folder (`F1-second/`). One unit, three findings.

| unit | auditor | ruling | firmness | reason in one line |
|---|---|---|---|---|
| `synthesis/unified-model.md` | minor | upgraded-to-fail | JC | Finding (a) is real and is what the addendum calls a judgement-call fail: a held, verified study that bears on the row and whose omission misleads on a strict reading. Findings (b) and (c) are real; (c) is wording only; the auditor's correction for (b) is wrong in two places and is replaced below. |

### (a) Line 184, depletion row: upgraded to fail, JC

Opened today:

- `synthesis/unified-model.md` line 184 and the table header at line 170. The cell sits under "The evidence shows". It opens "After short first tasks:" and gives two projects, d = 0.04 (interval includes zero) and d = 0.06 (not significant). The file links `dang-2021-ego-depletion-multilab` nowhere (grep: 0 hits; line 184 links only the 2025 note of that team).
- `library/frontier-2020s/dang-2021-ego-depletion-multilab.md`: `verified: true`, `evidence_type: replication`, status verified. Key findings: d = 0.10, small and significant, 12 laboratories, 1,775 participants. Replication and critique: the 2021 paper counts its own first task among those under ten minutes.
- OpenAlex, `https://api.openalex.org/works/doi:10.1177/1948550619887702` (W3014898655, not retracted): preregistered multi-laboratory replication, 12 laboratories, N = 1,775, small and significant effect, d = 0.10; 0.16 after an exclusion.
- Full text, PMC8186735, through the NCBI efetch API (HTTP 200; Europe PMC answered 500 and was not retried): preregistered primary outcome, error rate, d = 0.10, 95% interval 0.01 to 0.19, p = .036. The Discussion counts this study and the 2016 report among those with first tasks generally under ten minutes. So the study belongs under the row's own heading "After short first tasks".
- `ledger/claims/ego-depletion.md` and `ledger/claims/mental-effort-lowers-later-self-control.md`, the two claims the row links: both list the 2021 note under `supporting`. The first gives the short-task range as 0.04 to 0.16; the second gives 0.04 to 0.10 in the main estimates and states the 2021 result with its interval.

Ruling. The auditor's facts are all right. The class is wrong. The addendum, item 5, has no "near W50, not a fail": a held item that bears on the unit, and whose omission misleads only on a strict reading, is a `JC` fail and counts for the gate. That is this case. Under "The evidence shows", the row lists two of the three held preregistered multi-laboratory tests with short first tasks, both non-significant, and leaves out the third, which is significant in its registered primary test. A reader of the row alone concludes that no registered multi-laboratory test found a short-task effect. The library and both linked claims say otherwise. The auditor wrote the same thing: the cell "reads as if every short-task multi-laboratory test was null".

The auditor's three reasons for holding it at minor do not meet the definition:

1. "Same unit as the 2025 study the row cites." True for counting units. But the row cites the 2025 study only for long first tasks. Nothing in the row tells the reader that team also has a short-task result.
2. "Its size is inside the range the row states." The figures the row prints for short tasks are 0.04 and 0.06. The omitted 0.10 is above both, and it is the only one of the three whose interval excludes zero. Only the words "very small" in the next cell reach it, and the row gives no source for them.
3. "The grade does not turn on it." True, and not the test for a `JC` fail.

Not firm: no sentence in the row is false, "near zero to very small" does cover 0.10, the grade is right, and the row does state the stronger counter-evidence (the 2025 study). On a lenient reading this is a completeness slip. Hence `JC`, not `firm`.

Correction (replaces the auditor's; it puts the study under the short-task heading, where the paper puts itself, and prints no figure that the note lacks). In line 184, after "The two projects share ten authors and count as one unit." insert:

> A third preregistered project with a short first task, 12 laboratories and 1,775 participants, found d = 0.10, small and significant ([[dang-2021-ego-depletion-multilab]]); it comes from the team of the long-task study below and counts as one unit with it.

Leave the "Say instead" cell as it is. Do not add the interval 0.01 to 0.19 unless the note's Key findings gain it first: today it is in the full text and in the split claim, not in the note.

### (b) Line 161, Movements cell: finding confirmed; the auditor's correction is replaced

Opened today: the `## Who moved first` section of all ten files in `cases/movements/`.

- The cell names three cases with an organised core and says "none named in three of ten". Four cases are unaccounted. Confirmed.
- The three with no organiser named are `black-lives-matter-2020` (who called the protests is not named), `gilets-jaunes-2018` (places, not named leaders) and `tea-party-2009` (who organised the first protests is not given). The count of three holds.
- The four unaccounted cases do name organisers ahead of the crowd. `gezi-park-2013`: chambers, 2012 demonstrations and coordinating platforms before the sit-in; first in the park, some fifty activists and residents. `hong-kong-protests-2019`: CHRF organised the June marches; formal organisations were the early risers. `leipzig-monday-demonstrations-1989`: a church circle set the time and place. `occupy-wall-street-2011`: the Adbusters call, the planners, and a bullet headed "A core, on one reading".

On its own I hold this at minor. No sentence is false, and the gap shows in the cell's own arithmetic. It still understates the cases: organisers come before the crowd in seven of ten, not three. Fix it with (a).

The auditor's correction is wrong in two places and must not be used as written:

1. It sets the four apart as organisers who acted "without steering the crowd". The cases say that of Tahrir (organisers set it going and then did not steer it, Clarke and Kocak p. 1028), which the correction leaves in the organised-core group. They do not say it of Gezi, where the Commissioner names Taksim Solidarity as a leading platform once the wave began, nor of Occupy.
2. It says the Gezi organisers set "the call, the time or the place". The case says only that organised opposition came before the sit-in and that the first in the park were some fifty activists and residents.

Correction (one table cell, no pipe characters):

> Organisers or organised groups came before the crowd in seven of ten cases: a planning body or organised core ([[freedom-summer-1964]], [[capitol-january-6-2021]], [[tahrir-square-2011]]); a call, planners and, on one reading, a core ([[occupy-wall-street-2011]]); the body that organised the June marches ([[hong-kong-protests-2019]]); a church circle that set the day and place ([[leipzig-monday-demonstrations-1989]]); organised opposition before the sit-in, with some fifty activists and residents first in the park ([[gezi-park-2013]]). In Tahrir, Hong Kong and Leipzig the cases add that the organisers or networks did not steer the crowd or supply its incentives. No organised core is named in three of ten ([[black-lives-matter-2020]], [[gilets-jaunes-2018]], [[tea-party-2009]])

### (c) Line 237, "towns or city-days": confirmed minor, wording only

Opened today: line 237; link 10 (lines 138 to 146); `frontier/hypothesis-police-force-next-week-turnout.md` lines 98 to 101; `map/` card `policing-legitimacy` line 66; the notes `siddiqui-2025-bangladesh-repression-backfire` (8 divisions by day, 488 observations) and `onursal-2026-arrests-delay-protest`; OpenAlex `https://api.openalex.org/works/doi:10.1177/07388942261472915` (W7172094863, not retracted: survival analysis on 149 countries, 1991 to 2020).

The held outside studies are a municipal panel, city-days, a division-by-day panel and a cross-national survival analysis. "Towns or city-days" covers two of the four. The point of the sentence (none is a test inside crowds; the sign differs) is unchanged. Minor.

The auditor's "compare ... countries" says a little more than the note holds: the Onursal note records that the abstract does not name the unit. Correction:

> Outside observational studies work at the level of towns, city-days, divisions or countries, not crowds, and the sign of force on later protest differs among them by severity and tool (link 10)

### Not re-opened in this second look

The rest of the auditor's eleven checks (grade labels, the other figures, the other absence lines, the frontier bins, the counts). The task was the three findings. Europe PMC full text for PMC8186735 (HTTP 500); the same text was read through NCBI.
