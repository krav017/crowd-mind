# R6t part CARD2: owner report (theorist)

Brief: `work/brief-r6t.md`, section "Owner". Part file: `work/r6t-CARD2.md`. Eight cards, eleven leads. All eight cards changed. No grade changed. Nothing declined outright; two leads were applied with a correction to the lead.

Date note: the brief gives 2026-12-27; the clock passed midnight UTC before this pass began. Records and `last_checked` carry 2026-12-28, the day the pages were opened, as the LIB3 files of this batch do.

Every changed file: `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-28`, one `r6t_p8` record, earlier records kept, no duplicate key (frontmatter parsed with a YAML loader).

## Per file

### map/1-foundations-history/modern-turn/mcphail-critique.md (changed, line 46)

- Lead (both copies: the 1983 review is called a review of field and archival work): **applied.** The line now says a review of about 15 years of research on behaviour inside gatherings, that the abstract names no kinds of study, and that the full text was not read. "No pooled numbers" became "The abstract gives no numbers", since nothing past the abstract was read.
- Opened: OpenAlex record and abstract, `https://api.openalex.org/works/doi:10.1146/annurev.so.09.080183.003051`. The abstract says the authors review the past 15 years of research on behaviour in the middle phase of a gathering. It names no study type. The note agrees.
- Twins: a repo grep for the phrase finds only the two fix records that removed it earlier. None left.

### map/2-social-influence/persuasion/source-credibility.md (changed, line 80; sources)

- Lead (repo-wide: the advance-notice arm of costello-2025 is carried nowhere) and lead (line 79 rests on rauchfleisch-2026 alone): **applied.** The bullet now opens with "may weaken" and says the two held tests disagree. It gives the Rauchfleisch arm as a notice with the chatbot's quoted instructions, including the one to hide its goal, and the Costello arm with n = 132, 9.10 against 10.9 points, the modelled gap and its interval, the preregistered regression (p = .382), the power limit of 53% to 63%, and the three design differences. It ends by reading the halving as one preprint's result on political persuasion.
- `costello-2025-just-the-facts` (verified: true) added to `sources`.
- Opened: arXiv PDF `https://arxiv.org/pdf/2611.05572v1`, text read at Table 1 (p. 4), arm sizes (p. 6), baseline (p. 9), results and power (p. 12), the half-effect line (p. 13), supplement Tables S6 and S7 (p. 17 and p. 18). arXiv HTML `https://arxiv.org/html/2608.11794v1`: abstract, design, results on intent disclosure, limitations (the authors call the disclosure a package). arXiv API for both records: each is still version 1 with no journal reference on 2026-12-28.
- Correction to the lead: it treats the two arms as one manipulation. They are not. Costello's is a plain notice in advance. Rauchfleisch's is a label plus the quoted instructions. The card says so. The LIB3 report reached the same reading.

### map/7-media-digital-crowds/ai/ai-persuasion.md (changed, line 249; sources)

- Same two leads: **applied**, from the same pages. The bullet now says "may cost", gives both preprints, and adds one fact from the supplement that neither note holds: among the six variants with no detectable gap to the baseline, the advance-notice arm is the only one whose interval reaches past a halving of the effect (supplement p. 17, text under Table S6; Table S7, p. 18, row Overt: lower bound 54% to 56% of the baseline effect). That fact cuts toward the Rauchfleisch result and keeps the comparison fair.
- `costello-2025-just-the-facts` added to `sources`.
- Neighbours checked: the How to use it line on a disclosed assistant and the Defence line stay true. No other line in the card states the disclosure result.

### map/3-emotion-identity/collective-emotion/moral-outrage.md (changed, lines 51 and 55)

