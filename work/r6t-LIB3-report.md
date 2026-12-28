# R6t part LIB3: owner report (librarian)

Brief: `work/brief-r6t.md`. Part file: `work/r6t-LIB3.md`. Ten files, 14 leads.

Result: 8 files changed, 2 left as they were. No grade change. No new library note. Validator: `validate: 0 error(s), 317 warning(s)`.

## Date note for the orchestrator

The brief fixes the date at 2026-12-27. The UTC clock passed midnight during this pass. Only the Centola manuscript was opened on 2026-12-27; every other page was opened on 2026-12-28, and all eight edits were written on 2026-12-28. The changed files therefore carry `last_checked: 2026-12-28` and `r6t_p8: {date: 2026-12-28, ...}`, and "opened" dates in the body are the true ones. If the batch must read 2026-12-27 in the frontmatter, that is a two-line change per file; the body dates should stay. The second key should date its signature 2026-12-28 on these eight files.

## Per file

### library/bench/centola-2010-online-network-experiment.md (changed)

Lead (cost of the seeded behaviour not verified; open the full text): **applied.**

Opened: OpenAlex record and abstract for doi 10.1126/science.1185231 (not retracted). Full text: the author's submitted manuscript with its supporting material, 31 pages, in the University of Pennsylvania repository (handle 20.500.14332/2253; the OpenAlex green open-access copy), fetched 2026-12-27 and read whole. The published Science text was not opened; the note says so and says a figure may differ in the version of record. PubMed Central holds no copy (ID converter checked).

What the manuscript says, now in the note with manuscript pages:
- The behaviour was signing up for a health forum website with ratings of online health resources (pp. 6, 15-18). It was free (p. 31), recorded once and irreversible (p. 20).
- The author calls it easy next to real health behaviours and names that as a key limit (pp. 8, 30-31). The stronger need for reinforcement with costly behaviour is his expectation, not a result.
- 1,528 participants, 764 per condition; six trials of matched network pairs; 98, 128 or 144 nodes; 6 or 8 neighbours; three weeks per trial; 4 May to 5 September 2009 (pp. 4, 6-7, 21).
- Reach 53.77% against 38.26%; speed over four times; P < 0.01 for both (pp. 7, 23-26). Hazard ratios 1.67 (1.35 to 2.05) for a second signal and 1.32 (1.01 to 1.73) for a third (pp. 8, 26-27).
- The network was randomized. The number of signals a person received was not assigned (p. 16).

So "cheap, one-off acts" in `ledger/claims/complex-contagion.md` and `methods/networks.md` now rests on an opened page. The last bullet above also bears on the LEDGER and METH lead about "controlled exposure" (see twins).

Wording: 0 runs of 6 or more words shared with the manuscript text (own script); `wording_check --offline --cross`: 0 hits.

### library/bench/hillsborough-independent-panel-2012-report.md (changed)

Both leads (the line "Later inquest proceedings were not checked"; point to the held Jones note): **applied.**

Opened: the held note `jones-2017-hillsborough-families` (verified: true) and its source, the GOV.UK record and PDF of the Jones report. Paras 2.1 and 2.3 (printed p. 40) give: first inquests April 1990 to March 1991, accidental death; quashed by the High Court in December 2012 after the panel report, a decision resting heavily on the panel's pathology findings; fresh inquests March 2014 to April 2016, unlawful killing. The note now carries these with the link. It still says the inquest records themselves were not opened, which is true.

One run of 7 tokens with the Jones text (mostly dates) was reworded. Final check: 0 runs.

### library/bench/stott-2008-tackling-hooliganism.md (changed)

Both leads (flat statement that the authors helped design the policing; source it or hedge it): **applied as a hedge.** No source was found.

Opened: OpenAlex record and abstract for doi 10.1037/a0013419 (closed access, no repository copy); Crossref record (no update, funders listed); Semantic Scholar record (closed, abstract withheld); OpenAlex abstracts of reicher-2004 (10.1108/13639510410566271), reicher-2007 (10.1093/police/pam067) and of the companion Euro 2004 paper (10.1002/ejsp.338, no note, named here only). None states that the authors advised on or designed the Portuguese policing. The UKRI grant API returned 410 (retired) and was not pursued. The full text was not opened.

