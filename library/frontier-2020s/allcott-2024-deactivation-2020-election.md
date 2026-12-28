---
id: allcott-2024-deactivation-2020-election
type: source-note
title: "The effects of Facebook and Instagram on the 2020 election: A deactivation experiment"
authors: ["Allcott, Hunt", "Gentzkow, Matthew", "Mason, Winter", "Wilkins, Arjun", "Barberá, Pablo", "Brown, Taylor", "Cisneros, Juan Carlos", "Crespo-Tenorio, Adriana", "Dimmery, Drew", "Freelon, Deen", "González-Bailón, Sandra", "Guess, Andrew M.", "Kim, Young Mie", "Lazer, David", "Malhotra, Neil", "Moehler, Devra", "Nair-Desai, Sameer", "Nait El Barj, Houda", "Nyhan, Brendan", "Paixao de Queiroz, Ana Carolina", "Pan, Jennifer", "Settle, Jaime", "Thorson, Emily", "Tromble, Rebekah", "Velasco Rivera, Carlos", "Wittenbrink, Benjamin", "Wojcieszak, Magdalena", "Zahedian, Saam", "Franco, Annie", "Kiewiet de Jonge, Chad", "Stroud, Natalie Jomini", "Tucker, Joshua A."]
year: 2024
venue: "Proceedings of the National Academy of Sciences, 121(21), e2321584121"
doi_or_url: 10.1073/pnas.2321584121
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2321584121
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: meta-2020-election
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Full text opened at PMC11126999: the six items of the participation index, the drops of 0.167 and 0.090 standard deviations with P and Q below 0.01, and the online items behind the Facebook drop: match. Record at OpenAlex: not retracted; the 2026 correction is already in the note. Deps line equals a fresh grep. wording_check offline and a 7-word run test against the full text: 0 hits.", verdict: pass}
last_checked: 2026-12-27
librarian_fix:
  - date: 2026-12-14
    changes:
      - "Full text re-opened through Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11126999/fullTextXML). Confirmed and added: the primary analysis samples (19,857 Facebook, 15,585 Instagram) are limited to people who used the platform more than 15 minutes a day at baseline; on Facebook they are what remained of 10.6 million invited and 52,821 willing to deactivate; samples are weighted to US platform users on race, party, education and (among heavier users) baseline activity. The skeptic's Method sentence (27% assigned to 6 weeks, control paid to deactivate for 1 week) matches the text and is kept."
      - "Thesis and What it changes now carry the scope: heavier users, against a 1-week-deactivation control."
      - "Follow-ups recorded in Replication and critique. Emotional-state companion: OpenAlex W4409633598 (NBER w33697, April 2025) and W7224252896 with Crossref https://api.crossref.org/works/10.1257/pol.20240806 (AEJ: Economic Policy 18(4) 188-207, November 2026); abstract read on both; author's copy listed on https://allcott.people.stanford.edu/research. Average-user paper: OpenAlex W4412653049 and Crossref 10.2139/ssrn.5341362 give title, three authors and 2025 only; no abstract on either; SSRN page 403 (curl and web fetch); not on Allcott's Stanford research page; one web search found no other copy. Its content was not read."
    resolved: "2026-12-14, skeptic, verdict minor. Full text re-opened (Europe PMC fullTextXML for PMC11126999): recruits and primary analysis samples limited to more than 15 min a day at baseline; 27% to 6 weeks, control paid to deactivate for 1 week; 10.6 million invited, 52,821 consented and willing, 19,857 in the Facebook primary sample; weighting on race, party, education and baseline activity. All match. Thesis and What it changes carry the scope. AEJ follow-up: Crossref https://api.crossref.org/works/10.1257/pol.20240806 re-opened (AEJ: Economic Policy 18(4) 188-207, November 2026; abstract gives 0.060 SD Facebook and 0.041 SD Instagram against controls who deactivated for the first of the six weeks; exploratory split over-35 and women under 25); OpenAlex W4409633598 (NBER w33697) gives the same. SSRN 5341362: Crossref and OpenAlex W4412653049 re-opened, no abstract on either; SSRN page returned 403; Allcott's research page lists the emotional-state paper but not this one. Not-read statement is accurate. All three redteam_round4 defects resolved: sample description, 15-minute scope with 1-week control, both follow-ups recorded with their effect on the reading. Fixed in place: one 7-word run shared with the full text (Method, 15-minute sentence) reworded."
