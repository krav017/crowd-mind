# Red-team round 2, part C1

Date: 2026-12-28. Auditor: skeptic. Round: 2. Seed and sample: as set in `work/redteam-r2-parts.md`, heading "C1 (7)".

## Counts

- Units: 7
- Pass: 3
- Minor: 2
- Fail: 2 (1 firm, 1 JC)
- Fail rate: 2 of 7 = 28.6%
- Could not audit: 0

## Table

| # | unit | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | `map/1-foundations-history/classical-crowd-theory/freud-leader-identification.md` | pass | | na | All 12 notes opened; every number matches the note and the re-opened abstract; three absence lines hold; grade dead and both ledger labels are right. |
| 2 | `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md` | fail | W49 | firm | Line 80 says the source note states a design role for the Euro 2004 evaluators. The note was changed on 2026-12-28 and now says the role is not confirmed. |
| 3 | `map/2-social-influence/group-decisions/group-polarization.md` | minor | W44 | na | Line 75 states the risky-shift lineage of the 1969 paper as fact. The note gives it as what secondary accounts say, not read on an opened page. |
| 4 | `map/2-social-influence/minority-influence/committed-minorities.md` | minor | W44 | na | Line 112 gives "3 bots in groups of 12" for both arms. The note (Method) and the full text give 3 bots in the consistent arm and 4 in the inconsistent arm. Counts and conclusion are right. |
| 5 | `map/2-social-influence/norms/dynamic-norms.md` | fail | W50 | JC | Line 48 states the focus-theory salience rule with no caveat. The cited note records a preregistered replication (n = 1,798) that reversed the salience result. The sibling card carries it. |
| 6 | `map/2-social-influence/persuasion/cialdini-principles.md` | pass | | na | All 19 notes opened; every number matches; the absence line on commitment, liking and unity holds as worded; three ledger labels right. Leads listed below. |
| 7 | `map/2-social-influence/persuasion/source-credibility.md` | pass | | na | All 20 notes opened; every number matches the notes, the abstracts and four open full texts; absence lines hold; grade contested is justified. |

## Method used on every unit

1. Card read in full. Every cited note opened; `verified: true` confirmed on each.
2. Every sentence under Boundary conditions, Evidence and Best counter-evidence compared with the note. Abstracts re-opened at OpenAlex (Semantic Scholar or Europe PMC where OpenAlex holds none). Open full texts opened for load-bearing numbers.
3. `python3 tools/carryback.py --unit <slug> --min-score 3` run; each candidate read against the card's claim.
4. Replication and critique section of every cited note read for items the card omits.
5. Sibling cards and ledger claims read; grade labels beside links compared with the linked files.
6. Every absence, "only" and "no study" line tried by grep over `library/`.
7. `python3 tools/wording_check.py --offline --cross --paths <the 7 files>`: 0 hits in card prose, 0 long quotes. Two 7-token hits sit in frontmatter change records (see Outside finds, item 3).

## Blocks: failed and minor units

### 2. elaborated-social-identity-model: FAIL, W49 (file behind the library), firm

Evidence.
- Card line 80, Best counter-evidence: "The source note says the Euro 2004 evaluators helped design the policing. The abstract does not confirm this."
- `library/bench/stott-2008-tackling-hooliganism.md`, frontmatter `r6t_p8` dated 2026-12-28: the flat statement of a design role was replaced by a hedge. Line 45 now reads that whether the authors helped design the policing is not confirmed: the abstract is silent, the full text is paywalled and was not opened, and no opened page states it. The note adds what the opened records do show: Stott and Adang co-wrote both guideline papers, the 2007 one uses Euro 2004 as an example, and Crossref lists the ESRC and the UK Home Office as funders.
- The card's `last_checked` is 2026-12-27, one day before the note changed. The note's own record `skeptic_r6t_p8` says four files outside that part still quote the old line.
- OpenAlex abstract for doi 10.1037/a0013419 re-opened: no word on who designed the policing.
- `methods/fieldwork.md` line 144 already carries the corrected wording.

Exact correction for line 80: "Whether the Euro 2004 evaluators helped design the policing is not confirmed: the abstract is silent and the full text was not opened. The note does record that Stott and Adang co-wrote both guideline papers of the approach, that the 2007 one uses Euro 2004 as an example, and that the UK Home Office co-funded the study. So the evaluation is by advocates of the model ([[stott-2008-tackling-hooliganism]], Replication and critique)."

