# O3 impact: nonviolence

Skeptic, read-only, 2026-12-27. Three new notes, all verified and skeptic-signed today:

- `library/frontier-2020s/dworschak-2023-civil-resistance-streetlight.md` (`replication`, no group, full text read)
- `library/frontier-2020s/crabtree-2026-peaceful-resistance-evidence.md` (`replication`, no group, abstract only)
- `library/frontier-2020s/chenoweth-2026-evidence-surprisingly-strong.md` (`critique`, group `navco`, abstract only)

## Notes

**What I opened today, myself.**

- Dworschak: Crossref record (Comparative Politics 55(4), 639-651, issued 2023-07-01, one author, `relation` empty; the first two tries answered 429, the third 200). OpenAlex record (abstract, not retracted, 19 citing works). The accepted manuscript from White Rose Research Online (eprint 196441, 34 PDF pages, dated 5 January 2023), converted to text. Read: pp. 2-13 whole, appendix A.1, A.2, A.3, A.4 figure captions, A.5 with Tables A.3, A.4 and A.5. Table 1 (p. 5) also rendered as an image and read by eye, because the text conversion drops the tick marks. Manuscript page = PDF page minus 1; appendix page A-1 = PDF page 18.
- Crabtree and Holbein: Crossref record of the main DOI (posted 2026-05-30, abstract) and of versions 1 and 4. Version 1 is dated 2026-05-05, titled "Is Peaceful Resistance Really Better?", authors Holbein then Crabtree. Full text not tried again: two agents got 403 today.
- Reply: both Crossref records (10.2139/ssrn.7357040 and 10.2139/ssrn.7357058), both abstracts. Created 73 seconds apart on 2026-08-28. Full text not tried again.

The three notes match these pages on every point this file uses.

**All nine librarian leads: confirmed.** Details under each file.

**Facts I read in the manuscript that the Dworschak note does not carry yet.** They bear on the grade ruling. The librarian adds them to the note first; the claim and cards cite the note, not this file.

- N1. Table 1 (p. 5), tick marks read by eye. Logged participants is a covariate in Models 1, 2, 3, 7 and 8. Target polity score is in Models 1, 7 and 8. Target capabilities is in Models 2, 7 and 8. Models 4, 5 and 6 run on all 323 campaigns and hold neither participation nor regime strength constant: Model 4 has the three campaign-goal markers, Model 5 continent fixed effects, Model 6 decade fixed effects. Observations: 141, 153, 163, 323, 323, 323, 134, 134. Replication row for nonviolence: 0.91 (0.49) one star, 0.52 (0.43), 0.43 (0.43), 1.09 (0.25) three stars, 1.26 (0.26) three stars, 1.08 (0.28) three stars, 0.96 (0.53) one star, 0.43 (0.68).
  So the five models with a weak or absent nonviolence effect are exactly the five that hold participation constant. The three models with three stars hold no regime-strength measure constant. The book's own table cannot separate the two. Only Table A.3 does (already in the note): regime strength in, participation out, 1.620 and 1.339.
- N2. Footnote 7 (p. 5): with the sample held equal across all eight models, the differences in significance stay the same.
- N3. p. 8: the book ran its own stress test (its p. 79 and web appendix). It recast half of the violent campaigns as failed nonviolent ones. Violence still did not come out ahead. Dworschak calls this a useful first step and notes it is a two-variable comparison with no covariates. This is the strongest point in the original team's favour and no held note states it.
- N4. Table A.1 (p. A-1): logged participants reproduces at 0.387 (standard error 0.123) in Model 7 and 0.520 (0.166) in Model 8, three stars in both. Participation is the firm predictor in the fullest models; the nonviolence marker is not.
- N5. Table A.4 (p. A-12), linear probability form with participation held constant: Model 7 gives 0.204 (0.101), two stars; Model 8 gives 0.116 (0.111), no star.
- N6. p. 7: Chenoweth answered Lehoucq in 2016. She granted that some cases were left out and said his inclusion criteria may have differed from the book's.
- N7. Appendix A.3 (p. A-4): the nonviolent list was drawn mainly from three qualitative works. One of them studies transitions from autocracy to democracy, so it selects on success. The violent list came from more systematic collections.
- N8. Appendix A.5 (p. A-9): why dropping participation is not clean. A large campaign may both win more often and be able to afford nonviolent means, so size can be a common cause, not only a path.

