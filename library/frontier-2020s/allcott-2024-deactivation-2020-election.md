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
last_checked: 2026-12-14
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
    - "Sample scope missing. The full text limits the primary analysis samples to participants who used the focal platform for more than 15 minutes a day at baseline. The note's Thesis and What it changes read the nulls as general; they hold for heavier users against a 1-week-deactivation control."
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
---
## Thesis
Among people who used Facebook or Instagram for more than 15 minutes a day, six weeks off the platform before a national election barely moved political attitudes, compared with a control group that stayed off for one week. It lowered online political participation.

## Method
A randomized deactivation experiment run with Meta before the 2020 US election. The abstract gives the samples as 19,857 Facebook and 15,585 Instagram users, from whom a random subset was assigned to deactivate for 6 weeks; per the full text (PMC11126999), 27% were assigned to that arm and the control group deactivated for 1 week. The full text says both the recruits and the primary analysis samples were limited to people who spent over 15 minutes a day on that platform at baseline. On Facebook, 10.6 million users were invited and 52,821 consented and were willing to deactivate; 19,857 met all conditions. Samples are weighted to match US platform users on race, party, education and baseline activity. Effects are estimated with instrumental variables to allow for imperfect compliance. The abstract refers to a preregistered significance threshold. Record and abstract read at Crossref and OpenAlex. Part of the same project as [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]] and [[gonzalez-bailon-2023-ideological-segregation]].

## Key findings
- Deactivating either platform lowered an index of political participation, mostly online participation.
- Facebook deactivation did not significantly change an overall knowledge index. Secondary analyses suggest less general news knowledge and possibly less belief in online misinformation.
- A possible drop in self-reported net votes for Trump did not pass the preregistered threshold.
- Effects on affective polarization, issue polarization, perceived election legitimacy, candidate favorability and turnout were precisely estimated and near zero.

## Replication and critique
No retraction (searched: OpenAlex `is_retracted` field and Crossref update relations for the DOI, 2026-12-14). PNAS issued a correction on 18 March 2026 (doi 10.1073/pnas.2607249123; text read through PubMed Central, PMC13011935). It adds an undisclosed conflict of interest of one peer reviewer, who had received a 2021 grant from a Facebook research programme. It changes no data, estimate or conclusion, but it adds to the independence concern below: a tie to Meta reached the peer review as well as the author list. This is the closest thing to a large replication of [[allcott-2020-welfare-effects-social-media]], and it does not repeat that study's drop in polarization. Limits: Meta employees are coauthors and outsiders cannot rerun it; six weeks in one election season cannot show slow, cumulative effects; and users who deactivate still live among people who did not. It is not independent of the other Meta 2020 papers, so they count as one group.

Later work on the same experiment (searched 2026-12-14):
- Allcott, Gentzkow, Wittenbrink and others, "The Effect of Deactivating Facebook and Instagram on Users' Emotional State", NBER Working Paper 33697 (2025), published in American Economic Journal: Economic Policy 18(4), 188-207 (November 2026), doi 10.1257/pol.20240806. Abstract read on OpenAlex and Crossref. Against the same 1-week control, six weeks off Facebook improved a combined measure of happiness, depression and anxiety by 0.060 SD, and six weeks off Instagram by 0.041 SD. Exploratory splits put the Facebook gain among people over 35 and the Instagram gain among women under 25. It has no note yet. It does not change the political reading. It shows the same deactivation did move a non-political outcome, so the political nulls are not simply a manipulation that did nothing. Same team and data, so it is not independent support.
- Allcott, Kiefer and Tangkitvanich, "The Effects of Facebook and Instagram on Political Outcomes for the Average User", SSRN 2025, doi 10.2139/ssrn.5341362. Only the record was seen (OpenAlex W4412653049, Crossref); neither serves an abstract, and the SSRN page returned 403. Not read. The title suggests it carries the estimates from heavier users to the typical user, which is exactly the scope limit above, but what it finds is unknown. Until it is read, the nulls here hold for users above 15 minutes a day.

## What it changes in the map
It is the strongest single piece of evidence against the claim that platform use drives polarization in the short run. That evidence is scoped: it covers people who used the platform more than 15 minutes a day, and it compares six weeks off with one week off, not with no break. It does not test long-run or society-wide effects, or light users.

## Cards that depend on it
Algorithmic amplification; echo chambers and polarization; deactivation experiments; platform-run research and independence.
