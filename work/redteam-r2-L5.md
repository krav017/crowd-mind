# Red-team round 2, part L5: 20 library source notes

Date: 2026-12-28. Agent: skeptic. No repo file edited except this one.

## Counts

- Units: 20. Pass: 9. Minor: 10. Fail: 1. Fail rate: 5% (1 of 20).
- Fails by class: W53 (open full text contradicts a sentence of the note): 1.
- Firm: 1. JC: 0.
- Could not audit: none.

Every unit was re-audited from scratch: record re-fetched (OpenAlex and Crossref, or the cited page), every Thesis, Method and Key findings sentence read against the abstract or the open page, later items searched (record fields, OpenAlex citing-works title search, PubMed "Comment in" where indexed, grep of `library/`), absence lines tried, cross-referenced notes opened, `tools/carryback.py --unit <slug> --min-score 3` read, `tools/dependents.py --check -v` run (20 notes: 0 stale, 0 with no citer), `tools/wording_check.py` run online with a private cache (20 notes: 0 prose hits, 0 quote-rule hits). Earlier review blocks were not used as evidence.

## Table

| # | note (`library/bench/`) | verdict | class | finding |
|---|---|---|---|---|
| 1 | maybin-2017-attention-span-myth | minor | W44 | Page facts all match the BBC page. Line 41 credits "frequent task switching at work" to mark-2008, whose abstract reports the cost of interruptions in a lab task, not how often people switch. |
| 2 | mcelreath-2008-payoff-frequency-strategies | pass | | Record and every sentence match the abstract; Watson 2021 and the shared-author line hold. |
| 3 | mcphail-1983-gatherings | minor | W44 | Line 42 credits a specific critique to reicher-2001, whose own note says the chapter text was not read and its detailed arguments are not verified. |
| 4 | melnikoff-2018-mythical-number-two | minor | later item unopened, W44 | Line 42 lists four comments by DOI as unopened and says the main defence predates the paper. PubMed gives their titles and authors; one is a direct 2018 reply by the defenders, Evans and Stanovich among them. |
| 5 | menkveld-2019-flash-crash-fragmented | pass | | Record and findings match the abstract; cross-references hold. |
| 6 | milgram-1969-drawing-power-crowds | minor | W44 | Line 36 "Observers recorded how passersby responded" is not in the opened abstract. All else matches, including the Gallup 2012 line. |
| 7 | mogan-2017-synchrony-meta | pass | | Record matches; the note's own absence line on the abstract holds; Rennung figures match the open full text. |
| 8 | muthukrishna-2016-conformist-transmission | pass | | Record matches; every finding matches the abstract on the LSE repository page. |
| 9 | nagin-2017-procedural-justice-compliance | pass | | Record and findings match; Wood 2020 correction and re-analysis lines confirmed. |
| 10 | nassauer-2019-situational-breakdowns | minor | W44 | Thesis line 43 ranks motives and plans below situations; the abstract says situations can override them and does not rank them. |
| 11 | neville-2011-experience-collective-participation | minor | W46 | Lines 32 and 39 say sample sizes and numbers are not available; the open accepted manuscript gives them. Line 37 leaves out that only the indirect path was significant. |
| 12 | ni-2014-ice-bucket-transmissibility | pass | | Every figure matches the abstract and the open full text (PMC4267700). |
| 13 | nyhan-2010-when-corrections-fail | minor | W44 | Line 28 "source of the term backfire effect" and line 39 "larger studies" are on no opened page. Publisher abstract and OSF node not re-opened. |
| 14 | orben-2019-adolescent-wellbeing-digital-technology | pass | | PubMed abstract matches; the two comments in the note are the two PubMed lists. |
| 15 | parkinson-2009-affecting-others | **fail (firm)** | W53 | Line 41 says every measure is self-report from one person. The open accepted manuscript reports the other person's own private ratings for 49 decisions, and they predicted the participant's emotion. |
| 16 | peisakhin-2018-russian-television-ukraine | minor | wrong small detail | Line 59 calls the prior-belief pattern "a third independent case"; the library holds one earlier case (adena-2015). |
| 17 | pew-2011-tea-party-religion | pass | | Every percentage matches the Pew page. |
| 18 | pinckney-2016-nonviolent-discipline | minor | stale link, W46 | The cited URL now redirects to a page with no abstract and no author line. The open PDF linked there supports the findings and holds the data source and estimates the note says are not recorded. |
| 19 | pooley-2013-invasion-misremembered | pass | | Title, authors, pages 1920-1948 and every finding match the journal page and the first page of the open PDF. |
| 20 | proulx-1991-underground-evacuation-messages | minor | W44 | Table and all counts match the open PDF. "Unannounced" (line 39) is not in the paper; "Consistent with" van-der-wal-2021 (line 71) holds for the alarm and staff, not for announcements. |

## Failed unit

### 15. parkinson-2009-affecting-others: fail, firm, W53

