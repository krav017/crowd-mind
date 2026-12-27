# R6 owner report: `methods/networks.md`

Modeler, 2026-12-27. Base for "has the linked file changed": 81371a7. One file edited. No git, no `build_index.py`.

Result: **changed**. `status: draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, one record `r6_p8`. No grade label changed. 25 lines added, 15 removed against e38ced7. The file now holds 49 distinct links (35 at the start).

## 1. Audit findings (`work/redteam-r1-M1.md`)

The guide was not in the round 1 sample, so M1 holds no failed unit for it. Four items in M1 bear on it.

| M1 item | result |
|---|---|
| Observation: methods guides link source notes whose status is `draft` | Not present here. Every linked source note is `verified: true` and `status: verified` (checked by script, 14 newly linked notes included). The only `draft` targets are the sibling guides `evidence-literacy` and `simulation`, which other R6 tasks changed today. |
| Forecasting guide F2: a copied run inside a frontmatter record | Checked for this file. `wording_check.py --offline --cross --paths methods/networks.md`: 0 prose hits, 0 long quotes, after the edit. The `r6_p8` record quotes no source. |
| CSS guide F3: a third rival pinned on Shalizi 2011 | Not repeated here. Section 4 says observation cannot separate "the two" (similar people linking up, and influence), which is what the note says. Question 5 names a shared event with no source attached. No change. |
| CSS guide F5: "the only randomized test" without scope | The same class sat in the weak-ties block ("The one causal test"). Scoped to job moves; see section 4 below. |

## 2. Leads

### `work/r6-leads.md` (4 lines, 2 distinct points)

| lead | result | written from |
|---|---|---|
| L31: "In one registered trial" (3 lines: redteam-fix-r1-LA:64 and :163, r1-resign-results:131) | **Applied.** Now "one cluster randomised trial in 32 Honduran villages", with "registered six days after the last village was treated, so it does not count as preregistered". | kim-2015 note, Method (registry record first submitted 20 August 2012; villages treated 4 to 14 August 2012; typed primary-study); claim influencers-start-cascades, "Not solid" paragraph. |
| L94: "The false-news result used only stories that fact-checkers chose to check" is stale (r5-last-twins:15) | **Applied.** The line now says the main sample holds only such stories, then gives the authors' own check: 13,240 cascades of 2016 that no fact-checker had covered, three student raters, nearly the same differences; same team, same platform, one year; no outside repeat held. The Drolsbach figure (36.62% fewer retweets) is now stated. | vosoughi-2018 note, Key findings (p. 1150) and Replication and critique; claim false-news-spreads-faster-than-true, "Second limit"; drolsbach-2023 note, Key findings. |

### `work/r6-o3-leads.md` (3 lines, 1 point)

| lead | result | written from |
|---|---|---|
| L107: the fix (assignment) has been applied to the worked case, with mixed signs for weight and no spread of happiness; the claim stays contested | **Applied** as a short passage after "The fix is assignment": four held roommate studies (weight: one positive, two negative; happiness: none), the limit that roommates are not chosen friends, the grade, and a pointer to the two cautions in `evidence-literacy` section 5. | van-woerden-2020 (104 students), yakusheva-2011 (abstract only, no number), frijters-2019 (214 men; abstract words it as no significant effect), eisenberg-2013 (1,641 students, about seven months); claim network-contagion-of-obesity-and-happiness. |

## 3. The file against the repo today

Grade labels. `python3 tools/validate.py | grep -i labelled` returns nothing. Read by eye as well: small-world-networks solid (short paths only, as the card's Grade bullet says); network-degree-and-hubs, clustering-and-weak-ties, homophily, simple-versus-complex-contagion, structural-virality and threshold-models contested; claims influencers-start-cascades, weak-ties-carry-novel-opportunities, complex-contagion, false-news-spreads-faster-than-true and network-contagion-of-obesity-and-happiness contested. All equal the files' `grade` fields. The one `ledger/changelog.md` row dated 2026-12-27 (the new narrow depletion claim) does not touch this guide.

Glosses after a grade. "solid for the short-path claim only": the card's own limit. "contested: the clustering is real, the causal step is not established": the claim's first two sentences today.

Linked files that changed since 81371a7, diffs read (18 of 35):

- Cards (8): network-degree-and-hubs, clustering-and-weak-ties, small-world-networks, homophily, simple-versus-complex-contagion, structural-virality, threshold-models, agent-based-models.
- Claims (5): influencers-start-cascades, weak-ties-carry-novel-opportunities, complex-contagion, false-news-spreads-faster-than-true, network-contagion-of-obesity-and-happiness. Each was also read in full as it stands.
- Notes (4): kim-2015 (retyped, registration passage), shalizi-2011 (roommate studies added), juul-2021 (the unchecked-cascades line), goel-2016 (frontmatter only).
- Guide (1): evidence-literacy (section 5 still holds the passage this guide points to).

Unchanged since the base (no diff), Method, Key findings and Replication and critique read all the same: aral-2009, backstrom-2011, bakshy-2011, broido-2019, centola-2010, cha-2010, drolsbach-2023, eckles-2024, kossinets-2009, mcpherson-2001, monsted-2017, rajkumar-2022, st-onge-2023, travers-1969, watts-1998, wimmer-2010. The guide `simulation` is linked by name only.

`python3 tools/carryback.py --paths methods/networks.md --unit networks --min-score 3`: 18 candidates, 4 inline. Carried: dodds-2003, eisenberg-2013, frijters-2019, van-woerden-2020, wan-2025, aral-2017, beaman-2021, ugander-2012. Not carried: see section 5.

Sentences changed because a linked line changed or a held item bears on them:

| place | change | rests on |
|---|---|---|
| Degree and hubs, evidence | late registration; "seeding trials are mixed"; no repeat of the indegree null by another team; the Malawi trial that points the other way for a different rule | kim-2015 note, Method and Replication and critique; claim influencers-start-cascades ("Seeding trials are mixed"); beaman-2021 note (200 villages; abstract only, no effect size) |
| Small worlds, evidence | the e-mail repeat: more than 60,000 participants, 18 targets, 13 countries; reaching a target hung on willingness to forward | dodds-2003 note, Method and Key findings (typed replication); card small-world-networks |
| Weak ties, definition | the "not the same thing" line now has its held study: 11 phone and Twitter networks, long-range ties nearly as strong as ties among mutual friends | park-2018 note, Method and Key findings (abstract only) |
| Weak ties, evidence | both halves shown in one randomized link-sharing experiment (253 million subjects); the causal test scoped to job moves, with its two strength measures; one platform each, no outside repeat held | bakshy-2012 note; rajkumar-2022 note, Key findings; claim weak-ties-carry-novel-opportunities ("The only causal test of jobs"); card clustering-and-weak-ties (changed line on the two measures) |
| Contagion, measure | count clusters as well as contacts; two studies, neither randomized | ugander-2012 and aral-2017 notes, Key findings; card threshold-models (changed line) |
| Contagion, data | the carrier experiment beside the bot experiment | lee-2025 note, Method |
| Contagion, evidence | reinforcement scoped to cheap, one-off acts with the three teams that controlled exposure; the runners study for a costly, repeated behaviour; the Malawi trial as indirect support; "one experiment" now "tested on people in one experiment, by the lab that wrote the theory", no repeat held; the second model | claim complex-contagion (Half one, Half two, New search, narrower claim); card simple-versus-complex-contagion (changed Grade bullet); aral-2017 (about 1.1 million runners), lee-2025 (about 4 million focal people), beaman-2021, wan-2025 notes |
| Sampling bias, items | see lead L94 above | as above |
| Sampling bias, chains | "understate" is now conditional and marked as an inference; about one in five arrived; the e-mail repeat modelled dropout, median 5 to 7 steps | card small-world-networks, Best counter-evidence; travers-1969 abstract, opened today at https://api.openalex.org/works/doi:10.2307/2786545 (64 of 296; it does not state the attrition point); dodds-2003 note |
| Homophily against influence | see o3 lead L107 above | as above |
| Reach against influence | Bakshy's average result for large accounts added beside the prediction limit; a new paragraph for the superspreader study with its two limits | bakshy-2011 note, Key findings; deverna-2024 note (10% sample of 2020 tweets; top 1,000 accounts, 73 to 78%, next eight months); claim influencers-start-cascades ("Nearest to the strong form") |
| Shape from counts | "most large events grew by broadcast" replaced by what the note reports: broadcast, chains and mixes; many-generation spread slight at every size; popularity mostly from the largest single broadcast | goel-2016 note, Key findings |

Lines read against changed files and left as they were: friendship paradox (kim-2015 note); clustering (kossinets-2009); 4.74 links and "paths that exist" (backstrom-2011); the small-world model line (watts-1998); 64 of 296 (travers-1969); homophily block (mcpherson-2001, wimmer-2010; card grade paragraph); the St-Onge warning; structural virality block (goel-2016, juul-2021; card boundary on private messaging and the measurement-artefact rival); section 3; boundary problem; Shalizi sentence; 300% to 700% (aral-2009); cha-2010 line; "the basic small-world model has no hubs" (card, Boundary conditions).

Methods-only check. The guide holds no command and no tool output. Every figure in a changed sentence was re-read in its `verified: true` note as listed above. `python3 -m pytest simulations -q`: 85 passed (no simulation touched).

## 4. Absence and thinness lines tried

| line | tried | result |
|---|---|---|
| "In one registered trial" (hubs) | kim-2015 note and claim: one cluster randomised trial of indegree seeding held; registration late. Library grep for indegree and seeding: 16 notes, none a second randomized test of highest-indegree seeds (alexander-2022 has no such arm; beaman-2021 tests a different rule). | rewritten; the new "no repeat by another team" line carries `(searched: ...)` |
| "Only small-world-networks is solid" (section 3) | `grade` fields of the six cards. | kept |
| "solid for the short-path claim only" | card Grade bullet. | kept |
| "The one causal test" (weak ties) | Library grep for weak tie and tie strength: 22 notes. rajkumar-2022 is the only randomized test of jobs; bakshy-2012 is a randomized test of link sharing. Only dodds-2003 is typed replication, and it is of the chain search. | rewritten: "The one causal test of job moves"; bakshy-2012 carried; "no outside repeat of either" with `(searched: ...)` |
| "In one college cohort" (homophily) | wimmer-2010 note: one cohort at one college. | kept |
| "rests on one experiment" (contagion, network half) | Claim complex-contagion: "Only centola-2010 tested this on people ... No replication was found". Library grep for clustered and random networks: 12 notes; lee-2025 and monsted-2017 test reinforcement only; eckles-2024 and wan-2025 are models. | kept in substance, reworded with `(searched: ...)` |
| "the one large natural experiment" (new, costly behaviour) | Claim and card wording. Library: aral-2017 is the natural experiment; beaman-2021 is the other held study of a costly behaviour and is carried beside it as indirect support. | written with both |
| "The source note does not record the formula" (structural virality) | goel-2016 note read; grep of `library/`, `map/`, `ledger/claims/`, `frontier/`, `cases/` for Wiener and mean pairwise distance: no hit on this measure. | kept |
| "used only stories that fact-checkers chose to check" | vosoughi-2018 note, p. 1150 check. | rewritten (lead L94) |
| "No outside team has repeated the check" (new) | vosoughi-2018 note, Replication and critique; grep for 13,240 over `library/`, `map/`, `ledger/claims/`, `cases/`, `frontier/`: the note, juul-2021, the claim, one card and three frontier files, all citing the authors' own check. | written with `(searched: ...)` |
| "Completed chains understate true distance, because long chains break more often" | Card calls it an inference; 1969 abstract opened today, does not state it. | rewritten as conditional |
| "the causal step is not established" (worked case) | Claim, first lines and both halves. | kept; assignment studies added |
| "Predicting which user would produce a large cascade was unreliable" | bakshy-2011 note; deverna-2024 answers a neighbouring question (sources named in advance, retweets not cascades). | kept; the DeVerna study carried with its limits |
| "abstract only, no effect size, and no comparison with random seeds is stated" (new, Beaman) | beaman-2021 note, Method; kim-2015 note, Replication and critique; abstract re-read today at OpenAlex. | written |

## 5. Declined

No audit finding and no lead was declined. Carry-back candidates not carried, each because it answers a study this guide uses as a one-line design example and no sentence of the guide is contradicted:

- altay-2023, cinelli-2020 (false-news scope): the line now gives the authors' check and the opposite-sign sample and points to the claim, which holds both.
- pfander-2025, stein-2023 (accuracy of crowd fact-checks): about the quality of labels, not about sampling bias in cascades.
- lyons-2011, christakis-2013, van-den-bulte-2001 (the Framingham dispute and an earlier contagion re-analysis): the guide gives Shalizi, Aral 2009 and the claim link; `evidence-literacy` section 5 carries the dispute.
- romero-2011, state-2015, weng-2013, centola-2007 (observational support and the theory paper): covered by "several teams" and the claim and card links; the St-Onge warning already names the observational limit.
- Inline items without notes (Kleinfeld 2002, the 2012 follow-up to the Facebook distance paper, Airoldi and Christakis 2024, Holme 2019, Hinz 2011): not cited, by rule 3. None changes a sentence of the guide.

## 6. Could not settle

- **Yakusheva 2011 rests on an abstract** (its note says so; OpenAlex served no abstract text to my script today). The guide marks it "abstract only, no number read".
- **Cost of the behaviour in the 2010 experiment.** The guide follows the claim in listing it among "cheap, one-off acts" tested with controlled exposure. The centola-2010 note says the abstract calls it only a health behaviour and that its cost is not verified. If the skeptic reads "cheap" as too strong for that study, the fix is to move it out of the bracket; the claim has the same wording.
- **Wording check coverage.** The offline index holds 21 source texts. For 23 notes behind new or changed sentences I fetched the OpenAlex abstract today and ran a 7-token shared-run check against the guide: 0 runs for all 21 that returned text. Two returned no abstract text (yakusheva-2011, kim-2015); those sentences were compared with the notes by eye.
- **"Two studies" (cluster count).** ugander-2012 gives no sample size in its abstract, so I dropped "large" for the pair. The cards say "two large studies".

## 7. Twins for other owners

Facts corrected here, grepped across `map`, `mind`, `synthesis`, `exams`, `methods`, `applications`, `frontier`, `cases`, `ledger/claims`:

- Kim 2015 "registered trial": no copy left outside the library (`synthesis/unified-model.md:82` already says registered only after the villages had been treated).
- "Only stories that fact-checkers chose": every other copy already gives the authors' check (claim, CSS guide line 106, two frontier files).
- "Most large events grew by broadcast": the card's Claim line and `cases/digital/justine-sacco-2013.md:80` state it as the card's claim with its grade; no change needed.

Librarian:

- `library/bench/travers-1969-small-world-experiment.md:42`: "Long chains are more likely to break, so completed chains understate true distances" is stated flat. The card small-world-networks (line 77) calls it an inference, and the 1969 abstract (opened today) does not state it. Word it as an inference.
- `library/frontier-2020s/rajkumar-2022-weak-ties-causal.md:42`: "This is the first large experimental test of" the weak-ties theory. bakshy-2012-social-networks-diffusion is an earlier randomized experiment (253 million subjects) that compares strong and weak ties, for link sharing. Scope the line to jobs.
- Dependents lines that now omit this guide: `library/bench/dodds-2003-global-social-search.md:51`, `library/core-50/vosoughi-2018-true-false-news.md:78`, `library/frontier-2020s/lee-2025-complex-contagion-field-experiment.md:62`, `library/frontier-2020s/van-woerden-2020-roommate-bmi.md:64`, `library/bench/yakusheva-2011-freshman-15-peer-effects.md:61`, `library/bench/frijters-2019-roommate-health-outcomes.md:67`, `library/bench/eisenberg-2013-roommate-mental-health-contagion.md:67`: add methods guide networks.
- Topic-only dependents lines; networks now cites the note: `library/bench/bakshy-2012-social-networks-diffusion.md:48`, `library/bench/park-2018-long-range-ties.md:54`, `library/bench/ugander-2012-structural-diversity.md:46`, `library/bench/aral-2017-exercise-contagion.md:47`, `library/frontier-2020s/wan-2025-reach-reinforcement.md:56`, `library/frontier-2020s/deverna-2024-superspreaders-low-credibility.md:49`, `library/frontier-2020s/beaman-2021-network-targeting.md:49`, `library/bench/goel-2016-structural-virality.md:46`, `library/bench/travers-1969-small-world-experiment.md:48`.

## 8. Outside finds

None. Pages opened today were OpenAlex records of DOIs the library already holds (abstract text and the retraction flag: none flagged). No study without a note is named in the guide.

## 9. Final checks

```
python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"
validate: 0 error(s), 0 warning(s)

python3 tools/wording_check.py --offline --cross --paths methods/networks.md
cross-source mode: files scanned 1; source texts in the index 21; files with prose hits 0; prose hits 0; long quotes 0

python3 -m pytest simulations -q
85 passed
```