The note now says the design role is not confirmed, with the search record, and states what the opened records do show: Stott and Adang co-wrote both guideline papers; the 2007 abstract uses Euro 2004 as an example of the guidelines in practice; this abstract presents the study as theory, research and police practice building on each other; Crossref lists the Economic and Social Research Council (publisher-asserted, award RES-000-23-0617) and the UK Home Office (asserted by Crossref) as funders. The funder line is new to the repo.

### library/core-50/gonzalez-bailon-2023-ideological-segregation.md (changed)
### library/core-50/nyhan-2023-like-minded-sources.md (changed)

Lead ("one collaboration, one platform and one election"; "one company" is exact): **applied in both.**

Opened: OpenAlex abstracts of all four project papers. The feed paper (10.1126/science.abp9364) names Facebook and Instagram; the other three name Facebook only. Both notes now say "one company" and give the reason with a link to the feed note.

### library/frontier-2020s/candia-2026-moral-saturation.md (unchanged)

Lead (the moral-outrage card calls the team independent; the note records one shared author): **already done in the note.** Line 38 already states that Kteily is among the 11 authors of brady-2026 and that the team is not fully outside Brady's network.

Opened: OpenAlex author lists for 10.1038/s41562-026-02560-y, 10.1038/s41586-026-10536-1, 10.1093/pnasnexus/pgaf327 and 10.1073/pnas.1618923114. The note is right: one shared author with the 2026 paper, none with the 2017 or 2025 papers. OpenAlex works citing Candia 2026: six listed, none a reply or a replication by title. The card line is not mine (see twins).

### library/frontier-2020s/go-2026-coordinated-llm-comments.md (changed)

Lead (believability was rated per article for the comments shown; the 69% trust result on p. 42367 is missing): **applied, both parts.**

Opened: the ACL Anthology PDF, pp. 42365, 42367, 42368, 42385-42387 and 42389. OpenAlex (0 citing works, not retracted) and Crossref (no update) re-checked.

- Believability is QTreat.5, a 7-point item answered once per article about the comments shown (p. 42365; item text p. 42386, Appendix J.3, which starts on p. 42385). All 20 comments under an article come from one source; only detector-flagged ones carried the badge, 8 to 20 per article, mean 16.3 (pp. 42365, 42368). The note now says the rating covers the whole thread as displayed.
- New bullet: 69% of label-condition participants said the label reduced their trust in labelled comments (QPost.29b; mean 1.99 on a 1 to 5 scale, 3 = no change; p. 42367); base 502, with 26% no change and 6% more trust (Appendix N, p. 42389); those reporting a large loss of trust (n = 233) were not detectably less persuaded than those reporting little (n = 61; d = 0.08, p = .57; pp. 42368, 42389).

Two short runs shared with the paper were reworded. What remains shared is strings of statistics.

### library/frontier-2020s/piccardi-2025-feed-reranking.md (changed)

Three leads, one point (the "content, not the presence of an algorithm" reading holds for affective polarization only): **applied.**

Opened: OpenAlex abstract for doi 10.1038/s41586-026-10098-2; the held note `gauthier-2026-x-feed-algorithm`; the open full text at Europe PMC (PMC13061628). nature.com returned 503 for the article page and the PDF and was not opened. The full text gives the combined index of policy and current-event views at 0.12 s.d. higher after switching the ranked feed on (95% CI 0.04 to 0.21), no effect of switching off, and precisely estimated nulls on affective polarization both ways. The last paragraph of Replication and critique now limits the reading to affective polarization and states the issue-view result.

### library/frontier-2020s/rauchfleisch-2026-persuasive-intent-disclosure.md (changed)

Lead (cross-reference costello-2025-just-the-facts): **applied, with one correction to the lead.** The lead calls it the same manipulation. It is a similar one, not the same. Costello's Overt arm is one notice in advance that the AI will try to change the person's mind (Table 1, p. 4). Rauchfleisch's arm is a label plus the chatbot's quoted instructions, including the instruction to conceal its goal (arXiv HTML, design section and limitations, re-opened). The note lists the differences.

Opened: arXiv PDF 2611.05572 version 1, pp. 3-7, 12, 13; arXiv HTML 2608.11794v1; the arXiv API record (still one version, no journal reference).