**Units for the claim `nonviolent-campaigns-succeed-more-often` after the changes below.**

- Validator rule. For: `navco` (stephan-2008, chenoweth-2011, chenoweth-2015, chenoweth-2026) and onken-2021: 2 units, unchanged. Against: lehoucq, anisin, kadivar, `navco` (chenoweth-2020-future, chenoweth-2023, pinckney-2016), dworschak, crabtree-2026: 6 units, was 4.
- Stricter human test. The original team stands on both sides. Dworschak used the book's own files. The preprint's abstract names no data; a replication of the book implies the same files. If so, the two are one line of evidence (`methods/evidence-literacy.md:65`). Anisin's recount extends the same list. Every count on either side comes from one dataset family.

**For the orchestrator (wrong kind for the affected list).**

- `PROGRESS.md:63` asks how the claim stands. Ruling below: stays `contested`, no split.
- `ledger/changelog.md`: no row. No grade moves.
- DECISIONS, one line wanted. The author rule of 2026-12-27 joins notes that use the same dataset. Dworschak (and probably the preprint) use the `navco` team's files. Joining them to `navco` would merge critics with the team they test. Proposed exception: an outside re-analysis is not joined to the group whose data it tests; two outside re-analyses of the same files are stated as one line in the text and not linked, because the preprint's data are not named on any opened page.
- Validator gap, for the modeler. `dworschak-2023` and `crabtree-2026` are typed `replication`. Both are same-data re-runs, and one is an abstract. A claim listing them as `supporting` would pass the solid rule by machine. No such claim exists and none is proposed here.
- `crabtree-2026` has no group and `crabtree-2015` has group `kern-west-german-tv`, so the validator does not join them. Correct: different question, different data, no file cites both.
- Generated files (`LEDGER.md`, `BIBLIOGRAPHY.md`, `INDEX.md`) follow from a rebuild.

## Affected files

### ledger/claims/nonviolent-campaigns-succeed-more-often.md  (owner: skeptic; librarian countersigns)

- L6 `supporting`: add `chenoweth-2026-evidence-surprisingly-strong`. Group `navco`; no unit added. It defends an advantage, not the ratio.
- L7 `opposing`: add `dworschak-2023-civil-resistance-streetlight` and `crabtree-2026-peaceful-resistance-evidence`.
- L19: now gives the ratio only from the publisher description. / The note: Figure 1 (p. 7) and Table A.2, the 134-campaign sample of Models 7 and 8: nonviolent 29 successes and 21 failures, violent 23 successes and 61 failures; 58% against 27% by the note's arithmetic. / Must add this count, attributed to `[[dworschak-2023-civil-resistance-streetlight]]`, and name the sample. The last sentence (no outside team built its own list and found the same lead) stays true: Dworschak used the team's files and tested no other dataset (appendix A.2).
- L24, Lehoucq bullet: "its abstract gives no counts" stays true. / The note: Dworschak relays the essay's count, 13 South American campaigns missing, 11 nonviolent, 3 of the 11 successful (p. 7). / Must add the count as relayed by Dworschak; Lehoucq's own text is unread. After N6 is in a note: the book's first author granted some omissions and questioned his inclusion criteria.
- L28: "None has a note of its own, only abstracts were read, and none carries weight on the grade". / False for all three since today. / Must go. Replace the three plain-text items with links. Weight: Dworschak full weight as a peer-reviewed re-analysis read in full; the preprint low weight (abstract only, unreviewed, four versions in 25 days, contested); the reply no weight as evidence for the ratio (original team, no new data in the abstract).
- L30, Dworschak: "reproduces the original result and finds it highly sensitive". / Lead 1 confirmed at Table 1, p. 5. / Must say, from the note:
  - Data: the book's Table 3.1, NAVCO 1.1, 323 campaigns from 1900 to 2006; Models 7 and 8 use 134.
  - Coefficients and standard errors of all eight models reproduce.
  - The marks do not all reproduce. Models 2, 3 and 8 are printed with three stars; the book's own files give 0.52 (0.43), 0.43 (0.43) and 0.43 (0.68), none significant at 10%. The book's footnote ties the stars to a joint test with logged participants. Nonviolence alone is significant in five of eight models.
  - Model 8, the fullest, shows no significant effect. Model 7 shows 0.96 (0.53), significant at 10% only.
  - Bootstrap of Model 7, 10,000 resamples, no cases added: 93.28% of coefficients positive, 15.96% at p < 0.05, 27.85% at p < 0.1; the 90% and 95% intervals include zero.
  - One simulated failed nonviolent campaign added to Model 7 puts most p-values above 0.1. The added cases are drawn from 28 real failed nonviolent campaigns that the book's analysis had dropped for missing covariates. No overlooked campaign is identified or coded.
  - Without the participation covariate: 1.620 (Model 7) and 1.339 (Model 8), significant in most simulations with up to 17 and up to 7 added failures. These are exposed to an unmeasured confounder (robustness values 14.5% and 4.6%).
  - Verdict (pp. 11-13): no robust statistical evidence that civil resistance beat violent resistance; at most no difference. He does not say that violence works better or that civil resistance fails.
  - Limits: same data, no new sample, simulated cases, not preregistered as far as the manuscript shows.
