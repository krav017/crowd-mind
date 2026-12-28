# R6t METH report (owner pass, modeler)

Brief date 2026-12-27. The run ended on 2026-12-28 UTC, so the pages were opened on 2026-12-28 and the files carry `last_checked: 2026-12-28` and `r6t_p8.date: 2026-12-28`, as the LIB3 files do. Git was not run in write mode. `build_index.py` and `dependents.py` were not run. Scratch folder: `<scratchpad>/METH/`.

All five files changed. Each is now `status: draft`, `reviewer_agent:` empty, with one `r6t_p8` record. No grade label changed.

## methods/computational-social-science.md (changed)

- Lead (felt-emotion line, M1 F5: scope to the supporting studies, name the four trials that asked about feeling): **applied in part, the rest already done.** The R6 pass had already scoped the Kramer sentence and carried piccardi-2025, beknazar-yuzbashev-2026 and stray-2026. The guide never counted "one" trial. Missing was alsharawy-2025-tiktok-influencers, which the claim holds. One sentence added from its abstract: a field experiment at one large US university, more negative feeling after watching political influencers on TikTok, abstract only, sample size not known, called early by its authors. It is placed as a viewing experiment, not a reranked feed.
- Lead ("the only randomized test" needs the claim's scope): **already done.** The sentence reads "In the library, ... the only randomized test that changed the emotional tone of a feed and then read the users' own posts", which is the claim's scope.
- Lead ("a common cut-off" for 0.76): **applied.** The sentence now gives 0.76 as the choice of one earlier study, with 0.43 and 0.25 (on a second Botometer score) in two others. "A widely used detector" stays: the paper calls the tool by far the most used in studies of Twitter bots.
- Found while reading the corrected notes, not in a lead: the piccardi-2025 note now limits its own reading (content, not the ranker) to feeling toward the other side. The guide said the note offered the reading unsplit. Two sentences reworded to say the note states the limit. The facts in the paragraph did not change.
- Opened: PLOS ONE full text of Rauchfleisch and Kaiser 2020 (journals.plos.org, 200; every occurrence of 0.76, 0.43, 0.25 and "threshold" read); OpenAlex abstract of 10.1177/14789299251323741 (200, not retracted); the notes rauchfleisch-2020, alsharawy-2025, piccardi-2025, gonzalez-bailon-2021 as they stand; the claim emotional-contagion-through-feeds.

## methods/fieldwork.md (changed, but not for its lead)

- Lead (McPhail 1983, "narrative review of about 15 years of field and archival work"): **already done in this file.** Line 83 says the review covers about 15 years of research and that the abstract does not say what kinds of studies it covers. The abstract (OpenAlex, 10.1146/annurev.so.09.080183.003051, 200) says "the past 15 years' research" and names no study types. A grep of map, mind, exams, synthesis, cases, frontier, ledger and applications for "field and archival" finds no live copy, so the card twin is cured too.
- Found while reading the corrected notes: the stott-2008-tackling-hooliganism note no longer says the authors helped design the policing. Section 4 of the guide still said "The source note ... says the authors helped design the policing they evaluated". Rewritten: the design role is not confirmed (abstract silent, full text not opened); the note records that two of the authors co-wrote both guideline papers and that the later one uses Euro 2004 as an example. LIB3 had listed this line as a twin for this file.
- Opened: OpenAlex abstracts of 10.1037/a0013419 and 10.1093/police/pam067 (both 200; the 2007 abstract names Euro 2004 as an example of its guidelines in practice); author lists of the three notes; the notes mcphail-1983, stott-2008, kim-2026, hillsborough-independent-panel-2012-report as they stand (the last two need no change here).

## methods/forecasting.md (changed)

- Lead (blind-first paragraph, advisory: name the randomized running-median display): **applied.** Added after the tournament contrast: an online experiment, not a platform or a tournament; a running consensus (the median on numerical questions) against nothing; over all questions the consensus crowd ranked below the blind crowd in all four comparisons, significantly in three; on the three chance-of-event sets it leaned the other way, by point readings from one figure of a preprint reanalysis, no test, a rank and not a Brier score; one line of evidence. The conclusion (open) is unchanged.
- Leads (Baron 2014 note; regrade extremizing once held): **no change, as the second lead says.** `ls library/*/ | grep baron` finds only baron-1996. The paragraph keeps the word hypothesis. The abstract was re-opened at OpenAlex (200, not retracted) and still says what the bullet says.
- Leads (crowd-accident lists, lines 95 and 99: no rate per gathering; edelmann is a fifth held list): **applied.** The fourth caution already said a list has a floor and no denominator. The bullet itself counted the stadium list as "a fourth". It now names vanumu-2020 as the fourth (137 incidents, 1883 to 2017) and edelmann-2026 as the fifth, and says in the bullet that all five hold only gatherings that ended in an accident and give no rate per gathering. This matches methods/fieldwork.md section 6.
- Lead (mind/05, small-group discussion and the Mercier large-room test): **already done in this file.** Line 178 carries it and matches the note (error of the group mean fell on one numeric question, not on the other).
- Lead (void state): **applied as a stated rule; the tool is not changed.** Section 9 now has a void bullet (source and backup both gone; leave `outcome` and `brier` empty; list the id, date and reason in the reasoning note; never resolve by guess) and a paragraph on what the tool does: `outcome` accepts only empty, 0 or 1; a void row stays out of the mean and the calibration table; the report still counts it as open and, after its date, as overdue; so overdue minus void is what still needs resolving. Tested on scratch copies of the log: `--check --today 2027-07-01` counts one open row as overdue; the value `void` stops the run with an error and writes nothing. The rule agrees with mind/05-forecasting-protocol.md line 128 and forecasts/reasoning-2026-12.md line 37. `tools/score_forecasts.py` is not in this part's file list; see Unsettled.
- Found while reading the corrected notes: the mellers-2014 note now records an exception to the overall ranking in the 2012 report's Figure 3. One sentence added to the extremizing bullet: for the group that saw the spread, discounting old forecasts alone scored lower, about 0.24, than the push alone. The figure was viewed: Controls about 0.32, 0.30, 0.27, 0.24, 0.23; Crowd Beliefs about 0.29, 0.27, 0.24, 0.26, 0.22; Teams about 0.26, 0.25, 0.22, 0.19, 0.19. Every figure already in the guide matches.
- Opened: Simoiu and colleagues 2019 (ojs.aaai.org PDF, 200; Table 3 and the significance passage on p. 178); Kontalexi and colleagues 2026 (arxiv.org/html/2612.17048v1, 200; Table 1 and section 3.3; the Figure 7 readings are an image and stay marked as readings); Ungar and colleagues 2012 (cdn.aaai.org PDF, 200; pp. 38 to 42, Figure 3 viewed); OpenAlex abstract of 10.1287/deca.2014.0293; the notes feliciani-2023, hsieh-2009, yang-2024, vanumu-2020, edelmann-2026, mercier-2022, simoiu-2019, kontalexi-2026, mellers-2014, benjamin-2023; the frontier file hypothesis-blind-first-forecast-gain; `python3 tools/score_forecasts.py --check` (12 logged, 12 open, 0 resolved, 0 overdue).

## methods/networks.md (changed)

- Lead (Centola 2010: what the seeded behaviour was): **applied.** The corrected note gives it; the manuscript was opened here too. The act is a free, one-time sign-up for a health forum website (manuscript pp. 6, 20, 31). The "cheap, one-off acts" bracket now names the three acts: that sign-up, the passing on of new hashtags, a free data coupon.
- Lead ("controlled exposure" for the 2010 study): **applied, and one twin in the same file.** "Three unrelated teams ran experiments and found it." Only the coupon experiment assigned the number of sources per person (one encouraged friend or two, abstract). In the 2010 experiment the network was assigned and the number of signals followed from which neighbours signed up (manuscript p. 16). The Data line of the same section named the bot experiment as one "that sets how many sources reach each person". The PLOS ONE full text says the bots sought follow-backs and that users came to follow one or several bots; the number of bots per user was not assigned. That line now names only the coupon experiment and says what the bot team did set.
- Lead (advisory, structural virality and sampling bias): **applied.** The size warning carries both results of the reanalysis (the false and true news gap almost wholly explained by size; differences among videos, pictures, news and petitions remained). The sampling bullet names mosleh-2025 (about 7%, sites and engagement) and, beside it, cinelli-2020 (no difference in spreading pattern, one topic, a short period), so the source-level data read as one weak lean and one null, as in the CSS guide and the claim.
- Opened: Centola 2010 submitted manuscript with supporting material (Penn repository bitstream, 200, 31 pages); OpenAlex abstracts of 10.1126/science.1185231, 10.15195/v12.a28, 10.1073/pnas.2100786118, 10.1073/pnas.2425739122, 10.1038/s41598-020-73510-5 (all 200, none retracted); PLOS ONE full text of 10.1371/journal.pone.0184148 (200); the notes centola-2010, monsted-2017, lee-2025, juul-2021, mosleh-2025, cinelli-2020, travers-1969, ugander-2012, rajkumar-2022; the claim complex-contagion as it stands (draft, awaiting its countersign).

## methods/simulation.md (changed)

- Lead ("payoffs set by the experimenters" against the andreoni-2021 note): **applied, from the full text.** The 96% is 23 of 24 groups, in the four conditions that varied the threshold. In three the experimenters set the gain and the penalty. In the fourth the participants chose the penalty; they set it high and five of six groups kept the norm. Also stated, from the same page: the curve the groups are scored against uses two parameters estimated from the same experiment, and the authors report a similar fit when part of the conditions supplies them (supplement not opened). That bears on what "level 4, prediction" means for this study, so it is in the bullet. The table row is unchanged.
- Opened: Europe PMC fullTextXML for PMC8072257 (200; Experimental Conditions, Results and the Figure 4 legend); OpenAlex abstract of 10.1073/pnas.2014893118; the note andreoni-2021; the card threshold-models (already corrected by its owner, same facts).

## Declined

None. Two leads needed no edit because the file already had the fix (McPhail in fieldwork.md; Mercier in forecasting.md). The Baron lead asks for no change until a note exists.

## Twins for others

- `library/bench/monsted-2017-twitter-bots.md:32`: "which let them control how many sources reached a user". PLOS ONE full text (Results; opened 2026-12-28): each bot followed accounts and kept those that followed back; a user who followed one bot was then courted by the others; "many of the target users followed several distinct bots". The team set what the bots posted. The number of bots that reached a user followed from how many that user chose to follow. Also in that text and not in the note: 39 bots, about 25,000 followers at the time of the interventions.
- `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md:74`: "Coordinated bots controlled how many sources reached a user." Same corrected fact.
- `map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md:61` and `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md:80`: both say the stott-2008 source note says the evaluators helped design the policing. The note no longer says so. Fact: no opened page states a design role; the abstract is silent and the full text is unread; Stott and Adang co-wrote both guideline papers and the 2007 one uses Euro 2004 as an example. (LIB3 listed these too.)
- `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md:21`: "Its source note says the authors helped design the policing they evaluated". Same corrected fact.
- `simulations/forecast_scoring/README.md:43`: "The protocol says to mark a void forecast by hand in the report". The protocol (mind/05-forecasting-protocol.md line 128) now says to list the void in the reasoning note and leave `outcome` empty. The rest of the README line is right. Owner: modeler; the file is not in this part.
- `library/frontier-2020s/andreoni-2021-social-tipping.md:47` (librarian, advisory): the 96% is 23 of the 24 societies in the four threshold conditions (full text, Results). The fitted curve uses parameters estimated from the experiment's data (mu = 1.73, sigma = 1.91), with an out-of-sample check in the supplement. The note has neither.

## Outside finds

None new. Baron and colleagues 2014 (doi 10.1287/deca.2014.0293) is still named without weight and still has no note.

## Checks

- `python3 tools/wording_check.py --offline --cross --paths` on the five files: 0 prose hits (its index holds 21 source texts). Own check of every added line against the pages opened today (two PLOS ONE texts, the arXiv HTML, the Centola manuscript, the Europe PMC text, the two AAAI PDFs and twelve abstracts): 0 shared runs of 7 words.
- Frontmatter of the five files parses; no duplicate top-level key.
- `python3 -m pytest simulations -q`: 85 passed.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s), 0 warning(s)` at the last run. The warning count fell from 299 to 21 to 0 during the session as other parts were signed. No warning named a methods file at any run, and no link was reported as mislabelled.

## Unsettled

1. Void state in the tool. The rule is now written, and it matches the tool as it is. A real void state needs `tools/score_forecasts.py`, its tests, `simulations/forecast_scoring/README.md`, `forecasts/README.md` and one line each in mind/05 and this guide. Proposed design: accept `void` in `outcome`; require `brier` empty; count it under a new "void" row; leave it out of open, overdue, the mean and the bins. That is a separate small unit for the modeler.
2. Extremizing stays a hypothesis until the librarian writes the Baron 2014 note (open since round 1). With the note held, the paragraph becomes "one team, contested at best", and exams/exam-predict-and-forecast.md:125 follows.
3. Level 4 in the simulation guide. With the fitted-parameter hedge stated, the Andreoni study is still the nearest held case of a model forecasting an outcome (the design fixed the predicted side of the 35% line before play). The skeptic may judge that the table row needs the same hedge.
4. The Kontalexi figure readings (+0.08, +0.13, +0.04) cannot be checked from the HTML text; the guide gives no figure from them, only the direction.

## Second key

Skeptic, 2026-12-28. I did not write these changes. `git diff HEAD` read for all five files. Every changed or added sentence was compared with the note it rests on and, where the sentence turns on what the source says, with the source's own page opened today. Each file carries one `skeptic_r6t_p8` record, `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-28` (the owner's records are dated 2026-12-28, so the sign-off is not dated before the change).

| file | verdict | fixed in place |
|---|---|---|
| methods/computational-social-science.md | pass | none |
| methods/fieldwork.md | pass | none |
| methods/forecasting.md | pass | none |
| methods/networks.md | minor | one absence line narrowed |
| methods/simulation.md | pass | none |
| work/r6t-METH-report.md | pass | none |

### Pages opened today

- PLOS ONE full text of Rauchfleisch and Kaiser 2020 (journals.plos.org, 200): 0.76 is one study's choice (Keller and Klinger), 0.43 another's, 0.25 on the complete automation probability a third's; at 0.76 with a 15% bot share, precision 0.59 and recall 0.2; the tool is called by far the most used in studies of Twitter bots.
- OpenAlex abstracts (all 200, none retracted): 10.1177/14789299251323741, 10.1037/a0013419, 10.1093/police/pam067, 10.1146/annurev.so.09.080183.003051.
- Simoiu and colleagues 2019, AAAI PDF (200): four arms assigned at random; Table 3; consensus below control in all four cells, significant in three, not in the open-ended domain-level cell (p. 178).
- Kontalexi and colleagues 2026, arXiv HTML v1 (200): reanalysis of the control and consensus arms; 399 tasks; the three chance-of-event domains.
- Ungar and colleagues 2012, AAAI PDF (200): Figure 3, p. 41, rendered and viewed. For the group that saw the spread: decay about 0.24, transformation about 0.26. The owner's fifteen bar readings match what I see.
- Centola 2010 submitted manuscript, Penn repository bitstream (200, 31 pages): registering for a health forum website (pp. 6, 15); recorded once, no re-registration (p. 20); free of charge (p. 31); number of signals set by who adopted (p. 16).
- Monsted and colleagues 2017, PLOS ONE full text (200): 39 bots, new hashtags, about 25,000 followers at the time of the interventions; users followed one or several bots.
- Andreoni and colleagues 2021, Europe PMC fullTextXML for PMC8072257 (200): 23 of 24 societies; four threshold conditions; penalty chosen by participants in one, mean threshold 40%, five of six kept the norm; curve from mu = 1.73 and sigma = 1.91 estimated from the data; out-of-sample check in the supplement.

### Leads

All leads are cured, already done or rightly left. None is over-corrected.

- CSS: felt-emotion scope cured (four studies that asked about feeling, as in the claim); the only-randomized-test line already carried its scope; cut-off wording cured.
- Fieldwork: McPhail already cured; no live copy of the old phrase in map, mind, exams, synthesis, cases, frontier, ledger or applications.
- Forecasting: accident lists cured (five lists, no rate per gathering); blind-first advisory applied; void rule stated and equal to what `tools/score_forecasts.py` does (code read, `--check` run: 12 logged, 12 open, 0 overdue); Mercier already carried; extremizing rightly kept as hypothesis (no note for the 2014 paper in `library/`).
- Networks: the 2010 act is now on an opened page; "controlled exposure" replaced; the Data-line twin on the bot experiment cured; both advisories applied.
- Simulation: lead cured; the setting is still called built.

### Fixed in place

- methods/networks.md, contagion, Data line. "Among the held experiments only [the coupon experiment] did that" was wider than the library. The library also holds milgram-1969-drawing-power-crowds, a street experiment in which the size of the stimulus crowd was set. The line now reads "Among the three reinforcement experiments named in the next bullet". This equals the claim complex-contagion, which says only the third of its three assigned the number of sources.

### Advisories, not required

1. methods/forecasting.md, section 7: the Simoiu sentence names two of the four arms. The other two displays (most recent, most confident) did not differ significantly from control (note, Key findings). Naming them would show that one display of three did harm.
2. methods/simulation.md, table row for level 4: left as it is. The bullet under the table carries the fitted-parameter hedge. If the row is ever read alone, add "parameters fitted on the same data".
3. Owner's Unsettled 1 stands: a real void state needs `tools/score_forecasts.py`, its tests and three README lines. Until then the written rule is correct.

### Twins for others, confirmed by my own grep today

- `library/bench/monsted-2017-twitter-bots.md:32`: "which let them control how many sources reached a user". The PLOS ONE full text says users followed one or several bots; the number per user was not assigned. Librarian.
- `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md:74`: "Coordinated bots controlled how many sources reached a user." Same fact. Theorist.
- `map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md:61` and `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md:80`: both say the stott-2008 note says the evaluators helped design the policing. The note says the design role is not confirmed. Theorist.
- `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md:21`: same stale statement about the note. Skeptic (ledger), librarian countersigns.
- `simulations/forecast_scoring/README.md:43`: says the protocol tells the forecaster to mark a void by hand in the report. The protocol (mind/05-forecasting-protocol.md:128) says to list it in the reasoning note and leave `outcome` empty. Modeler.
- `mind/05-forecasting-protocol.md:84` and `mind/playbooks/write-a-forecast.md:50` already carry the third randomized display (read today). No twin there.
- `library/frontier-2020s/andreoni-2021-social-tipping.md:47`: the 96% is 23 of 24 societies in the four threshold conditions, and the curve uses parameters estimated from the data (full text, Results and Figure 4 legend). Advisory, librarian.

### Checks

- `python3 tools/wording_check.py --offline --cross --paths` on the five files: 0 prose hits.
- Frontmatter of the five files parses; no duplicate top-level key.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s), 0 warning(s)`.
