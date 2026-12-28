---
id: ferguson-2025-social-media-experiments
type: source-note
title: "Do social media experiments prove a link with mental health: A methodological and meta-analytic review"
authors: ["Ferguson, Christopher J."]
year: 2025
venue: "Psychology of Popular Media, 14(2), 201-206"
doi_or_url: 10.1037/ppm0000541
verified: true
verified_via: https://api.crossref.org/works/10.1037/ppm0000541
verified_on: 2026-12-26
unverified_reason:
access: paywalled
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
  followup_2026_12_26:
    agent: librarian
    triage: 'work/recheck-r4-part1-fails.md, Fail: ferguson-2025-social-media-experiments, corrections 1 to 6'
    opened:
    - 'https://api.openalex.org/works/doi:10.1037/ppm0000541 (200): abstract read, with the correction notice at its head; not retracted.'
    - 'https://api.crossref.org/works/10.1037/ppm0000541 (200): title, author, 14(2), 201-206, issued 2025-04, record created 2024-05-02; no abstract; updated-by lists the correction.'
    - 'https://api.crossref.org/works/10.1037/ppm0000586 (200): correction record, 14(2), p. 328, dated 2025-02-03; no abstract.'
    - 'https://api.openalex.org/works/doi:10.1037/ppm0000586 (200): type erratum; no abstract. Erratum text unread.'
    - 'https://api.openalex.org/works/doi:10.1037/ppm0000574 (200): Thrul abstract read; 27 studies, seven excluded, d = -0.175 and d = 0.156.'
    - 'https://worldhappiness.report/ed/2026/social-media-is-harming-adolescents-at-a-scale-large-enough-to-cause-changes-at-the-population-level/ (200): Exhibit M read; 27 studies, d = 0.088, interval -0.018 to 0.197, and a citation of p. 205 of the paper on adolescents.'
    - 'https://api.openalex.org/works/doi:10.1038/s41598-025-90984-3 (200): LeMahieu abstract read; 10 studies, N = 4,674.'
    changed:
    - '1. Method: absence line replaced. Crossref holds no abstract; OpenAlex serves one. The 2026-12-13 attempt is kept as dated history.'
    - '2. Method: design of the pooled experiments now stated from the abstract.'
    - '3. Thesis: scope set to users in general; the word adolescents removed from the Thesis. The adolescent conclusion moved to Key findings, attributed to the Haidt and Rausch chapter citing p. 205, marked as not opened in the paper.'
    - '4. Key findings: six bullets from the abstract added (prior evidence, demand characteristics, null pooled evidence, heterogeneity, citation bias, recommendations). 27 studies and d = 0.088 with its interval stay attributed to the critics pages.'
    - '5. Replication and critique: content of the correction notice stated from the abstract; erratum text recorded as unread after one try at Crossref and OpenAlex; retraction check added.'
    - '6. Two sentences added on what the abstract and the critics disagree about; What it changes in the map gains the age and demand-effect caveats. verified_on set to the date the record was re-opened.'
  followup_2026_12_26_b:
    agent: librarian
    triage: 'work/recheck-r4-part3-fails.md, Fail 2, corrections 1 to 6'
    opened:
    - 'https://api.openalex.org/works/doi:10.1037/ppm0000662 (200): work W4409639536, Rausch and Haidt, Psychology of Popular Media 16(1), 85-89, dated 2027-01-01, not retracted, record updated 2026-12-19; journal copy listed as published version, SSRN copy as submitted version; abstract read.'
    - 'https://api.openalex.org/works/doi:10.2139/ssrn.5224958 (200): resolves to the same work.'
    - 'https://api.crossref.org/works/10.1037/ppm0000662 (200): journal-article, 16(1), 85-89, created 2026-12-17, issued 2027-01, no abstract.'
    changed:
    - '1 and 2. Replication and critique: the Rausch and Haidt item is now described as a commentary in the same journal, with venue, pages, DOI and its SSRN preprint, read in abstract only, with what the abstract argues. It has no library note (owner rule); it stays a later item inside this note.'
    - '3. Erratum line: one sentence added that the commentary abstract calls the corrections inadequate and does not say how.'
    - '4. Key findings, adolescent bullet: two opened pages now cite p. 205, both by one pair of authors; p. 205 still unopened.'
    - '5. Dates as the records give them: in press on 2026-12-26, issue dated January 2027.'
    - '6. The commentary abstract is not in the wording cache; the new sentences were compared with it by script for shared runs of 6 tokens or more.'