- L31, Crabtree and Holbein: content is right. / Must link the note and add: the abstract names no dataset, sample, model or estimate, and does not say whether missed cases or regime strength were added. Drop the inline DOI; "May 2026" may stay (version 1 on 2026-05-05, version 4 on 2026-05-30).
- L32, reply: content is right. / Must link the note and add two facts from it: the Crabtree and Holbein abstract does not say the odds are equal (equal odds is the reply's reading; the nearest published line is Dworschak's "at most no difference"); and the reply's abstract neither defends the regression table nor restates the ratio. The second SSRN record (lead 9) needs no line here once the note is linked; the note carries both DOIs.
- L34: Manekin and Mitts 2021 and Abbs and Gleditsch 2021 stay outside finds with no weight. They are not among the 14 approved papers. Reword the lead-in only ("Two more outside finds" now follows held notes).
- L36, "Why not dead: the raw gap over armed insurgency is reproduced by Dworschak". / Lead 2 confirmed. He reproduces the regression table. The raw counts are in his Figure 1. His conclusion is no robust statistical evidence. / Must say why it is not dead, in these terms:
  - The raw gap is in the book's own regression sample (58% against 27%) and in Anisin's recount (48% against 30% for fully violent campaigns).
  - The estimate is positive in all eight models and in 93.28% of bootstrap draws.
  - With regime strength held constant and participation not held constant, the lead stays significant (1.620, 1.339).
  - No held source shows equal odds or a violent lead. Both critics stop short of that in their own words.
  - "It is not peer reviewed" is true of the 2026 preprint only. Dworschak is peer reviewed.
  And why it is weaker than before: the adjusted lead cannot be told from zero once participation is also held constant, and the estimates without participation are open to confounding. Whether participation is the path by which nonviolence wins or a common cause of method and success is not settled by these data. After N1, N3 and N8 are in the note, cite them here.
- L42, "Dworschak finds the gap fragile, not gone" and "This is not met, but it is closer than before". / Lead 3 examined. Ruling in "Grade rulings" below: **Dworschak is not one of the two.** / Must say:
  - Scored against the trigger. Independent re-analysis: yes. Regime strength included: yes, Models 7 and 8 hold target polity score and target capabilities constant. Missed cases included: by simulation only. Gap vanishes: not shown. It becomes indistinguishable from zero only when participation is also held constant; without that covariate it stays (Table A.3). The author writes "at most" no difference.
  - Crabtree and Holbein cannot be scored: abstract only, no data named.
  - If the preprint uses the book's files, it and Dworschak are one line of evidence, not two.
  - What would meet the trigger: a re-analysis that adds real coded campaigns, or uses another campaign list, and finds no lead with regime strength held constant. Do not reword the trigger itself.
- L44: "Library notes ... should be added and checked before the next review". / Done today. / Delete. The second sentence becomes a rule in force: one peer-reviewed re-analysis, read in full, finds the ratio's statistical base not robust. The two-to-one figure may be quoted only as a count for a named sample, never as a base rate or an effect. Checked by grep: no card quotes it.
- Frontmatter: add a dated record of this re-examination (units 2 for, 6 against by the validator; one dataset family by the human test). No `grade_history` row, grade unchanged. Status falls to draft until the librarian countersigns.

