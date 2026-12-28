---
id: eisenberg-2013-roommate-mental-health-contagion
type: source-note
title: "Social contagion of mental health: evidence from college roommates"
authors: ["Eisenberg, Daniel", "Golberstein, Ezra", "Whitlock, Janis L.", "Downs, Marilyn F."]
year: 2013
venue: "Health Economics, 22(8), 965-986"
doi_or_url: "10.1002/hec.2873"
verified: true
verified_via: "https://api.crossref.org/works/10.1002/hec.2873"
verified_on: 2026-12-27
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3: {date: 2026-12-27, checked: "Record at Crossref and OpenAlex (authors, volume, pages, online 2012-10-11, not retracted). Full author manuscript opened at PMC4381550 through the BioC interface: every line of Thesis, Method and Key findings read against sections 3 to 5, Tables I to III, the note to Table II and the footnotes; all samples, coefficients, standard errors, p-values and interval bounds match. Later items repeated: Crossref relation and update fields empty, PubMed lists no comment or erratum, 102 citing works on OpenAlex scanned by title, the Quinn 2023 and Yakusheva 2014 abstracts read at OpenAlex. Author lists of the ten held notes named under Independence opened: no shared author. Deps line equals a fresh grep. wording_check (abstract) and --offline --cross: 0 hits; my own 7-word run test against the full manuscript: 0 hits. Fixed in place: the IV footnote says the estimates are not appreciably closer to Framingham, so no nearer became not appreciably nearer.", verdict: minor}
---
## Thesis
Two Framingham papers reported that happiness and depression pass strongly between friends and neighbours. Those figures could be inflated, because people pick companions like themselves and share surroundings with them. This paper removes the choice problem by studying first-year students whose roommates the university picked for them. It finds little spread of mental health between roommates: none for happiness, a small amount for anxiety, and for depression among men only.

## Method
Read in full as the author manuscript (NIHMS667183) at PMC4381550, through the PMC BioC interface, on 2026-12-27. The publisher's version was not opened. Crossref dates the article online on 11 October 2012 and in the August 2013 issue.

- Setting (section 3): two large, selective US universities, one public with about 6,000 first-year students and one private with about 4,000.
- Design: online surveys in August 2009, before arrival, and in March and April 2010. Only students who had not asked for a named roommate are in the main analysis.
- Assignment: the housing offices matched students by fixed rules on variables the authors hold. Given those variables, a roommate's traits are treated as chance. A balance check on baseline traits found no roommate coefficient significant at p < 0.05.
- Sample: 4,971 eligible students; 3,501 (70%) answered at baseline; 2,589 of them had a roommate who also answered; 1,641 answered the follow-up. That is 33% of those eligible. 79% lived in double rooms (Table I).
- Measures, all self-reported screens: happiness (three items, 0 to 9), depression (PHQ-2, 0 to 6), anxiety (two items, 0 to 8), general distress (K-6, 0 to 24).
- Model: own score at follow-up on the roommate's score at baseline, with own baseline score, the assignment variables and demographics. Standard errors are clustered by room. Roommates are counted as first assigned, so the estimates are intention-to-treat.

## Key findings
Coefficients are the change in a student's follow-up score for each extra point on the roommate's baseline score (Table II, N = 1,641).

- Happiness: -0.020 (SE 0.028, p = 0.48). The upper end of the 95% interval is 0.04 (section 4).
- Depression: 0.012 (SE 0.031, p = 0.71). The upper end of the 95% interval is 0.07.
- Anxiety: 0.053 (SE 0.027, p = 0.05). After the authors' correction for three tests the p-value is 0.15 (note to Table II).
- General distress: 0.049 (SE 0.030, p = 0.10). The running text calls this effect significant; the table gives p = 0.10.
- Taken as one question, whether mental health spreads at all, the null is not rejected.
- Subgroups, which the authors call exploratory (Table III): depression among men 0.088 (SE 0.039, p = 0.03); among women -0.059 (SE 0.046, p = 0.20); the difference between the sexes has p = 0.01.
- Students did not keep away from roommates in poor mental health, and the weak effects are not explained by low contact. About half of assigned roommates became close friends (Discussion).
- Roommates who started with similar mental health were more likely to grow close. That is direct evidence of selection inside a tie that began by assignment.
- The authors set their happiness bound of 0.04 beside the Framingham figure of 0.25 for nearby friends. The two are on different scales (score points here, a rise in probability there); the authors treat them as comparable.
- The authors say the result is not a direct refutation of Framingham. Roommates are not spouses, siblings or old friends, the students are young, and they lived together for about seven months.

## Replication and critique
Checked 2026-12-27. Crossref lists no correction, retraction or related item. OpenAlex marks the paper as not retracted. Of 102 citing works on OpenAlex, none has a title that marks it as a comment, reply, correction or replication of this paper.

- It is an assignment-based test of the happiness result in [[fowler-2008-spread-happiness]], on a different tie. It is not a replication: the population, the tie, the measure and the time span all differ.
- It gives data for the selection worry raised by [[shalizi-2011-homophily-contagion]], [[cohen-cole-2008-obesity-contagious]], [[cohen-cole-2008-implausible-network-effects]] and [[lyons-2011-evidence-poor-medicine]].
- A later roommate study (Quinn and colleagues 2023, doi 10.1371/journal.pone.0286709, abstract read at OpenAlex, no note) followed 245 pairs of previously unacquainted roommates. It reports spread of depressive symptoms among pairs who became close.
- Limits stated in the text: only 33% of eligible students are in the analysis, though the authors found little sign of selective drop-out. All outcomes are self-reports. The roommate's baseline score is a noisy stand-in for mental health during the year (the same student's two scores correlate 0.38 to 0.48), so the estimates may be conservative. An instrumental-variable check about doubled most coefficients, but it did not bring the happiness and depression estimates appreciably nearer to the Framingham figures (footnote).
- Independence: the author list was checked against every held note on network contagion of health and mood ([[christakis-2007-spread-obesity]], [[fowler-2008-spread-happiness]], [[christakis-2013-social-contagion-theory]], [[vanderweele-2011-sensitivity-contagion]], the four critiques above, [[aral-2009-influence-homophily]], [[aral-2017-exercise-contagion]]). No author is shared and the data are the authors' own survey. Eisenberg is the third author of a 2014 roommate paper on weight led by Yakusheva (doi 10.3368/jhr.49.1.234, no note). That is a different outcome, so this note is not joined to [[yakusheva-2011-freshman-15-peer-effects]].

## What it changes in the map
A lead for the owners, not a grade ruling.

- [[network-contagion-of-obesity-and-happiness]], happiness half: this is an assignment study with a tight interval that finds no spread of happiness between roommates. It points against the claim as popularly stated, for one kind of tie. It does not test chosen friends.
- [[homophily]]: similar baseline mental health predicted closeness among assigned roommates. That is a measured case of selection producing similarity.
- The anxiety and male depression results are small, and the authors do not treat them as confirmed.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[emotional-contagion-appraisal]]`, `[[emotional-contagion-mimicry]]`, `[[homophily]]`, `[[mcdougall-group-emotion]]`; claims: `[[network-contagion-of-obesity-and-happiness]]`; mind: `[[04-rival-explanations]]`; methods: `[[evidence-literacy]]`, `[[networks]]`; synthesis: `[[unified-model]]`; other notes: `[[christakis-2013-social-contagion-theory]]`, `[[fowler-2008-spread-happiness]]`, `[[shalizi-2011-homophily-contagion]]`.
