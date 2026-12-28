---
id: allcott-2020-welfare-effects-social-media
type: source-note
title: "The Welfare Effects of Social Media"
authors: ["Allcott, Hunt", "Braghieri, Luca", "Eichmeyer, Sarah", "Gentzkow, Matthew"]
year: 2020
venue: "American Economic Review, 110(3), 629-676"
doi_or_url: 10.1257/aer.20190658
verified: true
verified_via: https://api.crossref.org/works/10.1257/aer.20190658
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
shares_authors_with: [allcott-2024-deactivation-2020-election]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. OpenAlex author lists of this paper and braghieri-2022: Braghieri is the only shared author, and the data differ (a 2018 trial against the college rollout). Stated in the text without a link: accepted; a link would move social-media-harms-teen-mental-health from 8 to 7 units and no grade. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review_2:
  verdict: minor
  date: 2026-12-14
  checked:
    - "Crossref re-opened (https://api.crossref.org/works/10.1257/aer.20190658): title, four authors in order, AER 110(3) 629-676; no updated-by. OpenAlex W2911601927: is_retracted false. Publisher abstract re-read at https://www.aeaweb.org/articles?id=10.1257/aer.20190658, including item (iv) that the indexed copies truncate. Each Key findings bullet matches it."
    - "librarian_fix checked: both Asimovic links resolve to notes verified today; the Bosnian sentence (lower out-group regard; lower news knowledge and anxiety) matches that study's Results in PMC8237683; the Cyprus sentence (preregistered, same team, could not reject zero) matches its abstract."
    - "Critique search: OpenAlex cites filter with title searches for replication, comment, reanalysis, deactivation and welfare effects on 2026-12-14; no comment or reanalysis of this paper; deactivation follow-ups are allcott-2024 (cited), Ventura 2025 (WhatsApp, Brazil) and a 2026 AI-deactivation preprint, none a replication of this design."
    - "Linked opposing notes lemahieu-2025 and ferguson-2025 re-read: both are verified and support 'no reliable average effect' with the dispute stated."
  fixes:
    - "Method: 'Some users were paid to deactivate' changed to 'assigned to switch off'. Payment is not in any page opened (abstract at AEA, Crossref, OpenAlex; NBER and AEA PDF returned 403); marked not verified."
    - "Method: rewrote the timing phrase, which shared a 7-word run with the abstract."
  note: "independence_group is empty. allcott-2024 shares the first author and Gentzkow with this paper but sits in group meta-2020-election (shared dataset). By CLAUDE.md the two are not independent lines; any solid grade must not count them as two."
librarian_fix:
  date: 2026-12-14
  changed: "Replication and critique: the two Asimovic deactivation trials, cited before by DOI with no note, now link their notes asimovic-2021-facebook-deactivation-bosnia and asimovic-2023-deactivation-replication-cyprus; the Cyprus rerun is marked as same-team; one sentence added that the Bosnian trial also found lower news knowledge and lower anxiety (PNAS full text, PMC8237683, Results). Status lowered to draft for skeptic re-check."
librarian_fix_p8:
  date: '2026-12-26'
  agent: librarian
  triage: 'work/recheck-r4-part3-fails.md, Fail 1, correction 1'
  opened:
  - 'https://web.stanford.edu/~gentzkow/research/facebook.pdf (200, 3,416,916 bytes, 122 PDF pages): the authors copy dated 8 November 2019. Read in whole: main text pp. 3, 13, 15, 21; Online Appendix pp. 19-23. Read in part: pp. 2, 10-11, 14, 16, 18, 22; Online Appendix pp. 14, 17, 24 and 56 (Figure A35). The AER version of record was not opened; its PDF answered 403 on 2026-12-14 and was not tried again.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11126999&retmode=xml (200): the 2020 study, turnout and Trump-vote paragraphs re-read for the comparison sentences in Replication and critique.'
  changed:
  - 'Method: copy read and pages read are stated. Recruitment, the 102-dollar payment, the randomized sample of 1,661 (580 and 1,081) and the estimand are now given with page locators. The two not-verified lines on sample size and payment are replaced; the 2026-12-14 change away from the word paid is reversed, because p. 2 states the payment.'
  - 'Key findings: turnout added. Voter-file measure, 81% match rate, 0.03 (SE 0.03) in the records, -0.03 (SE 0.02) by self-report, the two robustness samples, the over-report of voting, and the engagement index. Each null is worded as not detected.'
  - 'Key findings: the secondary vote-preference item added (-0.04, SE 0.02, p = 0.06, q = 0.08), with what the item measures and the two caveats the authors give.'
  - 'Key findings: the polarization index split into its measures. Beyond the brief; added because the page read shows that the party-feeling measure alone was not a detected effect, and citers use this study on affective polarization.'
  - 'Replication and critique: the 2020 study is named as a second trial with a turnout outcome by overlapping authors; the vote-preference items of the two trials are set side by side; one sentence on which polarization measures moved.'
  - 'What it changes in the map: one sentence on what the turnout null does and does not show.'
  not_done:
  - 'HANDOFF 5a optional item (two 24-hour deactivation periods for all participants) was not taken up; those pages were not read in full.'
