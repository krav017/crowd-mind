---
id: lu-2023-inoculation-meta
type: source-note
title: "Psychological Inoculation for Credibility Assessment, Sharing Intention, and Discernment of Misinformation: Systematic Review and Meta-Analysis"
authors: ["Lu, Chang", "Hu, Bo", "Li, Qiang", "Bi, Chao", "Ju, Xing-Da"]
year: 2023
venue: "Journal of Medical Internet Research"
doi_or_url: 10.2196/49255
verified: true
verified_via: https://api.openalex.org/works/doi:10.2196/49255
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_fix:
  date: 2026-12-14
  reason: "What it changes in the map described the pooled misinformation-credibility estimate (d -0.36) as an effect 'right after the intervention'. In Table 1 of the full text (PMC10498317, re-opened through the PMC OAI service on 2026-12-14) -0.36 is the main effect over 31 studies and all delays (24 immediate, 4 at one week, 3 at two weeks or more). The immediate-only figure is -0.37 (k 24)."
  changes:
    - "The first sentence of What it changes in the map now calls -0.36 pooled over 31 studies and every delay and gives -0.37 for the 24 immediate studies. No other text, number or field changed."
  status: "Lowered to draft and reviewer_agent cleared so the skeptic can re-sign."
  resolved: "2026-12-14, skeptic: pass, verified. Full text re-opened through the Europe PMC REST fullTextXML service (PMC10498317). Table 1, row for credibility assessment of misinformation: main effect -0.36 (k 31); measuring time immediately -0.37 (k 24), one week -0.43 (k 4), two weeks or more -0.19 (k 3, CI -0.34 to -0.04), Q 4.13, P .12. The edited sentence matches; 31 = 24 + 4 + 3. No other text changed. No 7-word run shared with the abstract or full text other than outcome names with their statistics."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
redteam_round2:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  scope: "gate 5 red-team round 2, part B, from scratch"
  checked:
    - "Crossref (JMIR 25, e49255, 2023, five authors; no update-to) and OpenAlex (verified_via; is_retracted false) re-opened. Every number checked against the abstract: 42 studies, 42,530 participants, four databases; d -0.36 (-0.50 to -0.23), 0.20 (0.06 to 0.33), 0.20 (0.13 to 0.28), 0.18 (0.12 to 0.24), -0.35 (-0.79 to 0.09, P = .12). All match. evidence_type meta-analysis is right."
    - "Correction 10.2196/80134 (Crossref and OpenAlex, erratum, 13 August 2025): clarifications to Methods, as the note says. Loughnan and colleagues 2025, 10.2196/64430 (OpenAlex text): at least 11 studies, weighted 35.7%, should have been excluded from the misinformation-credibility analysis; matches the note. Crossref search found no author reply. A 2026 signal detection re-analysis (simchon-2026-inoculation-sdt-meta, already in the library, Cambridge group) supports discernment gains; it is not a critique of this paper."
    - "Wording: the only 7-word runs with the abstract are the statistics themselves (d and confidence intervals). No defect found."
