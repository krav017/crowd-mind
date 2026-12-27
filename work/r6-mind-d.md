# Round 6, owner pass: mind batch d (theorist)

Date: 2026-12-27. Base for linked files: 81371a7. Files: `mind/07-failure-modes.md`, `mind/08-ethics-line.md`, `mind/playbooks/audit-a-pop-science-claim.md`. All three changed and are now `status: draft` with `reviewer_agent` empty and one `r6_p8` record each. No grade label changed in any of them.

## What was read

- `work/brief-r6.md`, `work/brief-mind-final.md`, `work/brief-redteam-fix.md`, the four-places part of `work/brief-carryback.md`.
- `work/redteam-r1-M1.md`: one item for these files (the audit playbook passed, with one observation on step 13). Files 07 and 08 were not in the M1 sample.
- `work/r6-leads.md` and `work/r6-o3-leads.md`: five leads, all for 07. None for 08 or the playbook.
- `synthesis/unified-model.md` as signed today, whole.
- Every wikilink in the three files (07: 64 links, 08: 37, playbook: 19) resolved, and each grade label compared with the grade in the linked file today. All equal. `python3 tools/validate.py | grep labelled` is empty.
- `git diff 81371a7` of every linked card, claim, note and mind file that changed since the base, read as word-level body diffs. Unchanged since the base: 01, 04 (at the time of the diff), 05, 06, detect-a-late-stage-mania, tell-herding-from-common-information, detect-synthetic-consensus, design-a-social-proof-message and the claim shorter-attention-wave-half-life. Everything else linked had changed and was read, including assess-a-claim-of-mass-panic, evidence-literacy and collective-resilience.
- Source notes read before citing, all `verified: true`, with their Replication and critique sections: goetzmann-2015-bubble-investing, goetzmann-2026-bubbles-booms-crashes, greenwood-2019-bubbles-for-fama, dworschak-2023-civil-resistance-streetlight, cookson-2023-echo-chambers, van-woerden-2020-roommate-bmi, rauchfleisch-2020-bot-detection-false-positives, rauchfleisch-2026-persuasive-intent-disclosure, salganik-2008-leading-herd-astray, den-elzen-2026-bad-news-youth, simchon-2026-inoculation-sdt-meta (Thesis, Method, Key findings), van-der-wal-2021-incident-videos, liang-2024-seoul-crowd-crush, bernardini-2021-terrorist-acts-videos (Key findings).
- Tools: `tools/carryback.py --unit <slug> --min-score 3` on each file (0 candidates each; thin lines listed below), `tools/absence_check.py --report` to a scratch path (two weak pairs, both unrelated: 08 l.99 with andre-2026, playbook l.56 with chu-2020), `--help` of twins.py, absence_check.py and wording_check.py.

## mind/07-failure-modes.md

