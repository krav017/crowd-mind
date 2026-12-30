---
id: christakis-2013-social-contagion-theory
type: source-note
title: "Social contagion theory: examining dynamic social networks and human behavior"
authors: ["Christakis, Nicholas A.", "Fowler, James H."]
year: 2013
venue: "Statistics in Medicine, 32(4), 556-577"
doi_or_url: 10.1002/sim.5408
verified: true
verified_via: https://api.crossref.org/works/10.1002/sim.5408
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: review
independence_group: framingham-christakis-fowler
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
o3_p8: {date: 2026-12-27, added: [van-woerden-2020-roommate-bmi, yakusheva-2011-freshman-15-peer-effects, frijters-2019-roommate-health-outcomes, eisenberg-2013-roommate-mental-health-contagion], changed: "Replication and critique: the closing sentence on experimental evidence now adds the held assignment evidence between roommates, mixed in sign for weight and none for happiness, with the limit that roommates are not chosen friends"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read line by line. The added sentences compared with the four roommate notes and with the sources opened today: van Woerden full text at PMC7685435 (positive, 104 students); Yakusheva 2011 abstract at PubMed (women, negative sign; marked abstract only); Frijters abstract at Crossref and accepted manuscript at LSE eprint 104117 (214 men in Kolkata, negative sign); Eisenberg author manuscript at PMC4381550 (1,641 students, no spread of happiness, Discussion says not a direct refutation of the Framingham estimates). Impact bullet L39 cured; the sentence on chosen friends kept. No claim is made that this review discusses the roommate studies. Counts tried by grep over library/: four held assignment notes for the two outcomes, none on chosen friends. Crossref lists no update and OpenAlex marks the paper as not retracted (2026-12-27). Sibling claim read: agrees. wording_check --offline --cross: 0 hits; my own 7-word run test: 0 hits.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: the three comments printed with the paper and the authors' rejoinder added from the PubMed record, with what two of the comment abstracts say; the PubMed address added to the Method"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "PubMed records 22711416, 23341079, 23341080, 23341081 re-opened: comments, pages, DOIs and both abstracts match. One wording fix in place: OpenAlex serves the opening text of the rejoinder, so the bracket no longer says that only a record exists", verdict: minor}
---
## Thesis
The authors review and defend their own programme: several datasets and methods together suggest that behaviours and states spread through networks, up to about three degrees.

## Method
A review and reply, published online in June 2012 and in print in February 2013 (Crossref dates). It walks through the methods and assumptions used on the Framingham Heart Study, on Add Health, and on other observational and experimental data collected by the authors and others. Abstract read on OpenAlex and on PubMed (PMID 22711416, https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22711416&rettype=abstract&retmode=text, opened 2026-12-30).

## Key findings
- The authors describe the regularities behind the proposed three degrees of influence property.
- They review the statistical approaches used for obesity, smoking, cooperation and happiness.
- They state plainly that the work is not the final word.
- They concede that current methods for causal inference on network data have known limits, some of them unavoidable, and call for new methods.
- No new effect sizes appear in the abstract.

## Replication and critique
No retraction listed. This is the reply to [[shalizi-2011-homophily-contagion]], [[lyons-2011-evidence-poor-medicine]], [[cohen-cole-2008-obesity-contagious]] and [[cohen-cole-2008-implausible-network-effects]]. The paper was printed with three comments in the same issue, which its PubMed record lists (Statistics in Medicine 32(4), 2013): Wasserman (pp. 578-580, doi 10.1002/sim.5483; no abstract), Thomas (pp. 581-590, doi 10.1002/sim.5551) and VanderWeele (pp. 591-596, doi 10.1002/sim.5653). The authors' rejoinder follows (pp. 597-599, doi 10.1002/sim.5698; only its opening text is served, on OpenAlex, and it is not summarised here). The two comment abstracts were read on PubMed on 2026-12-30. Thomas, co-author of [[shalizi-2011-homophily-contagion]], tests how far such results change under other model choices. He stays pessimistic that data observed all at one time can show whether a yes-or-no health outcome or a product adoption is contagious. VanderWeele, author of [[vanderweele-2011-sensitivity-contagion]], separates three readings of the three-degrees rule: association, causation and direct effects. He says the evidence Christakis and Fowler give is for the association reading. None of the four has a note. The 2013 paper is written by the authors under criticism, so it is not independent support for [[christakis-2007-spread-obesity]] or [[fowler-2008-spread-happiness]]. The concession about method limits matters: the original authors no longer claim the observational models settle causation. Independent partial support comes from [[vanderweele-2011-sensitivity-contagion]]. Experimental evidence that some behaviours do spread through ties exists elsewhere, for example [[centola-2010-online-network-experiment]], but that is not evidence about obesity or happiness in friendship networks. For those two outcomes the library holds assignment evidence on a neighbouring tie, roommates placed by a college. For weight the signs are mixed: [[van-woerden-2020-roommate-bmi]] found more gain with a heavier roommate (104 students), while [[yakusheva-2011-freshman-15-peer-effects]] (women, abstract only) and [[frijters-2019-roommate-health-outcomes]] (214 men in Kolkata) found the opposite sign. For happiness, [[eisenberg-2013-roommate-mental-health-contagion]] found no spread among 1,641 students, and its authors say this does not directly refute the Framingham estimates. None of the four tests chosen friends.

## What it changes in the map
It marks where the defence now stands: suggestive, not proven. The fair summary of the debate is that contagion of obesity and happiness is possible and unproven.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[homophily]]`; claims: `[[network-contagion-of-obesity-and-happiness]]`; other notes: `[[christakis-2007-spread-obesity]]`, `[[cohen-cole-2008-implausible-network-effects]]`, `[[cohen-cole-2008-obesity-contagious]]`, `[[eisenberg-2013-roommate-mental-health-contagion]]`, `[[fowler-2008-spread-happiness]]`, `[[frijters-2019-roommate-health-outcomes]]`, `[[lyons-2011-evidence-poor-medicine]]`, `[[shalizi-2011-homophily-contagion]]`, `[[van-woerden-2020-roommate-bmi]]`, `[[yakusheva-2011-freshman-15-peer-effects]]`.

Network contagion of health behaviour. Three degrees of influence. Homophily versus influence.