critscan_fix:
  date: 2026-12-14
  found: "PNAS correction, doi 10.1073/pnas.2607249123, published 18 March 2026 (Crossref record https://api.crossref.org/works/10.1073/pnas.2607249123 lists it as a correction to this article). Its text, read through the PMC efetch service (PMC13011935), says a reviewer had received a 2021 grant from a Facebook research programme within 48 months of the review and this should have been disclosed; the article was updated to add the disclosure."
  changed: "Replication and critique records the correction and states that it changes no result; the 'no retraction' line now gives a searched list. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Crossref record for 10.1073/pnas.2607249123 re-opened: correction to this article, published 18 March 2026, PNAS 123(12). Text re-read through PMC efetch (PMC13011935): reviewer received a 2021 grant from a Facebook research programme within 48 months before the review; disclosure added; no data or result changed. Matches the note. Crossref update filter for the original DOI lists only this correction; OpenAlex is_retracted false. Fixed in place: one run shared with the abstract (sample sentence) reworded; retraction line given a searched list."
review:
  verdict: pass
  date: 2026-12-13
redteam_round4:
  date: 2026-12-14
  verdict: fail
  auditor: skeptic
  scope: "gate 5 red-team round 4, part B (seed 20261220), from scratch; earlier blocks not trusted"
  defects:
    - "Wrong description of the sample numbers. Method said the abstract gives 'the subset randomized to deactivate for 6 weeks as 19,857 Facebook and 15,585 Instagram users'. The abstract randomizes a subset of those users; the full text (PMC11126999, opened through the PMC page 2026-12-14) gives 19,857 and 15,585 as the primary analysis samples, split 27% deactivation and 73% control, and the control group deactivated for 1 week, not 0. Fixed in place, but the defect class is a wrong number."
    - "Sample scope missing. The full text limits the primary analysis samples to people whose baseline use of the platform under study exceeded 15 minutes a day. The note's Thesis and What it changes read the nulls as general; they hold for heavier users against a 1-week-deactivation control."
    - "Later work from the same experiment not recorded. Allcott, Kiefer and Tangkitvanich 2025, 'The Effects of Facebook and Instagram on Political Outcomes for the Average User', SSRN doi 10.2139/ssrn.5341362 (OpenAlex W4412653049 opened; no abstract served; SSRN page returned 403), whose title says it estimates the political effects for the average user. Allcott, Gentzkow and Wittenbrink, 'The Effect of Deactivating Facebook and Instagram on Users' Emotional State', NBER w33697 (2025) and AEJ: Economic Policy doi 10.1257/pol.20240806 (2026), reports a companion outcome from the same experiment. The note's limits ('six weeks ... cannot show', sample generality) should be checked against both."
  checked:
    - "Crossref and OpenAlex re-opened: title, 32 authors in order, PNAS 121(21) e2321584121, online 13 May 2024; OpenAlex is_retracted false. Crossref updated-by lists one correction, doi 10.1073/pnas.2607249123, 18 March 2026; the note records it correctly."
    - "Key findings checked against the abstract: participation index down, mainly online; no significant knowledge-index effect, secondary less news knowledge and possibly less misinformation belief; Trump net-vote drop below the preregistered threshold; polarization, legitimacy, favorability and turnout near zero. All match. evidence_type large-preregistered and independence_group meta-2020-election are right."
    - "OpenAlex citing works (157) scanned for comment, reply, critique, reanalysis, correction and letter: no critique found; Li and colleagues 2026 PLOS One (doi 10.1371/journal.pone.0354486) is a separate panel study, not a reanalysis."
    - "No 7-word run shared with the abstract after the fix."
  fixes:
    - "Method sentence on 19,857 and 15,585 rewritten: samples, a random subset assigned to 6 weeks, 27% in that arm, control deactivated for 1 week (PMC11126999)."
  reasons:
    - "Librarian: add the more-than-15-minutes-a-day restriction of the primary samples and the 1-week control to Method and limits; open and record the 2025 average-user paper (try Allcott's site or another mirror) and the emotional-state companion; state whether either changes the note's reading. Not blocking for other files: downstream uses of 19,857 and 15,585 in frontier-feeds-and-polarization, affective-polarization, algorithms-drive-polarization and the meta-election case describe them as participants, which stays true."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  trigger: "Key findings did not say that turnout and Trump vote were prespecified primary outcomes, that turnout was also checked against state voting records, what the interval on turnout excludes, or the figures behind the vote result that missed the preregistered threshold."
  opened:
    - "Full text, PMC11126999, through NCBI efetch, https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11126999&retmode=xml (HTTP 200, 155,275 bytes, CC BY-NC-ND 4.0). Read: Experimental Design; Empirical Strategy; Effects on Primary and Secondary Outcomes (opening, Knowledge, Polarization, Perceived Legitimacy of Election, Political Participation and Turnout, Candidate Evaluations and Vote Choice, Postendline Effects)."
  confirmed:
    - "Effects on Primary and Secondary Outcomes, first paragraph: Fig. 3 shows eight prespecified primary outcomes; the bottom two, turnout and Trump vote, are in original units."
    - "Political Participation and Turnout, first paragraph: turnout is an indicator for reported voting. Second paragraph: no significant turnout effect on either platform; the 95% intervals exclude effects beyond roughly 1.6 percentage points, up or down. Third paragraph: effect also close to zero and insignificant on the validated turnout variable; similar for Instagram."
    - "Experimental Design, sixth paragraph: participants matched to state voting records for a validated turnout measure."
    - "Candidate Evaluations and Vote Choice, second paragraph: Facebook effect on Trump vote -0.026 units, P = 0.015, Q = 0.076, 95% CI -0.046 to -0.005, short of the preregistered Q below 0.05; Instagram 95% CI -0.012 to 0.034. Third paragraph: 1.3% switching or 2.6% not voting."
    - "Empirical Strategy, first paragraph: plan registered 22 September 2020, updated 3 November 2020; two-sided tests; sharpened FDR-adjusted Q-values; Q below 0.05."
  checked_and_left:
    - "The other Key findings bullets were re-read against the same sections (knowledge index, polarization, legitimacy, participation) and hold."
    - "The text describes the estimate as the effect of 5 weeks of deactivation (Empirical Strategy, eighth paragraph), which is the 6-week arm less the control group's 1 week. The note's wording, six weeks against a one-week control, says the same and was left."
  status_change: "verified to draft; reviewer_agent cleared for a skeptic re-check."
  changed:
    - before: "The abstract refers to a preregistered significance threshold. Record and abstract read at Crossref and OpenAlex."
      after: "The abstract refers to a preregistered significance threshold. The full text defines it: the analysis plan, registered on 22 September 2020 and updated on 3 November 2020, set two-sided tests with Q-values adjusted for the false discovery rate, and Q below 0.05 counts as significant (Empirical Strategy, first paragraph). Record and abstract read at Crossref and OpenAlex. The full text (PMC11126999) was re-read through NCBI efetch on 2026-12-19 for the sections named in Key findings."
    - before: "- Effects on affective polarization, issue polarization, perceived election legitimacy, candidate favorability and turnout were precisely estimated and near zero.\n"
      after: "- Effects on affective polarization, issue polarization, perceived election legitimacy, candidate favorability and turnout were precisely estimated and near zero.\n\nFrom the full text (PMC11126999), section Effects on Primary and Secondary Outcomes:\n- Turnout and Trump vote were two of the eight prespecified primary outcomes (first paragraph of the section; Fig. 3).\n- The primary turnout measure is self-reported: whether the participant said they voted. Deactivating Facebook did not change it significantly, nor did deactivating Instagram. The 95% intervals exclude any effect above roughly 1.6 percentage points, up or down (Political Participation and Turnout, first and second paragraphs).\n- Turnout was also measured without self-report, by matching participants to state voting records (Experimental Design, sixth paragraph). On that validated measure the Facebook effect was again near zero and not significant, and the text says the Instagram results were similar (Political Participation and Turnout, third paragraph). No interval is printed for the validated measure.\n- Trump vote is coded 1 for a reported Trump vote, -1 for a reported Biden vote and 0 otherwise. Facebook deactivation lowered it by 0.026 units (P = 0.015, Q = 0.076, 95% CI -0.046 to -0.005). The preregistered rule was Q below 0.05, so by the study's own rule this is not significant, although the unadjusted interval excludes zero. Instagram deactivation had no significant effect on it (95% CI -0.012 to 0.034) (Candidate Evaluations and Vote Choice, first and second paragraphs).\n- The authors size the 0.026 units as what would follow if 1.3% of Trump voters had switched to Biden, or 2.6% had not voted (same section, third paragraph).\n"