skeptic_resign_e_p8:
  date: 2026-12-26
  verdict: minor
  checked:
    - "git diff 67f6455 read line by line. The authors' copy was fetched again (https://web.stanford.edu/~gentzkow/research/facebook.pdf, 200, 3,416,916 bytes, dated 8 November 2019) and every added figure was read at its locator: p. 2 (2,743 recruited; under $102 randomized; treatment paid), p. 10 ($102 in exchange for deactivation), pp. 10-11 (offer prices $102 and $0), p. 13 (L2 match on name, birth year, zip code), p. 15 (both secondary items and the reasons given), p. 16 (1,661; 580; 1,081), p. 18 (local average treatment effects), p. 21 (turnout three points up and three down, neither detected; voted Republican p 0.06, adjusted 0.08, secondary), p. 22 and footnote 22 (index 0.16; p 0.09 without congenial news exposure), p. 3 (affective polarization not significantly reduced)."
    - "Online appendix tables: A6 and A7 (81%, no detectable difference in match rate), A8 (0.03, SE 0.03, 1,341, control mean 0.71; 0.02, SE 0.02, 1,661; 0.02, SE 0.03, 818), A9 (0.43), A10 (Voted 0.03, SE 0.03, p 0.32; party affective polarization -0.06 SD, SE 0.04, p 0.16; congenial news exposure -0.20, SE 0.05; issue polarization -0.10, SE 0.04, p 0.01; vote polarization -0.00, SE 0.02, p 0.91), A11 (Voted Republican -0.04, SE 0.02, p 0.06, q 0.08; self-report -0.03, SE 0.02, p 0.18), A12 (polarization index -0.16, SE 0.04; engagement index 0.07, SE 0.06, p 0.27); OA pp. 14 and 17 (item wording; range -1 to 1). Every study figure matches."
    - "Comparison sentences on the 2020 study checked against PMC11126999 (NCBI efetch, 200): turnout by self-report and by a match to state voting records, not significant; Trump vote -0.026, Q = 0.076, preregistered threshold Q below 0.05. They match that text and the allcott-2024 note."
    - "Nulls: each is worded as not detected; no sentence says no effect. wording_check --offline --notes: 0 prose hits, 0 quote-rule hits. Own run check against the PDF text and the PMC text: no shared run of 7 words."
    - "Payment: the 2026-12-14 skeptic fix was right for the pages then open and is wrong against the page. p. 2 says the treatment group was paid to deactivate and p. 10 gives $102 in exchange for deactivation. The reversal stands."
  fixes:
    - "Method: the page count of the copy read 122; pdfinfo and pypdf both give 121 (63 pages of main text, 58 of online appendix). Corrected in the body. The librarian_fix_p8 record and work/fix-librarian-E-handoffs.md still say 122; read them as 121."
    - "Method: 'the control group was offered nothing' now ends 'for deactivating'. Page 10 says every participant was paid for surveys."
    - "Replication and critique: 'a preregistered threshold of 0.05' now reads 'that study's preregistered threshold', since no opened page gives a preregistered threshold for the 2018 trial."
  note: "Not changed today, for the librarian: Method still says the others kept using Facebook. Page 10 of the copy says every participant was asked to keep the account deactivated for 24 hours after midline and after endline. HANDOFF 5a stays open. Two measures carry it is the note's summary; the paper's words are that those two effects are the largest and significant, and footnote 22 says the index holds with any one measure left out."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the source for the fourth finding, which the indexed abstract truncates"
    - "added the Asimovic 2021 and 2023 deactivation trials as missing counter-evidence (no notes yet)"