Added: Overt arm, n = 132 (p. 6); belief fell 9.10 points (5.74 to 12.45) against 10.9 at baseline; modelled gap 1.79 points weaker (credible interval 6.11 weaker to 2.48 stronger); 80% power only for 53% to 63% of the baseline effect (p. 12); post hoc probability of at least .97 that the arm kept half or more of the effect (p. 13). The note says the two preprints lean different ways and that the halving is one preprint's result on political persuasion. The absence line ("one other held study of an AI dialogue") carries its search.

The reverse link is LIB1's file; LIB1 has added the Overt row there, and my figures match it.

### library/frontier-2020s/vohs-2021-ego-depletion-multisite.md (unchanged)

Lead (line 54: "two files cite the note" is now three): **declined under brief rule 3.** The line sits in "Cards that depend on it", which the brief says to leave for the tool. The fact in the lead is right: `grep -rl` finds the slug in `ledger/claims/ego-depletion.md`, `ledger/claims/mental-effort-lowers-later-self-control.md` and `methods/evidence-literacy.md`.

## Twins for other owners

Line numbers as of this pass; other parts are editing at the same time.

1. `map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md:61`, `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md:78`, `methods/fieldwork.md:142`, `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md:21`: each says the stott-2008 source note says the authors helped design the policing. The note no longer says that. Corrected fact: no opened page states a design role; the full text is unread; what is shown is that Stott and Adang co-wrote the two guideline papers, the 2007 one uses Euro 2004 as its example, and Crossref lists the ESRC and the UK Home Office as funders.
2. `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md:71`: "Sample sizes are not verified." Corrected fact: 1,528 participants, six paired trials, networks of 98 to 144 nodes (submitted manuscript, pp. 4, 6-7, 21).
3. `ledger/claims/complex-contagion.md:39` and `methods/networks.md:75` ("three unrelated teams controlled exposure", already a LEDGER and METH lead): the Centola note now records that the network was randomized and the number of signals per person was not assigned (manuscript p. 16). Both files can also drop any doubt about "cheap": the behaviour was a free, one-off forum sign-up.
4. `map/3-emotion-identity/collective-emotion/moral-outrage.md:50` ("An independent team", already a CARD2 lead) and `ledger/claims/outrage-is-socially-reinforced-online.md:38` ("two outside teams", not in any part file I saw): Candia 2026 shares one author, Kteily, with brady-2026; none with brady-2017 or brady-2025.
5. `mind/08-ethics-line.md:104`: "This is not trust afterwards" is true of the believability item, but the paper also asked about trust after the session: 69% of label-condition participants said the label lowered their trust in labelled comments, and that stated distrust did not go with less persuasion (pp. 42367, 42368, 42389). The same line says "the AI comments"; the item rated the whole thread shown.
6. `methods/computational-social-science.md:86`: "The piccardi-2025 note offers one reading..., so that reading must be split by outcome." The note now makes that split itself. The sentence can say so.
7. `ledger/claims/identity-first-sorting-by-feeds.md:71`: "one platform" (already a LEDGER lead). Confirmed from the four abstracts: "one company".
8. Advisory only: `library/bench/jones-2017-hillsborough-families.md:39` shares an 8-token run with the report's para 2.30 ("inquests ran from March 2014 to April 2016"); it is mostly dates.

## Outside finds (no note, no weight)

- Stott, Adang, Livingstone and Schreiber 2007, "Variability in the collective behaviour of England fans at Euro2004", European Journal of Social Psychology, doi 10.1002/ejsp.338 (OpenAlex abstract opened). A qualitative companion to stott-2008 on the same tournament. Not cited in the note.

## Unsettled

- Whether the Stott 2008 authors had a design or advisory role in the Euro 2004 policing. It needs the paywalled full text or another opened page.
- Centola 2010: figures come from the submitted manuscript. The version of record was not opened, so a figure could differ.
- Frontmatter date, as noted at the top.

## Requests to other agents

- Skeptic (second key): eight files to sign; the Centola note has the most new material.
- Orchestrator: the Vohs dependents line needs the tool run (three citers, not two).

## Finish line

`python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"` printed `validate: 0 error(s), 317 warning(s)`.

## Second key

Skeptic, 2026-12-28. Eight changed files reviewed, eight signed: 6 pass, 2 minor, 0 fail. No grade change. Signatures are dated 2026-12-28, the true date and the date on the owner's records (the brief says 2026-12-27). `git diff HEAD` read for every file. Every source below was fetched again by me; nothing was taken from the owner's report.