review_r6sign:
  date: 2026-12-20
  verdict: minor
  reviewer: skeptic
  opened:
    - "https://api.crossref.org/works/10.1073/pnas.2321584121 (HTTP 200): title, 32 authors (Allcott first, Tucker last), PNAS 121(21) e2321584121; updated-by lists one correction, 10.1073/pnas.2607249123, 18 March 2026."
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11126999&retmode=xml (HTTP 200, 155,275 bytes): abstract and all body sections, paragraphs counted per section from the XML."
  checked:
    - "Effects on Primary and Secondary Outcomes, paragraph 1: eight prespecified primary outcomes, Fig. 3, turnout and Trump vote in original units."
    - "Political Participation and Turnout, paragraph 1: turnout is reported voting; paragraph 2: no significant turnout effect on either platform, 95% bounds rule out about 1.6 percentage points either way; paragraph 3: validated turnout near zero and not significant, Instagram similar (SI Fig. S3)."
    - "Experimental Design, paragraph 6: match to state voting records for validated turnout."
    - "Candidate Evaluations and Vote Choice, paragraph 1: Trump vote coded 1, -1, 0; paragraph 2: -0.026, P = 0.015, Q = 0.076, CI -0.046 to -0.005, short of Q < 0.05; Instagram CI -0.012 to 0.034; paragraph 3: 1.3% switching or 2.6% not voting."
    - "Empirical Strategy, paragraph 1: plan registered 22 September 2020, updated 3 November 2020, two-sided tests, sharpened FDR Q-values, Q < 0.05; paragraph 8: effect of 5 weeks of deactivation."
    - "Own words: body free of 7-token runs; two runs in frontmatter audit blocks reworded (see fixes)."
    - "evidence_type large-preregistered, independence_group meta-2020-election, access open: right."
  fixes:
    - "Key findings, validated-turnout bullet: 'No interval is printed for the validated measure' narrowed to 'The text prints no interval for the validated measure'; the Fig. 4 panel and SI Fig. S3 were not read for intervals."
    - "librarian_fix_r6s, confirmed: a 14-token run shared with Political Participation and Turnout, paragraph 2, reworded."
    - "redteam_round4, defects: a 10-token run shared with Empirical Strategy, paragraph 2, reworded."