| item | source | result |
|---|---|---|
| Lead, r6-leads:106 and r6-o3-leads:19, 124-126 (mode 3: the count behind the boom line; the disputed industry result) | card minsky-kindleberger-anatomy; notes goetzmann-2015, goetzmann-2026, greenwood-2019; synthesis section 6 | Applied. The line names the national-market count, adds the United States count 1792 to 2024 by the same first author as one unit (abstract only), gives the industry run-up result (abstract only, no rate) and says the result is open, with both halves of the 2026 abstract. No rate, no instruction. |
| Lead, r6-o3-leads:64, 127 (optional: a held example of selecting on the outcome) | note dworschak-2023, manuscript pp. 6-8 and appendix A.3 | Applied. One of the three source works of the nonviolent list studies transitions to democracy; failed nonviolent campaigns are argued to be the likeliest missing cases. Marked as argued and simulated, not found and coded. |
| Lead, r6-o3-leads:47 (mode 10, contagion claim: label holds, no change needed) | claim network-contagion-of-obesity-and-happiness; card homophily, Rival explanations and Real example | Label holds. The gloss did not: the card and claim now give two reasons (the cohort method, and assigned-roommate studies that disagree: weight one for and two against, happiness one null). Rewritten to both. See Declined. |
| Lead, r6-o3-leads:71 (Platform fatalism line: read, no change) | card engagement-ranking claim; synthesis | Already done. Line kept. |
| Own find, mode 7 | card digital-emotion-contagion, Claim | The clause on feeling said more than the card. Now: whether the reader also comes to feel the emotion is not settled. |
| Own find, mode 10, finfluencers | card finfluencers, Rival explanations and its 2026-12-14 review; note cookson-2023 | The old gloss stated as fact what the card holds as one of two candidate routes (2023 version of its source only; dropped in the 2025 revision). Now the card's selection rival (followers already optimistic, would have bought anyway) and the one held figure (a declared bull five times more likely than a bear to follow a user bullish on the same stock). |
| Own find, mode 10, guard | card homophily, diagnostic question 4; note van-woerden-2020 | Added: ask how the tie was assigned; the habits-survey matching in one roommate study. |
| Own find, mode 13 | claims ego-depletion (dead) and mental-effort-lowers-later-self-control (contested, new today); synthesis section 4 | Added one sentence: dead as worded, the after-effect graded apart. This is the file's own point about over-correcting. |
| Own find, Crying bot | note rauchfleisch-2020 (Results: cut-off 0.76, 15% bots, about 41% of flags human, about 80% of bots missed; scores pulled March to June 2019) | Added. Same figures as mind/playbooks/detect-synthetic-consensus.md line 82. |

Absence and thinness lines tried:
- Mode 9, "one team's model": kept. The claim institutional-herding-is-modest still rests the low-reading argument on the Frey note; the second analysis it reports has no note.
- Mode 5, "all `dead`": kept; all four examples are dead today.
- Mode 12 and mode 11: kept; cards and claims unchanged on these points.
- Intro, "few solid": kept; 7 of 84 claims.
- Mode 3, "not found and coded": new, taken from the Dworschak note (Method step 2 and 3).

## mind/08-ethics-line.md

No M1 finding and no lead. Checked: all 37 labels; each "the card says" line against the card today (social-proof lines 80 and 88, cumulative-advantage, bernays, ai-persuasion 242 and 248, dynamic-norms, identity-leadership-model, ingroup-and-outgroup, synthetic-consensus, epistemic-vigilance 82, misinformation-spread 114, companion-bots, parasocial-bonds, committed-minorities, critical-mass, prebunking, inoculation-theory); the seven tests against synthesis section 7 (same seven, same order, same stop rule); field 10 of `mind/06-intervention-design.md` (line 73, Ethics check). The file was last checked on 2026-12-13 and was behind the library in two places.

| item | source | result |
|---|---|---|
| Rule 7, warnings and doubt of true information | note den-elzen-2026 (registered; null on discernment; true posts rated lower, exploratory); note simchon-2026 (33 experiments, no rise in bias, two developers among authors, abstract only); card prebunking lines 64-74 | Added the held trial and, beside it, the pooled re-analysis that reports the opposite. Marked disputed. Words only, no effect size. |
| "failure lessons from the cards, not measured effect sizes" | grep below | Kept and narrowed with its search. Two neighbouring held results added: inverted download counts lowered total downloads (salganik-2008, same lab as the Music Lab); stating what a chatbot was told to do cut its effect by about half and made people judge the methods less acceptable, while an AI label alone changed nothing where nearly everyone already took the partner for an AI (rauchfleisch-2026, preregistered preprint). |

Absence line tried: "No held study measures the trust lost when fake proof is found out". Searched `library/`, `map/`, `ledger/claims/`, `cases/`, `frontier/` for fake review, fabricated, astroturf, sock puppet, bought followers, hidden or undisclosed sponsor, fake proof, and loss of trust, lost trust, destroys trust, erodes trust. Hits are cards stating the lesson, detection studies and trust-in-science surveys. None measures trust after exposure of fake proof. Kept with the search written in.

