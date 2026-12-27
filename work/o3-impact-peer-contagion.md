# O3 impact: peer-contagion

Skeptic, read-only, 2026-12-27. Brief: `work/brief-o3-impact.md`. No file other than this one was edited.

## Notes

Four new signed notes, all `verified: true`, `status: verified`, `evidence_type: primary-study`, no `independence_group`, no shared author with each other or with any held note on network contagion.

| slug | design | sample | direction | read from |
|---|---|---|---|---|
| `eisenberg-2013-roommate-mental-health-contagion` | assigned roommates, two US universities, baseline to follow-up about 7 months | 1,641 (33% of 4,971 eligible) | happiness: none (-0.020, SE 0.028, upper 95% bound 0.04). Depression 0.012 (p = 0.71, upper bound 0.07). Anxiety 0.053 (p = 0.05; 0.15 after correction for three tests). Men's depression 0.088 (p = 0.03), exploratory. The overall null of no mental health contagion is not rejected. | full author manuscript, PMC4381550 |
| `yakusheva-2011-freshman-15-peer-effects` | assigned roommates, one private US Midwestern university, women | not in the abstract | negative: a heavier roommate went with a smaller gain. No number read. | abstract only (PubMed) |
| `frijters-2019-roommate-health-outcomes` | random room allotment, one all-male college in Kolkata, measured weight | 214 | negative: weight -0.113 (SE 0.049, 5%), BMI -0.124 (SE 0.060, 5%), obesity -0.219 (SE 0.110, 10%), overweight -0.081 (not significant) | accepted manuscript (LSE eprint 104117); printed tables not opened |
| `van-woerden-2020-roommate-bmi` | assigned roommates, one public US university, measured BMI, four waves | 104 in 52 rooms, 81% women | positive: roommate BMI by time 0.06 (95% CI 0.02 to 0.10, p = 0.007) on the path from late autumn to late spring. Floormates -0.01 (95% CI -0.04 to 0.03). | full text, PMC7685435 |

What I re-opened today, to test the librarian's five leads before ruling:

- Eisenberg full text (PMC BioC). Table II, the note under it, Results and Discussion carry every figure above, the upper bounds 0.04 and 0.07 set beside Framingham's 0.25 and 1.18, the failure to reject the overall null, and the authors' statement that the result is not a direct refutation of Framingham. Lead 3 and lead 4: confirmed.
- van Woerden full text (PMC BioC). Roommates no more alike than floormates on Pell Grant status (P = 0.576), weight status (P = 0.460) or baseline BMI (P = 0.060), but more alike in race or ethnicity (P = 0.048). The Discussion says not all roommates may have been assigned at random and that students could contact each other before term. 81% women, 73% named the roommate as a friend. Lead 5: confirmed.
- Frijters record and abstract (Crossref) and the accepted manuscript PDF (LSE). Table 3 with controls: -0.113 two stars, -0.124 two stars, -0.219 one star, 214 observations. The abstract's first sentence is the no-significant-effect line; its second says an obese roommate lowers the others' chance of obesity. Lead 1: confirmed.
- Yakusheva, Kapinos and Eisenberg 2014 (doi 10.3368/jhr.49.1.234), abstract at OpenAlex: 751 men and 845 women; peer influence on weight gain among women, little among men; women influenced only by roommates thinner than themselves, better off and more sexually experienced. The abstract gives no sign. van Woerden's Discussion says its own result for women agrees with it. Lead 2: confirmed. The paper has no note and is not among the 14, so it carries no weight.

Units for the claim after the notes (author rule, DECISIONS 2026-12-27): for, 3 (the Framingham pair as one unit, VanderWeele, van Woerden); against, 7 (Shalizi, the two Cohen-Cole notes as one unit, Lyons, Aral 2009, Yakusheva 2011, Frijters, Eisenberg). Before: 2 and 4. Eisenberg 2013 and Yakusheva 2011 share no author; Eisenberg is third author of the 2014 weight paper only, which has no note.

