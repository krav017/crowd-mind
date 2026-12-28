# R6t part FRONT: owner report (theorist)

Brief: `work/brief-r6t.md`. Part file: `work/r6t-FRONT.md`. Six files, 10 leads (the repo-wide intent-disclosure lead counted once per file).

Result: 5 files changed, 1 left as it was. 3 lead locations declined with evidence. No grade change. No new library note.

## Date note for the orchestrator

The brief fixes the date at 2026-12-27. Every page was opened and every edit written on 2026-12-28 UTC. The five changed files carry `last_checked: 2026-12-28` and `r6t_p8: {date: 2026-12-28, ...}`, and body sentences that say "opened" give the true date. LIB3 did the same and its second key signed on that date. If the frontmatter must read 2026-12-27, that is two lines per file; the body dates should stay.

## What I opened (all 2026-12-28)

- arXiv PDF 2611.05572v1 (Costello and colleagues, "Just the Facts"), text of pp. 3 to 13: Table 1 (p. 4), arm sizes (p. 6), baseline drop 10.9 (p. 9), Overt contrast and the power sentence (p. 12), post hoc .97 (p. 13).
- arXiv HTML 2608.11794v1 (Rauchfleisch and Jungherr): abstract, design section (T2 card quotes the chatbot's instructions, with the one to conceal the goal), limitations (the disclosure is a package).
- arXiv API records of both preprints: one version each, no journal reference. Crossref record of 10.31234/osf.io/h7n8u_v4: posted content, no published version listed.
- PLOS ONE full text of 10.1371/journal.pone.0241045 (Rauchfleisch and Kaiser 2020): every passage with 0.76, 0.43, 0.25, 41%, 15% and "high threshold".
- PLOS ONE full text of 10.1371/journal.pone.0184148 (Monsted and colleagues 2017), whole body; OpenAlex abstract.
- arXiv PDF 1507.05110v1 (Pastor and colleagues 2015), pp. 3 to 5 and the reference list.
- OpenAlex abstracts of 10.1016/j.trpro.2014.09.085 (Garcimartin 2014), 10.1103/physreve.92.062817, 10.1016/j.dibe.2026.101052 (Kim 2026). Crossref record of the Garcimartin paper (no abstract).
- AAAI report FS-12-06 (Ungar and colleagues 2012), text of pp. 37 to 42, for the blind-first file.
- Not opened: the Garcimartin 2014 full text. The University of Navarra repository (dadun.unav.edu, handle 10171/36831) returned 403 and the ScienceDirect page returned 403. Neither was retried.
- The notes as they stand: rauchfleisch-2026, costello-2025-just-the-facts, go-2026, rauchfleisch-2020, kim-2026, mellers-2014, monsted-2017, centola-2018, garcimartin-2014, pastor-2015, gonzalez-bailon-2021, liang-2024; and the three LIB reports.

## Per file

### frontier/frontier-crowd-safety-and-dynamics.md (changed)

- Lead ("found in one lab twice", line 193): **applied.** Now "reported by one lab in two papers". Added from the opened preprint: the 2015 paper calls the 2014 paper preliminary tests (arXiv 1507.05110v1, p. 3). The preprint cites the 2014 paper for the power-law tail of time gaps and does not say whether its 95-person drills are new runs. The 2014 full text was not opened (two 403s), so the line says the question is open and the two papers are not counted as two separate tests.
- Twin handed on by LIB2 (line 204, the 9.48 figure called a simulated peak): **applied.** The Kim abstract prints 9.48 plus or minus 0.59 beside "recorded peak density" and does not say whose figure it is. The line now says so. In the same sentence, 7.57 is named for what the Liang note records: a simulated average during the crush.
- Checked and left: line 192 (five indicators, 25 runs, AUC 0.92 and 0.74) matches the Kim abstract. Lines 196, 198, 208 (stott-2008, Hillsborough panel) do not state the facts corrected in those notes.

### frontier/frontier-generative-ai-and-synthetic-crowds.md (changed)

- Lead (intent disclosure carried as the single test; lines 353 and 383): **applied at both.**
  - Suspected item: the Overt arm now sits beside the Rauchfleisch result. n = 132; belief fell 9.10 points (5.74 to 12.45) against 10.9 at baseline; modelled gap 1.79 points weaker (95% credible interval 6.11 weaker to 2.48 stronger); 80% power only for a gap of 53% to 63% of the baseline effect; post hoc probability of .97 or more that the arm kept at least half. The item states how the two treatments differ (one notice in advance against a label plus quoted instructions, a bundle) and ends on the rule the lead asks for: one preprint's result on political persuasion against one coarse null. The heading no longer states the halving as a rule.
  - What changed item: "points to intent disclosure, which works like the forewarning step" is replaced. A stated aim is given as unsettled, with both tests. The comment-label sentence that followed said "behave the same way"; after the insertion that pointed at the wrong antecedent, so it now names the identity label.
- Twin handed on by LIB2 (line 360, "the common 0.76 cut-off"): **applied.** 0.76 is one earlier study's choice (Keller and Klinger), beside 0.43 in a second and .25 on the complete automation probability in a third; the paper says many studies use a high threshold and never calls 0.76 common. Read in the PLOS full text.
- Checked and left: the Monsted line in Suspected ("A bot field experiment ... favour reinforcement for cheap sharing. Neither measures opinion") makes no claim about assignment and stands.

### frontier/hypothesis-ai-persuasion-attention-cap.md (changed)

- Lead, line 167: **applied.** The design line gave the halving as the one reason for a label that is silent on intent. It now gives both held tests, with the Overt arm's figures and its power limit, and keeps the reason that does not depend on either: a statement of intent is a second treatment.
- Lead, line 130: **declined.** See Declined.
- Lead, line 186: **declined.** See Declined.
- No change to the hypothesis sentence, the test, the power figures or the grade.

### frontier/hypothesis-blind-first-forecast-gain.md (unchanged)

- Lead 1 (advisory: three other files omit the running-median display): **nothing to apply here.** This file holds it (What is already tested, fifth bullet; What would count against it; Current grade). The lead is about `mind/05-forecasting-protocol.md`, `methods/forecasting.md` and `mind/playbooks/write-a-forecast.md`.
- Lead 2 (the private-first-number reason lacks the two randomized contrasts): **nothing to apply here.** This file holds both: da-2020 (62 of 103) and the tournament contrast (Ungar 2012, no note, no weight).
- Checked against the corrected mellers-2014 note and the report itself: random assignment to 12 conditions (p. 38); scores averaged over the days a question was open (p. 38); the anchoring remark (p. 39); plain mean about 0.29 with the display against 0.32 without; four of five pooling rules favour the display; under the transformation alone the blind group is ahead, about 0.24 against 0.26. All match the note as it now stands. The file keeps its status and signature.

### frontier/hypothesis-synthetic-majority-perception.md (changed)

- Lead (monsted-2017-twitter-bots missing from the near tests): **applied**, with the limit the lead names and three more from the full text.
  - New bullet. 39 bots made to look human, about 25,000 followers in all, new hashtags pushed together between 15 November and 2 December 2014, retweets as the outcome. The complex-contagion model (number of distinct sources) beat the simple one (number of exposures) on BIC at every assumed viewing rate.
  - Limits stated: the outcome is a cheap act, not belief or perceived majority; the number of bots a user followed was **not assigned** (it came from who followed back); actual viewing was not logged, so both models rest on an assumed rate; no opinion was measured. The caution about users who follow several bots differing from those who follow one is marked as this file's own.
  - The figures are not in the note. The bullet says they come from the PLOS full text.
- Same defect, found while fixing the count (W48): `centola-2018-tipping-points`, a held experiment with planted confederates at two bands of committed share, was also missing. One sentence added to the convention-game bullet from the note (pp. 4, 5, 6). The opening count is now eight, and it says which three studies let the number of planted voices vary.
- Brought in line: re-scope item 4 (the dose is untested for an opinion or perceived-share outcome), Why it is plausible (count of sources has field support for one cheap act, not assigned), Current grade (one sentence each), Searched (dated library grep, no new outside search).
- Lead, line 134 (Overt arm): **declined.** See Declined.
- Hypothesis sentence, test, power and grade unchanged. The absence line ("None measures the perceived majority while varying the number of planted accounts") was tried against both additions and holds.

### frontier/review.md (changed)

- Lead (intent disclosure, line 769): **applied.** Same content as the theme file, shorter: both tests, the power limit, the difference in treatments, the rule worded as one preprint against one coarse null.
- Lead ("a common cut-off", line 796): **applied.** "at a cut-off of 0.76, the choice of one earlier study".
- Lead (monsted-2017 in section 6): **already done here.** Section 6, Suspected, carries it ("Several coordinated sources beat one repeated source for cheap sharing"). The gap was in the hypothesis file, now closed.
- Lead (confirm stray-2026 and brady-2026 in section 2): **already done.** stray-2026-prosocial-ranking-challenge is cited in section 2 at four places (reranking item; Unknown: effects beyond 3 months, network-level effects, behaviour after a feed change). brady-2026-redesigning-algorithms-norms is cited at two (ranking changes what people see; the attack-over-praise Unknown) and once in the hypothesis-table notes. The feed theme file carries both as well. `synthesis/unified-model.md` cites neither today.
- Twin inside my files (line 858, "found in one lab twice"): **applied**, as in the theme file.
- Not changed: the hypothesis table says all 24 files were verified when read on 2026-12-27. Two of them are draft until the second key signs this batch. The sentence is dated, so it was left.

## Declined

1. `frontier/hypothesis-ai-persuasion-attention-cap.md:130` (intent-disclosure lead). The bullet is "AI labels among people who read". It reports the identity-label null (13.1 against 12.6) and its limit. It states no intent-disclosure result and no rule that a stated aim weakens a message, so there is nothing to set the Overt arm beside. The Overt arm is not an AI-identity label.
2. `frontier/hypothesis-ai-persuasion-attention-cap.md:186` (same lead). The only intent-disclosure sentence there is an engagement count: 3.4 messages against 3.0 after the required rounds. It makes no claim about weakened persuasion. The Costello pages opened give no message count for the Overt arm, so no second datum exists to add.
3. `frontier/hypothesis-synthetic-majority-perception.md:134` (same lead). The bullet is "AI label alone" and reports the identity null only.

## Twins for other owners

Line numbers as of the end of this pass; other parts are editing.

1. `library/bench/monsted-2017-twitter-bots.md:32` (librarian): Method says the bots "let them control how many sources reached a user" and that numbers of bots and users are not verified. The open PLOS full text gives: 39 bots; about 25,000 followers in all at the time of the interventions; interventions 15 November to 2 December 2014; new hashtags the paper calls supportive of positive behaviours; outcome is retweets. The number of bots a user followed was not assigned: bots followed accounts, kept those that followed back, and shared that list so the other bots followed them too (Methods, Botnet creation). Actual viewing was not observed; both models assume a viewing probability q, and the complex model has the lower BIC at every q (Results, Fig. 4).
2. `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md:73`: "Coordinated bots controlled how many sources reached a user." Corrected fact: the bots controlled the stimulus (new hashtags, timing); how many bots a user followed was not assigned.
3. `mind/playbooks/detect-synthetic-consensus.md:41`: "coordinated bots set how many sources reached a user", and "did plant bots and vary their number" for Monsted. Same corrected fact: the number varied across users by who followed back; it was not set.
4. `methods/networks.md:74` ("an experiment that sets how many sources reach each person, as in monsted-2017") and `:75` ("Three unrelated teams controlled exposure"): for Monsted the number of sources per user was not assigned and exposure was modelled, not logged. (LIB3 already handed on the same point for Centola 2010.)
5. `map/7-media-digital-crowds/ai/synthetic-consensus.md:133`: "Two bot experiments above did vary the number of planted accounts or sources (ye-2021, monsted-2017)". For Monsted, "left to vary" is exact.
6. `map/8-movements-physical-crowds/crowd-physics/crowd-density-and-flow.md:70`: "as the same group found again in pastor-2015". Advisory. No opened page says the 2015 runs with people are new drills; the 2015 preprint calls the 2014 paper preliminary tests (arXiv 1507.05110v1, p. 3). "Reported again" is the safe verb.
7. `synthesis/unified-model.md`: cites neither stray-2026-prosocial-ranking-challenge nor brady-2026-redesigning-algorithms-norms. Both are in `frontier/review.md` section 2 for link 7.
8. The other locations named in the intent-disclosure lead (`synthesis/unified-model.md`, `source-credibility.md`, `ai-persuasion.md`, `mind/06-intervention-design.md`, `design-a-social-proof-message.md`) are routed to their own parts. One fact for whoever writes them: the two disclosures are not the same treatment. Costello's is one notice in advance (Table 1, p. 4). Rauchfleisch's is a label plus the chatbot's quoted instructions, including the one to conceal its goal, which the authors call a package.

## Grade changes

None. The disclosure item stays in Suspected in both files; the three hypothesis files stay `hypothesis`.

## Unsettled

- Whether the 2015 human runs of the Navarra group are separate drills from the 2014 ones. Needs the 2014 full text (repository and publisher both 403).
- Whose figure 9.48 agents per square metre is, the record's or the model's (Kim 2026 full text 403, per the note).
- Whether a stated persuasive aim weakens AI persuasion. One preprint says it halves it; one preprint finds no detectable loss with power only for a gap of 53% to 63% of baseline. The treatments differ and no study varies both.
- `bond-2005-group-size-conformity` (held, verified) varies the number of confederates face to face. The synthetic-majority file reaches it only through the card [[informational-conformity]]; I did not add it as a near test, since no lead asked and the outcome is a public judgement in a room, not an online perceived share. A later pass may want one line.
- The frontmatter date, as noted at the top.

## Requests to other agents

- Librarian: extend `monsted-2017-twitter-bots` from the open PLOS full text (twin 1). Open the Garcimartin 2014 full text if a copy can be reached without a block.
- Skeptic (second key): five files to sign. The synthetic-majority file has the most new material; the Monsted figures rest on the full text, not the note.

## Memory

No fact in this pass came from memory. Nothing new to save.

## Finish line

`python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"` printed `validate: 0 error(s), 475 warning(s)` on the last run (465 a few minutes earlier; the count moves as other parts edit). The warnings are verified files that link to files set to draft in this batch. `python3 tools/wording_check.py --offline --cross --paths <file>` gave 0 prose hits and 0 long quotes on each of the five changed files. My own check of every added line against the six texts opened (Costello, Rauchfleisch 2026, Rauchfleisch 2020, Monsted, Pastor, Ungar): 0 shared runs of 6 tokens.

## Second key

Skeptic, 2026-12-28 UTC. I did not write these changes. `git diff HEAD` read for each of the five changed files; every changed or added sentence compared with a page I opened myself. Result: 5 pass, 0 minor, 0 fail. No grade change. No body text edited by me. Each file now carries `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-28` and one `skeptic_r6t_p8` record. I kept the owner's date (2026-12-28, the true UTC date of the edits and of every page opened), as LIB3's second key did.

### What I opened

- arXiv PDF 2611.05572v1 (Costello and colleagues): Table 1, p. 4; arm sizes, p. 6; baseline drop, p. 9; Overt contrast and power sentence, p. 12; post hoc .97, p. 13; supplement, PDF pp. 46 and 47 (Table S7).
- arXiv HTML 2608.11794v1 (Rauchfleisch and Jungherr): abstract, design, results, limitations.
- arXiv API records of both (one version each, no journal reference). Crossref record of 10.31234/osf.io/h7n8u_v4 (posted content, no published version).
- PLOS ONE full text of 10.1371/journal.pone.0241045 (Rauchfleisch and Kaiser 2020).
- PLOS ONE full text of 10.1371/journal.pone.0184148 (Monsted and colleagues 2017).
- arXiv PDF 1507.05110v1 (Pastor and colleagues 2015), pp. 3 and 4 and the reference list.
- OpenAlex abstracts of 10.1016/j.dibe.2026.101052 (Kim 2026) and 10.1126/science.aas8827 (Centola 2018).
- Notes as they stand: garcimartin-2014, pastor-2015, liang-2024, kim-2026, costello-2025-just-the-facts, rauchfleisch-2026, centola-2018, monsted-2017.
- Not opened: the Garcimartin 2014 full text (the owner reports two 403s; I did not try to get round them).

### Verdicts

| file | verdict | what was compared |
|---|---|---|
| `frontier/frontier-crowd-safety-and-dynamics.md` | pass | "Preliminary tests" for reference 17 is on p. 3 of the 2015 preprint; the only other citation of the 2014 paper is for the power-law tail; nothing says whether the 95-person runs are new drills. The Kim abstract prints 9.48 plus or minus 0.59 in brackets after "recorded peak density" with no owner named. 7.57 is the simulated average in the Liang note. |
| `frontier/frontier-generative-ai-and-synthetic-crowds.md` | pass | Overt arm: n = 132, 9.10 (5.74 to 12.45) against 10.9, gap -1.79 (-6.11 to 2.48), 53% to 63%, .97 or more. Rauchfleisch: 12.6, 13.1, 6.3; quoted instructions with the concealment order; campaign framing; "package". Botometer: 0.76 from Keller and Klinger, 0.43, .25 on the CAP score; "as many studies do" for a high threshold. |
| `frontier/hypothesis-ai-persuasion-attention-cap.md` | pass | One design line. Both tests match the opened pages. The two declines (the label bullet, the logged message count) are right: neither line states that a stated aim weakens persuasion. |
| `frontier/hypothesis-synthetic-majority-perception.md` | pass | Monsted: 39 bots, about 25,000 followers, 15 November to 2 December 2014, retweets, better BIC at every q, number of bots followed not assigned, viewing modelled. Centola sentence matches the note. Count of eight and "three with a varying number" are right. The absence line holds against both additions and a library grep. |
| `frontier/review.md` | pass | Same three corrections as the theme files, shorter, same figures. Already-done leads confirmed: Monsted in section 6; stray-2026 four times and brady-2026 twice in section 2. |

Leads: every lead for these files is cured, already done or rightly declined. None is over-corrected: the disclosure item stays in Suspected, the halving is still reported with its numbers, and the Overt null carries its power limit each time it appears.

Wording: `python3 tools/wording_check.py --offline --cross --paths <file>` gave 0 prose hits and 0 long quotes on each file. My own scan of every added line against the six opened texts found no shared run of 6 tokens.

### Advisories (not blocking)

1. Costello supplement, PDF p. 46: Overt is the only variant whose 95% interval includes a loss of more than half the baseline effect, and power to detect a halving was .61 to .75. The frontier files already print the interval (6.11 points weaker on a 10.9 baseline), so nothing misleads. One clause in the Costello note would make it explicit (librarian).
2. `bond-2005-group-size-conformity` varies the number of confederates face to face. The synthetic-majority file reaches it only through the card [[informational-conformity]]. The absence line is about planted accounts and a perceived majority, so it holds. A later pass may add one line.
3. Still open, as the owner says: whether the 2015 human runs are new drills (needs the 2014 full text) and whose figure 9.48 is (needs the Kim full text).

### Twins for other owners (confirmed present on 2026-12-28)

1. `library/bench/monsted-2017-twitter-bots.md:32` (librarian): "let them control how many sources reached a user". PLOS full text: the bots controlled the stimulus; how many bots a user followed came from follow-backs and a shared list (Results, Deploying the botnet; Methods). Viewing was modelled with a probability q, not logged. The note also lacks 39 bots, about 25,000 followers, 15 November to 2 December 2014, retweets as outcome.
2. `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md:74`: "Coordinated bots controlled how many sources reached a user." Same corrected fact.
3. `mind/playbooks/detect-synthetic-consensus.md:42`: "coordinated bots set how many sources reached a user". Same corrected fact.
4. `map/7-media-digital-crowds/ai/synthetic-consensus.md:134`: "did vary the number of planted accounts or sources" for Monsted. The number was left to vary, not assigned.
5. `map/8-movements-physical-crowds/crowd-physics/crowd-density-and-flow.md:70`: "as the same group found again in". Advisory: "reported again" is what the opened pages support (arXiv 1507.05110v1, p. 3).
6. `library/frontier-2020s/costello-2025-just-the-facts.md`, Key findings (librarian, advisory): add from the supplement, PDF p. 46, that only for Overt does the 95% interval include a loss of more than half the effect.
7. `methods/networks.md:76` now says only the coupon experiment assigned the number of sources per person: already corrected by its owner, nothing to do.

### Finish line

`python3 tools/validate.py | grep -E "^ERR|error\(s\)"` printed `validate: 0 error(s), 0 warning(s)`.