carryback thin line L59 ("One clear failure ends the design"): a rule, not an evidence statement. No change.

## mind/playbooks/audit-a-pop-science-claim.md

| item | source | result |
|---|---|---|
| M1 observation: step 13 asks for a coding of footage and the ledger holds one | claim mass-panic-in-disasters-is-rare (follow-up search and What would change the grade); note van-der-wal-2021 (126 videos, 107 incidents, running in 48%, delay in 35%, per video, no panic or helping code) | Applied from the note and the claim. The wished-for dataset is now worded as the claim words it (many events, video or official records, definition set in advance, per person). The word "preregistered" is gone: the claim does not ask for it and the note does not report it for the held coding. |
| Own find, step 12, "no traceable support" | claim, Why this grade; library search | Rewritten to what the repository holds, with its search. The claim says none of its sources gives a frequency of panic; the opposing sources do not show panic as usual (survival counts; one conceptual paper on runs and hoarding). On the cause half, the one held study that lists panic among the causes of a crush is now named (liang-2024, inferred from emergency calls). |
| Working prior (When to use) | count of `ledger/claims` today: 57 contested, 14 dead, 7 solid, 6 hypothesis | Holds. No change. |
| Checks, three tool commands | `--help` of each tool today | Hold. No change. |
| Step 3 and step 9 of the worked example | claim and cards panic-myth, collective-resilience today | Hold. No change. |

Absence line tried: "No held note has panic flight as the common response to physical danger". `grep -l -i -E "panic|stampede"` over `library/` returned 112 notes; the Thesis of each was read (list kept in scratch). None states it. Nearest: fletcher-2024 (conceptual, runs and hoarding), liang-2024 (one crush, panic inferred), cantril-1940 (a broadcast, covered by the dead claim in step 10), chertkoff-1999 (not read, contents list only).

carryback thin lines L52 and L67: procedure text, not evidence statements. No change.

## The nine checks of work/brief-mind-final.md

1. Grades: all labels equal today's grades in all three files.
2. Synthesis: mode 3 now matches section 6; mode 7 matches link 6; mode 10 matches link 5; mode 13 matches the section 4 row on ego depletion; 08's seven tests match section 7; the playbook's worked example matches the dead table and the panic lines.
3. Case procedure: none of the three files describes it.
4. Frontier: 07's hypothesis lines (synthetic-consensus, short-form video, attention half-life) keep their labels; no frontier statement changed.
5. Absence lines: listed above per file.
6. Forecasting: no file implies a track record. 08 names forecasting only as in scope.
7. Tools: named once, in the playbook's Checks. Commands re-run.
8. Rules: no buy or sell wording; manipulation described for detection only; `wording_check.py --offline --cross --paths` on the three files: 0 prose hits, 0 long quotes.
9. Numbers: every figure added was re-read in a verified note today (1792 to 2024; five times; 15%, 41%, 80%; 33 experiments; 126, 107, 48%, 35%; 112 is my own count).

## Declined

- r6-o3-leads:47, "no change needed" for 07 mode 10: declined in part. The label is right, but the sentence gave homophily as the whole reason for the grade. The card and the claim give two.
- M1 wording "A clause naming it would help": applied as three sentences, not a clause, because the limit of the coding (per video, no panic code) is what the reader needs.

## Twins for other owners

- `exams/exam-explain-markets-and-digital.md:237`: "A shift in feeling is not shown." The card digital-emotion-contagion now says this is not settled; the rest of that answer already gives the later trials.
- `mind/04-rival-explanations.md:68`: "[[finfluencers]], where followers choose voices that match their optimism". The finfluencers card holds this as one of two candidate routes, not as a finding: the 2023 version of its source names like-minded following as the cause, the 2025 revision drops it, and neither abstract reports a causal test (card Claim and its 2026-12-14 review). The card's selection rival today is that followers were already optimistic and would have bought anyway; selective following is shown on one investor network ([[cookson-2023-echo-chambers]]).

