---
id: debunking
type: model-card
title: Debunking and corrections
branch: 7
grade: solid
sources: [johnson-1994-continued-influence, chan-2017-debunking-meta, walter-2019-continued-influence-meta, nyhan-2010-when-corrections-fail, wood-2019-elusive-backfire-effect, guess-2020-counter-attitudinal-backlash, swire-thompson-2020-backfire-review, nyhan-2021-backfire-durability]
related: [prebunking, misinformation-spread, conspiracy-belief, inoculation-theory, epistemic-vigilance, source-credibility, ai-persuasion, affective-polarization, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "diff against 81371a7 read. All eight cited notes opened, with the 2022 retest recorded in the swire-thompson-2020 note and the 2022 title recorded in another. Independent units counted for solid: chan-2017 and walter-2019 are two meta-analyses with no shared author, so the grade holds for the direction. Carryback list from score 3, replication sections, the ledger claim backfire-effect (dead, as the card says) and the absence lines tried. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  debunking: correcting a false claim after people have already met it
  continued influence effect: a corrected falsehood keeps shaping what people infer about an event
  worldview backfire: the dead claim that a correction threatening identity strengthens the false belief
  familiarity backfire: the dead claim that repeating a myth in order to correct it makes it feel truer
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true, and the three new ones passed this batch. Re-fetched the abstracts of Chan 2017, Walter 2019, Johnson 1994, Guess 2020 and Nyhan 2021: k = 52 and N = 6,878, d ranges, 32 studies and 6,527 with r = -.05, three survey experiments, decay and elite cues all match."
    - "Grade solid stands for direction only, as the card states: two verified meta-analyses with different first authors, labs and methods agree that corrections move belief and leave a trace. No ledger claim covers this, so there is no ledger ceiling; the opposite claim backfire-effect is dead. Size of the residue and durability are not solid and the card says so. A ledger claim should be written to hold this grade."
    - "No retraction flags on OpenAlex; no published reanalysis of Chan 2017 found. The 2010 backfire study is framed as a superseded finding. Three rival explanations, ten sections, usable diagnostic questions. No trading instruction."
  fixes:
    - "Claim: 'its gain fades' changed to 'its gain often fades', the strength the Nyhan 2021 abstract supports."
    - "Real example: 'Larger studies' changed to 'Later studies'. Sample sizes of the 2010 study and of Wood 2019 were not read on an opened page."
skeptic_fix_2026_12_19d:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "One bullet in Boundary conditions. Nothing else re-audited; last_checked left as it was."
  fix: "'Most pooled studies are laboratory tasks with fictional reports, measured minutes later.' now reads 'Most studies in the first pool are laboratory tasks with fictional reports', with its locator. The timing clause is cut: no opened source says when most pooled studies measured belief. The sentence is scoped to the Chan pool because only that note describes the tasks."
  opened:
    - "chan-2017-debunking-meta and walter-2019-continued-influence-meta, read in full. The chan note supports laboratory tasks with fictional reports (Replication and critique) and gives no timing. The walter note says most pooled studies measure beliefs minutes after the correction (Replication and critique), but its Method says only the record and abstract were read."
    - "Both abstracts re-opened at OpenAlex and Crossref (https://api.openalex.org/works/doi:10.1177/0956797617714579 and doi:10.1177/0093650219854600, HTTP 200). Neither says when belief was measured."
    - "Full text of the Chan paper at https://pmc.ncbi.nlm.nih.gov/articles/PMC5673564/ (HTTP 200), searched with line breaks removed for minute, immediate, delay, time lag, timing, follow-up and days or weeks later. It does not code when outcomes were measured across the pooled studies. The one hit: its Method describes the warehouse-fire design, which it calls one of the most popular, as having a 10-minute unrelated task between the messages and the questions. Its Results say 69.2% of samples were collected in laboratories and 30.8% online."
    - "The Walter and Tukachinsky manuscript at the Chapman repository returned HTTP 403 and was not read. Europe PMC holds no copy."
  not_changed:
    - "Diagnostic question 5 (minutes later or weeks later) is a question to ask, not a statement of fact. Left."
  for_the_librarian:
    - "walter-2019-continued-influence-meta, Replication and critique: 'Most pooled studies measure beliefs minutes after the correction' has no source in what the note says was read. Cut it or locate it in the full text."
    - "chan-2017-debunking-meta could record two located facts from the open full text: the 69.2% laboratory share (Results) and the 10-minute filler task in the warehouse-fire design (Method). The same Method passage says many topics involved real-world matters, so 'fictional reports' for most pooled studies should be checked against Table 1."
  status_effect: "none. Wording only, narrower than before. Grade solid untouched. Status stays verified."
skeptic_cut_2026_12_19:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "Two cuts in Evidence. No new content. The rest of the body was read for statements that lean on the withdrawn lines of walter-2019-continued-influence-meta; none found. last_checked left as it was."
  cuts:
    - "Evidence, second pool: the clause 'compared corrected groups with never-exposed groups' is cut. The Walter note withdrew that statement on 2026-12-19 because the abstract does not name the comparison group and the full text was not opened. The bullet now reads: 'An independent meta-analysis pooled 32 studies and 6,527 participants. Average continued influence was r = -.05, small and only just significant.' The three figures match the abstract, re-opened today at OpenAlex and Crossref."
    - "Evidence, grade line: 'with different authors and methods' now reads 'with different authors'. Different authors is confirmed (the two Crossref author lists share no name). Independent methods is not on any opened page: the Walter list of pooled studies was not read, and the Walter reference list at Crossref includes the Chan paper. This cut goes beyond the two withdrawn statements; it follows from review_2026_12_19f on the Walter note, which is waiting for the librarian's second key."
  not_changed:
    - "'An independent meta-analysis' in the second-pool bullet stays. Under the repository rule, independent means different first authors or labs, and that holds."
    - "Boundary conditions bullets 1 and 2 and the timing advice in How to use it match the six features in the Walter abstract."
    - "Diagnostic question 5 is a question, not a statement about any source."
  grade_effect: "none. The rule for solid asks for two verified sources with different first authors, one a meta-analysis; both are meta-analyses. Status stays verified."
  for_the_theorist: "If the card should say that the overlap between the two pools is unknown, that is new content and is the owner's to add."
skeptic_cut_2026_12_19h:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "Two narrowings to the wording of chan-2017-debunking-meta as corrected and signed today. Every statement in the body that cites the Chan or the Johnson note was read against the two notes. last_checked left as it was."
  cuts:
    - "Boundary conditions, third bullet: 'Most studies in the first pool are laboratory tasks with fictional reports' now reads 'In the first pool, 69.2% of samples came from laboratory settings and 30.8% from online platforms'. The Chan note withdrew 'fictional' today: the word is not in the paper, whose Method says many topics involved real-world matters. The two shares are in the note (Replication and critique) and in the paper (Results, Descriptions of reports and studies; page opened today)."
    - "Evidence, first pool: '52 effect sets' now reads '52 independent samples'. 'Effect sets' was the Chan note's own label and the note dropped it today. The paper counts 52 statistically independent samples (Method, The selection of studies)."
  not_changed:
    - "Evidence, origin: laboratory experiments, causal role, alternative cause against plain negation. Matches the Johnson note as signed today."
    - "Evidence, first pool figures (d 1.14 to 1.33 and 0.75 to 1.06) and Best counter-evidence, third bullet (detail went with larger correction and larger persistence): match the Chan note's Key findings."
    - "'They disagree sharply on the size of the trace' matches the Walter note, which says the sizes differ sharply. The card gives no cause for the difference, and the Chan note now gives none either."
    - "No sentence in the body says the effects are large because the studies are laboratory tasks. The older review blocks above still quote the withdrawn wording; they are history and were left."
  grade_effect: "none. Status stays verified."
carryback_p8: {date: 2026-12-27, added: [], thin_lines_changed: 0}
---
## Claim
A correction moves belief toward the facts and seldom backfires, but it does not fully erase the false claim, and its gain often fades.

## Mechanism
1. A false detail enters a person's account of an event. It often fills the slot of the cause.
2. A correction arrives. The person accepts it and updates.
3. A bare denial leaves the causal slot empty. The mind keeps using the old detail when it reasons about the event.
4. A correction that supplies a plausible replacement cause fills the slot and leaves less residue.
5. Over time the correction fades, or trusted leaders repeat the false claim. Belief drifts back.
6. Reversal past the start is rare.

## Boundary conditions
- Corrections do better when coherent, when they fit the audience's worldview, and when they come from the original source of the false claim.
- They do worse when the false claim came from a credible source, was repeated before the correction, or was corrected late.
- In the first pool, 69.2% of samples came from laboratory settings and 30.8% from online platforms ([[chan-2017-debunking-meta]], Replication and critique).
- The solid grade covers direction only. Size of the residue and durability are disputed.

## Evidence
- Origin. Laboratory experiments showed that a retracted detail kept driving inferences when it explained the event, and that an alternative cause reduced this better than a plain negation ([[johnson-1994-continued-influence]]). Sample sizes: not verified.
- First pool. A meta-analysis of 52 independent samples and 6,878 participants put the debunking effect at d between 1.14 and 1.33. Belief in the false claim that survived debunking was put at d between 0.75 and 1.06 ([[chan-2017-debunking-meta]]).
- Second pool. An independent meta-analysis pooled 32 studies and 6,527 participants. Average continued influence was r = -.05, small and only just significant ([[walter-2019-continued-influence-meta]]).
- The two agree on direction: corrections work and a trace remains. They disagree sharply on the size of the trace. Do not quote one figure without the other.
- Backfire tests. Three survey experiments, one on a nationally representative sample, found no backlash even under conditions meant to favour it ([[guess-2020-counter-attitudinal-backlash]]). A second team reports the same direction ([[wood-2019-elusive-backfire-effect]]). A review judged backfire not robust and pointed to unreliable measures ([[swire-thompson-2020-backfire-review]]). Its authors then tested that account. In two experiments with 388 and 532 participants, none of 21 items backfired against a test-retest control, and items measured less reliably showed more apparent backfire (Swire-Thompson and colleagues 2022, recorded in the same note; no source note of its own).
- Grade. Two verified meta-analyses with different authors support the direction. That meets the rule for solid. The ledger has no claim for "corrections work but leave a residue". The opposite claim, [[backfire-effect]], is graded dead.

## Best counter-evidence
- The origin of the backfire idea is a real study with archived data. It reported that corrections could sometimes strengthen a misperception among people whose views were challenged ([[nyhan-2010-when-corrections-fail]]). Its design was not read at source. No meta-analysis of backfire was opened, so the rate is not known to be zero.
- Durability. The original author now writes that corrections usually improve accuracy somewhat, and that the gains often decay or are swamped by elite and media cues. Misperceptions can last for years after debunking ([[nyhan-2021-backfire-durability]]). A three-country panel study of fact-checks on COVID-19 calls their effects ephemeral in its title (Carey and colleagues 2022, recorded in the walter-2019 note; only the record was opened, so no result is given here).
- In the first pool, more detailed debunking went with a larger correction and also larger persistence.

## Rival explanations
- Demand effects. Participants told that a detail was wrong report the corrected answer to the researcher without changing what they think.
- Selection, not influence. In the field, people who read fact-checks are already more accurate and more trusting of the checker. Their accuracy is not caused by the check.
- Independent people responding to the same signal. A false belief can fall across a crowd because events disprove it, not because a correction reached anyone.

## Real example
In 2010 a political science paper reported that some corrections strengthened false political beliefs. The term backfire effect spread. Later studies did not find the effect. In 2021 the original first author wrote that later research and coverage had overstated the finding ([[nyhan-2021-backfire-durability]]). See [[what-died-and-why]].

## How to use it
- Analysis: after a false claim is corrected, forecast a real drop in belief, a small residue, and drift back if trusted voices keep repeating the claim.
- Marketing and sales: when a false rumor hits a product, correct early, before repetition. State what is true and what did cause the event, not only what is false. Use real, checkable proof and a source the audience trusts. Repeat the correction.
- Trading: a denied rumor can keep shaping how some holders reason about a firm. Expect belief to move most of the way back, not all the way. This describes a mechanism, not a signal to act on.
- Defence: do not stay silent out of fear of backfire. With lead time, see [[prebunking]].

## How it fails or backfires
- A bare denial with no replacement cause leaves the old story in use.
- A late correction meets a claim already repeated many times.
- A source the group distrusts is discounted. See [[source-credibility]].
- Fixing a belief does not by itself change a vote, a purchase or a loyalty.

## Diagnostic questions
1. Did the correction supply an alternative cause, or only a denial?
2. How many times was the false claim repeated before the correction, and how late was it?
3. Who issued the correction, and does the audience trust that source?
4. Are trusted leaders still repeating the false claim?
5. Was belief measured minutes later or weeks later?
6. Did behaviour change, or only the belief rating?