Outside finds that stay outside (no note, no weight, not among the 14): Lim and Meer 2017 (10.3386/w23901), Yakusheva 2014 (10.3368/jhr.49.1.234), Luo and Pan 2020 (10.1080/00036846.2020.1791312), Quinn 2023 (10.1371/journal.pone.0286709), Datar and Nicosia 2018, Trogdon 2008, and the systematic review by Müller, Fallucchi and Suhrcke 2024 (10.1016/j.ehb.2024.101354, record only).

## Affected files

### ledger/claims/network-contagion-of-obesity-and-happiness.md  (owner: skeptic; second key: librarian)

The only file that names the four papers. Ten body lines change. The grade does not (see rulings).

- L6 `supporting`: add `van-woerden-2020-roommate-bmi`. The claim's own up-trigger (L47) treats a roommate assignment study of weight as a direct test, so the note belongs in the list, with the tie caveat in the body.
- L7 `opposing`: add `yakusheva-2011-freshman-15-peer-effects`, `frijters-2019-roommate-health-outcomes`, `eisenberg-2013-roommate-mental-health-contagion`.
- L12-13 `grade_history`: add a row dated 2026-12-27, grade contested, reason: graded again after the four roommate notes; one held assignment study for weight in favour, two against, one for happiness against; neither trigger met; grade unchanged; no split.
- L26: now says the only independent support held for the two estimates is VanderWeele. Still true for the two Framingham estimates. Must add that for weight one held assignment study on a neighbouring tie points the same way ([[van-woerden-2020-roommate-bmi]]) and two point the other way.
- L28, first sentence: now says better designs held in the library cover neighbouring outcomes only. False today. Four held notes use assignment on the two outcomes themselves, on a neighbouring tie. Must say so.
- L28, last sentence: now says the one held study of felt emotion between people in contact is a 41-person diary. False today. [[eisenberg-2013-roommate-mental-health-contagion]] is held: 1,641 assigned roommates, self-reported happiness, depression and anxiety screens. Must name both and say which is which (diary: momentary, correlational; roommates: assigned, mood over about seven months).
- L32: now says no replication in favour that has a library note, no meta-analysis, with a search list that includes roommate and peer effect. The search now returns four notes. Must say: four roommate notes are held; none is typed replication, meta-analysis or large-preregistered; van Woerden repeats a design, not a named result, and is typed primary-study. Still no meta-analysis in the library. A systematic review of peer effects on young people's weight-related behaviour exists outside it (Müller, Fallucchi and Suhrcke 2024, record only, nothing taken from it; from the Yakusheva note). Re-date the search.
- L34: now says none of the assignment studies has a note, so none carries weight, and that abstracts were opened. False today for four of five. Must say: four have notes and are in the lists; Lim and Meer 2017 has no note and carries no weight.
- L36, van Woerden: add the link. "Placed with roommates at random" is the authors' term. The note says: students who named no roommate were matched after a short habits survey, in principle to someone with similar answers; they could contact each other before term; roommates were more alike in race or ethnicity than floormates (P = 0.048; baseline BMI P = 0.060). 104 students in 52 rooms, 81% women, staff-measured. Effect: roommate BMI by time 0.06 (95% CI 0.02 to 0.10) on the BMI path from late autumn to late spring; autumn alone 0.04 (95% CI 0.00 to 0.08, not significant); men 0.05 (95% CI -0.06 to 0.17, n = 20); floormates -0.01 (95% CI -0.04 to 0.03). Several models, no correction for multiple tests, no preregistration mentioned. Must say "assigned by the university" and carry the caveat. Lim and Meer stays as an outside find.
- L37, Yakusheva: add the link. Must say abstract only: women, one private Midwestern university, a heavier roommate went with a smaller gain, no sample size and no number read. Must add that the same first author's larger 2014 study (751 men, 845 women, no note, abstract at OpenAlex) reports peer influence on weight gain among women and little among men, and that van Woerden reads it as agreeing with its own positive result for women. So the 2011 result is not that author's last word. No weight for the 2014 paper.
- L37, Frijters: add the link. Now says the Kolkata college showed no significant roommate effect on weight gain. That is the abstract's first sentence only. The note says: 214 men; accepted manuscript Table 3 gives -0.113 kg per kg of roommates' admission weight (SE 0.049, 5% level), -0.124 for BMI (SE 0.060, 5%), -0.219 for obesity (SE 0.110, 10%), -0.081 for overweight (not significant); roommate obesity indicator mean 0.02; printed tables not opened. Must say: no positive spread and a weak negative link, not a clean null.
- L38, Eisenberg: add the link. Now says no evidence that happiness spreads, and modest evidence for anxiety and depression. The second half is the abstract's wording and is too strong against the full text. Must say: happiness -0.020 (SE 0.028, p = 0.48); anxiety 0.053 (p = 0.05, and 0.15 after the authors' correction for three tests); depression 0.012 (p = 0.71) overall, 0.088 (p = 0.03) for men only, which the authors call exploratory; the overall null of no mental health contagion is not rejected; 1,641 students, 33% of those eligible.
- L40: now says assigned roommates and classmates are not chosen friends. Keep. Add from the notes: about half of the assigned roommates became close friends (Eisenberg), 73% named the roommate as a friend (van Woerden), and roommates with similar baseline mental health were more likely to grow close (Eisenberg), which is selection inside an assigned tie.
- L47 (up-trigger): now says two such studies are named and two point the other way. Must say what is held: one in favour (van Woerden), two against (Yakusheva 2011, Frijters); the second in favour (Lim and Meer) has no note. Replication by a second team is not met inside the library.
- L52 (down-trigger): now says the happiness intervals were not read. False today. Must say: upper end of the 95% interval 0.04 score points per roommate point on a 0 to 9 scale (depression 0.07); the authors set 0.04 beside Framingham's 0.25, which is a rise in probability and so on a different scale; they say the result is not a direct refutation. One of the two studies the trigger asks for is held. For weight the trigger is not met either: two held studies have a negative sign, one of them with no interval read, and one held study is positive.
- L54 (next step): now says write the notes, grade again, split if the halves diverge. Done. Must record the ruling (contested, no split) and the new next steps: the Yakusheva 2011 full text (sample size, interval); a second assignment study of happiness; Yakusheva 2014 and Lim and Meer 2017 need owner approval for notes.
- L19-20: record blocks stay as history. Add a new block for this change. Status drops to draft until the librarian countersigns.