### ledger/claims/the-3-5-percent-rule.md  (owner: skeptic; librarian countersigns)

- L26: "The Lehoucq note also records Dworschak 2023, which reproduces the 2011 result and then finds it fragile." / Stale and imprecise (lead 1). / Must link `[[dworschak-2023-civil-resistance-streetlight]]` and say: same dataset as the rule (NAVCO 1.1, 323 campaigns, 1900 to 2006; the rule's own note names it); coefficients reproduce; the nonviolent lead is not statistically robust; the nonviolence estimate changes a lot with whether participation is held constant (0.963 against 1.620 in Model 7); no test of a threshold. After N4 is in the note: logged participation itself reproduces at three stars in Models 7 and 8, which is outside confirmation, on the same data, of "wide participation goes with success" and nothing more.
- L26, caution for the owner: do not write that the streetlight argument explains the clean record above 3.5%. Dworschak never mentions the threshold (text search: no hit). His missing cases are campaigns that failed before they grew, so they would sit below the line.
- L28: "Outside find, no library note, no weight here." / False since today. / Must link `[[crabtree-2026-peaceful-resistance-evidence]]` and `[[chenoweth-2026-evidence-surprisingly-strong]]`, drop the two API URLs, keep "Neither abstract mentions a participation threshold" (confirmed in both reply abstracts and the preprint abstract today).
- L6, L7 lists: **no change.** None of the three notes tests or states a threshold. They are text links only, like onken-2021 and kadivar-2018 in this file.
- L32, "Independent lines": unchanged (1 team for; the team's later papers, Anisin and Lehoucq against).
- L30 search record: still holds; none of the three is a test of the threshold.
- Frontmatter: dated record; status to draft until countersigned.

### map/8-movements-physical-crowds/mobilization/political-opportunity.md  (owner: theorist)

- L7 `sources`: add `dworschak-2023-civil-resistance-streetlight`.
- L56, book bullet: "It is observational, and its coding is disputed." then Anisin, Onken, Lehoucq. / Thinner than the library: the one peer-reviewed re-run of the book's numbers is missing (carryback score 6). / Must add, from the note: an outside re-analysis reproduces the coefficients of all eight models and finds the nonviolent lead not statistically robust; the estimate depends on whether participation is held constant (0.963 with, 1.620 without, Model 7). The card uses the book for participation pulling officials away, so the second fact is the one that matters here. The two 2026 preprints are not needed in this card: abstracts only, nothing checkable for this model.
- L58: "No replication, meta-analysis or preregistered study is in the library." / Becomes false as worded once a note typed `replication` is in `sources`. / Must narrow: none of the opportunity model; the one replication cited re-runs the book's success regressions and cuts against them. The ceiling stays contested.

### map/4-collective-dynamics/thresholds-tipping/critical-mass.md  (owner: theorist)

- L7 `sources`: add `dworschak-2023-civil-resistance-streetlight`.
- L89: the bullet already carries the critiques of the parent dataset (Anisin, the Onken reply, falling success). / Thinner than the library (carryback score 6). / Must add one clause: a peer-reviewed re-analysis of the same dataset argues that failed nonviolent campaigns are under-recorded in it and tests no threshold. "The recoding has not been independently replicated" stays true: Dworschak re-runs the book, not Anisin's coding. After N4 is in the note, the in-topic fact is that logged peak participation is the firm predictor in the reproduced models, a graded size effect with no threshold.
- L83: "No held note on this question is typed as a replication, meta-analysis or large preregistered study." / Stays true for tipping, but a note typed `replication` joins `sources`. / Add a clause: the one replication in the list concerns campaign success regressions, not a threshold.

### frontier/frontier-movements-and-mobilization.md  (owner: theorist)

- L201, heading "The nonviolent advantage is smaller than first reported". / Dworschak does not show a smaller lead. He shows a lead that is not statistically firm. / Must read as less firm, or smaller or less firm. The item stays under Suspected.
- L201: "Three outside papers are recorded in the ... notes, from abstracts only; none has a note of its own or any weight here." / False since today (lead 8). / Must link the three notes. Dworschak was read in full; the two 2026 items as abstracts.
- L201: "Dworschak 2023 reproduces the original result and finds it very sensitive to variables, missed cases and resampling." / Lead 8 confirmed: wrong on the marks, and it omits the confounder test and the verdict. / Must say: coefficients reproduce, three of eight printed significance marks do not; not robust to one added failed nonviolent campaign, to resampling, or to an unmeasured confounder; verdict of no robust statistical evidence and at most no difference; same data, simulated cases.
- L201, preprint and reply sentences: right in substance. Add that the preprint was read as an abstract that names no data, and that equal odds is the reply's reading, not the preprint's wording.
- L180 scope line: grade labels unchanged, both claims keep their grades.
- L173 is a dated red-team record. Leave it.
- Frontmatter: new dated record; second key by the skeptic.

### frontier/review.md  (owner: theorist)

- L882: "a 2023 re-analysis and a 2026 exchange of preprints dispute the size, recorded in the [[chenoweth-2011-why-civil-resistance-works]] and [[lehoucq-2016-does-nonviolence-work]] notes, with no weight here". / Stale. / Must link the three notes directly and say the re-analysis disputes the statistical firmness, not only the size. "smaller than first reported" in the same clause follows the theme file's new heading. Label stays Suspected; ledger label stays contested.
- L948: no change.

### library/bench/chenoweth-2011-why-civil-resistance-works.md  (owner: librarian)

- L51: "Neither has a note here, and only the abstracts were read". / False. / Link both notes; Dworschak read in full.
- L51: "reproduces the main result, then finds it fragile". / Lead 4 confirmed. / Coefficients and standard errors of all eight models of Table 3.1 reproduce; three of eight printed three-star marks (Models 2, 3, 8) do not reproduce for nonviolence alone; the book's footnote ties them to a joint test with logged participants.
- L51: "dated 5 May 2026 in OpenAlex". / Confirmed: that is version 1, under another title, authors Holbein then Crabtree. The DOI's Crossref record carries 2026-05-30, version 4. / Drop the inline date and DOI in favour of the link, or write May 2026.
- L51, reply: link the note; drop the inline DOI.
- L46 Key findings: the note knows the book only from a publisher description. / The library now holds, through Dworschak: Table 3.1 has eight models on NAVCO 1.1, 323 campaigns, 134 in the two fullest; raw counts in that sample 29 of 50 against 23 of 84. / Add as reported by `[[dworschak-2023-civil-resistance-streetlight]]`, not as read in the book.
- L57 dependents line: re-run the grep after the owners link.

### library/bench/stephan-2008-why-civil-resistance-works.md  (owner: librarian)

- L43: "gets the main result again". / Lead 5 confirmed. Same correction on the marks.
- L43: "Both take aim at 'Why Civil Resistance Works' ..., the title this article shares with the 2011 book." / Dworschak's target is the book's Table 3.1 on NAVCO 1.1. The 2008 article is cited once, in his introduction (p. 2). The preprint's abstract names the book. / Must say both test the book; this article is touched because it shares the data.
- L43: "neither has a note here", the 5 May date and the inline DOIs: as above.
- L49 dependents line: re-run.

### library/bench/lehoucq-2016-does-nonviolence-work.md  (owner: librarian)

- L45: "abstract opened on OpenAlex, no note in the library yet" and "first reproduces the book's result". / Lead 6 confirmed. Same corrections; link the three notes; same date point.
- L35: "Full text not read, so his re-counts are not recorded here." / One count is now held second-hand. / Add, marked as relayed by Dworschak (p. 7) and not read in the essay: 13 South American campaigns missing, 11 nonviolent, 3 of the 11 successful. Dworschak cites the essay as 2015, its online date.
- L42 "No numbers are given in the abstract": stays true.
- L45, after N6 is in the Dworschak note: the book's first author answered this essay in 2016. No held note says so now.
- L51 dependents line: re-run.

### library/frontier-2020s/chenoweth-2023-role-of-violence.md  (owner: librarian)

- L44: "abstract opened on OpenAlex, no note in the library yet", "reproduces the original result", "neither has a note here", the 5 May date. / Lead 7 confirmed. Same corrections and links.
- L50 dependents line: re-run.

### library/frontier-2020s/anisin-2020-debunking-nonviolent-myths.md  (owner: librarian)

- L56: the section lists the Onken reply and Anisin's answer only. / Thinner than the library. / Add: Dworschak takes up the missing-cases point, cites this paper for it (pp. 6-7), and tests by simulation what added failed nonviolent campaigns do to the book's Model 7. It is not a replication of Anisin's coding. "His own coding has not been independently replicated" stays true.

### library/frontier-2020s/chenoweth-2020-three-point-five-rule.md  (owner: librarian)

- L43: "Data critiques of the parent dataset are in [[anisin-2020-debunking-nonviolent-myths]]." / Add `[[dworschak-2023-civil-resistance-streetlight]]`: same NAVCO 1.1, argues under-recording of failed nonviolent campaigns, no test of the threshold.

### library/frontier-2020s/chenoweth-2020-future-nonviolent-resistance.md  (owner: librarian)

- L42: "Critics such as [[anisin-2020-debunking-nonviolent-myths]] argue the earlier success rates were overstated to begin with." / Add the Dworschak link: recorded failures of nonviolent campaigns are probably too few, and the regression lead is not robust.

### library/frontier-2020s/dworschak-2023-civil-resistance-streetlight.md  (owner: librarian)

Nothing in it is wrong. Additions and lines that turn stale:

- Key findings: add N1 to N8 above, each with its page. N1 and N3 matter most.
- L43: "what fails is its firmness once covariates are held constant". / One-sided against Table A.3. / Say: once participation is held constant along with the other covariates.
- L66: "The regression-adjusted gap cannot be told apart from zero ... Models 7 and 8 already hold target capabilities and polity score constant." / Reads as if regime strength removes the lead. / Add: with the same regime-strength covariates and without participation the estimate is 1.620 and 1.339 and significant, though open to confounding.
- L66: "the owners should decide whether this one meets it". / Ruled 2026-12-27: it does not; reasons in the claim.
- L68: critical-mass will cite this note once the card is updated.
- L71: "None yet" and the list of files that name the study without a link. / Regenerate from the links after the owners finish.

### library/frontier-2020s/crabtree-2026-peaceful-resistance-evidence.md  (owner: librarian)

- L71: add the ruling: low weight, not scored against the claim's trigger, one line of evidence with Dworschak if it uses the book's files.
- L76: "None yet" and the unlinked list. / Regenerate.

### library/frontier-2020s/chenoweth-2026-evidence-surprisingly-strong.md  (owner: librarian)

- L61: add: listed under `supporting` in the claim, no unit added.
- L62, "A possible separate claim for the owners to consider" (democratization). / Ruled: not opened. No held note tests it, and the owner's rule allows no notes beyond the 14. It stays a named lead.
- L66: "None yet" and the unlinked list. / Regenerate.

## Grade rulings

**Claim `nonviolent-campaigns-succeed-more-often`: stays `contested`.** The supporting side is still one dataset and one team with no outside confirmation, so solid is out; the new peer-reviewed re-analysis shows the lead is unproven, not that it is absent, so dead is out. The estimate is positive in all eight models, the raw gap is in the sample, the lead stays significant with regime strength held constant when participation is not, and both critics decline to claim equal odds as a finding.

The claim's own down-to-dead trigger is **not met, and Dworschak is not one of the two.** He meets two of its four parts (independent, regime strength included), meets a third by simulation only (missed cases), and does not meet the fourth (the gap vanishing). The preprint cannot be scored from an abstract. On the repo's count rule the two would in any case be one line on one set of files.

The claim now sits at the low end of contested. One more held source would move it: a re-analysis with real added campaigns or another campaign list that finds no lead with regime strength held constant.

**No split.** Examined: the count half (recorded nonviolent campaigns succeeded about twice as often, 1900 to 2006) and the causal half (choosing nonviolence raises the chance of success). Both are contested, for different reasons: the count rests on one list that probably under-records failed nonviolent campaigns, and the causal reading has no robust statistical support. Same grade, so no new claim. The count half cannot be solid: a re-run of the same files is not independent data, whatever its `evidence_type`.

**No claim on democratization.** Both the reply and Dworschak call it the better-documented outcome. No held note tests it.

**Claim `the-3-5-percent-rule`: stays `dead`.** None of the three notes tests or states a threshold; the two documented failures above the line stand. The narrow up-to-contested trigger (an independent recoding of participation after 2006) is untouched.

**Card `political-opportunity`: stays `contested`.** The new note bears on one evidence bullet, not on the opportunity model. No replication of the model is held.

**Card `critical-mass`: stays `contested`.** No threshold test is added. Card and claim agree.

**Frontier label, "nonviolent advantage" item: stays Suspected.** One same-data re-analysis read in full, one abstract, and the original team contests both.

Card and claim do not contradict each other after these changes. Neither card states the two-to-one ratio (grep of `map/` for twice, two-to-one and two to one). `political-opportunity` gives Anisin's recount (48%, 61%, 30%) with the dispute over it, as the claim does.

## New claims (splits)

None.

## R6 leads

- `exams/exam-evidence-and-dead-claims.md:179`: the model answer says the claim is not dead "because the raw gap over armed campaigns reappears in a critic's recount". Thinner than the claim now. Add the held re-analysis: coefficients reproduce, the adjusted lead is not robust, and the claim stays contested because the lead is unproven, not shown absent. Link `[[dworschak-2023-civil-resistance-streetlight]]`.
- `exams/exam-predict-and-forecast.md:133`: the broad reference class cites one recount at 48%. Add that the recorded list probably under-counts failed nonviolent campaigns, so a recorded rate is an upper bound. Re-check the 35% to 60% range against that. "Large size is a reason to move up a little" can cite the reproduced participation coefficient once N4 is in the note.
- `methods/forecasting.md:96`: "the data behind [[nonviolent-campaigns-succeed-more-often]]" is offered as a source of counts. Add the caution: the list was built from sources that favour recorded successes, and one re-analysis finds the lead not robust.
- `methods/forecasting.md:100`: two cautions about base rates (drift; one sample is not a law). A third now has a held source: uneven recording of failures.
- `methods/evidence-literacy.md:65`: "Two reanalyses of one dataset are one line of evidence, not two." Held example now available: Dworschak and the 2026 preprint on the 2011 book. Also state that a same-data re-run typed `replication` does not meet the solid rule in spirit.
- `mind/07-failure-modes.md:44` (optional): selecting on the outcome. The campaign list behind the 3.5% rule is a held example: one of its source works selects on success (N7, once in the note).
- `synthesis/unified-model.md:176`: no change required. "Wide participation goes with success; no fixed share holds" stands, and can cite the reproduction once N4 is in the note.

## Checked and not affected

- `map/2-social-influence/minority-influence/committed-minorities.md`: L132 cites the threshold paper for Bahrain only. The dataset critiques were screened out of this card before for the same reason; no change.
- `map/8-movements-physical-crowds/mobilization/networked-protest.md`: names chenoweth-2020-future in a search record only.
- `map/8-movements-physical-crowds/mobilization/resource-mobilization.md`, `riots/riot-escalation.md`: cite chenoweth-2017 and pinckney-2016 on other questions.
- `cases/movements/tahrir-square-2011.md:118`: links the claim with the label `contested`; label unchanged. No case cites a NAVCO note for a success rate.
- `cases/movements/leipzig-monday-demonstrations-1989.md`, `library/bench/bundestag-1994-enquete-sed-diktatur.md`, `library/bench/crabtree-2015-west-german-television.md`: the grep hit is the 2015 television study. Other question, other data.
- `applications/`: no row on nonviolence or campaign success. The rows that link `[[critical-mass]]` keep their label.
- `frontier/hypothesis-police-force-next-week-turnout.md`, `frontier/frontier-crowd-safety-and-dynamics.md`: cite pinckney-2016 on repression and violence only.
- `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md`: cites pinckney-2016 only.
- Library notes read and left: onken-2021, kadivar-2018, pinckney-2016, chenoweth-2015-violent-flanks, chenoweth-2019-physics-dissent, chenoweth-2017-structural-conditions, oliver-1985. None states a line the new notes make false.
- `mind/00-identity.md:107`, `methods/simulation.md:121`, `frontier/review.md:948`, `synthesis/unified-model.md:176`: cite `[[the-3-5-percent-rule]]` as dead; unchanged.

## Not verified

- The full texts of the 2026 preprint and of the reply. Neither was opened by anyone; both notes say so.
- The journal's typeset version of Dworschak. All page numbers are manuscript pages.
- The 2011 book itself. Everything said here about its Table 3.1, its footnote and its p. 79 stress test is as reported by Dworschak.
