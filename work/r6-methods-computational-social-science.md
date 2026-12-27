# R6 owner report: `methods/computational-social-science.md`

Modeler, 2026-12-27. BASE for linked files: 81371a7. Skeptic's diff base for this file: e38ced7.

Result: **changed**. `status: draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, one record `r6_p8`. Earlier records kept.

No web page was opened in this pass. Every fact written comes from a `verified: true` note, a card or a claim as it stands today. Each sentence was written from that file, not from the auditor's wording.

## 1. Audit findings (`work/redteam-r1-M1.md`, unit 1)

| finding | result | written from |
|---|---|---|
| F1, section 3: "That reading is untested" and "the presence of an algorithm does not" | applied, with two parts of the exact correction declined (below) | notes gauthier-2026-x-feed-algorithm (Method, Key findings), stray-2026-prosocial-ranking-challenge (Method, Key findings, Replication and critique), piccardi-2025-feed-reranking (Method, Key findings, Replication and critique), brady-2026-redesigning-algorithms-norms (Method, Key findings); claims algorithms-drive-polarization and time-ordered-feed-leaves-affective-polarization-unchanged |
| F1, second part: add the X experiment to section 2, design 3 | applied | gauthier-2026 note, Method |
| F2: two unread Science errata to the feed paper | applied, as its own bullet under "What they could not identify"; the grade sentence at the end of the feed paragraph points back to it | guess-2023-feed-algorithms note, Replication and critique; claim time-ordered-feed-leaves-affective-polarization-unchanged, grade_history row of 2026-12-26 |
| F3, section 1: shared outside events credited to Shalizi | applied | shalizi-2011 note (Thesis, Key findings: homophily, contagion, a person's own traits); goldenberg-2020 note (Key findings: shared events, similar people linking up) |
| F4, section 4: "far more visible" | applied: "significantly more visible than unverified bots", and bots drew more attention than ordinary human accounts | gonzalez-bailon-2021 note, Key findings |
| F5, section 3: "the only randomized test" | applied: scoped to the library and to tests that changed emotional tone and then read users' own posts | claim emotional-contagion-through-feeds; card digital-emotion-contagion, Evidence |
| Observation: guide links notes whose status is draft | already done: all 62 links resolve; every linked note is `verified: true` and `status: verified` today; validator 0 warnings | script over the links |

### Declined parts of the F1 exact correction, with evidence

1. **"A second, independent team tested the presence of a ranker on X."** Not written. The gauthier-2026 note dropped its own claim to be the first independent test on 2026-12-27, because milli-2025-engagement-divisive-content is an earlier independent audit of ranked against time-ordered feeds on the same platform (note frontmatter, `skeptic_redteam_fix_r1`). The guide now says "a team that shares no author with the Meta project", which is what the note's review record supports, and counts nothing.
2. **"No held study varies both in one design."** Not written as worded. brady-2026-redesigning-algorithms-norms holds an engagement-ranked feed, a time-ordered feed and a redesigned feed that demotes toxic posts in one design (note, Method: three arms). Its rankers were built by the authors and the note records perceived hostility between the parties, not the user's own feeling. The guide names that trial and narrows the absence line to: no held study varies the amount of hostile content and the presence of a platform's own ranker in one design and measures feeling toward the other party (searched: library grep for rerank, time-ordered, chronological and newest-first, 21 files, 2026-12-27).

The rest of the correction is applied in substance: 4,965 users, about 7 weeks in 2023, no significant change in affective polarization either way, 0.12 s.d. (95% interval 0.04 to 0.21) toward conservative positions when the ranked feed was switched on, no comparable effect when it was switched off; the months-long trial at 0.03 s.d., a preprint, one line of evidence with the Piccardi study.

## 2. Leads

`work/r6-leads.md`, section for this file (6):

| lead | result |
|---|---|
| redteam-fix-r1-LB:140, line 52: "for 10 days" | applied: 7 days of reranking in a 10-day experiment with 3 baseline days (piccardi-2025 note, Method) |
| r3-close:164, L77 "the only randomized test" too wide | applied (F5) |
| r5-close:39, r5-close:369, r5-last-twins:16 and :126, L93: vosoughi-2018 "holds only" fact-checker-chosen stories | applied: "the main sample" holds only such stories; the authors' own check on 13,240 uncovered cascades of 2016, labelled by three students, with nearly the same differences; no outside repeat (vosoughi-2018 note, Key findings p. 1150, Replication and critique). Added from the sibling claim false-news-spreads-faster-than-true: mosleh-2025 (about 7% more engagement, sites not stories) and the claim's grade |

`work/r6-o3-leads.md` (2, each listed twice):

| lead | result |
|---|---|
| L48: "Four designs appear in the library" misses the bot audit | applied: four experimental designs and a fifth, the bot audit, with haroon-2023-youtube-audit (100,000 accounts) and ibrahim-2026-tiktok-partisan-skew (323 week-long runs), the limit that it shows supply, and the simulation paper the haroon note records (no note of its own, no weight) |
| L81: "four routes" misses automated accounts | applied: five routes; the TikTok audit's collection ended when the platform stepped up bot detection (ibrahim-2026 note, Replication and critique) |

## 3. Linked files read against today's repo

Grade labels. `python3 tools/validate.py | grep -i labelled`: none. Read by eye as well: algorithms-drive-polarization contested, engagement-ranking contested, echo-chambers contested, time-ordered-feed-leaves-affective-polarization-unchanged contested (lowered from solid on 2026-12-26), emotional-contagion-through-feeds contested, digital-emotion-contagion contested, synthetic-consensus hypothesis, troll-farms-shift-opinion contested, false-news-spreads-faster-than-true contested, fake-news-exposure-is-concentrated contested, untrustworthy-source-volume-is-concentrated solid, moral-outgroup-content-spreads-further contested. `ledger/changelog.md` rows dated 2026-12-27: one, a new claim on mental effort, not linked here.

Diffs since 81371a7 read (`git diff 81371a7 -- <path>`), or the whole body read as it stands today:

- Claims: algorithms-drive-polarization, emotional-contagion-through-feeds, fake-news-exposure-is-concentrated, troll-farms-shift-opinion, moral-outgroup-content-spreads-further. Also read, newly linked: time-ordered-feed-leaves-affective-polarization-unchanged, false-news-spreads-faster-than-true, untrustworthy-source-volume-is-concentrated (grade and claim line).
- Cards: engagement-ranking, digital-emotion-contagion, echo-chambers, virality-drivers, synthetic-consensus.
- Frontier sibling: hypothesis-hostile-content-dose (the same question as the feed paragraph; its line 227 is scoped to affective polarization and agrees).
- Notes changed since BASE: allcott-2024, brady-2025, ferrara-2015, goldenberg-2020, gonzalez-bailon-2021, gonzalez-bailon-2023, grinberg-2019, guess-2023-feed-algorithms, guess-2023-reshares, juul-2021, kramer-2014, kross-2019, nyhan-2023, piccardi-2025, shalizi-2011, vosoughi-2018.
- Notes unchanged since BASE, bodies read again: allcott-2015, aral-2009, bollen-2011, brady-2017, burton-2021, cheng-2014, coviello-2014, drolsbach-2023, ferrara-2016, huszar-2022, monsted-2017, panger-2015, salganik-2006, verma-2014.
- `python3 tools/carryback.py --unit computational-social-science --min-score 3`: 37 candidates and 11 inline items read.

Sentences changed because a linked file changed:

- allcott-2024 (scope): the deactivation null now states the one-week control and the 15-minutes-a-day sample.
- kross-2019 and ferrara-2015 (the Twitter study used a sentiment algorithm, not word counts): the section 5 bullet tells the two measures apart.
- vosoughi-2018 and juul-2021 (full text read; the 13,240-cascade check): the sampling bullet.
- piccardi-2025 (7 of 10 days; emotion figures; intervals): sections 2 and 3.
- guess-2023-feed-algorithms (errata; the project's 2026 paper on Meta's temporary changes): section 3.
- grinberg-2019 and the claim (23% on Facebook; 26.2% exposed at least once; narrow solid claim): the concentration bullet.
- troll-farms-shift-opinion (both attitude studies observational; outcome is attitudes or vote): the bots bullet.

New links, all to `verified: true` notes or to claims: gauthier-2026-x-feed-algorithm, stray-2026-prosocial-ranking-challenge, brady-2026-redesigning-algorithms-norms, milli-2025-engagement-divisive-content, bergeron-boutin-2026-untrustworthy-sources-meta, freiling-2025-industry-control-reply, bagchi-2024-algorithms-curb-misinformation, haroon-2023-youtube-audit, ibrahim-2026-tiktok-partisan-skew, rauchfleisch-2020-bot-detection-false-positives, beknazar-yuzbashev-2026-toxicity-mental-health, mosleh-2025-news-quality-seven-platforms, kasper-2025-ingroup-outgroup-sharing, moore-2023-untrustworthy-websites-2020, flick-2015-informed-consent-facebook, meyer-2015-two-cheers-corporate-experimentation; claims time-ordered-feed-leaves-affective-polarization-unchanged, false-news-spreads-faster-than-true, untrustworthy-source-volume-is-concentrated.

One line fixed that no finding named: "They share one collaboration, one platform and one election." The project ran on Facebook and Instagram, so the guide now says "one company". The same phrase sits in four notes and one claim (twins below).

## 4. Absence and thinness lines, whole file

| line (section) | tried | result |
|---|---|---|
| "No survey reaches that" (1) | figure of speech about scale, not a claim about studies | kept |
| Shalizi: observation "cannot in general separate" (1) | shalizi-2011 note | rewritten (F3) |
| "Four designs appear in the library" (2) | library grep for audit, sock puppet, bot | rewritten: five, with the bot audit |
| "That reading is untested" (3) | library grep for rerank, time-ordered, chronological, newest-first: 21 files | rewritten; see F1 |
| "None found attitude change" (3) | the four Meta notes | narrowed to "no significant change in polarization or political attitudes"; the 2026 project paper's one non-robust exception stated in its own bullet |
| "the only randomized test" (3) | library grep for emotional contagion: 26 files, 11 of them studies; none but kramer-2014 randomizes the emotional tone of a feed | kept, scoped to the library and to that design; two later trials that measured feeling added |
| new: "in the one held experiment that did so" (ranker switched on, issue views) | claim time-ordered-feed...: "Switching ranking on: one test, on X"; brady-2026 switches on a researcher-built ranker and its note records no issue-view outcome; huszar-2022 and bandy-2023 measure no attitudes | written scoped to a platform's own ranker |
| new: "No held study varies ... in one design" (3) | as above | written with its search and with the Bluesky trial named |
| "no verified source note on the loss of API access" (4) | library, map, ledger/claims, cases, frontier grep for API, interface, data access, CrowdTangle, Pushshift | holds: no note on the topic. Rewritten with its search and with two passing records (rauchfleisch-2020: the detector and the 2019 Twitter interface no longer exist; ibrahim-2026: collection ended by bot detection) |
| "is the origin of the alarm" (4, ferrara-2016) | ferrara-2016 note: a review, record only; no source says it was first | rewritten: a review that raises alarm; not evidence of opinion change |
| "Only its record was opened" (4) | ferrara-2016 note, Method | kept |
| "the best direct tests found no shift" (4) | claim troll-farms-shift-opinion | kept, with "both observational" and "in attitudes or vote" |
| "holds only stories that fact-checkers chose" (4) | vosoughi-2018 note | rewritten (lead) |
| new: "No outside team has repeated that check" (4) | vosoughi-2018 note: searched 2026-12-27; claim false-news-spreads-faster-than-true | written with the note as its source; the nearest outside study (mosleh-2025) named with its limits |
| "No third party has settled it" (5) | notes burton-2021, brady-2025, candia-2026 (does not rerun the benchmark test; partly opposes the per-word reading), rebasso-2026 (tests demand, "does not settle the dispute"); claim moral-outgroup-content-spreads-further uses the same words today | kept unchanged |
| "Its note records a failed reproduction" (5) | library grep for Lachanski: only the bollen-2011 note | kept; the study named as having no note of its own |
| "The notice does not question the data" (6) | verma-2014 note | kept |
| "names a rerun ... as the test that could raise its grade" (6) | claim emotional-contagion-through-feeds, What would change the grade | kept; added the claim's own remark that the Piccardi trial has the method but moved hostile political posts |

## 5. Numbers touched, re-read in their notes

1,256, 7 of 10 days, 3 baseline days, about 2 points, intervals close to zero, anger about 5 and sadness about 4 on 100 points (piccardi-2025). 4,965, about 7 weeks, 2023, 0.12 s.d., 0.04 to 0.21 (gauthier-2026). 9,386, five rankers, three platforms, 0.03 s.d. (stray-2026). 806 (milli-2025). 100,000 (haroon-2023). 323 runs, one week each (ibrahim-2026). About 70%, three months, 19 of 20, 23% for 80% on Facebook (bergeron-boutin-2026). One week control, 15 minutes a day, 10.6 million invited, 19,857 (allcott-2024). 0.12 to 0.14 s.d., 699 of 1,394 (beknazar-yuzbashev-2026: 0.121 and 0.138 in the registered analysis). 15%, about 41%, about 80% (rauchfleisch-2020). 13,240, 2016, three students (vosoughi-2018). About 7%, seven platforms, January 2024 (mosleh-2025). 36.62% (drolsbach-2023). 609, three experiments (kasper-2025). 1% and 80%, Twitter 2016 (grinberg-2019). 26.2% in 2020 (moore-2023). Errata dates 2024-12-05 and 2026-03-19 (guess-2023-feed-algorithms).

Methods check (brief, step 6): the guide holds no tool command and no worked figure from a tool.

## 6. Considered and not carried (advisory, with reason)

- epstein-2021-local-trends, macy-2019-opinion-cascades, van-de-rijt-2019-self-correcting, the two same-lab Music Lab follow-ups: the guide cites salganik-2006 for its design only and states no result.
- st-onge-2023-nonlinear-bias: a modelling result on reading exposure curves in networks; it belongs to `methods/networks.md`, not to this guide.
- yu-2024-partisanship-social-media: confirms the Rathje direction, also among elites; the sampling point is made by kasper-2025.
- thorp-2024-context-matters and the Wagner commentary: the notes hold only that they revisit the papers, or the record alone.
- Fraxanet 2025, Wang and Inbar 2022, Brady 2019, the 2025 Allcott papers: recorded inside notes, no note of their own.

## 7. Twins for other owners

- `map/7-media-digital-crowds/ai/synthetic-consensus.md:137`: "verified accounts were far more visible and central than bots". The gonzalez-bailon-2021 note, Key findings, has "significantly more visible than unverified bots" from the abstract; "far" is not in it (M1, F4). Theorist.
- `library/frontier-2020s/gonzalez-bailon-2021-bots-less-central.md:51`: the Thesis says "far more visible" while its own Key findings say "significantly more visible than unverified bots". Librarian.
- `library/core-50/guess-2023-feed-algorithms.md:53`, `library/core-50/guess-2023-reshares.md:61`, `library/core-50/nyhan-2023-like-minded-sources.md:62`, `library/core-50/gonzalez-bailon-2023-ideological-segregation.md:66`, `ledger/claims/identity-first-sorting-by-feeds.md:71`: "one collaboration, one platform and one election". The project's experiments ran on Facebook and Instagram (feed, deactivation and untrustworthy-source notes, Method), so "one company" is exact. Librarian and skeptic.
- `library/frontier-2020s/piccardi-2025-feed-reranking.md:60`: "The results fit together if what matters is the specific content reranked, not the presence of an algorithm." After the X experiment this holds for affective polarization only; switching the ranked feed on moved issue views by 0.12 s.d. (gauthier-2026 note, Key findings). Librarian.

## 8. Not settled

- The texts of the two Science errata to the feed paper are unread anywhere in the repo. The guide says so and gives no account of what they change.
- The stray-2026 preprint status is as its note recorded it on 2026-12-27; the arXiv record was not re-opened in this pass.
- The gonzalez-bailon-2021 note does not say which classifier labelled its bots. The guide sets the Botometer error test beside it as a held example of detector error and does not say it is the same tool.
- Grade doubt for the skeptic: none. No grade is changed or questioned by this file.
- Outside finds: none; nothing outside the library was opened.

## 9. Tools

```
python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"
validate: 0 error(s), 0 warning(s)