### map/4-collective-dynamics/networks/homophily.md  (owner: theorist)

- L7 `sources`: add the slugs the body then cites (all four if the Real example names them).
- L79 Real example: the obesity dispute ends at the sensitivity analysis and the authors' 2013 concession. Thinner than the library: it does not say that the test the card itself asks for (diagnostic question 4, assignment of peers) has been run. Must add, after the robustness sentence: three held roommate studies of weight disagree in sign. [[van-woerden-2020-roommate-bmi]]: 104 students, 0.06 (95% CI 0.02 to 0.10), heavier roommate, more gain. [[yakusheva-2011-freshman-15-peer-effects]]: women, heavier roommate, less gain (abstract only). [[frijters-2019-roommate-health-outcomes]]: 214 men in India, -0.113 (SE 0.049). The closing sentence, that the cause is not settled, stays.
- Evidence (after L63) or Rival explanations L74-75: add [[eisenberg-2013-roommate-mental-health-contagion]] as measured selection inside an assigned tie: among assigned roommates, those with similar baseline mental health were more likely to become close. This fits mechanism step 2 (a tilt within the people one can meet).
- L96 diagnostic question 4, or Boundary conditions: add the caution from van Woerden. "Assigned" roommates were matched on a habits survey and were more alike in race or ethnicity than floormates (P = 0.048). Ask how the assignment was made.
- L64 grade paragraph: holds. None of the four is a replication, meta-analysis or large preregistered study of homophily.

### map/1-foundations-history/classical-crowd-theory/mcdougall-group-emotion.md  (owner: theorist)

- L7 `sources`: add `eisenberg-2013-roommate-mental-health-contagion`.
- L45: now says the most direct held test of transfer between people is the diary study. Stale. Two held tests exist and they differ in kind.
- L50: now says the most direct held test of transfer between people in daily contact is the 41-person diary. The superlative no longer holds: the diary is correlational, and the library now holds a test with assigned contact. Must say: with 1,641 assigned roommates over about seven months, happiness did not pass (-0.020, SE 0.028, upper 95% bound 0.04), anxiety passed weakly (0.053, p = 0.05; 0.15 after correction), depression among men only (exploratory), and the overall null is not rejected. Limits to state: self-report screens at two points, lasting mood and not emotion in the moment, a shared room and not a crowd.
- L50, last two sentences (Fowler 2008 at longer range): add that the one held assignment test of that result, on roommates, found no spread of happiness, and that its authors do not call it a refutation.
- L64 (Selection, not influence): may cite the same note for selection inside an assigned tie. Optional.
- Grade paragraph and label: no change.