Everything else in the card matched: 18 notes opened; abstracts re-opened for Tiratelli (414 riots), Drury 2020 (68 interviews, three locations), Stott 2018 (41 interviews), Stott 2008, Onursal 2026 (149 countries, 1991 to 2020), Nassauer, Adang, Stott 2025 (more than sixty events), Steinert-Threlkeld (24 cities, five countries), Drury 2000, Stott 1998. The line "No replication, meta-analysis or preregistered study is in the library" holds: 11 library files name the model, none typed replication, meta-analysis or large-preregistered. Both ledger labels (contested) match.

### 3. group-polarization: MINOR, W44 (hedge dropped)

Evidence.
- Card line 75: "Origin: a 1969 paper framed the group as a polarizer of attitudes, extending the earlier risky shift work. Its design and numbers were not read, so it is cited for the concept only."
- `library/core-50/moscovici-1969-group-polarizer.md` line 32: only the title was read. The risky-shift lineage is given as what secondary accounts say, and the note states that the point was not read on an opened page.
- Abstract not openable today: OpenAlex holds none, Semantic Scholar elides it, PubMed returns no record.

Exact correction: "Origin: a 1969 paper whose title frames the group as a polarizer of attitudes. Secondary accounts say it extended the earlier risky-shift work; that was not read on an opened page."

Everything else matched: 11 notes opened; abstracts re-opened for Isenberg (cut off, as the card says), Schkade, Sieber, Luskin 2022 (2,601 group-issue pairs, 21 Deliberative Polls), Sunstein, Fishkin 2024, Hobolt. Hobolt full text opened at the LSE repository: 86 group discussions, 724 participants (311, 347, 66), groups of 6 to 8, 30 minutes, paired changes 1.97 and -3.2. Both ledger labels (contested) match.

### 4. committed-minorities: MINOR, W44 (design detail compressed)

Evidence.
- Card line 112: "It held a 25% committed share fixed, with 3 bots in groups of 12, two invented product names and up to 24 rounds, in 56 groups per arm (Method)."
- `library/frontier-2020s/mlakar-2026-consistent-minorities-tipping.md`, Method, "Two arms": consistent arm, 9 people and 3 bots that always picked the alternative (25%); inconsistent arm, 8 people and 4 bots, 2 always picking the alternative and 2 switching at random, so average support was also 25%.
- Full text re-opened at Europe PMC (PMC13032008), section "Minority consistency manipulation": same design. The authors' phrase is that the average fraction of minority support was held at 25%.
- The counts are right: 37 of 56 and 28 of 56 (main outcome), 30 of 56 and 22 of 56 (full conversion), total effect 0.17 (-0.01 to 0.36). The card's conclusion rests on the consistent arm, which did have 3 bots of 12. No number, direction or conclusion changes.

Exact correction: "It held average minority support at 25% in groups of 12: 3 bots that always chose the alternative in the consistent arm; 4 bots in the inconsistent arm, 2 always choosing the alternative and 2 switching at random. Two invented product names, up to 24 rounds, 56 groups per arm (Method)."

Everything else matched: 13 cited notes and 3 neighbours opened. Centola accepted manuscript opened (194 subjects; minorities below 25% failed; 25% to 27% reached 72% to 100%; 31% reached consensus). Lucchini full text opened at Europe PMC (36,128 events, 30,133 users, ten-fold rise on the day of the first price spike, 11 days). Both ledger labels match (contested; dead for the 3.5% rule). Both absence lines hold.

### 5. dynamic-norms: FAIL, W50 (later item in a cited note omitted), JC

Evidence.
- Card line 48, Evidence: "Theory base: a norm guides action only when attention is on it. A trend message is one way to direct that attention. [[cialdini-1990-focus-theory]]"
- `library/bench/cialdini-1990-focus-theory.md`, Replication and critique: a preregistered replication (Bergquist and colleagues 2021, doi 10.1016/j.jenvp.2021.101573, two field experiments and one online, total n = 1,798) confirmed less littering in clean settings and reversed the single-piece-of-litter result. The note concludes that the salience manipulation did not hold.
- Abstract re-opened at OpenAlex: it says the same.
- Sibling card `map/2-social-influence/norms/descriptive-and-injunctive-norms.md` line 63 carries the replication. This card does not (grep for litter, replication and 1,798 in the card: no hit on it).
- Why JC and not firm: the item bears on one supporting sentence, not on the Claim. The Claim, the grade and all dynamic-norm figures are right.

Exact correction, added after the theory-base sentence: "A preregistered replication (total n = 1,798, recorded in the note, no note of its own) confirmed less littering in clean settings but reversed the single-piece-of-litter result, so the salience manipulation did not hold."