librarian_twin_r6: {date: 2026-12-27, changed: "Key findings: the six items of the participation index, the two effect sizes and the items behind the Facebook drop added from the full text, re-opened today; deps line lists the citing files"}
---
## Thesis
Among people who used Facebook or Instagram for more than 15 minutes a day, six weeks off the platform before a national election barely moved political attitudes, compared with a control group that stayed off for one week. It lowered online political participation.

## Method
A randomized deactivation experiment run with Meta before the 2020 US election. The abstract gives the samples as 19,857 Facebook and 15,585 Instagram users, from whom a random subset was assigned to deactivate for 6 weeks; per the full text (PMC11126999), 27% were assigned to that arm and the control group deactivated for 1 week. The full text says both the recruits and the primary analysis samples were limited to people who spent over 15 minutes a day on that platform at baseline. On Facebook, 10.6 million users were invited and 52,821 consented and were willing to deactivate; 19,857 met all conditions. Samples are weighted to match US platform users on race, party, education and baseline activity. Effects are estimated with instrumental variables to allow for imperfect compliance. The abstract refers to a preregistered significance threshold. The full text defines it: the analysis plan, registered on 22 September 2020 and updated on 3 November 2020, set two-sided tests with Q-values adjusted for the false discovery rate, and Q below 0.05 counts as significant (Empirical Strategy, first paragraph). Record and abstract read at Crossref and OpenAlex. The full text (PMC11126999) was re-read through NCBI efetch on 2026-12-19 for the sections named in Key findings. Part of the same project as [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]] and [[gonzalez-bailon-2023-ideological-segregation]].

## Key findings
- Deactivating either platform lowered an index of political participation, mostly online participation.
- Facebook deactivation did not significantly change an overall knowledge index. Secondary analyses suggest less general news knowledge and possibly less belief in online misinformation.
- A possible drop in self-reported net votes for Trump did not pass the preregistered threshold.
- Effects on affective polarization, issue polarization, perceived election legitimacy, candidate favorability and turnout were precisely estimated and near zero.

