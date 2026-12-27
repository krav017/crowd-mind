# O3 apply: peer-contagion, theorist (owner part)

Date: 2026-12-27. Brief: `work/brief-o3-apply.md`. Worklist: `work/o3-impact-peer-contagion.md`. No grade moved. All four cards changed and are `status: draft`, `reviewer_agent:` empty, one `o3_p8` record each. They wait for the skeptic.

## What was opened

- The four notes, read whole: `eisenberg-2013-roommate-mental-health-contagion`, `yakusheva-2011-freshman-15-peer-effects`, `frijters-2019-roommate-health-outcomes`, `van-woerden-2020-roommate-bmi`. All `verified: true`.
- Full texts for the strong sentences, through the PMC BioC interface today: Eisenberg (PMC4381550) and van Woerden (PMC7685435). Checked on the page: Table II figures, the two interval bounds (0.04, 0.07), the overall null, "exploratory" for subgroups, about half of roommates became close friends, similar baseline mental health and closeness ("somewhat more likely"), the not-a-direct-refutation sentence; for van Woerden the habits survey, 104 students in 52 rooms, 73% naming the roommate as a friend, P = 0.060 for baseline BMI. Yakusheva 2011 stays abstract only (said so in the card). Frijters figures are from the note (accepted manuscript; said so in the card).
- The sibling claim `ledger/claims/network-contagion-of-obesity-and-happiness.md` as it stands after the skeptic's update.
- `tools/carryback.py --unit <slug> --min-score 3` for all four cards. The four roommate notes surface for `homophily` (scores 6 to 8) and Eisenberg for `mcdougall-group-emotion` (score 8). Other candidates belong to other topics and were left alone.

## Per file

### map/4-collective-dynamics/networks/homophily.md (changed)

- `sources`: the four slugs added. All four are cited in the body.
- Real example, after the robustness sentence: the assignment test has been run on roommates and the three held weight studies disagree in sign. van Woerden from Method and Key findings (104 students, 52 rooms, staff-measured, 0.06, 95% CI 0.02 to 0.10, late autumn to late spring; partly matched assignment flagged). Yakusheva from Key findings (women, one private university, heavier roommate, smaller gain; "abstract only, no sample size or number read"). Frijters from Key findings (214 men, Kolkata, -0.113 kg per kg, SE 0.049; accepted manuscript; the abstract's no-significant-effect wording named, and the reading "no positive spread and a weak negative link"). One sentence says roommates are an assigned tie, not chosen friends, and none is a replication of the cohort result (each note's Replication and critique).
- Real example, ledger sentence: now gives both reasons the claim is contested (the cohort method cannot separate spread from selection; the assignment studies disagree). The closing two sentences stay.
- Evidence, new bullet before Grade: Eisenberg as a measured case of selection inside an assigned tie (Key findings, last-but-two bullet; hedge "somewhat more likely" from the full text, Results). States that mental health is self-reported and that no size was read for the closeness result.
- Rival explanations: "Influence, not selection" gains a pointer to the assignment tests and their mixed signs; "Selection, not influence" gains the Eisenberg closeness finding.
- Diagnostic question 4: ask how peers were assigned (van Woerden: the authors call it random; students who named no roommate were matched, in principle, on a short habits survey; roommates more alike in race or ethnicity than floormates, P = 0.048), and which assigned pairs grew close.
- Grade paragraph (old L64): untouched. Tried by grep over `library/`: none of the four notes is typed replication, meta-analysis or large-preregistered, and none is a test of homophily.

### map/1-foundations-history/classical-crowd-theory/mcdougall-group-emotion.md (changed)

- `sources`: Eisenberg added.
- Boundary conditions (old L45): the "most direct held test" superlative is gone. The line now says that beside the Framingham cohort paper two held studies test whether a person's reported feeling follows that of someone in daily contact, and that they differ in kind. Search list added (library/ for roommate, dyad, spouse, co-worker, mood convergence, emotion transfer, emotional contagion, mood contagion; run today).
- Evidence (old L50), split into three bullets:
  1. The diary study, unchanged in content, now marked as emotion at the moment of a decision.
  2. Eisenberg from Method and Key findings: 1,641 students, two universities, 33% of those eligible, screens before arrival and about seven months later; happiness -0.020 (SE 0.028), upper end of the 95% interval 0.04 on a 0 to 9 scale; anxiety 0.053 (p = 0.05; 0.15 after correction for three tests); depression among men 0.088 (p = 0.03), exploratory; the overall null not rejected. Limits stated: self-report screens at two points, lasting mood and not emotion in the moment, a shared room and not a crowd, no test of induction by the sight of an expression.
  3. Fowler 2008 at longer range, now followed by: the one held assignment test of that result is the roommate study, on a different tie; no spread of happiness; its authors say it is not a direct refutation, with their three reasons.
- Rival explanations, Selection (optional bullet in the impact file, taken): selection inside an assigned tie, from Eisenberg.
- Grade label and claim sentence: untouched.

### map/3-emotion-identity/emotional-contagion/emotional-contagion-appraisal.md (changed)