Second point, a lead and not a separate fail ground (W53). Card line 61 says of the meta-analysis: "Whether the meta-analysis corrected for this was not verified." The open repository copy (https://pure.rug.nl/ws/files/1571673074/1-s2.0-S0272494426001611-main.pdf, section 4.2.1) answers it: the funnel plot showed no marked asymmetry, Egger's test was not significant (t(74) = .51, p = .607) and trim-and-fill imputed zero studies. Proposed wording once the note is extended: "The meta-analysis tested for it (funnel plot, Egger t(74) = .51, p = .607, trim-and-fill added no studies) and reports no strong sign of publication bias in its pool (section 4.2.1)."

Everything else matched: Sparkman 2017, Aldoh 2021 (276, 284, 286; pilot 197), Reintgen Kamphuisen 2026 (79 studies, 49 articles, r = .03 to .10), Aldoh 2024 (N = 1,294), Weikertova and Urban 2023 (d = 0.07). "No ledger claim exists for dynamic norms" holds.

## Notes on the passed units

### 1. freud-leader-identification: pass

Abstracts re-opened: Steffens 2021 (k = 128, N = 32,834), Barreto 2017 (35 studies, N = 6,678), Selb 2018, Antonakis 2021 (17%, up to 19%), DeGroot 2000 (.31, .49), van Knippenberg 2013, Buggle and Vlachos 2022, Quarantelli, Hogg; Meslec 2020 and Ernst 2021 at Semantic Scholar. The line that the Banks 2017 abstract could not be opened holds (OpenAlex none, Crossref none, Semantic Scholar elided, Europe PMC no record). The two "no held study" lines hold against library grep.

### 6. cialdini-principles: pass, with leads

Abstracts re-opened: Genschow 2021, Feeley 2012 (k = 78, r = .126; k = 39, r = .052), Feeley 2025 (r = .14 over 89; r = .08 over 53), Barton 2022 (131 studies, 416 effect sizes), Goldstein 2008, Bohner 2014 (724, 204), Kalla 2018 (40 and nine), Rhodes 2020 (110 articles), Melnyk 2019 (297 studies), DellaVigna 2022 (1.4 against 8.7 points), Shapiro 2021 (more than 80%), Coppock 2020, Kalla 2020 (d = 0.08, 0.08, 0.04), Balliet 2014 (d = 0.32), Dery 2026. Maier and Szaszi letters opened in full at Europe PMC (0.43 to 0.04, BF01 = 0.95; 0.08 to 0.31; -0.01, 0.07, 0.08).

Leads, none of them a fail:
- **Barton 2022 open full text** (repository copy at researchmgt.monash.edu, Table 1 and Limitations). Purchase intentions: delta = 0.31 (95% CI 0.25 to 0.37), k = 193 effect sizes, N = 22,655. Publication bias was assessed with a file-drawer N only (between 30 and 6,985); the authors say unpublished studies were not included; nine outlier studies were removed in a sensitivity run. No bias-corrected estimate is given. The card's two "not verified" lines (50 and 60) are true statements of what was verified, and the full text agrees with their caution. Once the librarian extends the note, both lines can carry the figure.
- **Bohner correction** (doi 10.1371/journal.pone.0106606, opened at Europe PMC, PMC4139383): a republication notice to restore chi and phi characters. No number changes. The note calls it "not opened".
- **Liking.** The absence line on commitment, liking and unity holds as worded (no pool of requests). The nearest held pool for liking is `tukachinsky-2020-parasocial-meta-analysis` (k = 120): parasocial bonds correlate with persuasion outcomes, mostly cross-sectional, no coefficient recorded. The card names the nearest pool for unity and could name this one for liking.
- **Maier wording.** The card says the authors call the overall evidence undecided. The letter's words are an absence of evidence for an overall effect (BF01 = 0.95); "undecided" is its word for structure nudges. Fair paraphrase; no change needed.

### 7. source-credibility: pass

Abstracts re-opened: Hovland 1951, Kumkale 2004, Bailey 2022 (346 effect sizes, 129 data sets, N = 17,296; 32, 37, 48%), Walter 2019 (32 studies, N = 6,527), Carpenter 2014 (k = 134), Martin 2003, Brand 2020 (n = 269), Brand 2021 (n = 397), Jimenez 2019, Pornpitakpan 2004, Chellappoo 2020, Huang 2023 (121 experiments, N = 53,977), Boissin 2025 (N = 955), Ballot 2026 (554), Mercier 2017, Kitchen 2014, Watson 2021.

Full texts opened:
- Brand 2021 (PMC8357104, Table 1): Condition A sets same-topic against different-topic prestige, so the card's first comparison holds.
- Ballot 2026 (PMC13482579): d = 0.30 between labels, 87 doubters excluded, preregistered.
- Boissin 2025 (PMC12578366): 45% and 21%; 506 and 449.
- Rauchfleisch 2026 (arXiv HTML 2608.11794v1): 1,500 UK adults, 12.6 to 6.3 points; the intent card shows the verbatim instructions and the instruction not to reveal the goal.
- Costello 2025 (arXiv PDF 2611.05572v1): Overt arm n = 132; drop 9.10 against 10.9; gap -1.79 (-6.11 to 2.48); power for 53% to 63% of the baseline effect; Table S6 p = .382.

arXiv API: both preprints are version 1 with no journal reference. The absence line on expert against non-expert tests holds (library grep on source credibility, source cue, source label, expert, messenger, endorse, layperson). "The only pooled numbers on sender credibility in persuasive messages date from 1993" holds. Ledger label for mass-persuasion-is-easy (dead) matches.

## Not re-opened

Figures that match the note but that I could not read on a page today. None is contradicted by any page opened.

- Unit 1: the Banks 2017 abstract (elided at every index tried; the card says so itself). Freud 1921 and Haslam 2020 book texts.
- Unit 2: Gorringe ("about 40"), Demirel-Pegg (1,416 events), Castro, Siddiqui and the IPCC report: matched to notes only. Stott 2008 full text (paywalled).
- Unit 3: Moscovici 1969 abstract. Isenberg 1986 past the cut-off point of its abstract.
- Unit 4: Ye 2021 per-bot counts (6 of 7, 4 of 6, 6 of 7; 3 of 7), Ashery 2025 range (2% to 67%), Passaro 2026 shares (3, 16, 35%), Ehret 2022 and Efferson 2019 details: matched to notes only.
- Unit 5: the comparison condition of the Sparkman cafe study (the abstract does not name it; the card says so).
- Units 6 and 7: Wilson and Sherrell 1993, 9% and 16% (publisher page returned HTTP 503, a service outage; Semantic Scholar elides the abstract; OpenAlex holds none).
- Unit 6: Bergquist 2019, 91 field experiments and 227,730 participants (OpenAlex holds no abstract; the CORE API returned HTTP 429). Scheibehenne 2016 text (seven studies). The Cialdini book text.
- Unit 7: Petty and Cacioppo 1986 chapter (no abstract deposited).

## Outside finds and hand-ons

Never fails. Listed for the owner of each file.

1. **Stale twins of the Euro 2004 design-role line outside this part** (same defect as unit 2):
   - `map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md` line 61.
   - `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md` line 21.
2. **Note extensions from open full texts** (librarian; then grep every citer, W30):
   - `reintgen-kamphuisen-2026-dynamic-norms-meta`: publication-bias tests (section 4.2.1); k = 66 individual-level studies with N = 60,695; k = 13 observational; four outliers flagged.
   - `barton-2022-scarcity-meta`: pooled delta = 0.31 on purchase intentions (k = 193, N = 22,655); file-drawer N only; no unpublished studies.
   - `bohner-2014-towel-reuse-revisited`: the correction is a republication notice for chi and phi characters.
   - `brand-2021-domain-specific-prestige`: the full text names a preregistration and four conditions (A to D).
3. **7-token runs in frontmatter change records** (advisory; W56 leaves open whether the run rule covers frontmatter):
   - `elaborated-social-identity-model.md`, record `skeptic_r6t_p8`, against the Onursal abstract.
   - `committed-minorities.md`, record `skeptic_twin_r7`, against the Lucchini full text.
4. **Studies recorded inline with no note of their own**: Banks 2017 (abstract not openable); Meslec 2020; Ernst 2021; Buggle and Vlachos 2022; Schulte and Steinert 2023; Bergquist 2021 (focus-theory replication); Aldoh 2024; Weikertova and Urban 2023; Feeley 2025; Melnyk 2019; Dery 2026; Carlsson 2017; Pornpitakpan 2004; Druckman 2001; Watson 2021; Cruz y Celis Peniche 2024; Carey 2022; Kruglanski and Thompson 1999.
5. **Held note not cited by unit 3**: `abrams-1990-self-categorization-influence` reports an experiment in the group-polarization paradigm. It contradicts no card sentence.