- Note, line 41: "The sample is small and every measure is self-report from one person, so shared events and shared mood are not ruled out."
- Opened: the accepted manuscript on the Oxford repository, which is the open-access location OpenAlex gives for doi 10.1177/0146167209336611 (https://ora.ox.ac.uk/objects/uuid:a00e6ea9-a671-4afd-9d83-4dfb895ddd9f/files/m4312c231c486af35dab9c8786e09b558), section "Analyses Using Reference Persons' Ratings".
- What it says: for 49 decisions, from 19 participants, the other person rated their own anxiety and excitement in private. Those ratings correlated with the participant's own emotion (anxiety at the first time point r(49) = .42, p = .003; excitement .57 at the first time point, .44 from first to second, .44 at the second). They still predicted it with appraisals and the participant's rating of the other person's emotion controlled (beta = .28, .57, .49, .44).
- Other facts in the same manuscript, for the note: 41 participants (15 men, 26 women); 349 usable diary entries; 232 decisions, from 39 participants, where the participant was aware of the other person's feelings; first-time-point ratings were given in retrospect.
- Correction, exact: replace the sentence with: "Most analyses rest on the participant's own ratings. For 49 decisions (19 participants) the other person rated their own anxiety and excitement in private, and those ratings also predicted the participant's emotion with appraisals and the participant's perception controlled. The subset is small, the first-time-point ratings were given in retrospect and the design is correlational, so shared events are not ruled out."
- Twins to carry after the fix (not my units): `map/1-foundations-history/classical-crowd-theory/mcdougall-group-emotion.md` line 52 ("It is self-report and correlational"); `map/3-emotion-identity/emotional-contagion/emotional-contagion-appraisal.md` line 53 ("self-report from one person in each pair") and line 44 ("No coefficients are verified").
- Why firm: an opened page contradicts the note's own sentence on a point the note uses to weigh the study.

## Minor units

### 1. maybin-2017-attention-span-myth (W44)
- Line 41 says frequent task switching at work is documented in `[[mark-2008-cost-interrupted-work]]`. That paper's abstract (OpenAlex, doi 10.1145/1357054.1357072) reports a laboratory test of interrupted work: people worked faster and reported more stress. It does not count switching at work.
- Correction: "and the cost of interruptions (faster work, more stress) in [[mark-2008-cost-interrupted-work]]".
- Everything from the BBC page holds (2,000 Canadians surveyed, 112 with brain activity measured, the Statistic Brain trail, the Open University psychologist, published 10 March 2017, no correction shown).

### 3. mcphail-1983-gatherings (W44)
- Line 42 says social identity researchers argue that describing behaviour does not explain why crowd members pick one target and not another, "see [[reicher-2001-crowd-dynamics]]". That note records that the chapter's full text was not read and its detailed arguments are not verified. The critique is therefore on no held page.
- Correction: mark the sentence as the note-taker's reading, or cite a note that holds the argument.

### 4. melnikoff-2018-mythical-number-two (later item unopened, W44)
- Line 42: four comments listed by DOI, "not opened, so their content is not described", then "The main defence predates the paper".
- PubMed (PMID 29571664, "Comment in") names them: Osman, "Persistent Maladies: The Case of Two-Mind Syndrome" (10.1016/j.tics.2018.02.005); Chater, "Is the Type 1/Type 2 Distinction Important for Behavioral Policy?" (10.1016/j.tics.2018.02.007), whose short abstract calls the critique powerful but says the distinction may still serve policy; Pennycook, De Neys, Evans, Stanovich and Thompson, "The Mythical Dual-Process Typology" (10.1016/j.tics.2018.04.008); and the authors' rejoinder, Melnikoff and Bargh, "The Insidious Number Two" (10.1016/j.tics.2018.05.005).
- So the defenders, including both authors of the held `evans-2013-dual-process-theories`, replied directly in 2018. "The main defence predates the paper" should read: "The defenders replied in the same journal in 2018 (Pennycook, De Neys, Evans, Stanovich and Thompson; body not opened). Their earlier statement is [[evans-2013-dual-process-theories]]."
- Lines 36 and 37: the example "unintentional yet controllable" and the clause "because the four features are separate dimensions" are not in the opened abstract. Mark as not on the opened page.
- Twins repeating "not opened": `dual-process-thinking` card line 70; claim `two-systems-fast-and-slow`.

### 6. milgram-1969-drawing-power-crowds (W44)
- Line 36: "Observers recorded how passersby responded." The opened abstract does not say how responses were recorded.
- Correction: "The abstract does not say how responses were recorded."

### 10. nassauer-2019-situational-breakdowns (W44)
- Line 43: "Motives, strategies and prior plans explain less than events between a march's start and the first blow." The abstract (OpenAlex) says unfolding situations can override motivations and strategies and that the book compares their roles. It does not rank them. The note's own line 55 says the weight given to police strategy was not on the opened page.
- Correction: "The abstract says unfolding situations can override motivations and strategies; it does not rank them."

### 11. neville-2011-experience-collective-participation (W46)
- Lines 32 and 39 say sample sizes are not stated and numbers are not verified. The open accepted manuscript (St Andrews repository, the OpenAlex open-access location) gives: study 1, 23 football supporters interviewed on match days plus 4 in later interviews; study 2, 9 interviews on site and 14 people in four later group interviews; study 3, 98 questionnaires at a music festival; shared identity to relatedness beta = .49.
- Line 37 "The festival questionnaire confirmed the same links": in the manuscript the total effects of shared identity on positivity (0.16, p = .10) and intensity (0.22, p = .18) were not significant; the indirect effects through relatedness were (.25 and .49, p < .01).
- Correction: add the sample sizes and reword line 37: "In the festival questionnaire, shared identity was linked to positivity and intensity only through relatedness; the total effects were not significant."

### 13. nyhan-2010-when-corrections-fail (W44)
- Line 28 "This paper is the source of the term backfire effect" and line 39 "Later, larger studies": neither is on a page opened. The note records no sample size for this study or for wood-2019.
- Correction: "The effect it reported became known as the backfire effect" and "Later studies did not find the effect".
- The cross-references hold: guess-2020 (three large survey experiments), swire-thompson-2020 and nyhan-2021 abstracts re-opened and match.

### 16. peisakhin-2018-russian-television-ukraine (wrong small detail)
- Line 59: "a third independent case of the same result". The library holds one earlier signal study with a split by prior belief, `adena-2015-radio-nazis`. The `mercier-2017-how-gullible` note says the same, and the `epistemic-vigilance` card counts two broadcasters.
- Correction: "a second held case, after [[adena-2015-radio-nazis]]".
- Also not mentioned: `shen-2025-forced-selective-propaganda` (held; cites this paper) reports the opposite pattern in China, where the willing audience did not move.

### 18. pinckney-2016-nonviolent-discipline (stale link, W46)
- `doi_or_url` and `verified_via` now redirect (HTTP 200) to https://civilresistance.org/resources/making-or-breaking-nonviolent-discipline-in-civil-resistance-movements. That page gives title, author, series, "Published October 2016" and 102 pages. It carries no abstract and no line on the author's role. So "Publisher abstract read on the ICNC page" (line 34) and "The publisher page says the author supervised the NAVCO 3.0 data project" (line 43) cannot be re-opened there.
- The page links the open PDF (https://files.nonviolent-conflict.org/2018/08/ICNC-Monograph-Making-or-Breaking-Nonviolent-Discipline.pdf, 102 pages), which I read in the parts named. It supports the note: Summary (p. 5) gives the three findings; the back cover (p. 102) uses "inclusive and non-hierarchical" and says the author supervises NAVCO 3.0; p. 37 gives "thousands of actions"; the three campaigns are Serbia, Georgia and Kyrgyzstan.
- The PDF holds what line 34 says is not recorded:
  - Data: NAVCO 3.0, actions in 14 countries, 1991 to 2012, non-democratic periods only (p. 37). Table 2 lists 5,987 observations of the outcome (p. 82).
  - Repression: moving from none to all of the recent nonviolent actions repressed lowers the likelihood of keeping discipline by 19%, from about 98% to 79% predicted (pp. 38-39). Repression of the single action just before has no significant effect (p. 39).
  - Concessions: none to the highest observed share lowers it by almost 40% (p. 39).
  - Structure: hierarchy lowers it by 35%; visible internal disagreement raises it by 28%; diversity has little or no relation (p. 40; Table 3, p. 44). In the case chapter the author says hierarchy was present in all three campaigns, so its effect is hard to judge (p. 62).
  - The monograph states it passed three blind peer reviews (p. 2).
- Correction: point `doi_or_url` and `verified_via` at the new page; cite the PDF; add the figures above; reword finding 1 to "The share of recent nonviolent actions that were repressed predicts a break in discipline; repression of the single preceding action does not (p. 39)"; reword finding 3 to say that "inclusive" means participant ownership and open disagreement, and that diversity had no measurable effect.
- Twins that use finding 1 and would gain from the timing detail: claim `indiscriminate-policing-escalates-crowd-conflict` line 28; card `riot-escalation` line 65; `hypothesis-police-force-next-week-turnout` line 123.
- Absence line "No peer-reviewed replication found": an OpenAlex search today found none of this monograph. It did find a related peer-reviewed study (see outside finds).

### 20. proulx-1991-underground-evacuation-messages (W44)
- Record: Crossref and OpenAlex match (Fire Safety Science 3, 843-852, 1991). Abstract on the IAFSS page and the open PDF read in full. Table 1 checked row by row: every start and clear time matches, with the late groups at 7:00 and 10:15. Crowd sizes 66, 45 and 48, 12 cameras, 133 questionnaires, and the percentage mismatches in drills 1, 2 and 5 all match the text. (Drill 2 has one more mismatch the note does not list: 16 (57%) of 31 is 52%.)
- Line 39: "five unannounced drills". The paper does not use the word and does not say what passengers were told beforehand. It says only that the two staff in drill 2 knew a drill was coming. Correction: "five drills on real passengers (the paper does not say whether passengers were warned; the staff in drill 2 knew)". The same word is in `hypothesis-staff-guidance-cuts-delay` line 126.
- Line 71: "Consistent with later video coding: [[van-der-wal-2021-incident-videos]]". That paper's abstract (OpenAlex, doi 10.1016/j.ssci.2020.105121) agrees on two points: alarms went with more delay, and staff guidance with less. It differs on the third: neither live nor recorded announcements were linked to delay, while here a directive announcement with no staff was as fast as staff plus announcement. Correction: "Partly consistent with later video coding ([[van-der-wal-2021-incident-videos]]): there, too, an alarm alone went with more delay and staff guidance with less, but announcements showed no link with delay."
- Wording by hand against the PDF: no shared run of 7 words inside a sentence, apart from the commissioning body's name.

## Passed units: what was opened

- 2 mcelreath-2008: OpenAlex and Crossref (363(1509), 3515-3528); Watson 2021 abstract; efferson-2008 and molleman notes.
- 5 menkveld-2019: OpenAlex and Crossref (65(10), 4470-4488); CFTC-SEC and Kirilenko notes.
- 7 mogan-2017: Crossref and OpenAlex record; Rennung open full text (PMC5137339) for g = 0.48 and the blinded-experimenter split; Atwood 2022 abstract.
- 8 muthukrishna-2016: OpenAlex, Crossref, abstract at the LSE repository.
- 9 nagin-2017: OpenAlex and Crossref (13(1), 5-28); Crossref `updated-by` of Wood 2020 (correction dated 2021-06-28); re-analysis preprint abstract.
- 12 ni-2014: OpenAlex, Crossref, PubMed 25514905, full text PMC4267700.
- 14 orben-2019: OpenAlex, Crossref, PubMed 30944443 with its two "Comment in" items.
- 17 pew-2011: the Pew page.
- 19 pooley-2013: journal page; first page and body of the open PDF (title with "Paul F. Lazarsfeld", pages 1920-1948). Two observations, neither a defect: the body says "decades-long" where the abstract says "decade-long" (the note follows the abstract), and the body says, citing Socolow 2008, that Cantril overstated the panic, which fits the note's pointer to `socolow-2008-hyped-panic`.

## Not re-opened

- Mogan 2017: the abstract itself (withheld on OpenAlex, Crossref and Semantic Scholar; the publisher page was not pursued).
- Nyhan 2010: publisher abstract (Springer returned 503 three times) and the OSF node the note cites (API returned 403; not worked around). The Crossref record was re-opened on a retry.
- McElreath 2008, Menkveld 2019, Nagin 2017, Peisakhin 2018: full texts (script-only pages or 403). Their notes were checked against abstracts.
- Pinckney 2016: the abstract on the cited page (the page has changed). Its content was confirmed in the PDF instead.
- The cross-source mode of the wording tool: its index was empty offline, so only the per-note check ran.

## Outside finds (no note; never a fail)

- Tyler 2017, "Procedural Justice and Policing: A Rush to Judgment?", and Nagin and Telep's response (doi 10.1146/annurev-lawsocsci-120516-024409, same volume, pp. 55-58): a direct exchange on nagin-2017.
- Cracco and colleagues 2022 preprint, "The drawing power of crowds revisited" (doi 10.31234/osf.io/pdm4b): gaze following in virtual reality by group size.
- The four comments on Melnikoff 2018, now identified by title and author (see unit 4).
- Ryckman 2019, "A Turn to Violence: The Escalation of Nonviolent Movements", Journal of Conflict Resolution 64(2-3), 318-343 (doi 10.1177/0022002719861707): tests when nonviolent movements escalate, on NAVCO data and Algeria. Bears on pinckney-2016.
- Li and colleagues 2022, fire warnings and evacuation from a metro train (doi 10.1016/j.ijdrr.2022.103019): a later experiment on warning content. No abstract on OpenAlex.
- Still without notes, and correctly described as such where the units mention them: Gallup 2012 (doi 10.1073/pnas.1116141109), Watson 2021 (doi 10.3390/g12040089), Wood 2020 with its 2021 correction.

## How the rules were applied

- A detail not on the opened page and not contradicted by it is W44 and minor.
- An open full text that holds data the note says it lacks is W46 and minor when no sentence of the note is contradicted (units 11 and 18). It is a fail when a sentence is contradicted (unit 15).
- A later item that the note names but did not open is minor (unit 4).
- No note was failed for the older text below its generated "Cited by" line.

## Second look

Date: 2026-12-28. Agent: skeptic (second, did not audit this part). No repo file was edited except this one. Each finding was checked against the repo line and the page it rests on; the auditor's record was not used as evidence. Scratch files: scratchpad `L5-second/`.

Result: 11 units ruled. Confirmed-fail 1 (firm). Upgraded-to-fail 1 (JC). Confirmed-minor 9. Refuted 0. Part L5 after this look: 2 fails of 20 (10%), 1 firm and 1 JC.

| # | unit (`library/bench/`) | auditor | ruling | firmness |
|---|---|---|---|---|
| 1 | maybin-2017-attention-span-myth | minor, W44 | confirmed-minor | na |
| 3 | mcphail-1983-gatherings | minor, W44 | confirmed-minor | na |
| 4 | melnikoff-2018-mythical-number-two | minor, later item unopened, W44 | confirmed-minor | na |
| 6 | milgram-1969-drawing-power-crowds | minor, W44 | confirmed-minor | na |
| 10 | nassauer-2019-situational-breakdowns | minor, W44 | confirmed-minor | na |
| 11 | neville-2011-experience-collective-participation | minor, W46 | confirmed-minor | na |
| 13 | nyhan-2010-when-corrections-fail | minor, W44 | confirmed-minor | na |
| 15 | parkinson-2009-affecting-others | fail, W53, firm | confirmed-fail | firm |
| 16 | peisakhin-2018-russian-television-ukraine | minor, wrong small detail | upgraded-to-fail (W50, W49) | JC |
| 18 | pinckney-2016-nonviolent-discipline | minor, stale link, W46 | confirmed-minor | na |
| 20 | proulx-1991-underground-evacuation-messages | minor, W44 | confirmed-minor | na |

Rule used, the same as parts L1, L2 and L3: a detail that no opened page holds and none contradicts is W44 and minor; an open full text that holds more than the note, with no sentence of the note made false, is W46 and minor; a sentence an opened page contradicts is firm; a held note that names this study, reports a contrary pattern and is used that way by a sibling file, and that the unit never mentions, is W50 and a JC fail (round 1: centola-2007; round 2: L2 douglas-2017, L3 frye-2017).

### 15. parkinson-2009-affecting-others: confirmed-fail, firm (W53)

Opened: note L31, L38, L41. OpenAlex record for doi 10.1177/0146167209336611 (abstract; `oa_url` is the Oxford repository file). The accepted manuscript at https://ora.ox.ac.uk/objects/uuid:a00e6ea9-a671-4afd-9d83-4dfb895ddd9f/files/m4312c231c486af35dab9c8786e09b558 (HTTP 200, PDF, 42 pages), read at manuscript pp. 10 to 13 and 18 to 20.

- p. 11: when the nominated reference person was available, that person rated their own anxiety and excitement, in private, in a separate part of the questionnaire.
- pp. 12-13: 41 participants (15 men, 26 women); 377 questionnaires opened, 349 usable; 232 decisions from 39 participants where the participant was aware of the other's feelings (the main analyses); 49 decisions from 19 participants with the reference person's own ratings.
- p. 18: reference person's anxiety at T1 with participant's anxiety at T1, r(49) = .42, p = .003; excitement T1 with T1 r = .57, T1 with T2 r = .44, T2 with T2 r = .44. The reference person's anxiety was not linked to the participant's T2 anxiety, and none of the reference person's ratings was linked to the participant's appraisals in this subset.
- pp. 18-19: the four links stayed significant with the three appraisals controlled. In a separate step they stayed significant with the participant's own rating of the other's emotion controlled (beta = .28, .57, .49, .44).
- p. 20: T1 ratings were collected in retrospect.

Ruling: L41 "every measure is self-report from one person" is false on the open manuscript, and the note uses that sentence to weigh the study. Firm.

Correction to the auditor's correction. Two points were merged: the appraisal control and the control for the participant's perception are separate analyses, and the four betas belong to the second. The nulls in the subset belong in the note too. Exact replacement for the sentence "The sample is small and every measure is self-report from one person, so shared events and shared mood are not ruled out.":

> The sample is small and most analyses rest on the participant's own ratings of both people. The open accepted manuscript (https://ora.ox.ac.uk/objects/uuid:a00e6ea9-a671-4afd-9d83-4dfb895ddd9f, manuscript pp. 11, 13 and 18 to 20) adds a check. For 49 decisions from 19 participants, the other person rated their own anxiety and excitement in private. Those ratings went with the participant's own emotion (anxiety at the first time point, r = .42; excitement, r = .57, .44 and .44). The links held with the three appraisals controlled and, in a separate step, with the participant's rating of the other person's emotion controlled (beta = .28, .57, .49, .44). The other person's anxiety did not predict the participant's later anxiety, and none of the other person's ratings was linked to the participant's appraisals. The subset is small, first-time-point ratings were given in retrospect, and both people still report on themselves, so shared events and shared mood are not ruled out.

Also: L31 add "41 participants (15 men, 26 women); 349 usable entries; the main analyses use 232 decisions from 39 participants (manuscript pp. 10, 12)" and name the manuscript as read. L38 replace with "The abstract gives no coefficients; those in Replication and critique are from the accepted manuscript." Twins, confirmed present: `mcdougall-group-emotion` L52; `emotional-contagion-appraisal` L44 ("No coefficients are verified") and L53 ("self-report from one person in each pair").

### 16. peisakhin-2018-russian-television-ukraine: upgraded-to-fail, JC (W50, W49)

Opened: note L57 to L62. OpenAlex abstract for doi 10.1111/ajps.12355 (matches the note). `library/frontier-2020s/shen-2025-forced-selective-propaganda.md` L110: it names this note, says the paper cites it, and states the contrast (here the willing audience was the one that did not move). OpenAlex abstract for doi 10.1017/psrm.2025.10040: six survey experiments in China; people who would not choose the propaganda article show larger effects than those who read it willingly. `map/7-media-digital-crowds/propaganda-agenda-framing/propaganda.md` L32 and L63: the card files shen-2025 as "Against 'rarely converts'" and limits its claim to audiences who can look away. `python3 tools/carryback.py --unit peisakhin-2018-russian-television-ukraine --min-score 3`: shen-2025 is a candidate at score 3, route back. `library/bench/voigtlander-2015-nazi-indoctrination.md` Key findings: indoctrination worked best where prejudice already existed. `mercier-2017-how-gullible` L46 and `epistemic-vigilance` L47 ("two broadcasters").

Ruling on the auditor's finding: the count on L59 is untraceable as written, so the defect is real. The auditor's "the library holds one earlier case" is right for broadcast-signal studies only: voigtlander-2015 is a second held study with the same dependence on prior prejudice (schooling, no reversal).

Why a fail and not a minor. The auditor listed the shen-2025 omission as an aside. It is the round-1 class. A held, verified note names this study and reports the reverse pattern on who is moved; the propaganda card uses it against the lesson this note states at L62 ("It does not convert opponents"); the carryback tool returns it; this note says nothing. L59 meanwhile presents the pattern as a "third independent case of the same result". Why JC and not firm: no sentence about this study's own findings is wrong, and the Chinese design sorts people by the article they pick, not by prior leaning (the card says so), so it does not test this result. The omission misleads on a strict reading.

Exact replacement for L59:

> - The pattern by prior belief is the second held broadcast-signal case, in a different country and decade from [[adena-2015-radio-nazis]], where Nazi radio moved people most in places with a long record of anti-Semitism and pushed the other way elsewhere. A held schooling study shows the same dependence, without a reversal: [[voigtlander-2015-nazi-indoctrination]]. It fits [[mercier-2017-how-gullible]].
> - A later held experiment, which cites this paper, points the other way on who is moved. In six survey experiments in China, people made to read a state-media article moved toward the regime; the gain came from those who would have picked another article, and those who chose it did not move ([[shen-2025-forced-selective-propaganda]], Key findings). That design forces the reading, sorts people by the article they pick and not by prior leaning, and measures in the same session, so it does not test this result. It does limit the lesson below to audiences who can choose what to watch.

L62, replace "It does not convert opponents." with "It did not convert opponents here. Where reading was forced, reluctant readers did move ([[shen-2025-forced-selective-propaganda]])."

### 1. maybin-2017-attention-span-myth: confirmed-minor (W44)

Opened: note L41; OpenAlex abstract for doi 10.1145/1357054.1357072 (an empirical test of interrupted work: faster completion, more stress; nothing on how often people switch); the held `mark-2008-cost-interrupted-work` note, whose Replication and critique says the switching figures come from other studies that were not opened. BBC page not re-opened; the finding does not turn on it. The credit is not on an opened page and is not contradicted. Exact replacement for the two sentences from "Faster turnover" to "individual span.":

> Faster turnover of public topics is documented in [[lorenz-spreen-2019-accelerating-attention]]. A laboratory test found that people finished interrupted tasks sooner and reported more stress ([[mark-2008-cost-interrupted-work]]); it does not count how often people switch tasks at work. Neither measures a shrinking individual span.

Twin: `mark-2008-cost-interrupted-work`, What it changes in the map, "People are interrupted and switch often" carries the same unsupported detail.

### 3. mcphail-1983-gatherings: confirmed-minor (W44)

Opened: note L42; OpenAlex abstract for doi 10.1146/annurev.so.09.080183.003051 (matches the note); `reicher-2001-crowd-dynamics` Method and Key findings (full text not read; what the chapter says is not verified). The sibling `mcphail-1994-dark-side-purpose` L42 already words the same objection as unverified. Exact replacement for the sentence "Social identity researchers accept ... see [[reicher-2001-crowd-dynamics]].":

> Critics from the social identity tradition are said to accept the observational record but to object that describing behaviour does not explain why crowd members pick one target and not another. That objection is not verified on an opened page: the note [[reicher-2001-crowd-dynamics]] says the chapter's full text was not read.

### 4. melnikoff-2018-mythical-number-two: confirmed-minor (later item unopened, W44)

Opened: note L29, L36, L37, L42; PubMed PMID 29571664 (abstract and four "Comment in" lines); PubMed records 29571662, 29571665, 29937319, 29937320. Titles and authors are as the auditor gives them. Only Chater's has an abstract. The Pennycook, De Neys, Evans, Stanovich and Thompson item is a comment on this article, and the rejoinder comments on it. Not a fail: the note names all four by DOI and says honestly that they were not opened; "the main defence predates the paper" is not shown false, since the reply has no abstract. The auditor missed one line of the same class: the Thesis (L29) says the features "do not travel together", which the abstract does not say either.

Exact replacement for L42 from "PubMed lists four" to "has less force.":

> PubMed lists four published comments on the article in the same journal in 2018 (PMID 29571664; titles and authors read there, bodies not opened): Osman, "Persistent Maladies: The Case of Two-Mind Syndrome" (10.1016/j.tics.2018.02.005); Chater, "Is the Type 1/Type 2 Distinction Important for Behavioral Policy?" (10.1016/j.tics.2018.02.007), whose short abstract grants the critique force as a typology of processes and says the distinction may still serve policy; Pennycook, De Neys, Evans, Stanovich and Thompson, "The Mythical Dual-Process Typology" (10.1016/j.tics.2018.04.008), a direct reply whose authors include both authors of [[evans-2013-dual-process-theories]]; and the authors' rejoinder, "The Insidious Number Two" (10.1016/j.tics.2018.05.005). PubMed gives no abstract for the reply or the rejoinder, so their arguments are not described. The defenders' fuller statement predates the paper: [[evans-2013-dual-process-theories]] had already dropped the long attribute lists and kept only working memory and hypothetical thinking as defining features. Against that slim version this critique has less force.

L29, last sentence: "The authors argue that the scheme lacks support, conflicts with established findings and is incoherent, so sorting processes into two bins is unjustified and slows research." L36: "It conflicts with established findings; the abstract names none." L37: "It is internally incoherent; the abstract does not say why." Twins: `dual-process-thinking` L70; `two-systems-fast-and-slow` L42.

### 6. milgram-1969-drawing-power-crowds: confirmed-minor (W44)

Opened: note L36; OpenAlex record and abstract for doi 10.1037/h0028070. The abstract names the stimulus crowd, the street, the building and the response of passersby; it gives no recording method. Exact replacement for "Observers recorded how passersby responded.": "The abstract does not say how the responses of passersby were recorded."

### 10. nassauer-2019-situational-breakdowns: confirmed-minor (W44)

Opened: note L43, L55; OpenAlex abstract for doi 10.1093/oso/9780190922061.001.0001. It says the book compares the role of unfolding situations with that of motivations and strategies and that situations can override them. No ranking. Not contradicted, one step past the page. Exact replacement for the second Thesis sentence: "The abstract says unfolding situations can override motivations and strategies and that the book compares their roles; it does not rank them." Twins with the same over-reading: `riot-escalation` L61 ("not carried in by motives"); `indiscriminate-policing-escalates-crowd-conflict` L23 ("not out of prior motives").

### 11. neville-2011-experience-collective-participation: confirmed-minor (W46)

Opened: note L32, L37, L39; OpenAlex abstract; the accepted manuscript at https://research-repository.st-andrews.ac.uk/bitstream/10023/6776/1/Neville_2011_CSS_Experience_AM.pdf (HTTP 200, 40 pages), manuscript pp. 7, 8, 24, 28, 29. All of the auditor's figures match. Not a fail: L32 and L39 are true of the abstract, and L37 follows the abstract's own "confirm"; no sentence is false. One correction to the auditor: study 1 is not 23 plus 4. Three of the four later interviewees were among the 23.

- L32, replace "Abstract read on OpenAlex. Sample sizes are not stated there." with: "Abstract read on OpenAlex; accepted manuscript read at the St Andrews repository (manuscript page numbers). Study 1: 23 Dundee United supporters, all men, interviewed on match days, and 3 later interviews with 4 people, 3 of them from the 23 (pp. 7-8). Study 2: 9 demonstrators interviewed on site and 14 in 4 later group interviews, 1 of them also interviewed on site (p. 8). Study 3: 98 questionnaires at a three-day music festival in 2009 (p. 24)."
- L37, replace with: "In the festival questionnaire, shared identity predicted relatedness (beta = .49, p < .01) with strength of social identity entered alongside (p. 28). Shared identity was linked to positivity and to intensity only through relatedness: the indirect effects were significant (.25 and .49, both p < .01) and the total effects were not (0.16, p = .10; 0.22, p = .18) (pp. 28-29)."
- L39, replace with: "Numbers are from the accepted manuscript, not the abstract."

Twin that the full text does contradict: `festival-crowds` L63, "Shared identity went with ... a more intense positive experience. Sample sizes were not read."

### 13. nyhan-2010-when-corrections-fail: confirmed-minor (W44)

Opened: note L28, L31 to L39; Crossref record (Political Behavior 32(2), 303-330; no abstract); OpenAlex records for this paper and for wood-2019 (no abstract on either); OpenAlex abstract of doi 10.1073/pnas.1912440117; the held wood-2019, nyhan-2021 and guess-2020 notes. No held page says this paper is the source of the term, and no sample size is held for this paper or for wood-2019, so "larger" has nothing under it. Corrections: L28, replace "This paper is the source of the term backfire effect." with "The result it is cited for is what later accounts call the backfire effect ([[nyhan-2021-backfire-durability]])." L39, replace "Later, larger studies did not find the effect." with "Later studies did not find the effect."

### 18. pinckney-2016-nonviolent-discipline: confirmed-minor (stale link, W46)

Opened: the cited URL (308 to https://civilresistance.org/resources/making-or-breaking-nonviolent-discipline-in-civil-resistance-movements, HTTP 200): title, author, series, "Published October 2016", 102 pages, a link to the PDF; no abstract, no line on NAVCO. The PDF (https://files.nonviolent-conflict.org/2018/08/ICNC-Monograph-Making-or-Breaking-Nonviolent-Discipline.pdf, 102 pages) at pp. 2, 5, 37 to 40, 44, 62, 82, 102. Every figure the auditor gives matches. No sentence of the note is contradicted: the three findings are the Summary's (p. 5) and "inclusive and non-hierarchical" is the back cover's wording (p. 102). The auditor's correction stands, with these exact pieces:

- `doi_or_url`: the civilresistance.org address above. `verified_via`: the PDF address.
- L34, last two sentences: "The ICNC address now redirects to a page with no abstract. Read in the open PDF: the Summary (p. 5), Chapter 2 (pp. 37-40), Table 3 (p. 44), Table 2 (p. 82) and the back cover (p. 102). Data: NAVCO 3.0 actions in 14 countries, 1991 to 2012, periods of non-democratic rule only (p. 37); 5,987 observations of the discipline outcome (p. 82). The monograph says it passed three blind peer reviews (p. 2)."
- Finding 1: "The share of recent nonviolent actions that were repressed predicts a break in discipline: from none to all, the predicted likelihood that an action stays nonviolent falls from about 98% to 79% (pp. 38-39). Repression of the single preceding action has no significant effect (p. 39)."
- Finding 2: "Concessions also precede it: from none to the highest observed share, the likelihood of keeping discipline falls by almost 40% (p. 39)."
- Finding 3: "Hierarchy lowers the likelihood of keeping discipline by 35% and visible internal disagreement raises it by 28%; diversity has little or no relation (p. 40; Table 3, p. 44). Hierarchy was present to some extent in all three case campaigns, so the author calls its effect hard to judge (p. 62). 'Inclusive' is the back cover's word (p. 102)."
- Drop "No numbers appear in the abstract." L43: "The publisher page says" becomes "The back cover (p. 102) says".

### 20. proulx-1991-underground-evacuation-messages: confirmed-minor (W44)

Opened: note L39, L63, L71; the open PDF (https://publications.iafss.org/publications/fss/3/843/view/fss_3-843.pdf, 10 pages), searched for unannounced, warned, informed, advance and aware, and read at the design and results sections; OpenAlex abstract of doi 10.1016/j.ssci.2020.105121; the PMC full text of that paper (PMC10620751, NCBI efetch), Table 2 and the Results sentence on delay; the held van-der-wal-2021 note. The paper calls them evacuations and exercises, run at about mid-day on five weekdays, and says only that the two staff in drill 2 knew. In the video study, delay was more likely with an alarm and less likely with staff guidance, and not more or less likely with a prerecorded or live announcement. "Consistent with" is loose, not false: two of three points agree and the third is a null. The auditor's "an alarm alone" is not what the table codes (alarm sounding, present or absent).

- L39, replace "Stage 2 ran five unannounced drills, on real passengers," with "Stage 2 ran five evacuation exercises on station users at about mid-day on weekdays (the paper does not say whether users were warned beforehand; the two staff in drill 2 knew a drill was coming),".
- L71, replace the first sentence with: "Partly consistent with later video coding ([[van-der-wal-2021-incident-videos]], different team, different method): there, too, videos with an alarm sounding were more often delayed (48.8% against 28.2%) and videos with staff guidance less often (20.0% against 41.9%), but neither prerecorded messages (35.0% against 34.9%) nor live announcements (28.6% against 35.7%, not significant) were linked to delay (Table 2)."
- L63, optional: drill 2 has a second mismatch, 16 (57%) of 31 judged it not a real emergency (16 of 31 is 52%).

Twins carrying "unannounced" for this study: `hypothesis-staff-guidance-cuts-delay` L126; `panic-myth` L43; `collective-fear` L92.

### Not re-opened (second look)

- BBC page for maybin-2017; the finding rests on the mark-2008 abstract.
- Bodies of the four comments on Melnikoff 2018 (no abstract on PubMed for three; publisher pages not tried).
- Nyhan 2010 abstract (none on Crossref or OpenAlex; publisher page not tried). PMC efetch for Nyhan 2021 returned the record and abstract only.
- Full texts of Milgram 1969, Nassauer 2019, McPhail 1983, Peisakhin 2018 and Shen 2025 (abstracts only). The Shen sample size and page are read from the held note.