- `sources`: Eisenberg added.
- Best counter-evidence, new third bullet: with partner choice removed, transfer is weak at most. Anxiety 0.053 per roommate point (p = 0.05; 0.15 after correction), happiness -0.020 (SE 0.028), overall null not rejected. Limits for this card: no appraisals measured, so it tests transfer and not the route; mood on screens months apart, not feeling at a decision.
- Rival explanations, Selection: the closeness finding added, with the caution that it is sorting on mood, not on judgments of an event.
- Grade paragraph (old L47): left as written, as the impact file rules. It speaks of this route; the grep for appraisal over `library/` still returns only the two Parkinson notes and the Hess theory paper as bearing on it.

### map/3-emotion-identity/emotional-contagion/emotional-contagion-mimicry.md (changed)

- `sources`: Eisenberg added.
- Best counter-evidence, new last bullet: the chain's outcome (step 5) has one held test with assigned contact; happiness -0.020 (SE 0.028), upper bound 0.04 on a 0 to 9 scale; anxiety 0.053 (p = 0.05; 0.15 after correction). States that mimicry was not measured, the measure is lasting mood, and a shared room is not a dense group.
- Grade paragraph: one sentence added that points to that bullet. The absence line (no verified study shows mimicry carrying emotion through a crowd) was tried by grep over `library/` for mimicry and facial feedback (8 notes) and holds.

## Bullets declined or altered

- None declined.
- One altered against the source. The impact file's ruling 6 speaks of "two or three people in a room". Table I of the Eisenberg manuscript (opened today) gives double 0.79, triple 0.17, quad 0.04. The cards say "two to four people sharing a room (79% in doubles)". The note carries the 79% figure; the quad share is from the opened table.
- Homophily, impact bullet for the Real example gives Frijters as "-0.113 (SE 0.049)" only. Written from the note, the card adds the unit (kg per kg of roommates' average admission weight), "accepted manuscript", and the abstract's different wording, since the note's map lead warns against reporting it as a plain non-significant result.

## Sibling check

Card `homophily` against the claim, as the claim stands now: same count (one held roommate study of weight in favour, two against), same figures, same "abstract only" for Yakusheva, same reading of Frijters, same caveat on the van Woerden assignment, same closeness finding. `mcdougall-group-emotion` against the claim: the same two held studies of felt emotion between people in contact, told apart the same way; the same Eisenberg figures and the same not-a-refutation line. No disagreement found.

## Twins for other owners (not in my task list)

Theorist-owned folders, but outside this task's file list, so not edited:

- `mind/04-rival-explanations.md:61-63`: the assignment test can now be shown on the worked case with a split verdict (weight: one held roommate study positive, two with a negative sign; happiness: none).
- `mind/04-rival-explanations.md:65`: homophily "is the reason" the network-contagion claim is contested. No longer the whole reason: the held assignment studies also disagree.
- `synthesis/unified-model.md:83`: "With exposure assigned at random, adoption follows ties." True for acts. For states (weight, mood) assigned roommate ties gave mixed signs and a null for happiness. Scope it to adoption or name the exception.
- `synthesis/unified-model.md:29` and `:91`: the bracket for `emotional-contagion-appraisal` (one small diary study and one review, same lab). The card's grade paragraph did not change, so the bracket still equals the card. No change needed.
- `exams/exam-evidence-and-dead-claims.md:269` (Q94 model answer): a full answer now adds that assigned-roommate studies exist, that the three on weight disagree in sign, and that the tie is not chosen friendship.

Other owners:

- `methods/evidence-literacy.md:93` (modeler): assignment of peers has been run on the worked case four times; add the result and two cautions (an "assigned" roommate can be a matched one, van Woerden P = 0.048; selection returns inside an assigned tie, Eisenberg).
- `methods/networks.md:107` (modeler): the fix (assignment) has been applied to the worked case; the claim stays contested.
- `library/bench/eisenberg-2013-roommate-mental-health-contagion.md:67` (librarian): "None yet" is stale. Cards that now cite it: `homophily`, `mcdougall-group-emotion`, `emotional-contagion-appraisal`, `emotional-contagion-mimicry`, plus the claim.
- `library/bench/yakusheva-2011-freshman-15-peer-effects.md:61`, `library/bench/frijters-2019-roommate-health-outcomes.md:67`, `library/frontier-2020s/van-woerden-2020-roommate-bmi.md:64` (librarian): "None yet" is stale. Card that now cites each: `homophily`, plus the claim.
- `work/o3-impact-peer-contagion.md:117` (skeptic, ruling 6): "two or three people in a room"; the source table has 4% in quad rooms. Wording only; the ruling is not affected.

## Changelog rows owed

None. No claim was edited by me and no grade moved.

## Could not verify / requests

- Yakusheva 2011 full text (sample size, coefficient, interval, how weight was recorded): still unread. Request to the librarian, as the claim's next steps already say.
- Frijters: publisher's printed tables not opened; card says "accepted manuscript".
- No missing source was needed for these four cards.

## Checks run

- `python3 tools/wording_check.py --offline --cross --paths <file>` on each of the four: 0 prose hits, 0 long quotes.
- Own 7-word run test of every added line against the Eisenberg and van Woerden full texts: 0 hits.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s)`. No file of another agent was failing at that moment.
- Frontmatter parses; every slug in `sources` is cited in its body; grade labels unchanged (all four contested).