| file | verdict | what was compared |
|---|---|---|
| library/bench/centola-2010-online-network-experiment.md | pass | The submitted manuscript with supporting material (31 pages, Penn repository) read at each cited page. 1,528 and 764 per condition (pp. 4, 21); dates (p. 21); six paired trials, 98/128/144 nodes, 6 or 8 neighbours, three weeks (pp. 6-7); forum sign-up and one email per adopting neighbour (pp. 6, 15-18); free, one-time, irreversible (pp. 20, 31); signals not assigned (p. 16); 53.77% against 38.26%, over four times the rate, P < 0.01 (pp. 7, 23-26); 1.67 (1.35 to 2.05) and 1.32 (1.01 to 1.73) (pp. 26-27); the stated limit (pp. 8, 30-31). All match. The node count gives the sample: 2 x (98 + 3 x 128 + 2 x 144) - 12 seeds = 1,528. 0 shared runs of 6 tokens. |
| library/bench/hillsborough-independent-panel-2012-report.md | pass | Jones 2017 PDF from GOV.UK, paras 2.1, 2.3, 2.4, printed p. 40. The four added sentences match. 0 shared runs. |
| library/bench/stott-2008-tackling-hooliganism.md | pass | OpenAlex abstract (closed, silent on a design role); Crossref funders (ESRC award RES-000-23-0617; UK Home Office); abstracts of the 2004 and 2007 guideline papers (Stott and Adang on both; 2007 uses Euro 2004 as its example). Library grep finds no held page that states a design role. The hedge is right and not over-corrected. |
| library/core-50/gonzalez-bailon-2023-ideological-segregation.md | pass | The four 2023 abstracts at OpenAlex: the feed paper names Facebook and Instagram, the other three Facebook only. |
| library/core-50/nyhan-2023-like-minded-sources.md | pass | Same four abstracts. |
| library/frontier-2020s/go-2026-coordinated-llm-comments.md | minor | ACL Anthology PDF, pp. 42365, 42367, 42368, 42376, 42384, 42386, 42387, 42389. Item, scale, 69%, M = 1.99, base 502, 26% and 6%, n = 233 against 61, d = 0.08, p = .57 all match. One sentence fixed in place (below). |
| library/frontier-2020s/piccardi-2025-feed-reranking.md | pass | OpenAlex abstract and Europe PMC full text (PMC13061628) of the X experiment: combined index 0.12 s.d. higher after the switch on (95% CI 0.04 to 0.21, P = 0.004), nothing on the reverse switch, precisely estimated nulls on affective polarization. Matches, and agrees with the held gauthier-2026 note. |
| library/frontier-2020s/rauchfleisch-2026-persuasive-intent-disclosure.md | minor | arXiv PDF 2611.05572v1, pp. 4, 6, 9, 11, 12, 13; arXiv HTML 2608.11794v1 (the intent card quotes the instructions, with the one to conceal the goal; the authors call it a package); arXiv API (both still version 1, no journal reference). All figures and signs match. Three in-place fixes (below). |

### Fixed in place (wording, recorded in each file's `skeptic_r6t_p8`)

1. go-2026, believability bullet. The note gave "between 8 and 20 per article, 16.3 on average" for the label conditions as a whole. The paper reports that range with its LGCM and MACM analysis (p. 42368), and it cannot hold for human threads: the detector flagged 43 of the 1,600 human comments (Appendix D, p. 42376). The sentence now says so.
2. rauchfleisch-2026, Costello locator. The baseline drop of 10.9 points is on p. 9 of the Costello preprint. The note's locator listed pp. 4, 6 and 12 only. Page added.
3. rauchfleisch-2026, absence line. "One other held study ... varied a disclosure of intent" was searched with four terms. A wider grep (covert, stealth, undisclosed, hidden) finds the held note velez-2026-stealth-ai-persuasion, which sets a covert chatbot beside one openly persuasive chat. Its arms also differ in length and setting (its note: 54 against 212 words at the median; daily use over eight weeks against one chat), so it is not a disclosure test. The line now lists the wider search and names and scopes out that note.
4. rauchfleisch-2026, "What it changes in the map". "Intent disclosure works like a forewarning of persuasion" stood unhedged beside the new paragraph, in which a plain forewarning (Costello, Overt arm) shows no detectable loss. The line now reads as this study's result and points to the comparison.

