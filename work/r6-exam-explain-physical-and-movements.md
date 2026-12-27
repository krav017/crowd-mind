# R6, owner part: exams/exam-explain-physical-and-movements.md

Theorist, 2026-12-27. One file, 20 questions (Q1 to Q20). BASE for linked-file diffs: 81371a7. No git write, no index build, no other file touched.

Result: **changed**. Status set to `draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, one record `r6_p8`. The bank stays at 20 questions; no question was deleted or replaced. 17 questions changed: 16 model answers (Q1 to Q4, Q6, Q7, Q11 to Q20) and the stems of Q2 and Q5; Q8, Q9 and Q10 needed no change.

## 1. Audit findings (work/redteam-r1-A1.md)

| finding | verdict | what was done |
|---|---|---|
| Q11, minor (judgement): "this case adds one inquiry and no test of sequence" | applied | Written from lesson 3 of `cases/movements/black-lives-matter-2020.md` as it stands today: one official inquiry in its favour, one state-level before-and-after comparison (Oregon, after federal agents deployed) and no test of sequence inside events. |
| Q1, pass | no audit defect; changed under step 3 | See section 3. |
| Finds outside the sample | none concern this file | The three finds (the War of the Worlds claim, the liquidity-cascades card, the Q64 and sales twins) are not linked from this file. |

No finding declined.

## 2. Leads

`work/r6-leads.md`, section for this file: 5 leads, all the same line (Q2, "three earlier British stadium disasters"). **Applied** from the elliott-1993 note (Method: Ibrox 1971, Bradford 1985, Heysel 1985, Hillsborough 1989; three in Britain, Heysel in Brussels) and the case (rival 4, "four disasters involving British fans"; What was foreseeable names the three earlier ones). The second half of the first lead (the note's Thesis line) is already done: the note's Thesis now reads "involved British fans".

`work/r6-o3-leads.md`: no line names this file. I checked the three O3 topics that touch cards this file links (preference-falsification for Q17, homophily for Q13, Q14, Q18 and Q20, critical-mass for Q20): the sentences here that rest on those cards still hold.

## 3. Linked files: grade labels and diffs since 81371a7

All 59 linked files changed since BASE (20 cases, 26 cards, 12 claims, 1 playbook). I read the body diff of every one, sentence by sentence, then re-read the paragraphs of each case that the answer rests on.

Grade labels: 65 labels beside links, compared by script with the `grade` field of each linked file today: 0 mismatches. No grade moved in any of the 38 graded files. `python3 tools/validate.py | grep labelled`: nothing. The two glosses hold: framing-effects "`solid` for stated attitudes" (card: the behaviour limit rests on one meta-analysis) and identification-predicts-collective-action-participation "`solid` for intentions and self-reports" (claim: outcomes are mostly intentions and self-reports). Rival verdicts ("dead", "weakened", "alive") were compared with each case's verdict line.

Changes, each written from the case (and the card or claim where named):

- **Q1** (love-parade-2010; crowd-crush; dense-crowds claim). Added the court expert's account that movement toward a light mast, a container and the stairs helped start the ramp waves by about 16:30 in a festive mood, and the claim's own line that a push with intent can start motion no one controls. Cordon rival now carries the case verdict (alive as a contributor, weakened as sole cause) and the fact that the cordon was gone by about 16:24.
- **Q2** (hillsborough-1989). Stem: the crush, not every death, is placed in the two central pens (the case says most deaths were in pen 3). The lead above. "The panel pages read give no measured density or force" was narrower than the case's search today (whole report word-searched) and silent on what the report does give; now: no density in people per square metre and no force measurement, pens at double capacity (p. 38). The clause "so the claim stays contested" gave a reason the claim does not give; now the claim's own reason. Common wrong answer: the case now records that officers did write "panic" in first statements, of senior officers and radio voices, and that the report quotes none using it of the fans.
- **Q3** (itaewon-crush-2022; crowd-density-and-flow). The card now treats the effect of head-on streams on the flow curve as an inference; said so.
- **Q4** (astroworld-2021; crowd-safety-engineering). The card's rule is authority to stop inflow; the case applies the test to the show. The answer had the card saying "stop the event".
- **Q5** (mina-hajj-crush-2015). Stem only: "No inquiry result and no video analysis are available" narrowed to the library, as the case words it.
- **Q6** (the-who-cincinnati-1979). The stampede verdict now carries the case's three caveats from the press account (climbing report, the patron's shout, the coroner's office using both suffocation and stampede).
- **Q7** (london-bombings-2005). Added the review's testimony of alarm and flight (case, Strongest counter-account) and the outside Bataclan interviews, which back helping and not the identity step (case lesson; dezecache-2021 note).
- **Q11** (black-lives-matter-2020). Audit minor. Also: the inquiry says the size and look of the force set off further violence (p. 40), explains it by quoting crowd-psychology guidance (not an independent test), puts the looting down to opportunists (against the model's last step), and does not say police began the disorder.
- **Q12** (capitol-january-6-2021). Added the case's line under the selection rival: 29% of adults held the claim in March 2021 against a rally crowd of about 53,000.
- **Q13** (freedom-summer-1964; simple-versus-complex-contagion). Added the three studies of other protests by other teams (all observational) and the card's limit from the running study.
- **Q14** (gezi-park-2013). Added the daily event-count study the case holds (on-site policing read as backlash in weeks one to three; targeted arrests from 18 June with decline; counts do not show who joined).
- **Q15** (gilets-jaunes-2018; networked-protest). "The card's one causal estimate comes from Russia" was stale: the card and the case now give two (Russia 2011, corrected by its authors in 2023; China 2009 to 2017).
- **Q16** (hong-kong-protests-2019; policing-legitimacy). Added the trust series (5.6 to 2.6 out of 10) with the limit that the surveys did not ask how views formed. Selection rival now carries today's verdict: alive for the crowd, weak for the public.
- **Q17** (leipzig-monday-demonstrations-1989). The case now says all readings were fitted after the outcome and that the general theory is older (paper of April 1989, per the kuran-1991 note); and that no source read measured private views beforehand.
- **Q18** (occupy-wall-street-2011). "gives no counts" was too wide: the report's list of later events gives no participant counts, and its crowd figures elsewhere are few and rough. Added that the stalling verdict is disputed (gitlin note, a 2017 paper, not read).
- **Q19** (tahrir-square-2011). Three stale lines. "The sources read give no daily crowd counts": the case now relays newspaper counts (about 30,000 on day one, more than a million on the last day); what is missing is crowd size for Tahrir itself. "Support for the launch only": now with the planning committee of thirty. "Until non-participants are asked": the case now holds a national survey that includes people who stayed away; it was taken afterwards and only compares groups, so selection stays alive. Rival 1 gains Tunisia as a signal before the launch.
- **Q20** (tea-party-2009). Added the 2024 review of weather instruments recorded in the madestam note (abstract does not name this paper, text not read) and the case's point that the study shows bigger was better, not a threshold.

Read and left unchanged, with reason:

- **Q8** (world-trade-center-evacuation-2001; informational-conformity). Case changes are wording, the metro drills and the dread-risk dispute; no sentence of the answer depends on a changed line.
- **Q9** (london-riots-2011; social-identity-model-of-crowds; mcphail-critique; the identity claim). New material in the case is a sixth rival (contagion by closeness) and an outside riot archive; the answer's two rivals and their verdicts are unchanged.
- **Q10** (st-pauls-riot-1980; riot-escalation; the policing claim; le-bon-group-mind). New material is a sixth rival (several levels at once) and the riot archive; nothing the answer states changed.

Held items seen and not carried (would not change an answer; advisory at most): Q5 the clinical trace of 41 survivors sent on to city hospitals; Q8 the five metro drills; Q3 the amended Korean disaster law; Q9 and Q10 the 414-riot archive and the French contagion model.

## 4. Absence and thinness lines tried (whole file)

Kept (the linked case still says so today, with its searched list): Q3 no emotion or flight measured; Q4 no source read measured density, none of the six measures conduct; Q5 every step missing for 2015; Q6 the pages read do not count pushers; Q7 unity reported only in retrospect, one research team supplies the identity account (grep of `library/` for Bataclan and outside teams: dezecache-2021 backs helping and challenges the identity step, now stated); Q8 no direction given for cues; Q10 mixed intent and force on everyone not shown; Q12 nobody who believed and stayed home was studied; Q14 no source separates common signal from identity-based spread, and no replication of the Twitter panel (grep of `library/`, `map/`, `ledger/`, `cases/`, `frontier/` for Budak and Gezi: none); Q16 no independent dated series; Q20 one study, no independent re-analysis (case searched `library/` for Tea Party on 2026-12-27).

Rewritten: Q2 (density line), Q5 (stem), Q11 ("adds one inquiry"), Q13 ("one line of evidence" now beside three outside studies), Q15 ("one causal estimate"), Q18 ("gives no counts"), Q19 ("no daily crowd counts"; "until non-participants are asked").

## 5. Numbers touched

Each re-read in the case and, where a note holds it, in the `verified: true` note: 16:30 and 16:24 (love-parade case, Gerlach p. 27); double capacity (hillsborough case, panel p. 38); 29% and about 53,000 (capitol case; prri-2021 note, select-committee note p. 585); 5.6 and 2.6 out of 10 (hong-kong case; ipcc-2020 note, para 15.37); about 30,000, more than a million, committee of thirty (tahrir case; clarke-2018 note, pp. 1027, 1036); 18 June (gezi case). No number came from outside the repo.

## 6. Checks

- `python3 tools/wording_check.py --offline --cross --paths exams/exam-explain-physical-and-movements.md`: 0 prose hits, 0 long quotes.
- No buy or sell instruction; explain questions only; no private individual named.
- No new library note; no outside find.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s), 0 warning(s)`.

## 7. Twins for other owners

None found. Grep of `map/`, `mind/`, `synthesis/`, `methods/`, `applications/`, `frontier/`, `cases/`, `ledger/` for the old wordings ("British stadium disasters", "one causal estimate", "no daily crowd counts", "until non-participants are asked") found no other copy. The lines in `map/8-movements-physical-crowds/mobilization/networked-protest.md:81` and `frontier/hypothesis-protest-news-not-calls.md:136` say the Tahrir survey asked participants only, which is true of that survey.

## 8. Not settled

Nothing blocks the second key. One judgement for the skeptic: the four held items listed at the end of section 3 were left out as nice-to-have.