redteam_fix_r1: {date: 2026-12-26, changed: "The well-being dispute now carries both sides held in the library: the exploratory reanalysis by abstinence length and the 2020 trial's own well-being result, each written from its held note with its limit; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line; only the well-being sentences and the dependents line changed. Abstracts opened at OpenAlex and Crossref: Thrul 2025 (10.1037/ppm0000574: d = -0.175 under 1 week, 0.156 for 1 week or longer), the 2020 trial's well-being paper (10.1257/pol.20240806: AEJ Policy 18(4) 188-207, 0.060 SD on a combined index of happiness, depression and anxiety, control group off for the first week only), Lemahieu 2025 and Ferguson 2025. All match. No library note exists for 10.1257/pol.20240806 (grep). Full text of this paper not re-read today; its figures were checked on 2026-12-26 and are unchanged. Dependents line compared with grep. No shared run of 7 words with the abstracts opened.", verdict: pass}
librarian_twin_r5: {date: 2026-12-27, changed: "one sentence added on the author shared with braghieri-2022; no link set; deps line lists the citing files"}
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to the 2020 deactivation study, which the text already counts as the same line of evidence; body unchanged; author lists and author IDs opened today at OpenAlex"}
skeptic_twin_r8: {date: 2026-12-27, checked: "Author lists opened at OpenAlex: Allcott first and Gentzkow on both; same question. Joined to the Meta group; affective-polarization, algorithms-drive-polarization and the Meta case already call the two one line. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
Leaving Facebook for a month changes how people spend time, what they know and how divided they are. The platform as a whole, not one ranking rule, is the treatment.

## Method
A randomized field experiment in the United States. Some users were assigned to switch off Facebook for a four-week stretch that ended with the 2018 midterm election. Others kept using it. Record opened at Crossref; abstract read at Crossref and OpenAlex. The abstract gives no sample size and names no payment.

Full text read on 2026-12-26 in the authors' copy dated 8 November 2019 (https://web.stanford.edu/~gentzkow/research/facebook.pdf, 121 PDF pages). This is not the journal's version of record. The AER print was not opened, so page numbers below are this copy's and may differ from the journal's. The copy's online appendix has its own page numbers, written here as OA p. Read in whole: main text pp. 3, 13, 15 and 21; OA pp. 19-23. Read in part, for the passages cited below: pp. 2, 10-11, 14, 16, 18 and 22; OA pp. 14, 17, 24 and 56 (Figure A35). The rest of the paper was not read.

From that copy: 2,743 users recruited through Facebook ads named the price at which they would deactivate for four weeks. Those who named less than $102 were randomized. The treatment group was paid $102 to deactivate; the control group was offered nothing for deactivating (pp. 2, 10-11). This randomized group, which the paper calls the impact evaluation sample, has 1,661 people: 580 in treatment and 1,081 in control (p. 16). The estimates are local average treatment effects, meaning effects for people whom the payment moved to deactivate (p. 18).

## Key findings
- Deactivation cut online activity and raised offline activity, such as watching television alone and time with family and friends.
- It lowered factual news knowledge and lowered political polarization.
- It raised subjective well-being.
- After the study, the deactivation group used Facebook less and valued it less. The Crossref and OpenAlex copies of the abstract drop part of this item; the full sentence was read on the publisher page (https://www.aeaweb.org/articles?id=10.1257/aer.20190658).
- The abstract gives no effect sizes. Every figure below comes from the full text.

From the full text (authors' copy of 8 November 2019; locators as in Method):
- Turnout in the 2018 midterm was measured in two ways. The planned measure matched participants to a voter file from the data firm L2, using name, year of birth and zip code (p. 13). A survey item also asked people at endline whether they had voted. The analysis plan ranked that item as secondary, since the voter-file measure replaces it (p. 15).
- Match rate: 81% of the 1,661 participants were found in the voter file. The rate did not differ detectably between treatment and control (OA p. 19; Table A7, OA p. 20). That leaves 1,341 matched people (Table A8, OA p. 21).
- Turnout in the voting records: an effect was not detected. The estimate is 0.03, or 3 percentage points up, with a standard error of 0.03 and an unadjusted p of 0.32. It rests on the 1,341 matched people; 0.71 of the matched control group voted (p. 21; Table A10, row `Voted`, OA p. 22; Table A8, column 1, OA p. 21).
- Two other samples read the same way. Counting every unmatched person as a non-voter gives 0.02 with a standard error of 0.02 (1,661 people). Keeping only the 818 people matched under the strictest rule gives 0.02 with a standard error of 0.03 (Table A8, OA p. 21).
- Self-reported turnout: an effect was not detected either, and the sign is reversed. The estimate is -0.03 with a standard error of 0.02 and an unadjusted p of 0.18 (p. 21; Table A11, row `Voted (self-report)`, OA p. 23).
- Self-reports overstate voting. Among uniquely matched people whom the records show as non-voters, 43% said at endline that they had voted (Table A9, OA p. 21).
- These are non-detections, not proof of a zero. The tables print standard errors and p-values and no confidence intervals. A standard error as large as the estimate leaves room for a turnout effect of a few points in either direction; that is this note's reading, not a sentence in the paper.
- The political engagement index combines the voter-file turnout measure with clicks on a politics email. Its estimate is 0.07 standard deviations with a standard error of 0.06 and a p of 0.27 (Table A12, OA p. 24).
- Vote preference, a secondary outcome. The item `Voted Republican` is not a ballot record. It is a survey answer on a scale from -1 to 1: which party's congressional candidate the person voted for, or would have voted for if they did not vote, weighted by how convinced they were (p. 15; OA pp. 14 and 17). The estimate is -0.04 with a standard error of 0.02; the unadjusted p is 0.06 and the adjusted value is 0.08 (p. 21; Table A11, OA p. 23). The authors call this marginally significant and say deactivation may have lowered support for Republican congressional candidates. They attach two caveats of their own: the outcome was labelled secondary in the analysis plan (p. 21), and it was labelled so because they expected its estimates to be too noisy to be useful (p. 15).
- A related measure inside the polarization index, vote polarization, scores how strongly a person prefers the candidate of their own party. Its estimate is -0.00 with a standard error of 0.02 and a p of 0.91 (Table A10, OA p. 22).
- What the polarization finding covers. The index of seven measures dropped 0.16 standard deviations, with a standard error of 0.04 (pp. 3, 22; Table A12, OA p. 24). Two measures carry it: congenial news exposure (-0.20 standard deviations, standard error 0.05) and issue polarization (-0.10, standard error 0.04, p = 0.01). For party affective polarization, the gap in warmth toward one's own party and the other party, an effect was not detected: -0.06 standard deviations, standard error 0.04, p = 0.16 (Table A10, OA p. 22; pp. 3, 22). The authors report that the index result survives dropping any one measure, but that without congenial news exposure the estimate shrinks and its p rises to 0.09 (p. 22, footnote 22).

## Replication and critique
No retraction on the OpenAlex record. The same lead authors ran a much larger deactivation study in 2020 with the platform's cooperation, [[allcott-2024-deactivation-2020-election]]. There the effects on affective and issue polarization were close to zero. So the polarization result did not repeat in the bigger sample, while the loss of news knowledge partly did. The 2018 drop was in the index, in issue polarization and in congenial news exposure; on party affective polarization alone the 2018 trial had not detected an effect either (Key findings). The 2020 study also measured turnout, by self-report and by a match to state voting records, and again detected no significant effect (full text of that study, PMC11126999, re-read 2026-12-26). So the library holds two randomized deactivation trials with a turnout outcome, not one. Allcott and Gentzkow are authors of both, so the two are one line of evidence, not two. In both trials a vote-preference item moved away from the Republican side and stayed above 0.05 after adjustment for multiple tests: here 0.08 on a secondary item, there Q = 0.076 on a Trump-vote item, against that study's preregistered threshold of 0.05. The well-being gain is also disputed: pooled abstinence experiments in [[lemahieu-2025-social-media-abstinence]] and [[ferguson-2025-social-media-experiments]] find no reliable average effect. The dispute has two sides in the library. A reanalysis of the Ferguson data, [[thrul-2025-reanalysis-abstinence-length]], splits those experiments by length and reports a small gain for breaks of 1 week or longer (d = 0.156) and a small worsening for shorter ones (d = -0.175); the split was chosen after the results were known, so it is exploratory. The 2020 trial's own well-being paper (American Economic Journal: Economic Policy 18(4), 188-207, doi 10.1257/pol.20240806; described in [[allcott-2024-deactivation-2020-election]], no note of its own) reports that six weeks off Facebook improved a combined measure of happiness, depression and anxiety by 0.060 SD against a 1-week control. It comes from the same lead authors, so it is not independent support for this paper. One author, Braghieri, also wrote [[braghieri-2022-social-media-mental-health]] on Facebook's arrival at colleges (author lists opened at OpenAlex, 2026-12-27). That study uses other data and shares no other author, so the notes are not linked, but it is not a fully separate voice. Participants knew their condition, so self-reports may carry demand effects. Deactivation does not always point the same way: a one-week trial in Bosnia and Herzegovina found that people who deactivated reported lower regard for ethnic out-groups ([[asimovic-2021-facebook-deactivation-bosnia]]), and a preregistered rerun in Cyprus by the same team could not reject a zero effect ([[asimovic-2023-deactivation-replication-cyprus]]). The Bosnian trial also found lower news knowledge and lower anxiety after deactivation, in line with this paper.

## What it changes in the map
It is the best early causal evidence that using a platform adds to polarization, and it is now weakened by its own larger follow-up. It tests the whole platform. It cannot separate the feed algorithm from the network, the content or the time spent. On voting it is a second randomized test of platform access, beside the 2020 study, and it comes from an overlapping team. It did not detect a turnout effect in voting records or in self-reports, and its standard errors are too wide to show that there is none.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`; claims: `[[algorithms-drive-polarization]]`, `[[social-media-harms-teen-mental-health]]`; cases: `[[meta-election-studies-2020]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`; other notes: `[[allcott-2024-deactivation-2020-election]]`, `[[asimovic-2021-facebook-deactivation-bosnia]]`, `[[asimovic-2023-deactivation-replication-cyprus]]`, `[[boxell-2017-internet-use-polarization]]`, `[[braghieri-2022-social-media-mental-health]]`.