- Lead ("independent" for candia-2026 against the note's one shared author): **applied** in both places. Evidence now says another team, that its four authors share no name with the 2017 and 2025 spread papers, and that one of them, Kteily, is among the 11 authors of brady-2026, so the team is not fully outside that network. The grade paragraph says "one observational study by another team, which shares one author with a later Brady paper".
- Opened: OpenAlex author lists for 10.1038/s41562-026-02560-y (4 authors), 10.1038/s41586-026-10536-1 (11 authors, Kteily among them), 10.1093/pnasnexus/pgaf327 and 10.1073/pnas.1618923114 (no name in common), plus the 2021 and 2023 Brady papers (no name in common).
- Left alone: "independent" for the Burton re-analysis and for the Rebasso team. Their notes record no shared author, and no lead names them.

### map/4-collective-dynamics/diffusion/cumulative-advantage.md (changed, lines 61 and 66; sources)

- Lead (the card does not cite fox-2021; does its line count one or two outside replications): **applied.** The card counted nothing: it listed two outside labs (images; political positions) and left out the held preprint with academic papers. The preprint is now in the list with 215 users, one control world and three influence worlds, Gini 0.38 against 0.60 to 0.66, about 50 people per world and no stated preregistration. The count is now explicit: three held reuses of the design by outside labs, two of them small tests among products, with its search. `abeliuk-2017-taming-unpredictability` is named as left out, because its note was written from an abstract that states neither separate worlds nor a sample size (the point the LIB2 skeptic raised for the claim and the synthesis).
- The typed-replications line was right (salganik-2009 and epstein-2021) and stays. One sentence added: the preprint is typed as a primary study.
- `fox-2021-academic-literature-market` and `abeliuk-2017-taming-unpredictability` (both verified: true) added to `sources`.
- Opened: OpenAlex record and abstract of 10.31222/osf.io/w968j (direction of both results confirmed; the sample size is in the note, read by the librarian in the PDF). Crossref and OpenAlex title searches for a journal version on 2026-12-28: none found. Notes read: fox-2021, epstein-2021, macy-2019, salganik-2009, abeliuk-2017.

### map/4-collective-dynamics/simulation/agent-based-models.md (changed, lines 56 and 57)

- Lead (the commenters' report on smooth against step rules lacks its condition): **applied.** The card now says the commenters reported it for preferences that are strong enough, and gives the authors' answer: both rules end highly segregated under strong preferences, the smooth one gets there faster, and the commenters' runs stopped too early.
- Opened: the comment's abstract, `https://export.arxiv.org/abs/0801.0719v1` (segregation is greater with linear than with threshold preferences when preferences are sufficiently strong). The reply in full at PubMed Central, PMC4214614 through eutils (continuous functions do not end more segregated, they reach equilibrium sooner; the commenters' conclusion is put down to too few time steps).
- Lead ("repeated the effect with 95 volunteers"; are the 2015 human runs separate from the 2014 ones): **applied as the advisory asks, and not settled.** The card now says the group reported the effect again, that the 2015 preprint describes 95 volunteers under three instructed levels of competitiveness, and that no opened page shows whether those runs are separate from the 2014 ones.
- Opened: arXiv PDF `https://arxiv.org/pdf/1507.05110v1`. It cites the 2014 paper once, as "preliminary tests", and says a robust proof was still missing. It does not say whether data are shared. The 2014 full text: **not opened.** sciencedirect.com returned 403 and the University of Navarra repository (two handles) returned 403. Not retried. The OpenAlex abstract of the 2014 paper gives no group size or run count.

### map/4-collective-dynamics/thresholds-tipping/threshold-models.md (changed, line 38)

- Lead ("payoffs set by the experimenters" against the note's further treatments): **applied.** The line now gives the 96% as 23 of 24 groups in the four conditions that varied the threshold. It says the threshold followed from the game's payoffs, fixed by the experimenters in three conditions and chosen by the participants in the fourth, where they set the penalty high (average threshold 40%) and five of six groups kept the norm.
- Opened: full text at Europe PMC, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8072257/fullTextXML`, sections Experimental Conditions and Results, and the legend of Fig. 4.
- Numbers not in the note (23 of 24; 40%; five of six) come from that page and are located in the card.

### map/8-movements-physical-crowds/emergencies/panic-myth.md (changed, line 42)

- Lead (advisory: the 60 to 90 seconds holds only for the two directive control-room announcements): **applied.** The line now limits the figure to those two drills and gives the other two: the short announcement (concourse 75 seconds; escalator foot 7 minutes 40 seconds) and the staff drill (2 minutes 15 seconds and 3 minutes).
- Opened: the open PDF, `https://publications.iafss.org/publications/fss/3/843/view/fss_3-843.pdf`, the list of five procedures, Table 1 and the results text. Every time in the card matches the table.
- The same lead points at `collective-fear.md:92` (CARD1's file). Read against the table: it speaks of the announcement that named the fire, drill 5 (1:30 and 1:00), so it is exact as it stands. `exams/exam-intervene-ethically.md:153` says "within 90 seconds" for crowds told from the control room which way to leave: also exact.

## Twins for other owners

Line numbers as of this pass; other parts are editing at the same time.

1. `map/2-social-influence/norms/preference-falsification.md:72`: "In 54 groups with 1,020 participants ... predicted in 96% of instances" reads as 96% of 54 groups. Corrected fact: the 96% is 23 of 24 groups, in the four conditions that varied the threshold (Andreoni 2021 full text, Results and Fig. 4 legend); the whole experiment had 54 groups in nine conditions.
2. `ledger/claims/committed-minorities-flip-conventions.md:179`: same pairing of "54 groups" with "96% of instances". Same corrected fact.
3. `methods/simulation.md:89` (already a METH lead): "in a laboratory where the experimenters set the payoffs". Corrected fact: fixed by the experimenters in three of the four threshold conditions; in the fourth, participants chose the penalty, the average threshold was 40% and five of six groups kept the norm.
4. `library/frontier-2020s/andreoni-2021-social-tipping.md:47` (Key findings): gives 96% with no base. Fact to add: 23 of 24 societies; conditions TT-43, TT-30, TT-23 (six societies each: 0, 6 and 5 changed) and TT-Endo (average threshold 40%, one of six changed).
5. `library/frontier-2020s/costello-2025-just-the-facts.md` and `rauchfleisch-2026-persuasive-intent-disclosure.md`: neither holds two facts now used in the cards. (a) The preregistered regression for the advance-notice arm: b = 1.80, SE 2.06, p = .382 (supplement Table S6, p. 17). (b) Of the six variants with no detectable gap, it is the only one whose 95% interval includes a loss of more than half the effect (supplement p. 17; Table S7, p. 18).
6. `library/bench/garcimartin-2014-faster-is-slower.md` and `pastor-2015-faster-is-slower.md`: neither records that the 2015 preprint refers to the 2014 paper as preliminary tests (arXiv 1507.05110v1, p. 3). Whether the human runs overlap is still open; the 2014 full text answered 403 at the publisher and at the university repository.
7. `ledger/claims/outrage-is-socially-reinforced-online.md:38` ("two outside teams", already handed on by LIB3): confirmed again from the author lists. Candia 2026 shares Kteily with brady-2026.
8. The disclosure twins in the lead's own list (`synthesis/unified-model.md`, `mind/06-intervention-design.md`, `mind/playbooks/design-a-social-proof-message.md`, `frontier/review.md`, `frontier/frontier-generative-ai-and-synthetic-crowds.md`, `frontier/hypothesis-ai-persuasion-attention-cap.md`, `frontier/hypothesis-synthetic-majority-perception.md`) belong to other parts. Fact for each: two preprints, not one test; they are similar manipulations, not the same one.

## Outside finds

None cited. No new library note.

## Unsettled

- Whether the 2015 human exit runs are separate drills from the 2014 ones. Needs the 2014 full text.
- Whether a plain advance notice costs an AI dialogue anything. One preprint finds a halving with a richer disclosure on political persuasion; one finds no detectable loss with a plain notice on conspiracy beliefs, in a test too coarse to exclude a loss of about half. No design varies both.

## Grade doubts

None. All eight cards stay `contested`. The added evidence widens the disagreement in two cards and adds one small preprint in a third; none of it reaches the `solid` rule.

## Checks

- `python3 tools/wording_check.py --offline --cross --paths <the 8 files>`: 0 prose hits, 0 long quotes. The offline index holds 21 source texts, so a second check was run by hand: every added sentence against the opened texts (Costello PDF, Rauchfleisch HTML, Pastor PDF, Proulx PDF, Andreoni full text, Bruch and Mare reply) for shared runs of 7 words. Three runs with the Costello supplement were found and reworded; 0 remain.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s), 490 warning(s)`. The warnings are verified files that link cards now in draft.
- `tools/build_index.py` and `tools/dependents.py` were not run. No git command that writes was run.

## Second key

Skeptic, 2026-12-28 (the brief's date is 2026-12-27; the clock had passed midnight UTC, so the records carry the day the pages were opened, as the owner's do). `git diff HEAD` read for all eight cards. Eight signed: six pass, two minor (fixed in place), none failed. No grade changed; all eight stay `contested`.

### Verdicts

| file | verdict | what was compared |
|---|---|---|
| `map/1-foundations-history/modern-turn/mcphail-critique.md` | pass | OpenAlex abstract of 10.1146/annurev.so.09.080183.003051: a review of the past 15 years of research on behaviour in the middle phase of gatherings; no kinds of study named, no numbers. The line matches the abstract and the note. |
| `map/2-social-influence/persuasion/source-credibility.md` | pass | arXiv PDF 2611.05572v1 at Table 1 (p. 4), p. 6 (n = 132), p. 8 (which analyses were preregistered), p. 9 (10.9), p. 12 (9.10; gap -1.79, 95% CrI -6.11 to 2.48; 53% to 63%), supplement p. 17 (Table S6, p = .382). arXiv HTML 2608.11794v1: 1,500 UK adults, 12.6 to 6.3 points, the intent card with the quoted instructions and the one to hide the goal. arXiv API: both records version 1, no journal reference. All match. |
| `map/3-emotion-identity/collective-emotion/moral-outrage.md` | pass | OpenAlex author lists of the Candia 2026 paper (4 authors), the Brady 2026 feed study (11 authors, Kteily among them), and the 2017 and 2025 spread papers (no shared name). Both changed passages match. |
| `map/4-collective-dynamics/diffusion/cumulative-advantage.md` | pass | fox-2021 note for the figures; OpenAlex abstract of 10.31222/osf.io/w968j for direction; Crossref and OpenAlex title searches (preprint only); the count of outside reuses re-run by library grep (12 notes read by title and method: epstein-2021, fox-2021 and macy-2019 are the outside reuses; abeliuk-2017 is left out with a reason its abstract bears out). |
| `map/4-collective-dynamics/simulation/agent-based-models.md` | pass | Comment abstract at export.arxiv.org/abs/0801.0719v1 (the condition is strong preferences); the reply in full at PubMed Central, PMC4214614 (both rules end highly segregated, the continuous one sooner; the commenters' result put down to too few time steps); arXiv PDF 1507.05110v1 (95 volunteers, three instructed levels, the 2014 paper cited as preliminary tests). |
| `map/4-collective-dynamics/thresholds-tipping/threshold-models.md` | pass | Europe PMC full text, PMC8072257, Experimental Conditions and Results: four threshold conditions of six societies each; three fixed at 43%, 30% and 23%; in the fourth the subjects choose the penalty, average threshold 40%, one society of six changes; 23 of 24, 96%. |
| `map/7-media-digital-crowds/ai/ai-persuasion.md` | minor | Same two full texts as source-credibility, plus supplement p. 17 (only this arm's 95% interval includes a loss of more than half) and Table S7 on p. 18 (lower bound -54% and -56%). One fix in place, below. |
| `map/8-movements-physical-crowds/emergencies/panic-myth.md` | minor | The open PDF at publications.iafss.org: the five procedures, Table 1 and the results text. Every time matches. One fix in place, below. |

### Fixed in place

1. `ai-persuasion.md`, How it fails or backfires. The added sentence gave only the fact that leans toward a loss (this arm is the one variant whose interval reaches past a halving). The same paragraph of the supplement and p. 13 of the main text give the other side: a post hoc posterior probability of .97 that the arm kept half or more of the baseline effect. The clause is now in the sentence and p. 13 is in the locator. The costello-2025 note already holds the figure.
2. `panic-myth.md`, Mechanism step 7. Of the two directive control-room drills, procedure 4 also had two staff on the station; at the foot of the escalator the instruction came from the announcement and a staff member together. The line now says that two staff backed the announcements in one of the two drills. The attribution to the announcement still holds: procedure 5, with no staff, was as fast.

### Leads

All eleven leads are cured or applied as advisories. None is over-corrected. The owner's correction to the disclosure lead is right: the two arms are similar manipulations, not the same one (a plain notice in advance against a label with the quoted instructions). The question of whether the 2015 human exit runs are separate from the 2014 ones stays open; the card says so and counts one lab.

### Advisories (not defects)

- `source-credibility.md` and `ai-persuasion.md`: "80% power only for a gap of 53% to 63%" is the range over the six null contrasts (main text p. 12). This arm's own figure is 5.76 points, 53% (Table S7, supplement p. 18).
- `cumulative-advantage.md`: the Fox figures (215 users, world sizes, Gini values) rest on the verified note. The OSF download returned 403 today and was not retried; the abstract confirms direction only.
- `source-credibility.md`: the count "the two held tests" carries no search list in the card. Tried today by library grep (forewarn, persuasive intent, persuasion knowledge, told beforehand, disclosure of a goal or aim): it holds. velez-2026 is the only other candidate and its covert and overt arms differ in length and setting.

### Checks

- `python3 tools/wording_check.py --offline --cross --paths <the 8 files>`: 0 prose hits, 0 long quotes.
- Own test for shared runs of 7 words, added lines against the opened texts (Costello PDF, Rauchfleisch HTML, Pastor PDF, Proulx PDF, Andreoni full text, Bruch and Mare reply, three abstracts): 0 hits.
- Frontmatter of all eight parsed with a YAML loader: `status: verified`, `reviewer_agent: skeptic`, one `skeptic_r6t_p8` record each, no duplicate key.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s), 23 warning(s)`.
- `tools/build_index.py` and `tools/dependents.py` not run. No git command that writes.

### Twins for other owners (confirmed by reading the line today)

The owner's list above stands; items 1, 2, 4, 5, 6 and 7 were re-read and are still open. Corrected facts, each from a page opened today:

1. `map/2-social-influence/norms/preference-falsification.md:72`: "In 54 groups with 1,020 participants, the experimenters set the preferences through payoffs ... 96% of instances". The 96% is 23 of 24 societies, in the four conditions that varied the threshold; the experiment as a whole had 54 societies in nine conditions. In one of the four the participants chose the penalty themselves (average threshold 40%; five of six kept the norm). Andreoni 2021, Europe PMC PMC8072257, Experimental Conditions and Results.
2. `ledger/claims/committed-minorities-flip-conventions.md:179`: "1,020 people in 54 groups" beside "96% of instances" with no base. Same fact.
3. `library/frontier-2020s/andreoni-2021-social-tipping.md:47`: the 96% has no base. Add 23 of 24 societies and the four conditions.
4. `library/frontier-2020s/costello-2025-just-the-facts.md`, Key findings: two cards now cite it beside figures it does not hold. Add the preregistered regression for the advance-notice arm (b = 1.80, SE 2.06, p = .382; Table S6, supplement p. 17), the statement that this is the only variant whose 95% interval includes a loss of more than half (supplement p. 17), and its own detectable gap of 5.76 points, 53%, with the one-sided non-inferiority p of .038 (Table S7, supplement p. 18).
5. `library/bench/pastor-2015-faster-is-slower.md` and `garcimartin-2014-faster-is-slower.md`: neither records that the 2015 preprint calls the 2014 paper preliminary tests (arXiv 1507.05110v1, p. 3).
6. `ledger/claims/outrage-is-socially-reinforced-online.md:38`: "two outside teams" for Candia and Rebasso. Candia 2026 shares one author, Kteily, with the Brady 2026 feed study (OpenAlex author lists).
7. Advisory only: the 96% stands without its base in `map/4-collective-dynamics/thresholds-tipping/critical-mass.md:81`, `map/2-social-influence/minority-influence/committed-minorities.md:111`, `frontier/hypothesis-identity-tags-block-tipping.md:107`, `frontier/frontier-movements-and-mobilization.md:196` and `synthesis/unified-model.md:74`. None is wrong.
8. Advisory only: `map/8-movements-physical-crowds/crowd-physics/crowd-crush.md:80` says 95 volunteers told to push harder got through a door more slowly. The preprint agrees in direction but says the mean gap between people changed only mildly; the clear change is in the tail of long gaps (arXiv 1507.05110v1, p. 6).
