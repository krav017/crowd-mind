---
id: tannenberg-2021-autocratic-bias
type: source-note
title: "The autocratic bias: self-censorship of regime support"
authors: ["Tannenberg, Marcus"]
year: 2021
venue: "Democratization, 29(4), 591-610"
doi_or_url: 10.1080/13510347.2021.1981867
verified: true
verified_via: https://api.crossref.org/works/10.1080/13510347.2021.1981867
verified_on: 2026-12-27
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3: {date: 2026-12-27, checked: "Opened today: the Crossref record (title, one author, Democratization 29(4), 591-610, online 2021-11-15, print 2022-05-19, CC BY 4.0, relation empty, no update-to, updates filter 0, 42 references), the OpenAlex record W3212580025 (abstract, not retracted, cites filter 115 works, titles scanned: no comment, reply, erratum or replication), the Figshare record 19852632 and its 28-page appendix PDF, read whole, with Tables 21, 22, 23, 25 and 26 also rendered and read by eye. Every sentence of Thesis, Method and Key findings compared with the abstract and with Tables 2 to 8, 18 to 20 and 24 to 26, Appendices E and G and Figure 6: all coefficients, standard errors, star levels, sample sizes and item counts (20, 12, 5, 4; 11 plus 1 plus 8 trust items; 7 of 12 corruption items) match. Full text not opened by me either: the publisher page and PDF and the SSRN page each returned 403 and were left; the Gothenburg handle returned the record of the 2017 working paper, a different text, which no line here uses. Crossref records opened for the SSRN version, Calvo 2019 (no abstract at Crossref or OpenAlex), Isani 2022, Kobayashi 2022 and Robinson 2019; OpenAlex abstracts opened for Isani 2022, Guan 2026 and Kobayashi 2022: each summary holds. Author lists of the nine held notes named under Independence read: no shared author. Grep of library for Afrobarometer: this note only. Reference-list DOIs for Blair, Frye, Jiang and Shen match the held notes. wording_check --notes and --offline --cross: 0 hits; own 5-, 6- and 7-word check against the abstract and the appendix: 0 runs. Fixes in place, all from the opened appendix or Crossref: (1) matched-sample line now says Tables 25 and 26 show the interaction at only p < 0.1 for government news media and opposition parties; (2) silence line now gives the Tables 21 to 23 count, 6 of 34 interactions significant at p < 0.05, 5 of them negative; 'finds no extra silence' became 'reports no systematic extra silence'; (3) a Crossref-listed correction to Isani 2022 is named as not opened. No direction, design or grade lead changed.", verdict: minor}
o3_p8: {date: 2026-12-27, added: [], changed: "Replication and critique: the contrary eight-country study is now summarised from its abstract, opened today at HAL and Semantic Scholar, with what the abstract leaves unsaid; Method: one line on the 36 country panels of Figure 6 against the 37 countries of the abstract, counted today on page 25 of the appendix"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read whole, note read whole. Opened today: both HAL records of Calvo 2019 (hal-03355118 carries the sentence on selection and matching, hal-02458876 does not), its Semantic Scholar record (same abstract without that sentence), its Crossref and OpenAlex records (World Development 123, 104609; no abstract at either; not retracted); the Figshare appendix PDF of this paper, Appendix G and Figure 6. The rewritten bullet compared with the abstracts line by line: eight countries, statistics-office surveys beside Afrobarometer, more than 20 questions, no systematic difference by sponsor belief, the abstract's own term experimental design, nothing on regime type, countries not named: all hold. Figure 6 recounted from the text layer: 36 country names in six rows of six. Impact bullet on the contrary study cured; the optional Figure 6 line added. Fix in place, wording only: the figure's location now gives the position in the file and the printed page number, because the printed number 25 belongs to Table 2. Not signed as current: the section Cards that depend on it, left by the owner for the orchestrator's generated list, still says None yet and still lists shen-2021 as naming the study without a link. wording_check offline cross: 0 hits; own 6- and 7-word check against the abstracts and the appendix: 0 runs.", verdict: minor}
---
## Thesis
Survey answers about the regime cannot be compared across regime types without care. Where a country is more autocratic, respondents who think the state is behind the interview shade their answers in the state's favour. Cross-country figures for trust and approval then overstate support most where rule is harshest.

## Method
Written from the abstract and the online supplement; the full text was not opened (publisher PDF: 403; SSRN page: 403; Gothenburg repository: bot check; none was worked around).

Pages opened on 2026-12-27:
- Record: Crossref (URL in `verified_via`). One author. Online 15 November 2021, print May 2022. Licence CC BY 4.0.
- Abstract: https://api.openalex.org/works/doi:10.1080/13510347.2021.1981867.
- Supplement: the appendix file `fdem_a_1981867_sm5292.pdf` on Figshare (https://api.figshare.com/v2/articles/19852632, CC BY 4.0). It holds Appendices A to G, Tables 2 to 26 and Figure 6.

Design, from the abstract: an observational multilevel analysis of existing surveys, covering over 228,000 people across 37 countries in Africa. The exposure is not assigned by the researcher. It is the respondent's own belief about who ordered the survey: the government or an independent research body. The test is whether that belief moves answers more as the country gets less democratic.

Design details, from the supplement:
- The surveys are Afrobarometer rounds 2 to 7 (axis of Figure 6; the Crossref reference list names the same rounds).
- Models are two-level linear mixed models, respondents inside country-years. There are up to 157 country-years (Tables 2 to 8).
- The key term is the interaction of sponsor belief with the country's democracy score. Table 19 lists that score as `v2x_polyarchy`, V-Dem's electoral democracy index, running from 0.148 to 0.840 over 157 country-years.
- Controls: rural residence, age, education, sex and a lived poverty index.
- Outcomes (Table 20): 20 trust items, 12 corruption items, 5 approval items and 4 items on democratic values.
- Appendix B swaps the democracy score for a freedom-of-expression measure. Appendix G reruns the trust models on a sample matched 1:1 on propensity scores inside each country-year.
- Country count: Figure 6 (the 25th page of the appendix file, printed page number 49) plots the share holding the sponsor belief in 36 country panels, one fewer than the 37 countries of the abstract. The opened pages do not explain the gap. The figure 37 in this note is the abstract's.

How the outcomes and the democracy score are scaled in the models is defined in the article text, which was not opened. Coefficients below are given as printed and cannot be turned into scale points here.

## Key findings
From the abstract:
- Fear of the government goes with a bias on trust, approval and corruption questions that the author calls substantial and significant. It appears where the regime is more autocratic and not where it is more democratic.
- Harmless, apolitical questions show no systematic link to regime type.

From the supplement:
- Trust in the president (Table 2, column 1): sponsor belief 0.26 (standard error 0.04), interaction with democracy -0.27 (standard error 0.07), both p < 0.01. That model has 183,900 respondents in 156 country-years.
- Trust, all 20 items (Tables 2 to 4): the interaction is negative at p < 0.05 or better on 11 items. These are the president, members of parliament, local government, the ruling party, the electoral commission, the police, the courts, the army, traditional leaders, government news media and government broadcasters.
- Trust in opposition parties runs the other way: sponsor belief -0.13, interaction 0.17, both p < 0.01 (Table 2, column 5).
- The other 8 trust items show no significant interaction: tax officials, religious institutions, independent news media, independent broadcasters, neighbours, relatives, vendors and most people.
- Corruption (Tables 5 and 6): the sponsor coefficient is negative on all 12 items, at p < 0.01 on 11 of them. The interaction is positive at p < 0.05 or better on 7: the president, members of parliament, local government, the police, the courts, businesses and the item on whether corruption rose in the past year. The coding direction of these items is in the unopened text.
- Approval (Table 7): the interaction is negative at p < 0.05 or better for the president, members of parliament, local government and governors. It is not significant for traditional leaders.
- Democratic values (Table 8): on preferring democracy, sponsor belief is -0.17 and the interaction 0.20, both p < 0.01. The three items on one-party, army and strong-man rule show no significant interaction.
- Share holding the belief (Table 19): the government-sponsor indicator has a mean of 0.579 over 192,326 respondents. A variant that includes don't-know answers has a mean of 0.642 over 226,045.
- Who holds it (Table 18): in the more autocratic group, people who name the government are more rural (0.692 against 0.572), less schooled (3.178 against 4.091 on a scale of 0 to 9) and poorer (lived poverty 1.367 against 1.256). The more democratic group shows the same three gaps.
- Silence (Appendix E): the author reports no systematic sign that people who name the government refuse or answer don't know more often in autocracies. His reading is that a frightened respondent picks the safest answer, because silence about the president can itself look like dissent. Tables 21 to 23 show a scattered pattern, not a blank one: the interaction is significant at p < 0.05 on 6 of 34 items, in models of 57,139 respondents or fewer. On 5 of the 6 (tax officials, local government, and one-party, army and strong-man rule) the sign is negative, so the gap in skipped answers is wider where democracy is lower.
- Where the belief is common (Table 24): across 156 country-years with country fixed effects, the share naming the government rises with a country corruption measure (coefficient 1.30, p < 0.001 by that table's legend; R-squared 0.53). Democracy, state capacity and repression are not significant.
- Matched sample (Appendix G, Tables 25 and 26): the author reports the same pattern and significance on every trust item but one. Trust in vendors shows the bias at the 0.1 level, against his expectation. The two tables are a little weaker than that summary. At p < 0.05 the interaction holds on 10 of the 11 items listed above. For government news media (-0.38) and for opposition parties (0.15) it reaches only p < 0.1.

## Replication and critique
Checked on 2026-12-27.

- No retraction or correction. Crossref shows no `update-to` and no `relation`. A Crossref search for works that update this DOI returns 0. OpenAlex marks it not retracted. A title filter over the 115 citing works at OpenAlex found no comment, reply or erratum.
- Earlier version: an SSRN working paper by the same author under another title, "The Autocratic Trust Bias: Politically Sensitive Survey Items and Self-Censorship" (Crossref record 10.2139/ssrn.2980727, created June 2017). Its text was not opened.
- Main limit: nobody assigned the belief. Table 18 shows believers differ on residence, schooling, sex and poverty. Matching on five observed traits cannot remove unobserved ones. A regime supporter may be more likely both to see the state behind the survey and to trust the state. That would produce the same pattern without any lying. This caution is the librarian's, not the source's.
- Second limit: the study compares answers between people. It never observes one person's private view next to the public one. It also says nothing about cascades or sudden shifts.
- A contrary result on the same survey programme. Appendix G says its matched result contrasts with Calvo, Razafindrakoto and Roubaud (2019, World Development 123, 104609, DOI 10.1016/j.worlddev.2019.104609). Crossref confirms the record. Neither Crossref nor OpenAlex carries an abstract. The abstract was read on 2026-12-27 at HAL (record hal-03355118, https://api.archives-ouvertes.fr/search/?q=title_t:%22Fear%20of%20the%20state%20in%20governance%20surveys%22) and at Semantic Scholar (https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.worlddev.2019.104609?fields=title,abstract). It sets Afrobarometer data from eight African countries beside governance surveys run by national statistics offices, on more than 20 questions with similar wording about trust in institutions, corruption as people perceive it, and democracy. First result: Afrobarometer respondents who think the government is behind the survey do not answer in a systematically different way from those who think an independent body is. The HAL abstract adds that the differences left over come from selection on observed traits and shrink under propensity score matching. Second result: the statistics-office surveys set against Afrobarometer, a comparison the abstract calls an experimental design, also show no systematic self-censorship. This is the strongest counter-evidence to the present study: same survey programme, same exposure, a null. The abstract does not say that the test was split by regime type, and it does not name the eight countries, so the opened pages do not show whether the two papers test the same contrast. The full text was not opened. No note is held, so the study carries no weight on a grade here.
- Same data, same direction: Isani and Schlipphak (2022, Quality & Quantity, DOI 10.1007/s11135-022-01517-3, abstract read at OpenAlex, no note held) also use Afrobarometer, 36 countries and over fifty thousand respondents. They report that mistaking the sponsor has a significant and substantive effect on political trust. It is the same survey programme, so it is not an independent replication. Crossref lists a correction to that paper (DOI 10.1007/s11135-022-01591-7, December 2022), which was not opened.
- Other methods, other places, no notes held. Guan (2026, International Political Science Review, DOI 10.1177/01925121261498101, abstract read at OpenAlex) compared direct questions with a list experiment on trust in the head of state in 13 nondemocratic regimes. The list estimates were lower; the gaps were moderate in most cases and large in a few. Kobayashi and Chan (2022, International Journal of Public Opinion Research, DOI 10.1093/ijpor/edac028, abstract read at OpenAlex) used an online panel in Hong Kong before and after the National Security Law and report dropout and falsified answers among pro-democracy respondents.
- Held notes. [[shen-2021-self-censorship]] measures concealment by skipped regime questions and finds little of it in many authoritarian states. Appendix E here names that paper and offers its own approach as a complement and contrast. It also reports no systematic extra silence. It argues that a fearful respondent gives a safe answer instead of none, which is why it compares answers and not skips. The two agree on silence and differ on what silence shows. [[blair-2020-sensitivity-bias]] pools list experiments and puts typical bias under 10 percentage points. [[frye-2017-putin-popularity]] finds list estimates for Putin close to direct polls. [[jiang-2016-lying-or-believing]] finds expressed and actual support diverging after a purge in one city. [[kuran-1995-private-truths]] is the theory that Appendix E cites (the Crossref reference list gives the 1997 Harvard edition of that book). The same reference list, 42 items, includes the Blair, Frye and Jiang papers held here.
- Independence. The one author was checked against the author lists of the held notes on this question: shen-2021, shen-2025, jiang-2016, frye-2017, blair-2020, kuran-1991, kuran-1995, opp-1993 and andreoni-2021. No author is shared. No held note uses Afrobarometer (grep of `library/`). The note is its own unit. The author also co-wrote Robinson and Tannenberg (2019, DOI 10.1177/2053168019856449, no note held); if that study gets a note, the two share an author on one question and the author rule applies.

## What it changes in the map
A lead for the owners, not a grade ruling.

- Card [[preference-falsification]] and claim [[preference-falsification-and-sudden-cascades]]: it supports the first half. Stated support for a regime is inflated by fear, and more so where rule is more autocratic. It is a large cross-national measurement of shaded answers, not of silence.
- It gives no support to the second half. Nothing here shows hidden preferences ending in a sudden cascade.
- It is one observational study without a preregistration read on an opened page. It is not a replication or a meta-analysis, so it cannot be the confirming source that `solid` needs.
- It qualifies the use of [[shen-2021-self-censorship]] as opposing evidence: low nonresponse and shaded answers can both be true.
- Practical point for anyone reading opinion data from closed settings: ask who the respondent thinks is asking. The same caution applies to any survey of customers or staff run by the party being rated.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[preference-falsification]]`; claims: `[[preference-falsification-and-sudden-cascades]]`; mind: `[[03-mechanism-selector]]`; methods: `[[fieldwork]]`; applications: `[[crowd-patterns-in-marketing]]`, `[[crowd-patterns-in-sales]]`; exams: `[[exam-intervene-ethically]]`; synthesis: `[[unified-model]]`; other notes: `[[frye-2017-putin-popularity]]`, `[[jiang-2016-lying-or-believing]]`, `[[kuran-1991-now-out-of-never]]`, `[[kuran-1995-private-truths]]`, `[[shen-2021-self-censorship]]`.