redteam_round3:
  date: 2026-12-14
  verdict: fail
  auditor: skeptic
  scope: "gate 5 red-team round 3, part B (seed 20261219), from scratch"
  reasons:
    - "The note understates the published critique it cites. It says Loughnan and colleagues 2025 (doi 10.2196/64430) found at least 11 studies that should have left the misinformation-credibility analysis. The full letter (PMC12428163, opened through the PMC OAI service) also says: at least 11 studies, weighted 41.1%, should have left the real-information credibility analysis and 1 should have been added; 2 eligible studies were missing from credibility discernment; 1 study (8.2%) should have left misinformation sharing intention and 3 (19.3%) real-information sharing intention; six extracted data sets used the wrong experimental groups, affecting both credibility estimates; three studies had implausible sample sizes; and at least 9 high-powered studies were misclassified as active or passive. The note reports the real-information credibility estimate (d 0.20) and the discernment estimates as if only the misinformation analysis were in doubt."
    - "A published critique of the measure behind the note's main claim is missing. Lu and colleagues compute discernment as real-item ratings minus false-item ratings (Introduction, PMC10498317; the 2025 correction, doi 10.2196/80134, adds the same definition to Data Extraction). Higham, Modirrousta-Galian and Seabrooke 2023 (Current Opinion in Psychology, doi 10.1016/j.copsyc.2023.101785, abstract read at OpenAlex; Crossref reference list shows it cites this meta-analysis) argue that mean-difference discernment scores are confounded by response criteria and can wrongly show improved discernment. The library already holds the dispute (modirrousta-galian-2023-gamified-inoculation; simchon-2026-inoculation-sdt-meta, a signal-detection meta-analysis by an overlapping team that finds discrimination gains for games and videos). The Thesis ('improves their discernment') and What it changes ('supports a small immediate effect on discernment') state the result without this caveat or these links."
  requests:
    - "Librarian: rewrite Replication and critique with the full scope of the Loughnan letter, add the Higham 2023 critique (new source note) and link modirrousta-galian-2023 and simchon-2026; restate the Thesis and What it changes so the discernment result is a difference-score result with a live measurement dispute. Then return for skeptic re-check."
  checked:
    - "Crossref (JMIR 25, e49255, 29 August 2023, five authors; has-preprint relation; no update-to) and OpenAlex (verified_via; is_retracted false) re-opened. Numbers match the abstract: 42 studies, 42,530 participants, four databases; d -0.36 (-0.50 to -0.23), 0.20 (0.06 to 0.33), 0.20 (0.13 to 0.28), 0.18 (0.12 to 0.24), -0.35 (-0.79 to 0.09, P = .12). evidence_type meta-analysis is right. Correction 10.2196/80134 (13 August 2025) opened in full at PMC: it widens eligibility to quasi-experimental studies, removes one such study in a sensitivity check, defines discernment as a difference score and states that some arm sizes were split equally; the note's 'clarified the Methods section' is the correction's own description. No author reply to the letter found (Crossref search)."
    - "Citing works: all 142 OpenAlex citing works filtered by title; Semantic Scholar citation contexts read for 38."
    - "Wording: 7-word runs with the abstract are only the statistics."
  resolved:
    date: 2026-12-14
    verdict: pass, with fixes in place
    by: skeptic
    checked:
      - "Reason 1 fixed. The letter's full text re-opened (PMC OAI, pmc.ncbi.nlm.nih.gov/api/oai/v1/mh, PMC12428163). Every point in Replication and critique matches it: 11 studies and 35.7% (misinformation credibility, 8 other construct, 3 composite only); 11 and 41.1% plus 1 to add (real credibility); 2 to add, N = 1,215 (credibility discernment); 1 and 8.2% (misinformation sharing); 3 and 19.3% (real sharing); six wrong-condition data sets; 3 implausible sample sizes; at least 9 misclassified as active or passive; received 17 July 2024, published 28 August 2025; two email exchanges; full report on OSF and in four appendices."
      - "Correction re-opened (PMC12391837): eligibility widened to quasi-experimental studies with an Apuke 2022 sensitivity check; no-control exclusion added; difference-score definition added to Data Extraction; equal split of total samples; four queried authors did not reply; no change to pooled estimates stated. All match."
      - "Reason 2 fixed. higham-2024-difference-scores-discernment exists and was checked (signed the same day); modirrousta-galian-2023 and simchon-2026 linked and described as their notes say. Thesis and What it changes now call discernment a difference-score result under dispute. Crossref search found no author reply to the letter."
    fixes:
      - "Sharing discernment: 'computed from the two sharing-intention analyses' was wider than the correction, which also admits ready-made difference scores. Narrowed."
      - "What it changes said the paper reports no pooled durability estimate. Table 1 of the full text (PMC10498317) gives a timing split of the misinformation-credibility analysis: -0.37 (k 24), -0.43 (k 4), -0.19 at two weeks or more (k 3, CI -0.34 to -0.04), timing test P .12 (.13 in the text). The sentence was replaced with these figures and their limits."
      - "Round-3 reason 2 above reworded: it shared a 7-word run with the paper's Introduction."
    wording: "No 7-word run shared with the Lu full text, the letter, the correction or the Higham abstract, other than the title and the statistics."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "- Real information sharing intention: d = 0.09, 95% CI 0.03 to 0.16."
      after: "- Intention to share real information: d = 0.09, 95% CI 0.03 to 0.16."
    - before: "- Misinformation sharing intention: d = -0.35, 95% CI -0.79 to 0.09, not significant."
      after: "- Intention to share misinformation: d = -0.35, 95% CI -0.79 to 0.09, not significant."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.openalex.org/works/doi:10.2196/49255 (200)"
    - "https://api.crossref.org/works/10.2196/49255 (200)"
  checked:
    - "Record: OpenAlex (verified_via) and Crossref match title, five authors, JMIR 25, e49255, 29 August 2023; is_retracted false; no update-to."
    - "Two reworded Key findings lines: d 0.09 (CI 0.03 to 0.16) and d -0.35 (CI -0.79 to 0.09, not significant) match the before-lines and the abstract; labels only changed order."
    - "7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: the only runs of 7 or more are the statistic strings themselves (d, 95% CI and the numbers), exempt as number strings."
    - "evidence_type meta-analysis, access open: right."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line: one locator phrase in a stored 2026-12-14 record reworded, figures in it unchanged; body unchanged. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