Checked and already in step with today's cards: `mind/playbooks/detect-a-late-stage-mania.md` lines 52 and 82 (both counts and the open industry result), `mind/04-rival-explanations.md:68` (two reasons for the contagion grade; the finfluencer clause on the same line is the twin above), `mind/playbooks/detect-synthetic-consensus.md:82` (same bot-score figures).

## Not settled

- The 2026 working paper (goetzmann-2026) is read in abstract only; whether its replication supports or weakens the 2019 crash result cannot be said until the text is read. Mode 3 says so.
- The blanket-doubt question in 08 rule 7 has a registered outside trial on one side and a pooled re-analysis with developer authors on the other. The file states both.
- The second analysis of fund herding that the claim institutional-herding-is-modest reports (mode 9) has no note. Request to the librarian: a note for it, if the paper can be opened.
- Request to the librarian: Müller, Fallucchi and Suhrcke 2024 (systematic review of peer effects on weight-related behaviour), named in the contagion claim without a note. It would bear on mode 10.

## Validator

`python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"` prints: `validate: 0 error(s), 0 warning(s)`.

## Second pass

Date: 2026-12-27. One file, after the skeptic's fail (record `skeptic_r6_p8_fail`, 3 reasons): `mind/08-ethics-line.md`. It stays `draft`, `reviewer_agent` empty, `last_checked: 2026-12-27`. The `r6_p8` record got one more field, `second_pass`; the key appears once. The `skeptic_r6_p8_fail` record was left for the skeptic to replace.

Opened for this pass, all `verified: true`: notes costello-2025-just-the-facts, rauchfleisch-2026-persuasive-intent-disclosure, ballot-2026-chatbots-conspiracy-ai-label, boissin-2025-ai-perceived-human, chen-2026-persuasion-risks-framework, go-2026-coordinated-llm-comments, huang-2023-ai-persuasion-meta-analysis, velez-2026-stealth-ai-persuasion, wang-2026-tiktok-ai-label-deepfakes, simchon-2026-inoculation-sdt-meta, salganik-2008-leading-herd-astray, roozenbeek-2022-inoculation-videos (author list), groh-2024-political-deepfake-detection (Key findings); cards prebunking (lines 64 to 68), source-credibility (lines 59 to 61, 79), ai-persuasion (lines 221, 248). Pages opened by me today: https://arxiv.org/pdf/2611.05572 (200, 91 pages; Table 1 on p. 4, Results on pp. 12 and 13), https://aclanthology.org/2026.emnlp-main.1862.pdf (200; p. 42367), https://arxiv.org/html/2611.36730v1 (200; section "How stealth persuasion was perceived").

| correction | result | written from |
|---|---|---|
| 1. Source test, second question: the count of one held answer | **Applied, with one clause declined and three held items added.** The count is gone. The passage carries both tests of stating the aim, four chat tests of an AI label, the badge experiment and one pooled comparison, then "In each single experiment the disclosed message still moved people" and the planning line "down to about half". | rauchfleisch-2026 (12.6, 13.1 and 6.3 points; 98% of controls took the partner for an AI; methods judged less acceptable); costello-2025 note and preprint p. 4 (Overt arm: participants told beforehand) and p. 12 (not detectably weaker; 80% power for 6 to 7 points, 53% to 63% of the baseline effect); ballot-2026 (d = 0.30, 87 doubters excluded); boissin-2025 (label expert, 45% wrote as if to a person); chen-2026 (self-label contrast p. 6, told beforehand p. 11); huang-2023 (121 experiments, abstract only, label-only share not read) |
| 2. Absence line on trust lost when fake proof is found out | **Applied, and widened by one find.** The line now reads "No held study measures what being found out does to trust in the sender or in real proof afterwards", with AI label, badge, disclosure, covert and stealth added to the search list. The badge result is the second of three neighbouring results (d = -0.26 to -0.34; 33.2% without the badge, 32.7% with it; marked as belief at the moment of reading, not trust afterwards). | go-2026 note, Key findings, and p. 42367 of the paper (the two rates are rates of change across all AI observations, no label to label) |
| 3. Rule 7, "two of the game's developers" | **Applied as given**: "two developers of inoculation interventions among its authors". | simchon-2026 note, Replication and critique; prebunking card line 64; roozenbeek-2022 note author list |

