# R6t part MIND2: owner report (theorist)

Date of the pass: 2026-12-28 UTC (records carry the brief's date, 2026-12-27). Four files. Three changed, one unchanged.

## Pages opened in this pass

- PLOS ONE full text of Rauchfleisch and Kaiser 2020, `https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0241045` (HTTP 200). Every passage with 0.76, 0.43, 0.25 or "threshold" read.
- arXiv PDF 2611.05572 version 1 (Costello, Pennycook and Rand), `https://arxiv.org/pdf/2611.05572v1` (HTTP 200). Table 1 (p. 4), arm sizes (p. 6), results and power statement (p. 12), post hoc line (p. 13), supplement section on realized sensitivity and Table S7.
- arXiv HTML 2608.11794 version 1 (Rauchfleisch and Jungherr), `https://arxiv.org/html/2608.11794v1` (HTTP 200). Abstract, design section, results, measures table.
- arXiv HTML 2612.17048 version 1 (Kontalexi and colleagues), `https://arxiv.org/html/2612.17048v1` (HTTP 200). Table 1, section 3.3, appendix A.5, and the Figure 7 image, viewed.
- PubMed abstract of Mercier and Claidiere 2022 (PMID 34620497, HTTP 200).
- OpenAlex record of Simoiu and colleagues 2019 (doi 10.1609/hcomp.v7i1.5271, HTTP 200, abstract, not retracted).
- **Not opened:** the HAL manuscript of Mercier and Claidiere (`hal.science`, HTTP 504, not retried). The split by question (group-mean error down on one numeric question, not on the other) is taken from the verified note, which cites that manuscript. The PubMed abstract agrees in direction: aggregate answers on factual problems improved or did not change.
- Repo files read as they stand: the notes rauchfleisch-2026, costello-2025, rauchfleisch-2020, mellers-2014, da-2020, mercier-2022, simoiu-2019, kontalexi-2026, tannenberg-2021, blair-2020; the cards source-credibility and preference-falsification; the claim exchange-after-first-estimates-helps; frontier/hypothesis-blind-first-forecast-gain.md; mind/08-ethics-line.md; reports r6t-LIB1, LIB2 and LIB3.

## mind/playbooks/break-pluralistic-ignorance.md: unchanged

- Leads 1 and 2 (the small-gap line lacks the card's scope): **already done.** The leads quote an older line 60. Line 62 today reads: small "in list experiments pooled across survey topics"; the pooled figure is not specific to autocracies; one held observational study finds a bias in answers among people who think the government ordered the survey, with no size in percentage points; a study recorded in its note found no systematic difference in eight countries. Compared with the card (How it fails, line 102; Best counter-evidence, lines 77 and 80), the tannenberg-2021 note (abstract calls the bias substantial, no figure; the eight-country null in Replication and critique) and the blair-2020 note (typical bias under 10 percentage points, across topics). Each clause matches. The file keeps its status and signature.

## mind/playbooks/design-a-social-proof-message.md: changed (step 8)

- Lead "a visible motive to sell cuts trust" (two entries, line 44): **already done** in R6. No "motive to sell" and no "cuts trust" remain (grep).
- Lead "the card's one test" (line 46) and the repo-wide high-priority lead (the Overt arm carried nowhere): **applied.** Step 8 no longer states a rule. It says the question is not settled and sets the two held preprints side by side:
  - Rauchfleisch 2026: preregistered, UK adults, the chatbot's instructions shown, effect on a policy issue about halved, not reversed (abstract and results re-read: 12.6 against 6.3 points; the intent card quotes the instructions, including the one to conceal the goal).
  - Costello 2025, Overt arm: US adults holding a conspiracy belief, told beforehand that the AI would try to change their minds; no detectable weakening; 80% power only for 53% to 63% of the baseline effect (p. 12); the interval still allows a loss of about half (the supplement says the Overt interval alone includes a loss above half the effect; gap -1.79, interval -6.11 to 2.48, against a baseline of 10.9).
  - How the two disclosures differed, and that neither tested a human sender or a norm message.
  - The first study's lower rating of the campaign's methods (held in the note).
  - A closing line that the sender and its interest are named in any case, per the source test of mind/08-ethics-line.md.
- One point against the lead's wording, for whoever fixes the twins: the lead says "trust was not the outcome" in Rauchfleisch 2026. That is right for the main outcome. The preprint's sponsor-penalty scale does hold one item rating the organisation as untrustworthy (measures table, arXiv HTML). I therefore wrote no "trust was not measured" clause.
- The 2026-12-13 review note in this file says "No number in the file". The file now holds one figure, 53% to 63%, read on p. 12 of the preprint and held in the verified note.
- Own-words check: my first draft shared an 8-word run with the Costello supplement and a 7-word run with the Rauchfleisch text. Both reworded. Final run check against the six opened texts: 0 hits.

## mind/playbooks/detect-synthetic-consensus.md: changed (Common errors, Trusting one detector)

- Lead ("a common cut-off" is not on the opened page): **applied.** The PLOS text gives 0.76 as the choice of Keller and Klinger, beside 0.43 in one study and 0.25 on a second score in another. It says many studies use a high threshold and never calls 0.76 common. The sentence now gives the figure tested (0.76 on a 0 to 1 score), says it was one earlier study's choice, and adds the paper's point that other studies drew the line elsewhere. The 15%, 41% and 80% figures were re-read in the Results text and stand.
- Twins inside my four files: none (grep for common, usual and standard cut-off or threshold).

## mind/playbooks/write-a-forecast.md: changed (step 7)

- Leads on the missing pair of opposite randomized contrasts (three entries, line 46): **already done** in R6. Step 7 carries da-2020 (62 of 103 releases, blind users still saw the Wall Street consensus) and the tournament's first-year report (recorded in the mellers-2014 note, no weight). Both re-read against the notes as LIB1 left them; nothing in the LIB1 change (the "overall" ranking and the Figure 3 exception) touches these sentences.
- Leads on Mercier 2022 (two entries, lines 46 and 48): **applied.** After "small-group discussion rests on one study" the step now names the second team's large-room test: error of the group mean down on one numeric question and not on the other, not counted as support by the claim. Written from the note and the claim; same content as mind/00-identity.md:89.
- Advisory lead (the randomized running-median display): **applied.** Step 7 now names a third randomized test, outside any forecasting platform: paid online workers, blind against a running summary (the median on numeric questions); overall the display lowered the crowd's rank (simoiu-2019); on the three chance-of-event domains the shown median scored slightly above the blind control, by eye from a figure in a preprint reanalysis, no interval, no test (kontalexi-2026; Figure 7 viewed today, domains 1, 4 and 5 sit above zero). It says the readings lean against blind entry and settle nothing, because it is one data set and no arm hid the median until a first answer. The conclusion (open, signs differ) is unchanged.
- "Two randomized contrasts on real forecasts" now reads "in forecasting settings", the hypothesis file's phrase. The event questions in the third test are also forecasts of real events, so the old wording would have miscounted once the third test was named.

## Declined

None. Every lead was applied or was already done.

## Twins for other owners

State at the end of my pass (other parts were editing at the same time; line numbers as of then).

Cured by their owners while I worked, nothing left to hand on: `mind/06-intervention-design.md` (credible-source cell), `map/2-social-influence/persuasion/source-credibility.md` (How it fails), `map/7-media-digital-crowds/ai/ai-persuasion.md` (stated-aim bullet), `ledger/claims/troll-farms-shift-opinion.md` (cut-off wording), `exams/exam-predict-and-forecast.md` (the large-room test).

Still standing:

- `frontier/review.md:796` and `methods/computational-social-science.md:100`: "a common cut-off" for the bot-score line. Corrected fact: 0.76 was one earlier study's choice (Keller and Klinger), beside 0.43 and 0.25 in two others; the paper says many studies use a high threshold and never calls 0.76 common (PLOS full text, Introduction and Results). Both are already in the FRONT and METH lead lists.
- `methods/forecasting.md:181`: the blind-first bullet says two randomized contrasts and does not name the third randomized display. Corrected fact: simoiu-2019, reanalysed in kontalexi-2026, randomized a running-median display; overall it lowered crowd rank; on the three chance-of-event domains the shown median scored slightly above the blind control, by eye from Figure 7, no interval, no test. Already an advisory in the METH lead list.
- `ledger/claims/crowd-wisdom-needs-independence.md:92`, in no part file: "(the discussion route rests on one study)" as a pointer to the narrow claim, without the held large-room test (mercier-2022: group-mean error down on one numeric question, not on the other; not counted as support). Advisory; the narrow claim itself carries it.
- `library/frontier-2020s/costello-2025-just-the-facts.md`: still no link back to rauchfleisch-2026 (grep count 0). LIB3 handed this on already; repeated because step 8 of the design playbook now cites both notes.

## Grade changes

None. No grade label in the four files changed.

## Outside finds

None. Nothing outside the library is cited.

## Unsettled

- The two disclosure preprints cannot be reconciled from what is held: different topic, different disclosure, different country. No held study varies both kinds of disclosure, and none tests a human sender. Step 8 says so.
- The Mercier split by question rests on the note; the HAL manuscript returned 504 today.

## Checks run

- `python3 tools/wording_check.py --offline --cross --paths` on the three changed files: 0 prose hits, 0 long quotes.
- Own 7-word run check of every added line against the six texts opened today: 0 hits after two rewordings.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s)` on each of four runs. The warning count moved from 0 to 342 while other parts worked; every warning is a "verified file links a draft file" line whose draft target is a card or claim another part has open. No warning names one of this part's three changed files.
- Frontmatter of the three changed files parses; each has `status: draft`, empty `reviewer_agent`, `last_checked: 2026-12-27` and one `r6t_p8` record. Earlier records kept.

## Second key

Signed by the skeptic. Pages opened 2026-12-28 UTC; records carry the brief's date, 2026-12-27. I did not write these changes. `git diff HEAD` read for each file.

skeptic_r6t_p8: {date: 2026-12-27, checked: "this report against the three diffs, the pages below and fresh greps", verdict: pass}

### Pages opened by the second key

- arXiv PDF 2611.05572 version 1 (HTTP 200): Table 1, arm sizes, the Overt result and the power line in the main text, the supplement section on realized sensitivity, Table S7.
- arXiv HTML 2608.11794 version 1 (HTTP 200): abstract, design, results, measures table.
- PLOS ONE full text, doi 10.1371/journal.pone.0241045 (HTTP 200): Introduction, Data and methods, Results.
- arXiv HTML 2612.17048 version 1 (HTTP 200): Table 1, section 3.3, appendix A.5; the Figure 7 image, viewed.
- AAAI full text of Simoiu and colleagues 2019 (ojs.aaai.org, HTTP 200): conditions, pay, Table 3.
- PubMed abstract PMID 34620497 (HTTP 200); OpenAlex record of doi 10.1609/hcomp.v7i1.5271 (HTTP 200, not retracted).
- **Not opened:** the HAL manuscript of Mercier and Claidiere (HTTP 503, not retried). The split by question rests on the verified note and the claim.

### mind/playbooks/design-a-social-proof-message.md: minor, signed

- Step 8, sentence by sentence. Preregistered, UK adults, the chatbot's own instructions shown, one of them to conceal the goal, effect about halved (12.6 to 6.3 points) and not reversed, campaign methods rated less acceptable: all in the arXiv HTML. US adults holding a conspiracy belief, told beforehand, no detectable weakening (gap -1.79, 95% credible interval -6.11 to 2.48), 80% power for 53% to 63% of the baseline effect: all in the arXiv PDF. Separate teams. No human sender and no norm message in either design. The source test in mind/08-ethics-line.md asks who is speaking and who paid.
- Leads. The sell and trust wording: already gone (grep). "The card's one test" and the repo-wide lead: cured. Two held tests stand side by side and no rule is stated. Not over-corrected: the first result keeps its size and its preregistration.
- The owner's point on trust holds. The sponsor-penalty scale has an item that rates the organisation as untrustworthy, so "trust was not measured" would be wrong.
- **Fixed in place, wording only.** "its interval does not rule out a loss of about half" now reads "the far end of its interval still reaches a loss of just over half". Reason: Table S7 puts the lower bound of the interval at 54% to 56% of the baseline effect, and the supplement says only this arm's interval includes a loss above half. The old clause was true but read as if half sat well inside the interval. No number added.
- Advisory, not required: both notes hold the authors' post hoc probability of at least .97 that half or more of the effect was kept. Step 8 does not carry it. The range 53% to 63% is the main text's range for all the null contrasts; for this arm alone Table S7 prints 5.76 points, 53%.
- Neighbours: no grade label changed; validator prints no label warning for the file.

### mind/playbooks/detect-synthetic-consensus.md: pass, signed

- The universal score runs between 0 and 1. The Introduction gives 0.43 for one study, 0.76 for Keller and Klinger, and .25 on the complete automation probability for a third. Results tests 0.76 with an assumed bot share of 15%: precision 0.59, so about 41% of the flagged are people; recall 0.2, so about 80% of bots are missed. The paper says many studies use a high threshold and never calls 0.76 common. Each clause matches.
- Lead cured. No twin of the old wording is left in this part's files.
- Note for the reader, no change asked: the third study drew its line on a second score of the tool. The note states this.

### mind/playbooks/write-a-forecast.md: pass, signed

- Large-room discussion: the sentence equals the note, the claim and mind/00-identity.md:89. The PubMed abstract agrees in direction.
- Third randomized test. Random assignment to four arms, Mechanical Turk, paid per domain; the consensus arm showed the running median on numeric questions; Table 3 gives consensus 63, 57, 81, 80 against control 66, 60, 86, 87 (AAAI full text). Domains 1, 4 and 5 are the Oscar, business and political likelihood questions (Table 1 of the preprint), and their three difference markers sit above zero in Figure 7, by eye. No interval and no test for single domains. No arm showed the median only after a first answer.
- The count (two contrasts in forecasting settings, a third test outside a platform) and the lean equal frontier/hypothesis-blind-first-forecast-gain.md. The conclusion stays open.
- Leads: the pair of opposite contrasts was already done; the large-room test and the running-median display are applied.
- Advisory, no change asked: the experiment had two more display arms (the last three answers, the three most confident). Neither differed from control.

### This report: pass

- Each "applied" and "already done" line was checked against the diff and a fresh grep. The unchanged file, break-pluralistic-ignorance.md, reads at line 62 as the report says and needs no signature.
- One line is now out of date, through no fault of the owner: `frontier/review.md` no longer says "a common cut-off" (line 797 today gives 0.76 as one earlier study's choice). `methods/computational-social-science.md:100` still says it.
- The other twins listed are confirmed as standing today: `methods/forecasting.md:181`, `ledger/claims/crowd-wisdom-needs-independence.md:92`, and the missing link back in `library/frontier-2020s/costello-2025-just-the-facts.md` (grep count 0). One more of the same kind: `mind/05-forecasting-protocol.md:83` also says two randomized contrasts on real forecasts and does not name the third randomized display.

### Checks run by the second key

- `python3 tools/wording_check.py --offline --cross --paths` on the three files, before and after the fix: 0 prose hits, 0 long quotes.
- Own 7-word run test of every added line against the five full texts opened: 0 hits.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s)`. The warnings that name these three files are all "verified file links a draft file"; the draft targets are cards and claims other parts have open.
- Frontmatter of the three files parses: `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-27`, one `skeptic_r6t_p8` record each. Earlier records kept.
