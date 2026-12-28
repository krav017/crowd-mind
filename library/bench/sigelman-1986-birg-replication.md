---
id: sigelman-1986-birg-replication
type: source-note
title: "Basking in Reflected Glory Revisited: An Attempt at Replication"
authors: ["Sigelman, Lee"]
year: 1986
venue: "Social Psychology Quarterly, 49(1), 90"
doi_or_url: 10.2307/2786860
verified: true
verified_via: https://api.openalex.org/works/doi:10.2307/2786860
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: replication
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref record and OpenAlex abstract re-fetched; volume 49(1), start page 90, null result on yard signs match."
    - "Fix: removed 'in one election'; the abstract does not say how many elections were analysed."
    - "evidence_type replication is kept because the paper is an attempted replication, but it FAILED. It must never be counted as the replication that lifts a card to solid."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the 2002 Flanders field study, which found the effect in political posters and signs, is summarised from its opened OpenAlex abstract; map line now says the political tests disagree (superseded by redteam_refix_r1); deps line lists citing files"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique and map line: three further political tests added from their opened abstracts (Boen and Vanbeselaere 2002, Miller 2009, Bernhardt 2014); two outside teams find the effect, so the null here is the exception and may come from low-profile contests; the statement that the two field tests disagree is removed"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. OpenAlex abstracts opened today: Boen 2002 (482 posters, 180 signs), Boen and Vanbeselaere 2002 (388 houses, Zele, 8 October 2000), Miller 2009, and the opening of Bernhardt 2014 in W606261096. The citing filter returned 24 works, with both Boen papers and Miller and without Bernhardt. One fix in place: the map line gave contest prominence as the likely boundary; it now says one later paper proposes it.", verdict: minor}
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the 2016 re-creation of two of the football studies by an outside team named from its OpenAlex abstract, opened today (clothing result reproduced, pronoun result not)"}
skeptic_twin_r2: {date: 2026-12-27, checked: "git diff HEAD read. The added Jensen 2016 lines compared with the OpenAlex abstract and Crossref record opened today: 30(2), 149-161, nine authors, Study 1 reproduced, Study 2 not, more first-person plural pronouns, no sample size, preregistration not mentioned. The line that no large preregistered direct replication was found still holds; an OpenAlex search today adds none. Deps line matches a grep. No run of 7 words shared with the abstract.", verdict: pass}
---
## Thesis
If people display ties to winners and hide ties to losers, supporters of a winning candidate should keep their yard signs up longer than supporters of a loser. They did not.

## Method
A conceptual replication of [[cialdini-1976-basking-reflected-glory]] outside sport. The study analysed displays of yard signs for candidates for public office, both winners and losers. Abstract read at OpenAlex; record confirmed at Crossref, which lists the start page only. The abstract gives no counts of signs or households.

## Key findings
- No basking effect appeared in yard sign displays.
- The author discusses likely reasons for the failure and proposes refinements to the basking account.
- No numbers are given in the abstract, so none are recorded here.

## Replication and critique
This is itself the critique. It is a conceptual replication, not a direct one: the domain, the display and the population all differ from the football studies. A yard sign is a prior public commitment, and a campaign ends on election day, so removal may follow different rules from wearing a shirt. One null result cannot overturn the sport findings. It does show that the effect is not automatic across domains. The paper is short and has few citations (28 at OpenAlex). No retraction or correction is listed. Later political tests went the other way. Boen and colleagues (2002, Basic and Applied Social Psychology 24(3), 205-214, DOI 10.1207/s15324834basp2403_3; abstract opened on OpenAlex on 2026-12-26; no note here; OpenAlex lists it among the works citing this paper) had observers log houses in three urban areas of Flanders that showed a party poster (N = 482) or a removable lawn sign (N = 180) two days before a general election, and check them again the day after. The better a party's result against the previous election, the larger the share of its houses that still showed the display. The authors read this as two processes: showing off a tie to a winner and hiding a tie to a loser. Boen and Vanbeselaere (2002, Political Psychology 23(2), 385-391, DOI 10.1111/0162-895x.00286; abstract opened on OpenAlex on 2026-12-27; no note here) saw the same pattern in 388 houses in Zele around the Flemish communal elections of 8 October 2000. That is the same team, so the two count once. A second team agrees: Miller (2009, Analyses of Social Issues and Public Policy 9(1), 283-296, DOI 10.1111/j.1530-2415.2009.01194.x; abstract opened on OpenAlex on 2026-12-27; no note here) found that home signs for Obama, who won in 2008, stayed up longer than those for his opponent.

So the null here is the exception among the political field tests found. Bernhardt, Calhoun and Creegan (2014, North American Journal of Psychology 16(3), from page 507; only the opening section was read, in OpenAlex record W606261096 on 2026-12-27; no note here) offer a reason. The contests studied here were for county and state attorney, which draw little notice, while the studies that found the effect looked at a presidential race or national parties. They argue that basking needs a contest the public cares about. For this paper that is an explanation after the fact. The OpenAlex filter for works citing this paper returned 24 (2026-12-27); both Boen papers and Miller are among them, and Bernhardt is not. An outside team has re-created two of the three football studies: Jensen and colleagues (2016, Journal of Sport Management 30(2), 149-161, DOI 10.1123/jsm.2015-0340; abstract opened on OpenAlex on 2026-12-27; no note here). The clothing result of Study 1 was reproduced. The pronoun result of Study 2 was not, though the authors report significantly more first-person plural pronouns. The abstract does not mention preregistration and gives no sample size. No large preregistered direct replication of the football studies was found in Crossref or OpenAlex searches on 2026-12-13.

## What it changes in the map
It sets a boundary for the fandom card. Display of group ties after a win is documented in sport. For political signs it was absent here and present in the field studies of two other teams, one in Flanders and one in the United States. One later paper proposes that the boundary is how prominent the contest is. Treat generalization beyond sport as contested, not as absent.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[fandoms]]`, `[[sport-crowds]]`; other notes: `[[cialdini-1976-basking-reflected-glory]]`.
