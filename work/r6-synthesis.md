# R6 owner report: synthesis/unified-model.md

Theorist, 2026-12-27. One file changed: `synthesis/unified-model.md` (status `verified` to `draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, record `r6_p8` added, earlier records kept). No grade was changed. No library note was written.

Closing checks:

- `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s), 0 warning(s)`; no label warning.
- `python3 tools/wording_check.py --offline --cross --paths synthesis/unified-model.md`: 0 prose hits, 0 long quotes.
- Own script over the finished file: 261 links, none missing; 81 linked library notes, all `verified: true` with status `verified`; every grade word after a link equals the linked file's grade.
- `python3 tools/stats.py`: 136 cards, 84 claims (7 solid, 57 contested, 14 dead, 6 hypothesis), 40 cases, 12 forecasts logged, 0 resolved.

## 1. Audit findings S1 to S10 (work/redteam-r1-F1.md)

Each was applied from the source, not from the auditor's wording.

| id | verdict | what was done, and from where |
|---|---|---|
| S1 | applied | Section 1 item 5, link 4 Cards line, section 9 and falsifier row 4. The second research group's first bot experiment is now stated: 2, 3 or 4 bots in groups of 12; all regular players switched at some round in 6 of 7, 4 of 6 and 6 of 7 groups; no rise with the share; three of the two-bot switches did not last (ye-2021-inertia-trend-seeking, Key findings and Replication and critique). The 25% study keeps 37 of 56 and 30 of 56 (mlakar-2026 note). The two are named as one line of evidence (both notes, independence group). "A second lab ran one fixed share" is gone from all four places. |
| S2 | applied | Link 2, pluralistic-ignorance gloss: correction clearly worked twice (a one-off sign-up; stated willingness in a US experiment with no note, not independent of the 125-country survey team), and the 11-country test with 3,653 adults was largely ineffective. Source: the card's Boundary line and Best counter-evidence, and the andre-2024 note, Replication and critique. |
| S3 | applied | Link 5: "cluster randomised trial in 32 villages, registered only after the villages had been treated". Section 7: "one randomised trial, registered late". Source: kim-2015 note, Method; card network-degree-and-hubs. |
| S4 | applied | Section 9, link 6 bullet, and the link 6 gloss: the feed experiment and the rain study count emotion words; the Twitter study used a sentiment algorithm that the Kross test did not cover (ferrara-2015 note, Replication and critique; kross-2019 note; card digital-emotion-contagion, Best counter-evidence). |
| S5 | applied | Link 5 Cards line, Breaks if, section 1 item 6 and section 9: ugander-2012 and aral-2017 added as counter-evidence to a plain count of contacts (both notes; cards simple-versus-complex-contagion and threshold-models). |
| S6 | applied | Section 1 item 7: shipwreck survival records point both ways (elinder-2012, frey-2010; card collective-fear, Best counter-evidence). |
| S7 | applied | Link 6, moral-outrage gloss: the re-analysis, the same-lab preregistered rerun with the opposite result, no third-party ruling, the later observational study by other authors (rise with moral loading, fall with density), and the choice study (burton-2021, brady-2025, candia-2026, rebasso-2026 notes; card grade paragraph). The candia note records one author shared with another Brady paper, so the text says "other authors", not "independent". |
| S8 | applied | Link 7 case test: who moved first is contested (2015 CFTC complaint; the cross-market reading), and "no margin loop in the pages read" became the case's full-text search result. Link 8 case test: "supported, on the official account", with the single-stock stop-loss loop from the case. Sources: case flash-crash-2010, Who moved first and Mechanisms; notes cftc-2015 and menkveld-2019. |
| S9 | applied | Section 7 prebunking row: the figures are scoped to the video study (503 participants, developers' own group); maertens-2025 added (text and video about a month, games faster); the card's "days to months unless refreshed" replaces a bare "fades". maertens-2021 was read and not cited: the row already carries the with-test and without-test contrast, and a third figure from the same group adds no unit. |
| S10 | applied | Section 7 policing row: no randomised or matched test inside crowds; outside observational studies compare towns or city-days and differ in sign by severity and tool (castro-2022, steinert-threlkeld-2021 and siddiqui-2025 notes; card policing-legitimacy, grade paragraph). |

## 2. Leads

### work/r6-leads.md (24 lines, 7 distinct items)

- kim-2015 "registered" (link 5, section 7): applied, see S3.
- Section 8, pooled persuasion studies: applied. The line now says five of the 7 studies, with 15,443 of the 17,422 participants, are held in the library in some version, so the pool is not separate evidence (holbling-2025 note, Method; review section 5).
- gauthier-2026 dependents list: no change needed. It is a navigation line in the note; the synthesis sentence on the X experiment matches the note.
- "accepted applicants" (link 9): applied. Now "applicants who withdrew", as the mcadam-1986 note has it.
- Parasocial line (link 6): applied. "The one held test near it"; the two outside studies recorded in the claim are named as finds with no weight; what stays untested is said.
- Pluralistic ignorance (link 2): applied, see S2.
- "A visible motive to sell cuts trust" (section 7): applied. Now a stated motive to persuade weakens the message, by about half in one preprint, without reversing it (rauchfleisch-2026 note; card source-credibility).

### work/r6-o3-leads.md, lines naming this file

- Ego depletion row (section 4): applied. Short first tasks: d = 0.04 in 23 laboratories. Hard first task of 30 to 40 minutes: d = 0.35 in one team's study, registered for five of 14 samples, not repeated outside the team, no resource measured. "Tiring" is gone. The new claim mental-effort-lowers-later-self-control (contested) is linked beside ego-depletion (dead). "No card uses either" was tried: grep of `map/` for depletion and for the new slug returns nothing.
- Bubbles (link 11 and section 6): applied. The 2026 working paper is given with both halves of its abstract and as one unit with the 2015 count. Section 6, the Timing bullet: read, no change.
- Nonviolence (section 4, 3.5% row): read, no change. The row is about the threshold; the dworschak-2023 note says it tests no threshold. See Declined.
- Peer contagion (link 5 Predicts): applied. The prediction is scoped to adoption of a product or an act; the roommate studies are named through the claim (weight: one for, two against; happiness: no transfer).
- Appraisal bracket (section 1 item 7 and link 6): read, no change. The card's grade paragraph still reads one small correlational diary study and one review from the same lab. The roommate result is carried on the mimicry gloss, where the card's grade paragraph puts it.
- Inoculation (section 7): applied, with den-elzen-2026 for blanket doubt (exploratory result, no number quoted).
- YouTube lines (section 1 item 8, link 7): read, no change. Neither line states a YouTube result.
- Preference falsification (link 3): applied. tannenberg-2021 added with its design and limits; the pooled list-experiment figure is scoped ("its abstract does not say how many came from repressive states").

## 3. Step 3: the file against the repo today

Inventory by script (`git diff --stat 81371a7` over every linked file): 234 files were linked before this pass. 189 had changed since the base: 78 cards, 54 claims, 28 cases, 18 source notes and 11 other notes (hypothesis files and the review). I read a word-level diff of all 189, and the full current text wherever a synthesis sentence rested on the changed passage. `frontier/review.md` (+74, -61) was read as a diff and as it stands.

Changes that came from the diffs, beyond the findings and leads:

- Counts: 84 claims, 57 contested (was 83 and 56). The grade date and the section 8 date are 2026-12-27.
- Section 1: epistemic-vigilance gloss (partial evidence on two steps); structural-virality gloss (three core sources share authors); complex-contagion gloss (one experiment, one lab); the escalation-model gloss (three outside observational studies, not built as tests).
- Link 4: andreoni-2021 added on the threshold-models gloss (laboratory, payoffs set by the experimenters, 96% of instances). Tea Party line: the weather assumption is disputed in general by a later paper that the note records.
- Link 6: piccardi-2025 added (anger about 5 points, sadness about 4, inside the feed; nothing in the later survey), with the card's caveat that an angering post has not passed on its own mood. eisenberg-2013 added on the mimicry gloss.
- Link 7: piccardi-2025 (about 2 points of out-party feeling, interval close to zero) and bergeron-boutin-2026 (23% of Facebook users and 11% of Instagram users for 80% of exposure) added to Evidence. The anomaly re-test count is marked as disputed. The density claim now says fear is "usually" a late contributor, as the crush card does.
- Link 8: epstein-2021 named as the nearest outside replication, so the Breaks-if is marked not met.
- Link 10: the city inquiry quotes crowd-psychology guidance and is not an independent test (case black-lives-matter-2020; review section 11).
- Regime table: Tahrir added to the cases that name an organised core. "None named in three of ten cases" was re-counted: Black Lives Matter 2020, Gilets Jaunes and the Tea Party.
- Section 4: the priming row says "other teams", as the claim now does.
- Section 9: the red-team round 1 result is added from DECISIONS; the state line was re-measured.
- Section 10, row 4: says what an independent test must vary.

Section 8 against `frontier/review.md` as it stands:

| synthesis item | review location | result |
|---|---|---|
| Time-ordered feed, Shown | section 2, Shown, second item (contested) | equal; claim link added |
| Models about as persuasive as ordinary people, Shown | section 5, Shown, first item | equal; overlap of the pool added; the Open note now follows the section 5 Unknown list (larger real stakes; small bonus choices are Suspected) |
| Troll operation, Shown | section 6, Shown (item itself now marked contested) | equal; the marking and the one behavioural association added |
| Covert chatbot persuasion, Suspected | section 5, Suspected, first item | equal; the pilot added |
| Planted bot minorities, Suspected | section 6, Suspected, first item | updated to the review's counts and its card (committed-minorities) |
| Undifferentiated policing, Suspected | section 11, Suspected | equal; two limits added |
| Network-level feed effects, Unknown | section 2, Unknown | equal |
| Perceived majority, Unknown | section 6, Unknown | equal |
| Safety measures and deaths, Unknown | section 9, Unknown | equal |
| Post to withdrawal, Unknown | section 4, Unknown | equal |
| Regime table, large holders first (contested) | section 4, Shown | equal |

## 4. Absence and thinness lines tried

Tried by grep over `library/`, `map/`, `ledger/claims/`, `cases/` and `frontier/`, and against the Replication and critique of the cited note.

Rewritten:

- "a second lab ran one fixed share" (three places): answered by ye-2021.
- "correction clearly worked in one study": answered by the card and the andre-2024 note.
- "The one near test" (parasocial): kept as the one held test; two outside finds named.
- "the case found no margin loop in the pages read": now the case's full-text search.
- "Not measured causally for crowds": narrowed to no randomised or matched test inside crowds (grep of `library/` for dialogue, liaison, public order, crowd and protest policing: 8 notes, none with a randomised or matched design).
- "One natural experiment, not re-analysed": kept, with the disputed assumption added.
- "Five notes ... still await a sign-off record": false today. All five have status `verified` and a sign-off record. Replaced by the measured state.
- Section 9, link 6 bullet: "counts emotion words" was true of two of the four tone studies only.
- Residual defects: the gate 5 line alone was behind the record; the phase 8 round 1 result is added. The two figure counts are now dated to their DECISIONS rows.

Kept after trial:

- No study measured individual thresholds in a real crowd beforehand (threshold-models grade paragraph; grep of `cases/` for threshold: five cases name the card, none measures one).
- No independent confirmation of the dissenting-ally result; one independent test of unanimity (grep of `library/` for unanim, dissenter and ally: 16 notes; only mori-2010 tests unanimity with sincere majorities; the ally result is in the asch-1956 note only).
- No card on endings, on risk compensation or on the step from attitude to behaviour (grep of card titles and of `map/`).
- No case names the 15 cards listed in section 9; 64 of 136 cards are in no case's mechanisms list; four of five solid cards are in no case (script over `cases/`).
- No replication or preregistered test of conduct inside crowds (card social-identity-model-of-crowds, searched 2026-12-27).
- No source tests the spiral-of-silence loop (card, searched 2026-12-26).
- No direct evidence that margin increases force sales; no data study of margin calls forcing sales by leveraged holders (cards liquidity-cascades and forced-selling, both re-searched 2026-12-27).
- No opened study measures how much a safety measure lowers deaths (card crowd-safety-engineering; review section 9).
- No feed experiment randomises by cluster; no study orders posts against withdrawals (review sections 2 and 4, as they stand).
- No threshold measured before the event in any of the 40 cases.
- London riots: the official report dates the fade and gives no cause (case, line 110).
- 12 forecasts, logged 2026-12-13, none resolved, resolve dates 2027-06-30 to 2027-12-31 (`forecasts/log.csv`).
- "No card uses it" for power posing; "no card uses either" for the two depletion claims.

`python3 tools/carryback.py --unit unified-model --min-score 3`: 65 candidates and 8 inline finds read. Carried in: epstein-2021, bergeron-boutin-2026, maertens-2025, piccardi-2025, cftc-2015, menkveld-2019, goetzmann-2026, dang-2025, andreoni-2021. Read and left out because the sentence they answer already says what they add, or because they concern a point the file does not state: franzen-2023, bond-2005, lane-2016, kalla-2020, hauenstein-2024, katsagounos-2021, kelly-2025, andersen-2014, hung-2001, the remaining score 3 and 4 rows.

## 5. Declined

- O3 lead, optional: cite dworschak-2023 in the 3.5% row. Not done. The row is about a fixed threshold. The note and the claim both say the re-analysis tests no threshold; it reproduces the link between wide participation and success, which the row's "Say instead" already states.
- S9, part: cite maertens-2021 in the prebunking row. Not done, reason above. Nothing in the row conflicts with it.
- O3 lead: change the appraisal bracket. Not done. The card's grade paragraph is unchanged, and the brief ties a gloss to the limit the card gives today.

## 6. Twins for other owners

- `mind/06-intervention-design.md:50`: "A visible motive to sell cuts trust." The source-credibility card now says a visible motive to persuade weakens the message, halved and not reversed in one preprint (rauchfleisch-2026); trust was not the outcome.
- `mind/playbooks/design-a-social-proof-message.md:44`: "A visible motive to sell cuts it." Same fact.

No other stale twin was found by grep in `mind/`, `methods/`, `exams/`, `applications/`, `cases/` or `frontier/` for: the village trial called registered, "accepted applicants", fear "at most" a late contributor, 83 claims, a second lab with one fixed share. `methods/networks.md` and the two exam files already carry an `r6_p8` record for those points.

## 7. Not settled

- Section 9 state line. It says all 40 cases and all linked notes had status `verified` when this pass was made. Other owners are editing cases in the same round. The sentence is dated and says a changed file returns to `draft`, but the skeptic should re-measure it at sign-off.
- Residual-defects bullet on the 18 unopened figures. DECISIONS (2026-12-20) lists 13 from the SEC GameStop staff report and 5 from the Kramer paper. The skeptic re-opened SEC pp. 25-26 on 2026-12-26 for another line. Whether any of the 18 has since been opened properly is not recorded in a file I found. The line is now dated to its record.
- The time-ordered-feed claim stays contested on an open check (two unread errata). Nothing in this pass could close it.
- Offline wording check: the cache held 21 source texts. A run with network access would compare against more.

## 8. Grade doubts for the skeptic

None raised. Two notes for the record, no change asked:

- candia-2026 is called "independent" in the moral-outrage card's grade paragraph; the note records one author shared with a different Brady paper. The synthesis says "other authors".
- The claim mental-effort-lowers-later-self-control is contested on one supporting unit. The synthesis row gives the 0.35 with "one team", "registered for five of its 14 samples" and "not yet repeated by an outside team".

## 9. Outside finds and requests

- No new outside source was opened in this pass.
- Requests to the librarian, repeated from the files read: notes for the two concert studies named in the parasocial claim (Carter and colleagues 2026; Swarbrick and Vuoskoski 2023), for the two correction tests logged in the andre-2024 note (Geiger and colleagues 2025; Andre and colleagues), and the text of the two errata to the Meta feed paper.

## After the attack

Theorist, 2026-12-27. Attack files: `work/r6-synthesis-attack-A.md` (2 must-fix, 14 should-fix) and `work/r6-synthesis-attack-B.md` (1 must-fix, 9 should-fix). 26 defects: 26 applied, 0 declined. One advisory of part B was applied as well. Only `synthesis/unified-model.md` was edited. Status stays `draft`, `reviewer_agent` empty; the `r6_p8` record carries a new `after_attack` block. No grade changed. No library note was written and no outside page was opened.

Each fix was written from the file it rests on, opened today. Where my sentence differs from the attacker's replacement, the reason is in the last column.

### Part A

| id | sev | verdict | written from | what the file says now; difference from the attacker's wording |
|---|---|---|---|---|
| A1 | M | applied | case capitol-january-6-2021, Who moved first (organised core; first breach), the identity-leadership and engaged-followership paragraphs, Strongest counter-account, rival 1 | The untested-at-trial caveat is tied to the findings about the President only. The organised-group finding stands apart, with the seditious-conspiracy convictions of the leader of a second named group and at least one other person before the report was printed. "Political body" is the case's own caveat. |
| A2 | M | applied | note morgan-2012-social-learning (Key findings; Replication and critique); claim conformity-under-ambiguity-and-unanimity (ambiguity and unanimity paragraphs); note mori-2010 | Mori is now the one held unanimity test in a line-judgment task by a lab other than Asch's. Morgan's agreement result is added with the claim's own limit: payoff tasks, abstract only, use of social information and not yielding to a wrong majority. Tried: grep of `library/` for unanim (16 notes): no other line-task test. |
| A3 | S | applied | cards elaborated-social-identity-model (Evidence, Independent work) and riot-escalation (Boundary line on force and later turnout) | The count is gone in section 1 item 11 and in section 9. Both now say the outside observational studies differ in sign and were not built as tests. |
| A4 | S | applied | card digital-emotion-contagion, Claim | "Whether feeling itself transfers at scale is not settled." |
| A5 | S | applied | note madestam-2013-tea-party-protests, Replication and critique | The later paper is read in abstract only; its abstract does not name the study; the article text was not opened, so how the design fares is not known here. |
| A6 | S | applied | note andreoni-2021-social-tipping, Method and Replication and critique | "Real payoffs, where a person's threshold followed from the payoffs of the game and was not a trait measured in a crowd." The phrase that the experimenters set the payoffs is gone. |
| A7 | S | applied | note mlakar-2026-consistent-minorities-tipping, Method and Key findings | 112 groups, 56 per arm; 37 (30 preregistered) with bots that never wavered; 28 (22) where some switched at random. I give both arms; the attacker's wording gave one. |
| A8 | S | applied | case gamestop-2021, Timeline (27 and 28 January) and the liquidity-cascades paragraph | "For forced sales by holders no case here shows the order." The broker margin calls and the restrictions of 28 January are named. I did not write "the same day" or "before the fall": the case dates the calls to 27 and 28 January and the restrictions to 28 January. |
| A9 | S | applied | case meta-election-studies-2020 (Timeline; Who moved first; engagement-ranking paragraph; The team's side); note bagchi-2024 | Temporary ranking changes while the studies ran; the critique says the feed paper did not account for them. I added that the project's own 2026 paper confirms the changes, as the case records. |
| A10 | S | applied | case london-bombings-2005, Strongest counter-account ("Alarm and flight") | Testimony of a mass exit from a bus, of flight mode and of a false alarm spread by screaming, with no selfish act reported. Cited to the case: the review's note does not carry those paragraphs in its Key findings. |
| A11 | S | applied | card preference-falsification (Boundary conditions; Best counter-evidence); note tannenberg-2021-autocratic-bias, Replication and critique | The eight-country null is added with its limits: no note of its own, abstract only, and the abstract does not say the test was split by regime type. |
| A12 | S | applied | claim social-influence-makes-hits-unpredictable, Why this grade; note macy-2019-opinion-cascades | The opinion-worlds reuse (4,581 participants, abstract, no sizes) is named as the design carried to opinions, not a test of unequal outcomes among products. |
| A13 | S | applied | case ira-troll-farm-2016, propaganda and social-proof paragraphs | Exposure and interaction were measured against attitudes; the peer signal itself was not isolated. |
| A14 | S | applied | card small-world-networks, grade paragraph | "In the model", and "the solid grade covers the short paths only". I did not carry the card's "one human network" line into the synthesis: 30 library notes mention clustering, and I did not try that thinness line against all of them. |
| A15 | S | applied | note jaidka-2026-elite-effect, Method, Key findings, Replication and critique; frontier/review.md section 12; claim algorithms-drive-polarization | Added to link 7 Evidence: about 0.42 s.d. lower susceptibility to political rumours, affective polarization unchanged, preprint, arms recruited at different times so the election fell inside the later-recruited treated users' window and not most controls'. Worded "a preprint", not "one preprint", since the library holds other feed studies with belief outcomes. |
| A16 | S | applied | note tiratelli-2021-riot-patterns, Key findings | The state-force clause of link 11 now has its source. |

### Part B

| id | sev | verdict | written from | what the file says now; difference from the attacker's wording |
|---|---|---|---|---|
| B1 | M | applied | cards collective-resilience (Evidence), riot-escalation (Evidence, Best counter-evidence), elaborated-social-identity-model (Independent work); notes dezecache-2021, grimm-2013, sieben-2023, johnson-1987, tiratelli-2021, nassauer-2019 | "The identity mechanism" rests on one network; "most of" its case evidence is interviews by proponents. Four outside studies of emergencies and crushes found helping, on testimony, with no rate. The riot catalogue and the book from a separate tradition are named. Tiratelli is given from its note: riots often began with a provocation or a police intervention, and triggers and identity each explain less than assumed. Nassauer is given from its note (situations can override both sides' plans), not from the card's paraphrase. |
| B2 | S | applied | Who moved first of all ten physical cases | Cell rewritten case by case. Two departures from the attacker: the Cincinnati case says the crowd gathered first and the doors were then kept shut, so it is not listed under those who controlled entry; and I did not write that no case identifies a first mover inside the crowd. The file now says that is not established in the Cincinnati, Astroworld and Mina cases, which is what those three say. |
| B3 | S | applied | Who moved first of the digital cases; card structural-virality, Claim | Cell rewritten case by case. I added the Meta studies (research team) and the 1938 broadcast (listeners), which the attacker's cell left out. Two cases are not in the cell: covid-infodemic-2020 (its section is about first use of a label) and tiktok-tics-2021 (three groups, one dated cluster). |
| B4 | S | applied | notes greenwood-2019-bubbles-for-fama and goetzmann-2026-bubbles-booms-crashes; claim bubbles-are-identifiable-in-advance | The boom side of the base rate is in section 6: a substantially higher crash chance after a sharp industry run-up, abstract only, no rate; higher volatility in both directions per the 2026 abstract. |
| B5 | S | applied | note rauchfleisch-2026-persuasive-intent-disclosure, Method and Key findings; card source-credibility, How it fails | The halving is stated as a chatbot result, with the line that the test was not of a human messenger. |
| B6 | S | applied | cards identity-leadership-model and source-credibility, Evidence; notes steffens-2021, barreto-2017, coppock-2020 | "Small to modest" is gone. Each size has its source. Departure from the attacker: "moderate to large" is the rating of the first pool only (coefficient not verified); the second pool gives r = .60 in surveys and r = .35 in experiments. The two count as one source and measure ratings of leaders. |
| B7 | S | applied | card simple-versus-complex-contagion (Boundary conditions, grade paragraph, How it fails) | Limit on clustered seeding added to the Expected size cell. |
| B8 | S | applied | notes ye-2021 and mlakar-2026, Key findings; frontier/review.md section 6 | 16 of 20 groups; 3 of the 7 two-bot groups did not hold; 37 of 56 and 28 of 56 by arm. Twin at link 4 fixed under A7. |
| B9 | S | applied | note lewandowsky-2019-science-by-social-media, Method and Key findings | The 16 points are the gap between agreeing and opposing threads, with no group that saw no comments. |
| B10 | S | applied | note velez-2026-stealth-ai-persuasion, pilot bullet | Earlier nine-day pilot on another issue, people paid to discuss it; 0.168 while live, 0.101 three weeks later, about 0.03 and not significant about nine weeks after removal. |
| advisory | - | applied | cards policing-legitimacy and riot-escalation, Evidence; note stott-2008-tackling-hooliganism | The policing row now names the observational field study by the approach's designers (Euro 2004, no random assignment). Written without "the one", since the cards hold other field accounts from the same network. |
| advisory | - | no action | - | The loose line in `work/redteam-r1-F1.md` is not in my file. |

### Absence and thinness lines written or touched in this pass

- "The one held test of unanimity in a line-judgment task by a lab other than Asch's": grep of `library/` for unanim, 16 notes; the others are meta-analyses of the Asch task, voting studies, or payoff tasks. Holds.
- "Who moved first inside the crowd is not established" (three cases): each case's own searched line.
- "the only relay the sources report" (justine-sacco-2013): the case's own line, with its search.
- "none gives a rate" (four emergency studies): the collective-resilience card and the four notes (no percentages in the abstracts read).
- "one experiment from one lab" (clustered seeding): the simple-versus-complex-contagion card, grade paragraph, tried by its skeptic today against centola-2018, lee-2025 and alexander-2022.
- "no group that saw no comments": the Lewandowsky note, Method.

### Checks after the fixes

- `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s), 0 warning(s)`.
- `python3 tools/wording_check.py --offline --cross --paths synthesis/unified-model.md`: 0 prose hits, 0 long quotes (21 source texts in the offline index).
- Own script: 428 link occurrences, 279 distinct, none missing; 93 linked source notes, all `verified: true` with status `verified`; all 34 linked cases `verified`; every grade word after a link equals the linked file's grade.

### Twins for other owners (not edited here)

- Theorist, `map/4-collective-dynamics/thresholds-tipping/threshold-models.md:37`: "payoffs set by the experimenters"; the andreoni-2021 note says further treatments let participants set the cost of nonconformity themselves (A6).
- Modeler, `methods/simulation.md:89`: "a laboratory where the experimenters set the payoffs", same fact.
- Theorist, `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md:70`: "Three outside quantitative studies"; the riot-escalation card also holds onursal-2026-arrests-delay-protest and demirel-pegg-2018-gezi-escalation. The card does point to riot-escalation for arrests, so this is a count, not a missing study (A3).
- Skeptic (ledger), `ledger/claims/conformity-under-ambiguity-and-unanimity.md`, unanimity paragraph: names Mori alone while the ambiguity paragraph holds Morgan's agreement result (A2).
- Analyst, `cases/digital/ira-troll-farm-2016.md`: the propaganda and social-proof paragraphs can be read as in tension on whether attitudes were tested (A13).
- No twin found in `mind/`, `exams/`, `applications/` or `frontier/` for: the unscoped 37 of 56 (the exam answer and the review give both arms), the 16-point line (the hypothesis file, the synthetic-consensus card and the review give the comparison), the first-mover cells, "Small to modest", the shorter-pilot line.

### Not settled

- The Mellon article text (weather instruments) is still unopened: the publisher page returned 403, as the madestam note records. Not worked around.
- The Greenwood 2019 crash rate and the Goetzmann 2026 full text remain unread; section 6 gives directions only.
- Outside pages: none opened in this pass. Every number added was read in its `verified: true` note or its case today.
