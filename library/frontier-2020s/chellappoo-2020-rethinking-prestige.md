---
id: chellappoo-2020-rethinking-prestige
type: source-note
title: "Rethinking prestige bias"
authors: ["Chellappoo, Azita"]
year: 2020
venue: "Synthese, 198(9), 8191-8212"
doi_or_url: 10.1007/s11229-020-02565-8
verified: true
verified_via: https://api.openalex.org/works/doi:10.1007/s11229-020-02565-8
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref and OpenAlex records and abstract re-fetched. Online 2020-02-08, print 198(9), 8191-8212 in 2021; the note states this. No retraction flag."
    - "evidence_type critique is honest: no data. The abstract does not name the two studies, as the note says."
    - "Added by skeptic: Cruz y Celis Peniche 2024 as a related critique."
librarian_twin_r4: {date: 2026-12-27, changed: "direction of the 2024 modelling paper set right from its abstract, re-opened on OpenAlex; deps line lists the citing files"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Whole diff against HEAD: the Cruz y Celis Peniche 2024 lines and the deps line. OpenAlex abstract of 10.1163/15685373-12340196 opened: models said to capture indirect bias make assumptions that reduce them to direct bias; the equivalence, and with it the conclusion that success and prestige bias are adaptive, depends on a high correlation between cues and payoffs. The new wording has the direction right; the old one had it reversed. The last sentence is a fair inference from that condition. Volume, issue and pages match. Deps line equals a grep of the repo. No 7-word run with the abstract.", verdict: pass}
---
## Thesis
The case for prestige bias as a distinct, widespread learning bias is weaker than it looks. The same behaviour is explained as well by an ordinary agent who pursues goals and reasons about who is worth copying.

## Method
Philosophical critique in a philosophy of science journal. No new data. The author sets out what a prestige-bias account must assume about the underlying cognition, derives what it then predicts about flexibility and context-sensitivity, and checks two studies commonly cited as evidence. Record and abstract opened on OpenAlex. OpenAlex gives the year as 2020, the online publication; volume 198 is the later print volume.

## Key findings
- A bias account commits to a particular view of cognition, and so to predictions about how rigid or flexible copying is.
- On the author's reading, current evidence gives reason to doubt that a bias account explains more than a naive goal-directed agent account.
- The way experiments define prestige differs from the everyday meaning of the word. That weakens their standing as evidence of prestige bias.
- In the two studies examined, the data do not clearly favour the bias explanation.
- The abstract does not name the two studies.

## Replication and critique
No retraction flag on OpenAlex. This is an argument, not a test, and it comes from outside the cultural-evolution labs. It is the most direct critique of [[henrich-2001-evolution-of-prestige]] in the library. The measurement point applies to [[atkisson-2012-prestige-arrowheads]], where prestige was looking time, and to [[brand-2020-prestige-online]], where it was a copy count. No published reply was found in an OpenAlex search by the skeptic; the full text was not read. A later paper pushes the same way from the modelling side: Cruz y Celis Peniche (2024), Journal of Cognition and Culture 24(5), 466-492, DOI 10.1163/15685373-12340196, abstract re-opened on OpenAlex on 2026-12-27. It argues that several models said to show indirect bias, by success or prestige, rest on assumptions that make them behave like models of direct payoff bias. Its own agent-based model shows that this match holds only when the cues and the payoffs are highly correlated. The conclusion that prestige or success bias is adaptive rests on the same condition. So where prestige is a poor guide to payoff, those models do not show that copying the prestigious pays.

## What it changes in the map
It supplies the main rival explanation for the prestige card: flexible, reasoned choice of informants. It also forces the card to say what was measured in each study.

## Cards that depend on it
As of 2026-12-27 these files cite the note: cards [[tarde-imitation]], [[source-credibility]], [[status-seeking]], [[payoff-biased-learning]], [[prestige-bias]]; claim [[conformist-and-prestige-biased-learning]].