Declined, one clause of the wording given under correction 1: "all for chatbots". Two held items answer the same question outside a one-to-one chat. go-2026 is a label test on comments in a comment section, and the same paragraph cites it. huang-2023 pools 121 experiments that compare an AI source with a human source across roles such as assistants, journalists and doctors; the source-credibility card (line 60) carries it as a test of who the source is said to be. The file now says: all but the badge experiment and one pooled comparison are one-to-one chats with a chatbot.

Added beyond the three corrections, same class as the fail:

- boissin-2025 and chen-2026, the two label nulls the skeptic's reason names, each with its limit. Without them the label evidence read as one null against one effect; the library holds three nulls and one effect.
- velez-2026-stealth-ai-persuasion, found when the absence search was re-run with covert and stealth. Eight weeks of undisclosed arguing by a chatbot: users rated the platform higher on trying to persuade (0.128 SD) and on bias (0.120 SD) and were less willing to recommend it (0.113 SD); rated trust did not differ. The note holds these figures. The Holm-adjusted p = 0.049 and the trust estimate (0.026 SD, interval -0.035 to 0.087) were read on the preprint page opened today and are not in the note. Users were not told, so this is not a found-out test; the absence line stands as narrowed and this is its third neighbouring result.
- "could reliably detect" in the Costello sentence: the page gives 80% power, not a hard limit.

Not carried: wang-2026-tiktok-ai-label-deepfakes. Observational, engagement not persuasion, abstract only, sign of the label term not verified. The passage speaks of experiments and the pooled comparison only.

Read and not written into the file: the Costello preprint, p. 13, gives a post hoc posterior probability of at least .97 that every variant other than No Facts kept at least half of the baseline effect. That fits "down to about half" as the planning floor. The note does not hold this line.

Absence line tried again today. `grep -rilE` over `library/`, `map/`, `ledger/claims/`, `cases/`, `frontier/`: AI label (17 files), badge (7), disclos (51), deepfake (6), covert or undisclosed (18), stealth (10), forewarn (5), sponsor (12), and a proximity search of those terms with trust, credib, believab, recommend, reputation, backlash. Hits that measure something near: go-2026 (believability under a badge), velez-2026 (platform ratings under hidden persuasion), rauchfleisch-2026 (acceptability of methods under intent disclosure). None measures trust in the sender or in real proof after a fake is exposed. Kept as narrowed.

Whole-file checks after the edit: frontmatter parses, one `r6_p8` key; all new links are `verified: true` notes; no grade label touched; no contradiction with `synthesis/unified-model.md` section 7 (line 238, the seven tests). `python3 tools/wording_check.py --offline --cross --paths mind/08-ethics-line.md`: 0 prose hits, 0 long quotes. `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s), 0 warning(s)`.

Twins for other files, not touched here:

- `mind/06-intervention-design.md:52` and `mind/playbooks/design-a-social-proof-message.md:46`: both give the rauchfleisch-2026 result as the test of a stated motive ("The card's one test" in the playbook). The Overt arm of costello-2025 is a second held test and points the other way, within its power limit.
- `map/2-social-influence/persuasion/source-credibility.md:79` and `map/7-media-digital-crowds/ai/ai-persuasion.md:248` ("Stating the aim costs persuasion"): same, one test named, the costello-2025 arm not set beside it.
- Librarian: the costello-2025 note names "disclosure of the persuasive goal" in Method and gives no row for the Overt arm (raw reduction 9.10 points, posterior difference -1.79, p. 12) or the p. 13 posterior of keeping at least half. The velez-2026 note gives the three platform ratings without their interval or the Holm-adjusted p = 0.049, and says "Trust ... did not differ" without the estimate.
