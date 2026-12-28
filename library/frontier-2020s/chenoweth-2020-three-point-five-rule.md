---
id: chenoweth-2020-three-point-five-rule
type: source-note
title: "Questions, Answers, and Some Cautionary Updates Regarding the 3.5% Rule"
authors: ["Chenoweth, Erica"]
year: 2020
venue: "Carr Center Discussion Paper 2020-005, Harvard Kennedy School"
doi_or_url: https://www.hks.harvard.edu/centers/carr/publications/questions-answers-and-some-cautionary-updates-regarding-35-rule
verified: true
verified_via: https://www.hks.harvard.edu/sites/default/files/2024-05/Erica%20Chenoweth_2020-005.pdf
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: report
independence_group: navco
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
    - "added the Brunei 1962 exception (about 4%, armed, failed), read on page 5 of the opened PDF; the note had recorded only Bahrain"
o3_p8: {date: 2026-12-27, added: [dworschak-2023-civil-resistance-streetlight], changed: "Replication and critique: the Dworschak re-analysis added beside Anisin as a critique of the parent dataset (same NAVCO 1.1, failed nonviolent campaigns probably under-recorded, lead in the 2011 regressions not robust, no test of the threshold, participation reproduced as a firm graded predictor). Cards that depend on it left as it stands."}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read, note read whole. The added sentences against the Dworschak note and the accepted manuscript of Dworschak 2023, fetched again today from White Rose Research Online (eprint 196441, 34 PDF pages) and read at pp. 2-13 and appendix A.1 to A.5, with Table 1 rendered and read by eye: same NAVCO 1.1 (this note's Method names it, 323 campaigns, 1900 to 2006), the under-recording argument (pp. 6-8), lead not statistically robust (pp. 11-13), no threshold tested (text search of the manuscript for 3.5 and threshold: significance thresholds only), logged peak participation at 0.387 and 0.520 with three stars in Models 7 and 8 (Table A.1), worded as a graded effect and not a cut-off. The impact bullet is cured; its caution is kept: nothing says the streetlight argument explains the record above 3.5%. Grade label of the claim (dead) not stated in this note. Stale-phrase and absence lines of the whole body tried by grep over library/. wording_check offline and cross: 0 hits; a 7-word run test of the added lines against the manuscript and both abstracts: 0 prose runs. Advisory: the Cards that depend on it line still names topics, not files.", verdict: pass}
---
## Thesis
The author of the 3.5% rule restates it and limits it. The rule says that no government in her sample survived a challenge in which 3.5% of the population took part in a peak event. She calls it a historical tendency, not a law and not a recipe.

## Method
An eight-page discussion paper in question-and-answer form, dated April 2020. The PDF was opened and read. The figure comes from her 2013 analysis of NAVCO 1.1, which covers 323 violent and nonviolent campaigns from 1900 to 2006 that sought to remove a government or win territory. Peak participants were divided by national population.

## Key findings
- In that sample every campaign with at least 3.5% peak participation succeeded, and all of them were mainly nonviolent.
- Bahrain in 2011 to 2014 failed with more than 6% participation at its peak.
- A second exception appeared when missing data were filled in: an armed revolt in Brunei in 1962 reached about 4% of the population and was put down in 10 days. So two exceptions are on record, one of them armed.
- Most successful nonviolent campaigns won with less than 3.5%.
- The measure counts one peak event. It ignores build-up, momentum, organisation and leadership.
- In the author's words, the rule is "a tendency, rather than a law".

## Replication and critique
This paper is itself the strongest correction to the popular version. It is not peer reviewed. The sample covers only maximalist campaigns, so it says nothing about policy reform or protest inside democracies. Data critiques of the parent dataset are in [[anisin-2020-debunking-nonviolent-myths]] and [[dworschak-2023-civil-resistance-streetlight]]. The second works on the same NAVCO 1.1 data as the rule. It argues that failed nonviolent campaigns are under-recorded there, and it finds the nonviolent lead in the 2011 book's regressions not statistically robust. It tests no participation threshold. Its reproduction does show logged peak participation as a firm predictor of success in the book's two fullest models, which is a graded effect of size and not a cut-off. A momentum-based alternative is in [[chenoweth-2019-physics-dissent]].

## What it changes in the map
The claim that any campaign reaching 3.5% wins is refuted by its own author. What survives: very large peak participation went with success in a 1900 to 2006 sample of regime-change campaigns.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[critical-mass]]`; claims: `[[the-3-5-percent-rule]]`; frontier: `[[frontier-movements-and-mobilization]]`; synthesis: `[[unified-model]]`; other notes: `[[chenoweth-2011-why-civil-resistance-works]]`, `[[chenoweth-2019-physics-dissent]]`, `[[chenoweth-2020-future-nonviolent-resistance]]`, `[[oliver-1985-critical-mass]]`.

The 3.5% rule. Participation thresholds in protest. Descriptive statistic versus causal rule.