librarian_wording_p8: {date: 2026-12-26, runs: 1, change: "cross-source check (R5): one body sentence shared a run with the text of another library source; reworded, no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Link-only change: DOIs matched to the doi_or_url of thrul-2025 and lemahieu-2025; numbers unchanged (d = -0.175, d = 0.156, 10 studies, N = 4,674).", verdict: pass}
skeptic_resign_r5_p8: {date: 2026-12-26, checked: "git diff 40ce78d: one Thesis sentence reworded. Old and new say the same thing (the causal claim about adolescents and less social media time). Then the abstract was opened to decide the sentence: https://api.openalex.org/works/doi:10.1037/ppm0000541 (200, not retracted) serves an abstract today; https://api.crossref.org/works/10.1037/ppm0000541 (200) serves none and lists the correction 10.1037/ppm0000586. wording_check --offline --notes: 0 prose hits, 0 quote-rule hits; --cross: 0 prose hits.", verdict: fail, reasons: ["Method says Crossref and OpenAlex hold no abstract. OpenAlex serves the abstract today, so the absence line is contradicted by an opened page and the note still rests on two critics' descriptions.", "Thesis, the sentence reworded today: the opened abstract speaks of users' mental well-being and of whether these designs can answer causal questions. It does not name adolescents. The word has no opened page behind it (W44).", "Replication and critique says the content of the correction was not read. The abstract now carries the correction notice: an erratum reported online on 3 February 2025; several sample and effect sizes were wrong in the original data set; the notice calls the errors minor and says direction and conclusion are unchanged.", "Abstract findings missing from Key findings: demand-characteristic weakness in all studies, large between-study heterogeneity, higher effect sizes in studies with citation bias. Exact corrections in work/recheck-r4-part1-fails.md. Status stays draft; the rewording itself changed no meaning."]}
skeptic_resign_r5b_p8: {date: 2026-12-26, checked: "Rewritten note read sentence by sentence against pages re-opened today. https://api.openalex.org/works/doi:10.1037/ppm0000541 (200, not retracted): Thesis scope (users, no age group, doubt about causal designs), the Method design line, all six abstract bullets and the correction notice match the abstract; the abstract gives no study count, d or interval. https://api.crossref.org/works/10.1037/ppm0000541 (200): 14(2), 201-206, issued 2025-04, created 2024-05-02, no abstract, correction 10.1037/ppm0000586 dated 2025-02-03. Crossref and OpenAlex for 10.1037/ppm0000586 (200): p. 328, type erratum, no abstract. Thrul abstract (OpenAlex, 10.1037/ppm0000574): 27 studies, seven excluded, d = -0.175, d = 0.156. Haidt and Rausch chapter page, Exhibit M (200): 27 studies, d = 0.088, interval -0.018 to 0.197, p. 205 on adolescents. LeMahieu abstract (OpenAlex): preregistered, ten studies, N = 4674, null on affect, life satisfaction and duration. wording_check --offline --notes and --cross: 0 prose hits, 0 quote-rule hits. Corrections 1 to 6 of work/recheck-r4-part1-fails.md are all made correctly. Then the one later item the note leaves unread was opened: https://api.openalex.org/works/doi:10.2139/ssrn.5224958 (200).", verdict: fail, reasons: ["Replication and critique calls the Rausch and Haidt commentary an SSRN commentary whose text was not opened. OpenAlex at that DOI today returns work W4409639536 with an abstract and a published version: Psychology of Popular Media 16(1), 85-89, doi 10.1037/ppm0000662 (Crossref record opened, 200, created 2026-12-17, issued 2027-01, no abstract). The later item is mis-described and its abstract is unread (W50).", "Key findings says the chapter is the only opened page that ties the word adolescent to the paper. The commentary abstract, on a page the note cites by DOI, also quotes p. 205 for the adolescent conclusion. The line is narrower than the pages now open (W48).", "Everything written from the Ferguson abstract passes. Exact corrections in work/recheck-r4-part3-fails.md. Status stays draft."]}
skeptic_resign_e_p8: {date: 2026-12-26, checked: "git diff 67f6455 read line by line against pages re-opened today. https://api.openalex.org/works/doi:10.1037/ppm0000662 (200): work W4409639536, Rausch and Haidt, Psychology of Popular Media 16(1), 85-89, dated 2027-01-01, not retracted, journal copy as published version and SSRN copy as submitted version; https://api.openalex.org/works/doi:10.2139/ssrn.5224958 (200) returns the same work. The abstract was read: the central charge, the three counts, the four flaws of method, the closing sentence and the citation of p. 205 for the adolescent conclusion all match the note; the abstract does not say which corrections it finds inadequate. https://api.crossref.org/works/10.1037/ppm0000662 (200): journal-article, 16(1), 85-89, created 2026-12-17, issued 2027-01, no abstract. The paper's own record, https://api.openalex.org/works/doi:10.1037/ppm0000541 (200, not retracted): the correction notice matches the erratum line (reported online 3 February 2025; several sample and effect sizes wrong in the original data set; called minor; direction and conclusion unchanged). Crossref for 10.1037/ppm0000541 and 10.1037/ppm0000586 (200): correction dated 2025-02-03, 14(2), p. 328, no abstract; OpenAlex type erratum, no abstract. The Thrul and LeMahieu paragraph was moved, with only the stale SSRN sentence cut; its figures are unchanged. Corrections 1 to 6 of work/recheck-r4-part3-fails.md, Fail 2, are all made. wording_check --offline --notes: 0 prose hits, 0 quote-rule hits; own run check against both abstracts: longest shared run 6 words. Not opened: the commentary's full text, the erratum's text, p. 205 of the paper; the note says so.", verdict: pass}
---
## Thesis
Experiments that ask people to stay off social media do not show a reliable effect on mental health. The abstract speaks of users in general and names no age group. It also doubts that experiments of this kind can settle a causal question at all.