o3_p8: {date: 2026-12-27, added: [den-elzen-2026-bad-news-youth, sun-2025-prebunking-ipd-network-meta], changed: "Measurement critique: two outside teams that lean toward the critics added with links, neither a re-estimate of this pool; the count of works that leave the pool unchecked brought up to five; one sentence sets the registered trial's small drop in ratings of manipulative posts beside this pool's immediate estimate"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD, every changed sentence. Sun: Crossref record (preprint, 26 May 2025, relation empty), OpenAlex abstract, the Research Square main PDF and the supplement docx downloaded and read today: 14 papers, 25 experiments, 19,260 and 15 papers, 30 experiments, 30,530 (Results; Table S3, inoculation arm 729), Table S7 rows, Table S6 formula (treatment by phase), Table S9 phase rows and the inoculation by 4 week row; 29 of 44 papers without data; OpenAlex and Crossref title searches, no journal version. den Elzen: Crossref record (volume 24, December 2026, 70 references, no relation) and the publisher PDF from the Utrecht repository read today: 2,010 people, sections 2.2 to 3.5 (registration statement, AUC in place of the registered difference score, d = 0.18, AUC 0.75 against 0.76, p = .071, d = 0.22, d = -0.12), the Simchon passage of the Discussion. The -0.37 for 24 immediate studies and d = 0.20 for discernment against this note's own Key findings and Table 1 lines. Five works counted (higham-2024, modirrousta-galian-2023, simchon-2026, den-elzen-2026, sun-2025); the preprint's supplement leaves its papers unnamed. OpenAlex: not retracted. Impact bullets for this file: cured, none over-corrected. Stale no-note, 30,530-base and late-gain wording: none left in the body. wording_check --offline --cross: 0 hits; own 7-word scan against both full texts, the supplement and three abstracts: identifiers and the method's name only.", verdict: pass}
---
## Thesis
Across 42 studies, inoculation lowered how credible people found false items. It also raised discernment, but discernment here is a difference score: the mean rating of real items minus the mean rating of false items (Introduction, PMC10498317; definition added to Data Extraction by the 2025 correction). That measure is disputed, because it can show a gain when people have only shifted how readily they call anything true or false ([[higham-2024-difference-scores-discernment]]). A 2025 letter also reports inclusion, extraction and coding errors that reach most of the pooled analyses. The effect on intention to share misinformation was not significant.

## Method
A PRISMA systematic review and meta-analysis. Four databases were searched. The pool is 42 independent studies with 42,530 participants. Moderators include intervention strategy and type, topic, measurement time and research team. Record and abstract were read via OpenAlex; volume 25, article e49255 via Crossref. The Introduction (PMC10498317, opened through the PMC OAI service on 2026-12-14) defines discernment as the gap between real-item and false-item ratings. All pooled effects are standardized mean differences between intervention and control groups.

## Key findings
From the abstract. Each discernment figure is a difference-score result; see Replication and critique.
- Misinformation credibility: d = -0.36, 95% CI -0.50 to -0.23.
- Real information credibility: d = 0.20, 95% CI 0.06 to 0.33.
- Intention to share real information: d = 0.09, 95% CI 0.03 to 0.16.
- Intention to share misinformation: d = -0.35, 95% CI -0.79 to 0.09, not significant.
- Credibility discernment (difference score): d = 0.20, 95% CI 0.13 to 0.28.
- Sharing discernment (difference score): d = 0.18, 95% CI 0.12 to 0.24.
- Moderators: the abstract reports passive, content-based inoculation as more effective. The letter below disputes how studies were coded as active or passive.

## Replication and critique
Not retracted (OpenAlex is_retracted false, 2026-12-14). No replication of the pooled analysis found.

**Letter by Loughnan, van Stekelenburg, Pouwels and Kleemans (Radboud University), JMIR 27, e64430, published 28 August 2025, doi 10.2196/64430.** Full text opened at PMC12428163 through the PMC OAI service (CC BY). Received 17 July 2024 (JMIR preprint 10.2196/preprints.64430, Crossref). It rests on the paper's supplements, the primary papers, and two rounds of email with one author. Its full report sits on OSF and in four appendices. Points, by the letter's own section headings:
- Misinformation credibility: at least 11 studies, carrying 35.7% of the weight, should have been left out. Eight measured another construct; three gave only composite scales.
- Real information credibility: at least 11 studies, carrying 41.1% of the weight, measured another construct and should have been left out. At least 1 reviewed study should have been added.
- Credibility discernment: by the paper's own rules, at least 2 more studies (N = 1,215) that sit in both credibility analyses should have been added.
- Misinformation sharing intention: 1 study (8.2% of the weight) set two inoculation arms against each other without random assignment between them.
- Real information sharing intention: 3 studies (19.3% of the weight) measured another construct or had no no-intervention control.
- Wrong experimental conditions: in six extracted data sets the groups were not the comparison the analysis was meant to capture. This touched both credibility analyses and real information sharing intention.
- Implausible sample sizes: for 3 studies that reported only unstandardized effects, the group sizes the authors estimated were implausible. Since d and its standard error were computed from those sizes, both credibility analyses were affected. Other sample-size errors were also noted.
- Active versus passive: interventions were sorted by medium, not by whether participants took part in the refutation. At least 9 high-powered studies were misclassified, which undercuts the moderator result.

So the letter questions five of the six pooled outcomes by name and the main moderator. Sharing discernment is not named. Under the correction's definition it takes either a reported difference score or the two separate sharing measures from the same studies, so errors in the sharing inputs can carry into it.

**Correction, JMIR 27, e80134, 13 August 2025, doi 10.2196/80134.** Full text opened at PMC12391837 through the PMC OAI service. It amends the Methods text only. It widens eligibility to quasi-experimental studies and adds a sensitivity check that drops one such study (Apuke 2022). It adds an exclusion rule for studies without a control group. It adds the difference-score definition of discernment. It states that where a study gave only a total sample, the total was split equally between arms, and that four queried authors did not reply. It reports no change to the pooled estimates and does not mention the letter.

**Author reply.** None found. Searched 2026-12-14: Crossref for JMIR items titled as an authors' reply to this letter, and OpenAlex works citing the paper with "reply" or "response" in the title.

**Measurement critique.** [[higham-2024-difference-scores-discernment]] (Current Opinion in Psychology, 2024) cites this meta-analysis in its reference list. It argues that a mean-rating difference score mixes true discrimination with response criteria, so it can report better discernment when none exists. Signal detection measures such as ROC area are its remedy. The same lab re-analysed five game studies with ROC methods and found no discrimination gain, only more "false" answers to everything ([[modirrousta-galian-2023-gamified-inoculation]]). A signal detection meta-analysis of 33 experiments by a team that includes the games' developers reports the reverse: better discrimination for games and videos and no shift in response bias ([[simchon-2026-inoculation-sdt-meta]]). Two teams outside both camps have since leaned toward the critics. A randomised trial of the Bad News game in Dutch, registered by the paper's own statement, found no discernment gain on a criterion-free measure in 2,010 people aged 16 to 25 (adjusted AUC 0.75 against 0.76, p = .071; [[den-elzen-2026-bad-news-youth]]). A preprint that pools individual participant data found no gain in discrimination ability for inoculation: 0.002 (95% credible interval -0.127 to 0.144) in a comparison with 729 people in inoculation arms ([[sun-2025-prebunking-ipd-network-meta]]; not peer reviewed). The 33-experiment analysis stands against them, so the dispute is not settled. None of the five works re-estimates Lu's pool of 42 studies. The trial is one new sample. The preprint does not name the papers it pooled, so it cannot be counted as a re-estimate. Lu's d = 0.20 for discernment has therefore not been re-checked with a criterion-free measure.

On the one outcome this note is cited for, lower ratings of false items, the Dutch trial is an outside registered estimate. Its drop for manipulative posts was d = 0.18 (95% CI 0.09 to 0.27), which its authors call very small, against d = -0.37 here for the 24 studies that measured at once (the signs follow each paper's own convention; both mean lower ratings). The two are not like for like: one game played once by one age group, against a pool of many interventions whose study set the letter disputes.

Independence: the authors are outside the Cambridge inoculation group.

## What it changes in the map
Treat it as weak outside support for one thing: inoculation lowers the rated credibility of false items. The pooled d = -0.36 covers 31 studies and every measurement delay; the 24 studies that measured at once give d = -0.37 (Table 1, PMC10498317). Even that pooled estimate has a disputed study set. Its discernment gain is a difference-score result. It cannot by itself separate better discrimination from a general shift toward calling items false, and its inputs are disputed by a published letter with no reply. Cite it for discernment only next to the signal detection evidence on both sides. Its only evidence on durability is a timing split of the misinformation-credibility analysis (Table 1, PMC10498317): d = -0.37 when measured at once (k = 24), -0.43 at one week (k = 4) and -0.19 at two weeks or more (k = 3; 95% CI -0.34 to -0.04). The timing test was not significant (P = .12 in the table, .13 in the text). Three studies, taken from the analysis whose study set the letter disputes, are too few to show lasting protection, and the longest-delay estimate is about half the immediate one.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[inoculation-theory]]`, `[[prebunking]]`; claims: `[[prebunking-durability]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; mind: `[[08-ethics-line]]`; other notes: `[[higham-2024-difference-scores-discernment]]`, `[[sun-2025-prebunking-ipd-network-meta]]`.

[[prebunking]], [[inoculation-theory]]. Ledger: [[prebunking-durability]].