### map/3-emotion-identity/emotional-contagion/emotional-contagion-appraisal.md  (owner: theorist)

Thin, not false. Low priority.

- L7 `sources`: add `eisenberg-2013-roommate-mental-health-contagion` if cited.
- L49-51 Best counter-evidence: the diary's anxiety link is the card's only direct evidence of transfer, and L55-56 name shared events and selection as the threats. The library now holds the one study that removes selection by assignment: anxiety 0.053 per roommate point (p = 0.05; 0.15 after correction for three tests), happiness none. Must add one bullet with those figures and the limits: no appraisals measured, months and not a decision moment.
- L56 (Selection, not influence): Eisenberg's closeness finding is held evidence for this rival.
- L47 grade paragraph: holds as written (it speaks of this route; the new note does not test the route).

### map/3-emotion-identity/emotional-contagion/emotional-contagion-mimicry.md  (owner: theorist)

Thin, not false. Low priority.

- L7 `sources`: add the slug if cited.
- L57: says the strong studies test feedback inside one person, not transfer between people. True of those studies. The outcome of the chain (step 5, L41: moods converge among people in contact) now has a held test with assigned contact: no convergence in happiness between roommates over about seven months (upper 95% bound 0.04), weak for anxiety. Must add one bullet under Best counter-evidence (L59-64), stating that mimicry was not measured and that the measure is lasting mood, not emotion in the moment.
- Grade: no change.

### library/bench/christakis-2007-spread-obesity.md  (owner: librarian)

- L40-50 Replication and critique: lists the critiques and one outside quasi-experiment (L49). It names no assignment study. Add a bullet linking the three held roommate tests of weight, with sign and size as in the notes, and the line that they test a different tie and are not replications.
- L49: "points the other way" stays for Datar and Nicosia; the held roommate studies are mixed and should stand beside it.
- L56 dependents line names topics, not files (class W42, already on the HANDOFF list).

### library/bench/fowler-2008-spread-happiness.md  (owner: librarian)

- L49 Replication and critique: the only experimental work named is the Facebook feed study. Add [[eisenberg-2013-roommate-mental-health-contagion]]: an assignment-based test of this result on a different tie; happiness -0.020 (SE 0.028), upper bound 0.04; the authors set it beside this paper's 0.25 on a different scale and say it is not a direct refutation.
- L52: "single-cohort observational claim" stays true of the paper.

### library/bench/shalizi-2011-homophily-contagion.md  (owner: librarian)

- L39: says experiments avoid the problem and names three that randomize exposure to other behaviours. Thinner than the library: for the two outcomes this critique names, assignment studies are now held. Add the four links with one clause each on what they found.

### library/bench/christakis-2013-social-contagion-theory.md  (owner: librarian)

- L39, last sentence: says experimental evidence of spread exists elsewhere but is not evidence about obesity or happiness in friendship networks. Still true of chosen friends. Add that assignment evidence on weight and happiness between roommates is now held, with mixed signs for weight and none for happiness.

### The four new notes  (owner: librarian, after N3)

`library/bench/eisenberg-2013-roommate-mental-health-contagion.md` L67, `library/bench/yakusheva-2011-freshman-15-peer-effects.md` L61, `library/bench/frijters-2019-roommate-health-outcomes.md` L67, `library/frontier-2020s/van-woerden-2020-roommate-bmi.md` L64: each says "None yet" and "named without a link in" the claim. Both halves go stale the moment the owners link the notes. Regenerate the dependents line from the links after N3 (DECISIONS 2026-12-27, generated list). The "What it changes in the map" lead in the Frijters note (L64, split only if the owners judge the halves to differ) is answered by the ruling below; it may stay as written.

## Grade rulings

No grade moves. Six grades examined.