## Method
A single-author meta-analysis of experiments, with a review of their design weaknesses. The abstract describes the experiments reviewed: one group is asked to stay off social media for a set period, and a control group keeps its usual use.

Records opened on 2026-12-26: Crossref (https://api.crossref.org/works/10.1037/ppm0000541) and OpenAlex (https://api.openalex.org/works/doi:10.1037/ppm0000541). Crossref dates the issue April 2025 and shows that its record was created on 2 May 2024. The correction title and the Thrul abstract cite the article as Ferguson (2024). Crossref holds no abstract. OpenAlex serves one (opened 2026-12-26), with a correction notice at its head. The Thesis, the design line above and the first six Key findings are written from that abstract. History: an attempt on 2026-12-13 found no abstract; the note then recorded none at Crossref, OpenAlex or Semantic Scholar, and a blocked APA page. The APA page was not tried again, and the full text was not read.

The abstract gives no count of studies, no pooled d and no interval. Those figures come from two pages by critics, both opened again on 2026-12-26: the abstract of [[thrul-2025-reanalysis-abstinence-length]] (OpenAlex) and the chapter page of [[haidt-2026-social-media-harm]] (Exhibit M). The direction of the sign of d in the original paper was not confirmed.

## Key findings
From the abstract:
- The author calls the correlational and longitudinal findings mixed, with effects that are weak at most.
- Every experiment, whatever its result, has a weakness tied to demand characteristics. The author says this leaves it unclear whether such designs can answer causal questions.
- The pooled evidence for a causal effect could not be told apart from zero statistically.
- Results differed a lot from study to study (large heterogeneity).
- Studies marked by citation bias reported larger effects. The author reads this as a sign that researchers' expectations shaped some results. The abstract does not define citation bias.
- The author asks for stronger designs, open-science practice and no overstating of weak effects.

Not in the abstract, read on the critics' pages:
- 27 experimental studies were pooled (Thrul abstract; Haidt and Rausch chapter).
- The pooled effect was d = 0.088, with an interval from -0.018 to 0.197 that includes zero (Haidt and Rausch chapter, Exhibit M).
- The same chapter cites page 205 of the paper for a conclusion about adolescents: the result undercuts the causal claim that their mental health would improve with less social media use. The abstract of the later commentary by Rausch and Haidt (see Replication and critique) cites the same page for the same conclusion. So two opened pages tie the word adolescent to the paper, and both come from one pair of authors. Page 205 itself was not opened.

## Replication and critique
OpenAlex marks no retraction (opened 2026-12-26). A publisher correction exists (doi 10.1037/ppm0000586). The notice at the head of the abstract says an erratum was reported online on 3 February 2025. Several sample sizes and effect sizes in the original data set were wrong. The notice calls the errors minor and says they changed neither the direction nor the conclusion of the main results. The erratum's own text is still unread. It was tried once by DOI on 2026-12-26. Crossref returned the record: same journal, 14(2), page 328, linked to this article as a correction dated 2025-02-03, no abstract. OpenAlex returned the record: type erratum, no abstract. So no opened page says which numbers changed, or whether d = 0.088 is the original or the corrected figure. The abstract of the Rausch and Haidt commentary (below) counts inadequate corrections among the paper's flaws. It does not say what was left uncorrected.

[[thrul-2025-reanalysis-abstinence-length]] reanalysed the posted data. They dropped seven studies that were not reduction or abstinence interventions. The abstract describes the experiments it reviews as abstinence against usual use; by Thrul's count, seven of the 27 pooled studies did not fit that description. Interventions shorter than one week made mental health worse (d = -0.175); those of one week or more improved it (d = 0.156). Haidt and Rausch add that mixing short and long studies, and broad and clinical outcomes, hides an effect. The abstract itself reports large heterogeneity; the dispute is over how to split the studies. On the other side, a preregistered meta-analysis of abstinence studies, [[lemahieu-2025-social-media-abstinence]] (10 studies, N = 4,674), found no significant effect on affect or life satisfaction and no effect of duration. The experimental evidence is still disputed.

A later item, read in abstract only; it has no note in this library. Rausch and Haidt wrote a commentary on this paper for the same journal: Psychology of Popular Media, 16(1), 85-89, doi 10.1037/ppm0000662. Its title argues against using the meta-analysis in debates over depression and anxiety, and marks the piece as a commentary on Ferguson (2024). An SSRN preprint (doi 10.2139/ssrn.5224958) is its earlier version. OpenAlex files both under one work, W4409639536, lists the journal copy as the published version and the SSRN copy as the submitted version, and dates the work 1 January 2027 (https://api.openalex.org/works/doi:10.1037/ppm0000662, opened 2026-12-26). Crossref holds the journal record with no abstract: created on 17 December 2026, issue dated January 2027 (https://api.crossref.org/works/10.1037/ppm0000662, opened 2026-12-26). So on 2026-12-26 the commentary is in press, in an issue dated January 2027. The abstract was read at OpenAlex. The full text was not opened.

By its abstract, the commentary's central charge is that the review mixes methods, durations and outcomes, so that its pooled result cannot be interpreted, and that it leaves out key results. It gives three counts. The review reports nothing for the experiments that only cut time on social media. It folds depression and anxiety into composite outcomes and reports neither alone. It pools short abstention studies with longer reduction programmes and misreads experiments that lasted one day. The abstract then lists flaws of method: errors in extracting data, errors in choosing studies, too little transparency and corrections it calls inadequate. It ends by saying the paper fails as a meta-analysis and ought to stay out of scientific, public or legal debate about adolescents. The commentary comes from the same two critics as the chapter above, so it is not an independent voice.

## What it changes in the map
It shows that the answer from experiments depends on which studies are pooled and how long they ran. Grade the causal claim as contested, and note the under-one-week reversal. The abstract gives no ages, so applying the result to adolescents is an inference. Demand characteristics are a rival explanation for any self-reported change in an abstinence experiment.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[social-media-harms-teen-mental-health]]`; other notes: `[[allcott-2020-welfare-effects-social-media]]`, `[[braghieri-2022-social-media-mental-health]]`, `[[haidt-2024-anxious-generation]]`, `[[haidt-2026-social-media-harm]]`, `[[lemahieu-2025-social-media-abstinence]]`, `[[thrul-2025-reanalysis-abstinence-length]]`, `[[valkenburg-2022-umbrella-review]]`.

Social media and adolescent mental health. Digital detox and reduction experiments. Withdrawal effects in short abstinence studies. Garden of forking paths in meta-analysis.
