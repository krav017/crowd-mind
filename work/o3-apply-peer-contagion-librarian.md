# O3 apply: peer-contagion, librarian (owner part)

Librarian, 2026-12-27. Brief: `work/brief-o3-apply.md`. Worklist: `work/o3-impact-peer-contagion.md`. Eight files assigned: four changed, four unchanged. No grade is held by a library note, so no grade moved and no changelog row is owed.

## Pages opened today, before writing

Every added sentence was written from the new note and then read against its source.

- Eisenberg 2013: full author manuscript, `https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC4381550/unicode` (200). Table II (happiness -0.020, SE 0.028, p 0.48), Results (upper bounds 0.07 and 0.04), Discussion (0.04 set beside 0.25; not a direct refutation; about seven months; close friends in about half the cases), Results (similar baseline mental health, somewhat more likely to become close), footnote on the instrumental-variable check.
- van Woerden 2020: full text, `https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC7685435/unicode` (200). Table 2 (0.06, 95% CI 0.02 to 0.10, p 0.007), Study sample (short survey, in theory a similar answer), Results (104 students, 52 rooms, 81% women, P = 0.048).
- Frijters 2019: abstract at `https://api.crossref.org/works/10.1002/hec.3901` (200); accepted manuscript PDF from the LSE eprint page `https://eprints.lse.ac.uk/104117/` (200). Table 3 with controls: -0.113 (0.049) two stars, -0.219 (0.110) one star, 214 observations.
- Yakusheva 2011: abstract at PubMed, PMID 21216679 (200). Women, one private Midwestern university, negative sign, no sample size, no number. Full text not tried again.
- Yakusheva 2014 (no note): abstract at `https://api.openalex.org/works/doi:10.3368/jhr.49.1.234` (200). 751 men, 845 women; influence among women, little among men; no sign stated.

All figures agree with the four notes. No bullet in the impact file was wrong against a note.

## Changed (4)