1. **`network-contagion-of-obesity-and-happiness` (claim): contested stays.** Not solid: three supporting units, none a replication, meta-analysis or large preregistered study, and the claim's own up-trigger (an assignment study replicated by a second team) is not met inside the library, with two held assignment studies of weight pointing the other way. Not dead: for weight the held assignment studies disagree in sign; for happiness one assignment study on a neighbouring tie finds none, the claim's own trigger asks for two, and the authors of that one say it does not refute the original.
2. **Obesity half, taken alone: contested.** Real evidence on both sides, now including assigned designs on both sides (van Woerden for; Yakusheva 2011 and Frijters against). The negative studies do not show absence of influence: both report a peer effect with the opposite sign.
3. **Happiness half, taken alone: contested, at the low end.** Support is one observational cohort whose independent sensitivity check calls it less robust; that is a single famous study without independent confirmation, which the rules cap at contested. It is not dead by the rules: Eisenberg is not a replication (other tie, other measure, seven months, 33% of those eligible), it is one study where the trigger asks for two, and the same study finds weak anxiety spread.
4. **Split: ruled out.** The halves differ in direction of evidence but not in grade, and the brief and DECISIONS 2026-12-13 call for a split when a narrow statement earns a different grade. Two claims with the same grade would add a file and no information. The claim body must state the two halves separately, as rulings 2 and 3 do. The split triggers on a second independent assignment study of felt happiness with a narrow interval (then the happiness half goes to dead as a new claim linked to the parent).
5. **`homophily` (card): contested stays.** None of the four notes is a replication, meta-analysis or large preregistered study of homophily; Eisenberg adds one measured case of selection inside an assigned tie. The card and the claim do not contradict each other.
6. **`mcdougall-group-emotion`, `emotional-contagion-appraisal`, `emotional-contagion-mimicry` (cards): contested stays for all three.** Eisenberg adds counter-evidence on lasting mood between two or three people in a room; it does not test a crowd, emotion in the moment, or either route. The dead parts of the McDougall claim are unchanged.

`ledger/changelog.md`: no row is owed, since no grade changes. The claim's `grade_history` gets a dated "grade unchanged" row, as other claims do.

## New claims (splits)

None. Slugs were not reserved. A check for `happiness-spreads-through-friendship-networks` and `obesity-spreads-through-friendship-networks` found neither in use, should the split trigger later.

## R6 leads

- `methods/evidence-literacy.md:93`: says what separates influence from homophily is random assignment of exposure or of peers. For the worked case that test is now held four times. Add what assignment of peers found (weight: one positive, two negative sign; happiness: none) and two cautions the notes give: an "assigned" roommate can be a matched one (van Woerden, P = 0.048 on race or ethnicity), and selection re-enters inside an assigned tie (Eisenberg, closeness).
- `methods/evidence-literacy.md:40-42`: the ladder gives the Framingham study as the observational example. Optional: pair it with one of the roommate notes as the natural experiment on the same question.
- `methods/networks.md:107`: says the fix is assignment. Add that the fix has been applied to the worked case, with the result above, and that the claim stays contested.
- `exams/exam-evidence-and-dead-claims.md:269` (Q94 model answer): ends with the designs that would separate the rivals and the line that the critiques do not show spread is absent. Thinner than the library. A full answer now adds that assigned-roommate studies exist, that the three on weight disagree in sign, and that the tie is not chosen friendship. Links to the three weight notes.
- `mind/04-rival-explanations.md:61-63` (Selection, Test and What kills it): the rule "randomised exposure still produces adoption" can now be shown on the worked case with a split verdict. L65: "it is the reason the claim is contested" stays true but is no longer the whole reason; the held assignment tests also disagree.
- `synthesis/unified-model.md:83` (Networks, Predicts): says that with exposure assigned at random, adoption follows ties. True of the adoption experiments cited. For states and not acts (weight, mood), assigned ties gave mixed signs and a null. Scope the prediction to adoption, or name the exception.
- `synthesis/unified-model.md:29` and `:91` (Emotion): the bracket for `emotional-contagion-appraisal` reads one small diary study and one review. If the theorist adds the Eisenberg bullet to the card, the bracket should follow the card.
- `mind/03-mechanism-selector.md:87`, `mind/07-failure-modes.md:76`, `mind/playbooks/seed-adoption-of-a-costly-behaviour.md:71`, `mind/playbooks/tell-herding-from-common-information.md:48`, `synthesis/unified-model.md:81`, `methods/evidence-literacy.md:52`: each gives the claim as contested. The label and the reason hold. No change.

