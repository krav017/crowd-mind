---
id: time-ordered-feed-leaves-affective-polarization-unchanged
type: claim
claim: "In two US field experiments (Facebook and Instagram in 2020, X in 2023), moving users from the platform's ranked feed to a time-ordered feed for 7 weeks to 3 months produced no statistically significant change in affective polarization"
grade: contested
supporting: [guess-2023-feed-algorithms, gauthier-2026-x-feed-algorithm]
opposing: [piccardi-2025-feed-reranking, stray-2026-prosocial-ranking-challenge, brady-2026-redesigning-algorithms-norms, bagchi-2024-algorithms-curb-misinformation, milli-2025-engagement-divisive-content]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. guess-2023, gauthier-2026, freiling-2025, bagchi-2024, milli-2025, thorp-2024, brady-2026, stray-2026 and piccardi-2025 notes opened; arXiv 2603.19626v2 opened for the sentence on the null results it lists. Library grep: 11 notes, as the claim says. Units: 2 for, one of them large and preregistered; the two errata to the Meta paper are still unread, so the lower grade, contested, stands. wording_check --offline --cross: 0 prose hits.", verdict: pass, r5_twins_sign: {date: 2026-12-27, checked: "Bergeron-Boutin 2026 full text opened (Europe PMC PMC13418747, 200): accepted 25 June 2026; Discussion para 9 names the feed-ranking test among those with large exposure effects and little effect on beliefs and attitudes; no word on an erratum; temporary changes for all users, of which the academics say they had no knowledge. All match. Neither list is right, since it does not test the switch. Errata still unread, so contested stands. Units 2 for, 4 against, 6 in all. wording_check offline cross on the whole file and a 7-word run test on the pages opened: 0 prose hits in the new text.", verdict: pass}}
librarian_countersign_p8: {date: 2026-12-26, checked: "New claim, full check from scratch; every sentence read against its note. guess-2023-feed-algorithms note: Facebook and Instagram, 2020 US election, consenting users randomly assigned to a reverse-chronological feed, 3 months, less time on the platforms, more political and untrustworthy content and less uncivil content on Facebook, no significant change in affective or issue polarization, abstract only with no sample size or interval, two errata recorded and unread: match. gauthier-2026 note: summer 2023, no platform cooperation, preregistered, 4,965 in the main sample, about 7 weeks, 76% on the ranked feed before, precisely estimated nulls on affective polarization built from feeling thermometers, point estimate in an unopened supplementary table, combined index 0.12 s.d. (0.04 to 0.21) when ranking was switched on and no move back when switched off, published 18 February 2026: match. piccardi-2025 (preregistered, 10 days, 1,256 users, about 2 points on a 100-point thermometer in opposite directions), stray-2026 (preprint, shares authors with Piccardi, five rankers on three platforms, September 2024 to February 2025, 0.03 s.d.), brady-2026 (Registered Report, Bluesky, 2,000 enrolled, 8 weeks, perceived animosity higher on the engagement feed, no thermometer measure recorded, researcher-built ranker) and bagchi-2024 (eLetter of 26 September 2024, emergency ranking changes, abstract only): match. salvi-2025 note records the Author Correction that made a contrast non-significant: match. Erratum records opened by the librarian today at Crossref: the paper's record lists two corrections, 10.1126/science.adu8261 dated 2024-12-05 and 10.1126/science.aeh2575 dated 2026-03-19; both erratum records opened (Science 386(6726) and 391(6791)), each marked as a correction to the paper and neither carrying an abstract or text. For the first, Crossref gives 2024-12-05 as the date of the correction and 2024-12-06 as the issue date; the claim uses the first, and the ten-week gap after the eLetter holds for both. No erratum text was read by anyone. The rule is applied as stated: a supporting source with a known erratum that nobody has read is not counted toward the solid rule, which leaves one counted unit, so contested. Both history rows are present (2026-12-20 solid, 2026-12-26 contested) with reasons, and the changelog carries both. Lists: 6 slugs exist, all verified true (the two supporting notes read draft pending the g-k signatures); supporting 2 units, opposing 3. The tests under What would change the grade are real and checkable; the way back to solid is reading both errata. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-20, grade: solid, reason: "first grading, phase 8 ledger gap W4, narrow version split from algorithms-drive-polarization: two verified experiments by teams with no shared author, on different platforms and in different years, report the same null for the same switch and outcome, and the X experiment is large and preregistered; the sentence is cut to what both abstracts state; the Meta leg is read from its abstract and has two unread errata, recorded as the first downgrade trigger"}
  - {date: 2026-12-26, grade: contested, reason: "lowered from solid on an open check, not on a finding against the claim. Science has published two errata to the Meta leg (2024-12-05 and 2026-03-19). After a second attempt neither text has been read: the Crossref and OpenAlex records for both DOIs opened on 2026-12-26 and carry no text, and the publisher page answered 403 on 2026-12-20. A leg with a known, unread correction does not count toward the solid rule, because a correction can change a result without a retraction (the library holds one such case, salvi-2025). That leaves one counted leg. The claim returns to solid, with no new source, once both errata are read and leave the affective polarization result unchanged."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  task: 'new claim for HANDOFF W4; re-check of the skeptic ruling of 2026-12-13 inside frontier/frontier-feeds-and-polarization.md'
  opened:
  - 'Notes read in full: guess-2023-feed-algorithms, gauthier-2026-x-feed-algorithm, brady-2026-redesigning-algorithms-norms, piccardi-2025-feed-reranking, bagchi-2024-algorithms-curb-misinformation, thorp-2024-context-matters; stray-2026-prosocial-ranking-challenge from Thesis to Key findings. All verified true.'
  - 'https://api.openalex.org/works/doi:10.1126/science.abp9364 (200): abstract rebuilt; consenting users assigned to a reverse-chronological feed; no significant change in affective or issue polarization, in political knowledge or in other main attitudes over 3 months; is_retracted false.'
  - 'https://api.crossref.org/works/10.1126/science.abp9364 (200): two corrections listed, 10.1126/science.adu8261 (2024-12-05) and 10.1126/science.aeh2575 (2026-03-19). Their Crossref, PubMed (PMIDs 39637002, 41855352) and Europe PMC records carry no text; the publisher page answered 403. Content not read.'
  - 'https://api.openalex.org/works/doi:10.1038/s41586-026-10098-2 (200): abstract rebuilt; active US users, ranked or time-ordered feed for 7 weeks; neither switch significantly affected affective polarization or partisanship; is_retracted false.'
  - 'https://www.nature.com/articles/s41586-026-10098-2 (200): results text describes precisely estimated nulls for partisanship and affective polarization in both directions; affective polarization is built from feeling thermometers; the discussion calls the null consistent with the Meta study.'
  - 'Author lists of the two supporting notes compared by script: no shared surname; neither note has a shares_authors_with link; groups are meta-2020-election and none.'
  searched: 'library grep for chronological, time-ordered and newest-first: 11 notes. python3 tools/twins.py --slug for guess-2023-feed-algorithms and gauthier-2026-x-feed-algorithm: no failed replication or retraction of either recorded; critiques recorded are bagchi-2024, freiling-2025 and the two errata.'
  grade_decision: 'solid, for this sentence only. The 2026-12-13 ruling is confirmed with a narrower sentence: it now names the two experiments and says no statistically significant change, which is what both abstracts state.'
  open_check: 'The two errata to the Meta paper are unread. If either changes the affective polarization result, the grade falls to contested.'
  pass_2:
    date: 2026-12-26
    task: 'work/brief-ledger-r3.md items e and f'
    opened:
    - 'https://api.crossref.org/works/10.1126/science.adu8261 (429 twice, then 200 on a third request some minutes later, 2,314 bytes): erratum record, correction to 10.1126/science.abp9364 dated 2024-12-05, Science 386(6726); no abstract or text.'
    - 'https://api.crossref.org/works/10.1126/science.aeh2575 (200, 2,230 bytes): erratum record, correction to the same paper dated 2026-03-19, Science 391(6791); no abstract or text.'
    - 'https://api.openalex.org/works/doi:10.1126/science.adu8261 and https://api.openalex.org/works/doi:10.1126/science.aeh2575 (both 200): type erratum, closed access, no abstract, no full text held.'
    - 'https://api.openalex.org/works/doi:10.1126/science.abp9364 (200): is_retracted false; abstract rebuilt, still stating no significant change in affective polarization over the 3-month period.'
    - 'Notes read as they stood on 2026-12-26: guess-2023-feed-algorithms, gauthier-2026-x-feed-algorithm, bagchi-2024-algorithms-curb-misinformation, thorp-2024-context-matters; salvi-2025-conversational-persuasiveness-gpt4 for its Author Correction.'
    not_opened: 'The text of either erratum. science.org was not requested again (403 on 2026-12-20; the brief limits the retry to Crossref and OpenAlex).'
    searched: 'library grep 2026-12-26 for notes that link guess-2023-feed-algorithms: 25 notes. None dated after 2026-03-19 records, from an opened full text, what the Meta feed paper finds on affective polarization. Supporting lists of the other 7 claims graded solid checked for notes that record an unread erratum or correction: none.'
    changes:
    - 'grade: solid to contested; grade_history row added.'
    - 'Why this grade: the paragraph headed "The rule" is replaced by the rule as re-applied, the open check on the two errata, what still points to the null, and the dates of the critique and the first erratum.'
    - 'Limits, Meta-leg bullet: shortened to point at the rule paragraph; says the abstract served today may not be a corrected one.'
    - 'What would change the grade: rewritten for a contested claim. First line is the way back to solid (read both errata). The old first downgrade trigger is now a trigger toward dead for the two-experiment sentence.'
    - 'Cards line added for item e (engagement-ranking): the card stays contested under the parent claim.'
    decision_rule: 'A supporting leg with a known, unread correction notice is not counted toward the solid rule until the notice is read. Applied to this claim only; no other solid claim has such a leg.'
    lists: unchanged.
    status_change: 'none. Stays draft; reviewer_agent left empty for the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [milli-2025-engagement-divisive-content, freiling-2025-industry-control-reply], thin_lines_changed: 1, r5_twins: {date: 2026-12-27, added: [bergeron-boutin-2026-untrustworthy-sources-meta], changed: "the 2026 paper of the Meta project restates the feed null after both errata: same team, no erratum text, so the check stays open; its account of the temporary changes added; in neither list, since it does not test the switch; units 2 for, 4 against; grade unchanged"}}
---
## Why this grade

Parent claim: [[algorithms-drive-polarization]]

The parent is graded contested. This is the narrow null inside it. It is about a switch, not about feed content in general. Take people who use a platform's own ranked feed. Give them a newest-first feed. Measure their feeling toward the two parties some weeks later. Two teams did that.

- [[guess-2023-feed-algorithms]]: Facebook and Instagram during the 2020 US election, run by academics together with Meta researchers. Consenting users were randomly assigned to a reverse-chronological feed in place of the default ranked feed, for 3 months. They spent less time on the platforms and saw different content. Affective polarization did not change significantly, and neither did issue polarization (note, Method; Key findings; abstract only, with no sample size and no interval).
- [[gauthier-2026-x-feed-algorithm]]: X in summer 2023, run without the platform's cooperation and preregistered. The main sample is 4,965 active US users from a survey panel, paid to stay on a randomly assigned feed for about 7 weeks. 76% had used the ranked feed before the study. Moving off the ranked feed did not significantly change affective polarization, which was built from feeling thermometers. The paper's text calls the estimate a precise null (note, Method; Key findings). The point estimate sits in a supplementary table that was not opened.

The rule, re-applied on 2026-12-26. On a count, the rule for solid is met for this sentence and for nothing wider: two verified sources, no shared author, different platforms, companies, years and data, and the X experiment is large and preregistered. The grade is lowered to contested all the same, because one of the two legs cannot be confirmed as it now stands in print.

- Science has published two errata to the Meta paper, on 2024-12-05 (doi 10.1126/science.adu8261) and 2026-03-19 (doi 10.1126/science.aeh2575).
- Neither text has been read. On 2026-12-20 the publisher page answered 403. On 2026-12-26 the Crossref and OpenAlex records for both DOIs were opened: each gives a title, a date and the link to the corrected paper, and none carries the text of the correction.
- The skeptic's check asks for a search for corrections and retractions of each key study. Two corrections found and none read leaves that check open.
- A correction can change a result without a retraction. The library holds one case: an Author Correction turned a significant contrast in the Salvi debate study into a non-significant one ([[salvi-2025-conversational-persuasiveness-gpt4]], Replication and critique).
- So a leg with a known, unread correction is not counted toward the rule until the correction is read. That leaves one counted leg, and one study is contested at best.

What still points to the null holding. The Meta paper is not retracted (OpenAlex record, 2026-12-26). Both notices are typed as corrections or errata (Crossref and OpenAlex records). The X paper appeared on 18 February 2026, after the first erratum, and its discussion calls its own null consistent with the Meta study (Nature full text, opened 2026-12-20). Two later sources have now been opened. [[stray-2026-prosocial-ranking-challenge]], revised on 18 August 2026, five months after the second erratum, still lists the Meta time-ordered-feed test among experiments with null effects on polarization (arXiv HTML, version 2, opening section, opened 2026-12-27). Three of its authors, Guess, Tucker and Wojcieszak, are also authors of the Meta paper. The second is [[bergeron-boutin-2026-untrustworthy-sources-meta]], a paper of the Meta project itself, accepted in June 2026, after both errata. Its Discussion (para 9; PMC13418747, opened 2026-12-27) names the feed-ranking test among experiments of the project that changed exposure much and beliefs and attitudes little. It does not mention the errata, and that sentence does not name affective polarization. Both are mentions in passing by author teams with a stake in the result. Neither is the text of an erratum, so the check stays open. No source in the library reports a changed result. The grade marks an open check. It is not a finding against the claim.

One date is worth noting. The first erratum came ten weeks after a critique of the Meta experiment's control feed was posted as a Science eLetter on 26 September 2024 ([[bagchi-2024-algorithms-curb-misinformation]], Method). Whether the erratum answers that critique is not known. Only the dates were read.

Limits. Each one narrows what the sentence may be used for.

- A null means not detected. The Meta abstract says the change was not significant, and the note holds no interval. Small effects are not ruled out by anything on record here.
- Each platform has one test. The X study repeats the Meta result with another ranker, another company and another year. It is not a rerun on the same platform.
- The Meta leg is read from its abstract, and its two errata are unread (see the rule above). The abstract read is the one OpenAlex serves today; it may be the original and not a corrected one.
- In the Meta experiment the ranked control feed may not have been the everyday ranker. A critique reports temporary emergency ranking changes after the election, which the paper did not account for ([[bagchi-2024-algorithms-curb-misinformation]], Key findings; abstract only). The project's own 2026 paper confirms that Meta made temporary changes for all users around the election, and says the academic authors did not know of them ([[bergeron-boutin-2026-untrustworthy-sources-meta]], Key findings). That bears on what "ranked" meant in that leg. The critique reports no effect on attitudes. A later letter by other authors says the Meta team's reply accepts that other ranking choices might have given other results; the reply itself has not been read ([[freiling-2025-industry-control-reply]], Key findings).
- One person's feed changed. Everyone else's stayed ranked. The result says nothing about a whole network switching at once.
- Length: 7 weeks and 3 months. Nothing here covers years.
- People: users in the United States, consenting on Meta, paid and active on X.
- Outcome: feeling toward the parties. On X, switching the ranked feed on moved a combined index of policy and current-event views by 0.12 s.d. (95% CI 0.04 to 0.21), and switching it off did not move those views back (gauthier-2026 note, Key findings). So this claim does not cover issue attitudes, and it does not cover switching ranking on, which has one test.

Strongest counter-evidence, stated fairly. No source in the library finds that this switch changes affective polarization (searched: library grep 2026-12-20 for chronological, time-ordered and newest-first; 11 notes; the two supporting notes are the only ones that randomly assign a platform's own ranked feed against a time-ordered feed and measure the user's own affective polarization). Four results show the null does not carry over from the switch to what a feed contains.

- [[piccardi-2025-feed-reranking]]: a preregistered 10-day experiment with 1,256 X users, 3 days of baseline and 7 of reranking. Moving hostile political posts down or up shifted feeling toward the other party by about 2 points on a 100-point thermometer, in opposite directions. In the preprint both 95% intervals come close to zero: 0.15 to 4.06 and -4.79 to -0.17 (note, Method; Key findings).
- [[stray-2026-prosocial-ranking-challenge]]: a preprint that shares authors with the Piccardi study, so the two are one line of evidence. Five researcher-built rankers on Facebook, Reddit and X ran from September 2024 to February 2025. Pooled, the affective polarization index fell by 0.03 s.d. (note, Method; Key findings).
- [[brady-2026-redesigning-algorithms-norms]]: a Registered Report on Bluesky with 2,000 people enrolled, over 8 weeks around the 2024 election. Users on a researcher-built engagement feed perceived more animosity between the parties than users on a reverse-chronological feed (note, Key findings; abstract). That is a belief about how much the parties dislike each other. It is not the user's own feeling. The brady-2026 note, written without the paywalled main text, records no thermometer measure (searched: note, Method and Key findings). The ranker was built by the authors, not by a platform.
- [[milli-2025-engagement-divisive-content]]: an audit that set each of 806 Twitter users' ranked timeline beside a time-ordered one in February 2023. Ranking pushed up posts hostile to the other side, and users said such posts made them feel worse about it (note, Method; Key findings). That is their own report on posts they had just read. It is not a change measured over weeks.

How these fit. A time-ordered feed is not a low-hostility feed. In the Meta experiment it raised political and untrustworthy content while lowering uncivil content on Facebook (guess-2023 note, Key findings). The switch changes many things at once, and a null on the bundle does not show that each part is inert.

## What would change the grade

Up to solid, with no new source:
- Both errata to the Meta paper are read and neither changes the affective polarization result or its significance. The [[guess-2023-feed-algorithms]] note then records what each erratum changes, and the rule above is met in full. The publisher page blocks scripts, so this needs a person with a browser, or a library copy of the two notices.

Stays contested, with a narrower sentence:
- An erratum changes what "the platform's ranked feed" was in the Meta leg, for example by recording the emergency ranking changes. The null could stand, but the sentence would have to say which ranker was switched off.

Down, toward dead for the sentence as written:
- Either erratum changes the affective polarization result of the Meta leg or its significance. The sentence names two experiments and would then be true of one.
- A preregistered experiment that assigns a platform's own ranked feed against a time-ordered feed for 7 weeks or more and finds a significant change in affective polarization.
- An independent reanalysis of the Meta data that overturns its null.

Wider versions, none granted today:
- "Feed ranking has no effect on affective polarization." This claim does not say that, and the reranking results above speak against it.
- Beyond 3 months, or for a whole network: no test in the library.
- Switching ranking on: one test, on X.

Cards. [[engagement-ranking]] carries this null as one line of evidence. That card states a wider claim and stays contested under the parent claim, whatever grade this sentence holds.

Needed in the library: the text of both errata first; then a full-text reading of the Meta feed paper with the interval for affective polarization, and Supplementary Table 2.16 of the X paper for its point estimates.