Each: `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, one `o3_p8` record. Earlier records kept. Only the section "Replication and critique" changed in each.

### library/bench/christakis-2007-spread-obesity.md

- Impact bullet L40-50: cured. One bullet added after the Datar and Nicosia bullet, with three sub-bullets.
  - Lead: the held roommate studies are mixed; a different tie from chosen friends; none is a replication. From the Replication sections of the three notes.
  - [[van-woerden-2020-roommate-bmi]]: 104 students, 52 rooms, 81% women, staff-measured; 0.06 (95% CI 0.02 to 0.10, p = 0.007), late autumn to late spring; the assignment caveat (habits survey, P = 0.048). From its Method, Key findings and Replication sections.
  - [[yakusheva-2011-freshman-15-peer-effects]]: women, one private Midwestern university, heavier roommate, smaller gain; "abstract only", no sample size, no coefficient. Added from the note's first Replication bullet: the 2014 study by the same first author (751 men, 845 women, no note, no weight), worded "that note records". The note's own "low weight until the full text is read" hedge kept.
  - [[frijters-2019-roommate-health-outcomes]]: 214 men, Kolkata; -0.113 kg per kg (SE 0.049, 5%); -0.219 probability of obesity at the Asian cut-off (SE 0.110, 10%); figures marked as from the accepted manuscript; the abstract's no-significant-effect line; "no positive spread and a weak negative link". From its Key findings.
- Impact bullet L49: applied as written. The Datar and Nicosia bullet is untouched; the mixed roommate bullet stands beside it.
- Impact bullet L56 (dependents line): left, as the task message says.
- Absence lines in the section tried by grep over `library/`: "No source note yet" for Noel and Nyhan 2011 and for Datar and Nicosia 2018 both still hold (no file, no slug).

### library/bench/fowler-2008-spread-happiness.md

- Impact bullet L49: cured. Sentences added after the Facebook feed sentence, from [[eisenberg-2013-roommate-mental-health-contagion]] (Method, Key findings, Replication): 1,641 first-year students at two US universities, 33% of those eligible, August and the next March and April; happiness -0.020 per roommate point on a 0 to 9 scale (SE 0.028, p = 0.48); upper end of the 95% interval 0.04; the authors set it beside this paper's 25% (their 0.25), on a different scale; not a direct refutation; not a replication.
- Two limits kept from the note, beyond the impact bullet, because they are the note's hedges on the null (brief step 2): self-report, and the noisy baseline with the instrumental-variable check that about doubled most coefficients and did not bring happiness appreciably nearer to this paper's figure.
- Impact bullet L52: no change; "single-cohort observational claim" stays true of the paper.
- New line "The library holds one test of this result in which the companion was not chosen": tried by grep over `library/` for happiness, happy, assign, roommate. Only the Eisenberg note fits. Coviello 2014 instruments exposure among chosen friends and measures post wording.

### library/bench/shalizi-2011-homophily-contagion.md

- Impact bullet L39: cured. After the sentence on experiments that randomize exposure: one clause each for the four notes (van Woerden 0.06, 95% CI 0.02 to 0.10, 104 students, in principle matched on a habits survey; Yakusheva, less gain among women, abstract only, no number; Frijters -0.113, SE 0.049, 214 men, accepted manuscript; Eisenberg -0.020, SE 0.028, upper end 0.04, 1,641 students). Added from the Eisenberg note's Key findings: similar baseline mental health, somewhat more likely to become close (selection inside an assigned tie). Closing limit: roommates, not chosen friends.
- New line "None of the three measures weight or felt happiness": checked against the three held notes (Centola 2010: adoption of a health behaviour; Kramer 2014: wording of posts; Aral 2012: product adoption).

### library/bench/christakis-2013-social-contagion-theory.md

- Impact bullet L39, last sentence: cured. Added: assignment evidence on a neighbouring tie is held; weight mixed (van Woerden positive, 104 students; Yakusheva, women, abstract only, and Frijters, 214 men in Kolkata, opposite sign); happiness none among 1,641 students, with the authors' own line that this does not directly refute the Framingham estimates; none tests chosen friends. The existing sentence about chosen friends is kept.
- No sentence was added on whether this review discusses the roommate studies. Only its abstract was read, and it does not name them.

## Unchanged (4)

Status, signature and text untouched.

- `library/bench/eisenberg-2013-roommate-mental-health-contagion.md`
- `library/bench/yakusheva-2011-freshman-15-peer-effects.md`
- `library/bench/frijters-2019-roommate-health-outcomes.md`
- `library/frontier-2020s/van-woerden-2020-roommate-bmi.md`

Reason: the impact file lists one item for each, the "Cards that depend on it" line (L67, L61, L67, L64), and the task message leaves that line to the orchestrator's generated list. The Frijters "What it changes in the map" lead on a split may stay as written by the impact file's own word; the ruling (no split) is recorded in the claim.

Owed by the orchestrator: regenerate those four dependents lines. Each still says "None yet" and "named without a link in" the claim, and the claim now links all four.

## Declined

- Dependents lines of the four older notes (topics, not files; impact bullet on `christakis-2007-spread-obesity.md` L56, class W42): not edited. The task message assigns dependents lists to the orchestrator.
- Nothing else declined. No impact bullet was wrong against its note.

## Advisory for the second key (not applied, outside the worklist)

- `library/bench/fowler-2008-spread-happiness.md`, Replication and critique: the sibling claim also carries [[coviello-2014-detecting-emotional-contagion]], [[kross-2019-counting-emotion-words]] and [[parkinson-2009-affecting-others]] for mood. The note names only the Kramer feed study. The impact file did not list this, and the note's sentence is not false, so it was left.

## Sibling check

`ledger/claims/network-contagion-of-obesity-and-happiness.md` was read as it stood after the skeptic's edit. The four notes and the claim agree: van Woerden for, with the assignment caveat; Yakusheva 2011 against, abstract only, with the 2014 study recorded and unweighted; Frijters against, a weak negative link, not a clean null; Eisenberg against for happiness, with the scale caveat and the authors' not-a-refutation line.

## Twins for other owners

All were named as R6 leads in the impact file. Lines re-read today; each still stands as described.

- `methods/evidence-literacy.md:93`: assignment of peers is named as the test; it has now been run four times on the worked case (weight: one positive, two negative; happiness: none), and an "assigned" roommate can be a matched one.
- `methods/networks.md:107`: "the fix is assignment"; the fix has been applied to the worked case and the claim stays contested.
- `exams/exam-evidence-and-dead-claims.md:269`: Q94 model answer lacks the three held roommate studies of weight and their disagreement in sign.
- `mind/04-rival-explanations.md:61`: the test and kill lines can now be shown on the worked case with a split verdict; L65 is no longer the whole reason for the grade.
- `synthesis/unified-model.md:83`: "with exposure assigned at random, adoption follows ties" holds for adoption; for weight and mood, assigned ties gave mixed signs and a null.

## Outside finds (no note, no weight, not cited as support)

Yakusheva, Kapinos and Eisenberg 2014 (10.3368/jhr.49.1.234), named once in the obesity note as "that note records". Datar and Nicosia 2018 and Noel and Nyhan 2011 were already in the obesity note. None new.

## Checks

- `python3 tools/wording_check.py --offline --cross --paths <file>` on each changed file: 0 prose hits, 0 long quotes.
- Own 7-word run test of every added line against the texts opened today (Eisenberg, van Woerden, Frijters manuscript and abstract, Yakusheva 2011 and 2014 abstracts): 0 hits.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: final run, 0 errors, 161 warnings. No error in any of the eight files at any point. An earlier run in this session showed a broken link `[[mental-effort-lowers-later-self-control]]` in `ledger/claims/ego-depletion.md` and `work/r6-o3-leads.md` (other agents' files); it was gone by the final run.
- Warnings expected until the second key signs: verified files that link the four notes now at `draft`.
- `tools/build_index.py` not run. `ledger/changelog.md` not edited. No git command that writes.