python3 tools/wording_check.py --offline --cross --paths methods/computational-social-science.md
cross-source mode: files scanned 1; source texts in the index 21; files with prose hits 0; prose hits 0; long quotes 0
```

Earlier in the pass the validator showed one error from another agent's scratch folder (`work/scratch-r6-evlit/` without a README). It was gone at the last run. Not from this file. `tools/build_index.py` was not run. No git command but `diff`, `log` and `status`.

## Second pass

Modeler, 2026-12-27, after the skeptic's fail of the R6 pass (two required corrections, three advisories). All five applied. None declined. Each was written from the note, card or claim opened in this pass, not from the skeptic's wording alone. `status: draft`, `reviewer_agent` empty, `last_checked: 2026-12-27`. The `r6_p8` record is extended with a nested `second_pass` entry; there is still one `r6_p8` key.

One page was opened: https://api.openalex.org/works/doi:10.1038/s41598-020-73510-5 (200, `is_retracted` false). Its abstract names Twitter, Instagram, YouTube, Reddit and Gab, a sample defined by the COVID-19 topic, and no different spreading pattern for reliable and questionable sources. It agrees with the cinelli-2020 note.

| item | result | written from |
|---|---|---|
| Required 1, section 4, "Selection by a third party": the held null missing | applied. The bullet now sets the five-platform COVID-19 study beside the seven-platform study: one weak lean, one null. The drolsbach sentence and the grade sentence are unchanged | cinelli-2020-covid-infodemic note (Thesis: early pandemic; Method: five platforms; Key findings: no difference in spreading pattern; Replication and critique: sources not stories, one topic, short period); mosleh-2025 note, Key findings (about 7%); claim false-news-spreads-faster-than-true, "Third limit" and opposing list |
| Required 2, section 3, "A later experiment of the project" | applied: "A further experiment of the project, published in 2026". The experiment ran from 24 September to 23 December 2020 | bergeron-boutin-2026 note, Method; venue Science Advances 2026 |
| Advisory A, section 3, emotion paragraph: second trial in which users' writing followed the feed | applied: 742 users enrolled, toxic items hidden from the treated group for six weeks, toxicity of their own writing down 30% on Facebook and 25% on Twitter, a working paper, toxicity is not emotion. The "only randomized test" line is unchanged and still scoped to emotional tone | beknazar-yuzbashev-2025 note, Method and Key findings; card digital-emotion-contagion, Evidence; claim emotional-contagion-through-feeds |
| Advisory B, same paragraph: the larger trial's null on well-being | applied: the months-long ranking trial, a larger preprint that shares authors, detected no change in well-being; one of its five rankers pushed toxic posts down and that ranker also pushed bridging posts up | stray-2026 note, Method (arm 2), Key findings, Replication and critique (shared authors Beknazar-Yuzbashev, Rutherford, Stalinski; the toxic arm is bundled) |
| Advisory C, section 3, bullet "What two corrections change" | applied: corrections to the like-minded sources paper (one mislabelled row of a supplementary table) and to the deactivation paper (18 March 2026, a peer reviewer's undisclosed 2021 grant from a Facebook research programme); both texts were read, neither changes a result | nyhan-2023 note and allcott-2024 note, Replication and critique |

Two wordings differ from the skeptic's exact text, on purpose:

1. Required 1 opens "The library holds two outside studies that compare spread without fact-checker selection", not "Two outside studies without fact-checker selection are held". The count is a thinness line, so it was tried. Library grep for questionable, low-quality, low-credibility, untrustworthy, unreliable source and false news: 41 notes. Notes that compare how true and false, or low-rated and high-rated, content spreads: vosoughi-2018 and prollochs-2021 (the same fact-checked cascades), mosleh-2025, mosleh-2024 (withdrawn preprint of the same team; its note says do not cite it), cinelli-2020. altay-2022-quantifying-infodemic also has no fact-checker selection, but it reports the share of web visits and Facebook engagement by outlet class, not a comparison of spread. "That compare spread" keeps the count true. Zhao and colleagues 2020 is recorded in the claim with no note of its own, so it is not counted and not named.
2. Advisory A says "Another held randomized trial", not "a second". No count is made, so none has to hold.

Sentences around the additions that had to move with them:

- "A second trial points the other way on mood" is now "Another trial, by the lead authors of the toxicity trial", since a trial now stands before it (beknazar-yuzbashev-2026 note, Replication and critique: same lead authors).
- "Neither trial changed emotional tone alone" is now "None of these trials", since four are named. The claim says the same of its list of later trials.

Absence and count lines in the changed text, tried:

| line | tried | result |
|---|---|---|
| "The library holds two outside studies that compare spread without fact-checker selection" | grep above | holds as scoped |
| "The notes record corrections to two other papers of the project" | Replication and critique of all six notes with `independence_group: meta-2020-election`: feed paper two errata (unread), nyhan-2023 one correction (read), allcott-2024 one correction (read), reshares and gonzalez-bailon-2023 none (rechecked by the skeptic 2026-12-13), bergeron-boutin-2026 none recorded | holds; worded as what the notes record |
| "the only randomized test" (unchanged) | card and claim use the same scope today | kept |

Numbers in the changed sentences, re-read in their notes: five platforms (cinelli-2020); seven platforms, January 2024, roughly 7% (mosleh-2025); about 70%, three months, 2026 (bergeron-boutin-2026); 742, six weeks, 30% and 25% (beknazar-yuzbashev-2025); five rankers, 9,386 against 1,394 for "larger" (stray-2026, beknazar-yuzbashev-2026); 18 March 2026, 2021 grant (allcott-2024).

Not carried, for the skeptic to weigh: the claim emotional-contagion-through-feeds also lists brady-2026 (engagement with emotional posts, not writing or feeling) and alsharawy-2025 (TikTok viewing, abstract only) among its later trials. The guide's paragraph is about tests of wording and of feeling in feeds, and the skeptic's advisories did not name them. brady-2026 is already in the guide's feed paragraph.

Tools, after the edits:

```
python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"
validate: 0 error(s), 0 warning(s)

python3 tools/wording_check.py --offline --cross --paths methods/computational-social-science.md
cross-source mode: files scanned 1; source texts in the index 21; files with prose hits 0; prose hits 0; long quotes 0
```

64 links, all resolve; the five notes behind the new sentences are `verified: true` and `status: verified`. `tools/build_index.py` was not run. No git command but `diff` and `status`.