## Checked and not affected

- `map/1-foundations-history/classical-crowd-theory/tarde-imitation.md`: L45, L49 and L58 are about copying of acts and adoption; weight and mood are outside its claim. L55 gives the claim as contested, which holds. Carryback lists Eisenberg at score 4 by the back route only.
- `map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md`, `ledger/claims/emotional-contagion-through-feeds.md`, `cases/digital/facebook-emotional-contagion-2014.md`: about feeds and post wording. Their search lists are scoped to named sources and none should include a roommate study.
- `map/3-emotion-identity/collective-emotion/collective-euphoria.md:53`: the absence line (no held study measures shared joy and then a change in collective behaviour; search terms include happiness) still holds. Eisenberg measures happiness and no collective behaviour.
- `map/4-collective-dynamics/thresholds-tipping/threshold-models.md`, `map/4-collective-dynamics/diffusion/diffusion-of-innovations.md`, `map/4-collective-dynamics/diffusion/bass-diffusion-model.md`, `map/4-collective-dynamics/networks/small-world-networks.md`, `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md`, `map/5-judgment-uncertainty/forecasting-mimesis/mimetic-desire.md`, `map/8-movements-physical-crowds/mobilization/networked-protest.md`, `ledger/claims/complex-contagion.md`, `ledger/claims/social-media-lowers-protest-coordination-costs.md`, `cases/digital/ira-troll-farm-2016.md`, `cases/movements/freedom-summer-1964.md`: carryback lists the new notes at score 3 or 4 for all of them. Every one of these leads comes from the Independence line of the new notes, which names Shalizi 2011, Aral 2009 or Aral 2017. The lines in these files that cite those three were read: each is a general selection-against-influence caveat or a point about counting contacts. None speaks of weight, mood or roommates, and none is false or stale.
- `library/bench/cohen-cole-2008-obesity-contagious.md`, `library/bench/cohen-cole-2008-implausible-network-effects.md`, `library/bench/lyons-2011-evidence-poor-medicine.md`, `library/bench/vanderweele-2011-sensitivity-contagion.md`, `library/bench/aral-2009-influence-homophily.md`, `library/bench/aral-2017-exercise-contagion.md`, `library/bench/parkinson-2009-affecting-others.md`, `library/bench/kramer-2014-facebook-emotional-contagion.md`, `library/bench/kim-2015-network-targeting-trial.md`: no absence or thinness line on assignment studies of weight or mood. The VanderWeele note's map line (two halves, both contested) agrees with the rulings. The Frijters note already records that its manuscript misnames the data of the Cohen-Cole rerun.
- `applications/marketing/crowd-patterns-in-marketing.md:102,156`, `applications/sales/crowd-patterns-in-sales.md:96,130,157,179`, `applications/trading/crowd-patterns-in-markets.md:92`: rows that link `homophily`. Labels hold (contested). The advice to claim a peer effect only under randomized exposure agrees with the notes.
- `frontier/`: no theme file, hypothesis file or `review.md` line covers peer effects on weight or mood between people in contact (grep for roommate, peer effect, peer influence, obesity, happiness spread). The van Woerden note is tier frontier and is cited by no frontier file; nothing there is made false by it.
- `cases/`: no case rests on the four papers or on the Framingham studies.
- Generated files (`ledger/LEDGER.md` L51 counts 3 and 5, `library/BIBLIOGRAPHY.md`): the orchestrator rebuilds them; the counts become 4 and 8.

## Could not verify

- Yakusheva 2011: full text not opened by anyone (two copies answered 403). Sample size, coefficient and interval are unknown. Its weight in the claim is low for that reason.
- Frijters: the publisher's printed tables were not opened. The figures are from the accepted manuscript.
- Yakusheva 2014: the abstract does not state the sign for women; the positive reading is van Woerden's.