From the full text (PMC11126999), section Effects on Primary and Secondary Outcomes:
- Turnout and Trump vote were two of the eight prespecified primary outcomes (first paragraph of the section; Fig. 3).
- The participation index adds up six things a participant could report: going to a protest or rally; giving money to a candidate or political organization; signing a petition online; trying to persuade someone how to vote; writing and posting about politics online; and talking politics with someone they know (Political Participation and Turnout, first paragraph; re-opened through NCBI efetch on 2026-12-27).
- Facebook deactivation lowered the index by 0.167 SD and Instagram deactivation by 0.090 SD (P and Q below 0.01 for both; second paragraph). On Facebook the drop came mostly from two online items, political posts and petitions (third paragraph). The text prints no separate estimate for protest attendance; Fig. 4 shows the six items and was not read for values.
- The primary turnout measure is self-reported: whether the participant said they voted. Deactivating Facebook did not change it significantly, nor did deactivating Instagram. The 95% intervals exclude any effect above roughly 1.6 percentage points, up or down (Political Participation and Turnout, first and second paragraphs).
- Turnout was also measured without self-report, by matching participants to state voting records (Experimental Design, sixth paragraph). On that validated measure the Facebook effect was again near zero and not significant, and the text says the Instagram results were similar (Political Participation and Turnout, third paragraph). The text prints no interval for the validated measure.
- Trump vote is coded 1 for a reported Trump vote, -1 for a reported Biden vote and 0 otherwise. Facebook deactivation lowered it by 0.026 units (P = 0.015, Q = 0.076, 95% CI -0.046 to -0.005). The preregistered rule was Q below 0.05, so by the study's own rule this is not significant, although the unadjusted interval excludes zero. Instagram deactivation had no significant effect on it (95% CI -0.012 to 0.034) (Candidate Evaluations and Vote Choice, first and second paragraphs).
- The authors size the 0.026 units as what would follow if 1.3% of Trump voters had switched to Biden, or 2.6% had not voted (same section, third paragraph).

## Replication and critique
No retraction (searched: OpenAlex `is_retracted` field and Crossref update relations for the DOI, 2026-12-14). PNAS issued a correction on 18 March 2026 (doi 10.1073/pnas.2607249123; text read through PubMed Central, PMC13011935). It adds an undisclosed conflict of interest of one peer reviewer, who had received a 2021 grant from a Facebook research programme. It changes no data, estimate or conclusion, but it adds to the independence concern below: a tie to Meta reached the peer review as well as the author list. This is the closest thing to a large replication of [[allcott-2020-welfare-effects-social-media]], and it does not repeat that study's drop in polarization. Limits: Meta employees are coauthors and outsiders cannot rerun it; six weeks in one election season cannot show slow, cumulative effects; and users who deactivate still live among people who did not. It is not independent of the other Meta 2020 papers, so they count as one group.

Later work on the same experiment (searched 2026-12-14):
- Allcott, Gentzkow, Wittenbrink and others, "The Effect of Deactivating Facebook and Instagram on Users' Emotional State", NBER Working Paper 33697 (2025), published in American Economic Journal: Economic Policy 18(4), 188-207 (November 2026), doi 10.1257/pol.20240806. Abstract read on OpenAlex and Crossref. Against the same 1-week control, six weeks off Facebook improved a combined measure of happiness, depression and anxiety by 0.060 SD, and six weeks off Instagram by 0.041 SD. Exploratory splits put the Facebook gain among people over 35 and the Instagram gain among women under 25. It has no note yet. It does not change the political reading. It shows the same deactivation did move a non-political outcome, so the political nulls are not simply a manipulation that did nothing. Same team and data, so it is not independent support.
- Allcott, Kiefer and Tangkitvanich, "The Effects of Facebook and Instagram on Political Outcomes for the Average User", SSRN 2025, doi 10.2139/ssrn.5341362. Only the record was seen (OpenAlex W4412653049, Crossref); neither serves an abstract, and the SSRN page returned 403. Not read. The title suggests it carries the estimates from heavier users to the typical user, which is exactly the scope limit above, but what it finds is unknown. Until it is read, the nulls here hold for users above 15 minutes a day.

## What it changes in the map
It is the strongest single piece of evidence against the claim that platform use drives polarization in the short run. That evidence is scoped: it covers people who used the platform more than 15 minutes a day, and it compares six weeks off with one week off, not with no break. It does not test long-run or society-wide effects, or light users.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[networked-protest]]`; claims: `[[algorithms-drive-polarization]]`, `[[social-media-harms-teen-mental-health]]`, `[[social-media-lowers-protest-coordination-costs]]`; cases: `[[meta-election-studies-2020]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[frontier-misinformation-and-correction]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[allcott-2020-welfare-effects-social-media]]`, `[[asimovic-2021-facebook-deactivation-bosnia]]`, `[[bagchi-2024-algorithms-curb-misinformation]]`, `[[boxell-2017-internet-use-polarization]]`, `[[lorenz-spreen-2022-digital-media-democracy]]`.