### Advisories (no change required)

- centola-2010: the hazard-ratio sentence follows the manuscript ("a third by a factor of 1.32"). The manuscript does not say whether the third-signal ratio is against one signal or against two. The published Science text may settle it; it was not opened.
- stott-2008: the owner's report says the Home Office funder is "asserted by Crossref". In the Crossref record that flag sits on the funder identifier. The note's plain wording ("Crossref lists two funders") is the safe one and should stay.
- gonzalez-bailon-2023 and nyhan-2023: "the four Meta 2020 papers" are the four of 2023. The library holds six notes in the `meta-2020-election` group (plus allcott-2024 and bergeron-boutin-2026).
- piccardi-2025: "rose by 0.12 s.d." is a gap between those switched on and those who stayed, not a before-and-after change. The gauthier-2026 note uses the same verb.
- wording_check `--offline --cross` returns 0 hits on all eight, but its cache holds no source text for these notes ("with neither 8" in own-source mode). The run checks above are mine, against the fetched texts.

### Twins for other owners (confirmed by grep on 2026-12-28)

1. `map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md:61`, `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md:78`, `methods/fieldwork.md:142`, `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md:21`: each says the stott-2008 source note states that the authors helped design the policing. The note no longer says that. Fact: no opened page states a design role; the full text is unread; Stott and Adang co-wrote both guideline papers and the 2007 one uses Euro 2004 as its example; Crossref lists the ESRC and the UK Home Office as funders.
2. `library/frontier-2020s/costello-2025-just-the-facts.md`: no link to `rauchfleisch-2026-persuasive-intent-disclosure` anywhere in the file (grep count 0), though the lead asked for a cross-reference both ways and the file is already signed. Fact to add in Replication and critique: a similar but not identical manipulation (a label plus the chatbot's quoted instructions, including the one to conceal its goal) cut a political-persuasion effect from 12.6 to 6.3 points in a UK sample; the designs differ in topic, disclosure and sample.
3. `library/frontier-2020s/bagchi-2024-algorithms-curb-misinformation.md:54`: "The finding holds for one platform, one election". The feed experiment it critiques ran on Facebook and Instagram (abstract of 10.1126/science.abp9364). "One company" is exact, or the line should say the critique concerns the Facebook part.
4. `ledger/claims/identity-first-sorting-by-feeds.md:71`: "one collaboration, one platform and one election". Fact: one company.
5. `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md:71`: "Sample sizes are not verified." Fact: 1,528 participants, six paired trials, networks of 98 to 144 nodes (submitted manuscript, pp. 4, 6-7, 21).
6. `ledger/claims/complex-contagion.md:39` and `methods/networks.md:75`: "Three unrelated teams controlled exposure". For Centola 2010 the network was randomized; the number of signals a person received was not assigned (manuscript p. 16).
7. `map/4-collective-dynamics/networks/small-world-networks.md:99`: a bullet about costly behaviour cites Centola 2010 without saying that its behaviour was a free, one-off forum sign-up and that costly behaviour was not tested (manuscript pp. 20, 30-31).
8. `mind/08-ethics-line.md:104`: "This is not trust afterwards" needs the post-session result: 69% of label-condition participants said the label lowered their trust in labelled comments, and that stated distrust did not go with less persuasion (pp. 42367, 42368, 42389). The believability item rated the whole thread shown, not the AI comments alone.
9. `methods/computational-social-science.md:86`: says the piccardi-2025 note offers the content-not-ranker reading unsplit. The note now splits it by outcome itself.
10. `library/frontier-2020s/velez-2026-stealth-ai-persuasion.md`: no cross-reference to the two disclosure results (rauchfleisch-2026, costello-2025 Overt arm). Advisory.
11. From the owner, not re-checked by me: `map/3-emotion-identity/collective-emotion/moral-outrage.md` and `ledger/claims/outrage-is-socially-reinforced-online.md:38` on the independence of candia-2026 (one shared author, Kteily, with brady-2026).

### Finish line

`python3 tools/validate.py | grep -E "^ERR|error\(s\)"` printed `validate: 0 error(s), 0 warning(s)`.
