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
critscan_fix:
  date: 2026-12-14
  found: "PNAS correction, doi 10.1073/pnas.2607249123, published 18 March 2026 (Crossref record https://api.crossref.org/works/10.1073/pnas.2607249123 lists it as a correction to this article). Its text, read through the PMC efetch service (PMC13011935), says a reviewer had received a 2021 grant from a Facebook research programme within 48 months of the review and this should have been disclosed; the article was updated to add the disclosure."
  changed: "Replication and critique records the correction and states that it changes no result; the 'no retraction' line now gives a searched list. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Crossref record for 10.1073/pnas.2607249123 re-opened: correction to this article, published 18 March 2026, PNAS 123(12). Text re-read through PMC efetch (PMC13011935): reviewer received a 2021 grant from a Facebook research programme within 48 months before the review; disclosure added; no data or result changed. Matches the note. Crossref update filter for the original DOI lists only this correction; OpenAlex is_retracted false. Fixed in place: one run shared with the abstract (sample sentence) reworded; retraction line given a searched list."
review:
  verdict: pass
  date: 2026-12-13
---
## Thesis
Six weeks without Facebook or Instagram before a national election barely moves political attitudes. It lowers online political participation.

## Method
A randomized deactivation experiment run with Meta before the 2020 US election. The abstract gives the samples as 19,857 Facebook and 15,585 Instagram users, from whom a random subset was assigned to deactivate for 6 weeks; per the full text (PMC11126999), 27% were assigned to that arm and the control group deactivated for 1 week. The abstract refers to a preregistered significance threshold. Record and abstract read at Crossref and OpenAlex. Part of the same project as [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]] and [[gonzalez-bailon-2023-ideological-segregation]].

## Key findings
- Deactivating either platform lowered an index of political participation, mostly online participation.
- Facebook deactivation did not significantly change an overall knowledge index. Secondary analyses suggest less general news knowledge and possibly less belief in online misinformation.
- A possible drop in self-reported net votes for Trump did not pass the preregistered threshold.
- Effects on affective polarization, issue polarization, perceived election legitimacy, candidate favorability and turnout were precisely estimated and near zero.

## Replication and critique
No retraction (searched: OpenAlex `is_retracted` field and Crossref update relations for the DOI, 2026-12-14). PNAS issued a correction on 18 March 2026 (doi 10.1073/pnas.2607249123; text read through PubMed Central, PMC13011935). It adds an undisclosed conflict of interest of one peer reviewer, who had received a 2021 grant from a Facebook research programme. It changes no data, estimate or conclusion, but it adds to the independence concern below: a tie to Meta reached the peer review as well as the author list. This is the closest thing to a large replication of [[allcott-2020-welfare-effects-social-media]], and it does not repeat that study's drop in polarization. Limits: Meta employees are coauthors and outsiders cannot rerun it; six weeks in one election season cannot show slow, cumulative effects; and users who deactivate still live among people who did not. It is not independent of the other Meta 2020 papers, so they count as one group.

## What it changes in the map
It is the strongest single piece of evidence against the claim that platform use drives polarization in the short run. It does not test long-run or society-wide effects.

## Cards that depend on it
Algorithmic amplification; echo chambers and polarization; deactivation experiments; platform-run research and independence.
