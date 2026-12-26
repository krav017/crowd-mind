# Red-team round 1, part L1: 30 library source notes

- Date: 2026-12-26. Agent: skeptic. No repo file edited except this one.
- Units: 30. Pass: 18. Minor: 7. Fail: 5. **Fail rate: 5 of 30 (16.7%).**
- Fails by class: W54 copied run 2 (choi-2009, covington-2016); W50/W53 later item 2 (bruch-2006, centola-2007); W48/W52 false absence line 1 (berger-2012).
- Two of the five are judgement calls and are marked as such: covington-2016 (a run of exactly 7 words, 5 of them the source's metric name) and centola-2007 (the omitted item is a contrary empirical study, not a formal reply). The other three are clear. Without the two, the rate is 3 of 30 (10.0%).
- All 30 audited. Every record was fetched today from Crossref and OpenAlex (28 DOIs), Open Library (2 books), arXiv, PubMed, EconPapers and the two open PDFs.

## How two rules were applied

- **W42 ("Cards that depend on it").** 29 of the 30 notes name topics, not files. This is the known repo-wide open item W42 (HANDOFF section 4), so it is listed once below and does not set a verdict. Only abrams-1990 names files, and those files do cite it. If the orchestrator wants W42 counted per unit, 17 of the 18 passes become minor; the fail count does not change.
- **W50 (later item held in the library).** Fail when the omitted item is a formal reply, comment or correction to this paper, or a held study whose own note says it opposes this paper's central claim. Minor when a held note records a tension on a secondary point or a different outcome.

## Table

| # | note (`library/bench/`) | verdict | class | finding |
|---|---|---|---|---|
| 1 | abeliuk-2017-taming-unpredictability | pass | | Record and all findings match the abstract. No-replication line tried on OpenAlex: holds. |
| 2 | abrams-1990-self-categorization-influence | pass | | Three paradigms and all findings match. Cards line names 4 cards and 1 claim; all cite it. |
| 3 | alevy-2007-cascades-market-professionals | pass | | "over 1,500 decisions" and all findings match. No-replication line tried: holds. |
| 4 | anderson-2015-desire-for-status | pass | | Matches the abstract. Cross-claims match von-rueden-2016, durkee-2020, henrich-2001. |
| 5 | arceneaux-2012-tea-party-who-what-why | pass | | Matches. Parker and Barreto, and Tope et al. records exist as cited. |
| 6 | bakshy-2011-everyones-influencer | pass | | 1.6 million users, 74 million events, two months of 2009: match. |
| 7 | banas-2010-inoculation-meta | minor | twin wording | "Two-week decay matches" the Maertens notes, which report two months and one month. |
| 8 | banuazizi-1975-methodological-analysis | minor | later item unopened | DeJong 1975 comment is named as unopened; its abstract is open on OpenAlex and bears on the "not verified" bullet. |
| 9 | barabasi-1999-emergence-scaling | pass | | Matches. Broido line matches that note. |
| 10 | benford-2000-framing-processes | pass | | Matches. Cross-claims match benford-1997 and amsalem-2020. |
| 11 | berger-2012-viral-content | **fail** | W48/W52 | "Crossref does not hold" the SSRN DOI: false. Crossref holds it (created 2011). |
| 12 | blackhart-2009-rejection-meta | pass | | Matches. Gerber and Wheeler figures match; "no library note yet" is true. |
| 13 | bollen-2011-twitter-mood | pass | | 87.6% and "more than 6%" match arXiv. Lachanski and Pav summary matches; "no source note yet" is true. |
| 14 | bond-2012-real-effects-financial-markets | pass | | Matches the abstract. One detail not in the abstract (see not re-opened). |
| 15 | bruch-2006-neighborhood-choice | **fail** | W50, W53 | The authors' own reply, open on PMC, reports a code error and withdraws the main simulation result. The note says the reply was not read and calls the result "disputed". |
| 16 | campbell-2010-getting-it-wrong | pass | | Open Library 2010 record, 2016 edition and chapter 2 (pp. 26-43) match. |
| 17 | centola-2007-complex-contagions | **fail** | W50 (judgement) | ugander-2012-structural-diversity, held in the library, says it opposes this paper's clustering claim. The note omits it. |
| 18 | cftc-sec-2010-flash-crash-findings | pass | | SEC URL returned 403: not re-opened there. Every figure confirmed in the CFTC-hosted copy of the same report. |
| 19 | chen-2014-stock-opinions-social-media | minor | W50-adjacent | dim-2025 (held, same platform, supports the finding) is not mentioned; the cross hit is a common phrase. |
| 20 | chertkoff-1999-dont-panic | pass | | Open Library and the OpenAlex contents list match. |
| 21 | choi-2009-industry-herding | **fail** | W54 | 8-word and 7-word runs shared with the EconPapers abstract; Key findings bullet 1 is the abstract's sentence, lightly cut. The wording tool has no text for this note. |
| 22 | christakis-2013-social-contagion-theory | pass | | Matches; dates match Crossref. |
| 23 | cipriani-2009-herding-professionals | pass | | Matches. |
| 24 | clement-2005-analyst-herding | minor | W50-adjacent | jegadeesh-2010 note records a conflict on brokerage size; this note does not. |
| 25 | cohen-cole-2008-implausible-network-effects | minor | wording | "which appeared in the same BMJ issue" reads as covering christakis-2007, a 2007 NEJM paper. |
| 26 | cohen-cole-2008-obesity-contagious | minor | later item unopened | SSRN rejoinder is named as unopened; Crossref carries its abstract. |
| 27 | covington-2016-youtube-recommendations | **fail** | W54 (judgement) | 7-word run shared with the full text, in a bullet that follows the source sentence. The tool has no text for this note. |
| 28 | cross-2013-reflections-soros | pass | | Matches. Bryant summary matches its abstract. |
| 29 | de-almeida-2019-human-stampedes | pass | | 64, 34, 6 and 4 match. |
| 30 | dechene-2010-truth-effect-meta | minor | later item unopened | The 2026 meta-analysis is named as unopened; its abstract is open and gives the pooled size the note lacks. |

## Failed units

### 15. bruch-2006-neighborhood-choice: fail (W50, W53)

- Note, Replication and critique: "The reply was not read. Treat the claim that smooth preferences prevent segregation as disputed". Also: "Neither record carries an abstract on OpenAlex."
- Evidence. The OpenAlex record of the reply (https://api.openalex.org/works/doi:10.1086/597599) lists an open copy, PMC4214614. Full text opened today at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4214614&retmode=xml. In the Introduction the authors report an error in their computer code and say their 2006 findings for continuous functions with varying beta (2006, p. 692) "were wrong". They agree that continuous functions with a sufficiently high beta can produce segregation, and that the preference functions estimated from Detroit Area Study data are consistent with high segregation. In the Conclusion they accept that realistic preferences can give high segregation and call this a change from their earlier conclusion. They keep one claim: the form of the preference function still matters for segregation dynamics.
- So Key findings bullets 1, 2 and 4 are results the authors have corrected in print. "Disputed" understates it.
- Correction. Replace the two sentences from "The reply was not read." with: "In their reply (2009, doi 10.1086/597599, open at PMC4214614) Bruch and Mare report an error in their code. They state that their 2006 results for continuous functions were wrong, agree that continuous functions with strong enough preferences produce segregation, and accept that realistic preferences can give high segregation. They keep the narrower claim that the shape of the preference function affects segregation dynamics." Add under Key findings: "Bullets 1, 2 and 4 were corrected by the authors in 2009; see Replication and critique." Change "Neither record carries an abstract on OpenAlex" to "The reply's OpenAlex record has no abstract; the comment's abstract field holds an arXiv withdrawal notice."
- Twins that carry the same "disputed" or "challenged" wording and need the same fix from the opened page (W49, W55): `library/bench/schelling-1971-dynamic-models-segregation.md` line 45, `library/core-50/schelling-1978-micromotives.md` line 46, `map/4-collective-dynamics/simulation/agent-based-models.md` lines 45 and 63, `methods/simulation.md` line 32.

### 21. choi-2009-industry-herding: fail (W54)

- Evidence. Abstract opened at the note's `verified_via`, https://econpapers.repec.org/article/eeejfinec/v_3a94_3ay_3a2009_3ai_3a3_3ap_3a469-491.htm. Own n-gram check:
  - line 34, Key findings bullet 1: an 8-word run ("the cross-sectional correlation between the fraction of"), then a 6-word run ("buying an industry this quarter and"), then "averages 40%". The bullet is the abstract's sentence with a few words removed.
  - line 28, Thesis: a 7-word run ("follow each other into and out of").
- `wording_check.py --offline` lists this note under "neither abstract nor full text (unchecked)", so its 0 hits is not a clean result.
- Correction. Line 34: "Across industries, the share of institutions that are net buyers in one quarter correlates, on average, at 40% with the same share one quarter before." Line 28: "Institutions tend to buy and sell whole industries in each other's wake, not only single stocks."
- The 40% figure and all other statements match the abstract.

### 11. berger-2012-viral-content: fail (W48/W52, false absence line)

- Note, Method: "An SSRN working paper precedes it (DOI 10.2139/ssrn.1528077; OpenAlex merges that DOI into the journal record, Crossref does not hold it)."
- Evidence. https://api.crossref.org/works/10.2139/ssrn.1528077 returns 200: type posted-content, issued 2009, Berger and Milkman, record created 2011-12-28, with an abstract.
- Correction. Replace "Crossref does not hold it" with "Crossref holds it as posted content, issued 2009".
- Low severity; no finding of the study is affected. Also add (minor): [[robertson-2023-negativity-news]], held in the library, says its direction differs from this paper's positivity result; this note does not link it. Suggested sentence: "[[robertson-2023-negativity-news]] found that negative words raised clicks on headlines, the opposite direction, on a different outcome (clicks, not shares)."
- De León and Trilling 2021 and Chen, Pennycook and Rand 2023 (4,786 participants) match their abstracts. The no-direct-replication line was tried on OpenAlex and holds.

### 17. centola-2007-complex-contagions: fail (W50, judgement call)

- Evidence. `library/bench/ugander-2012-structural-diversity.md`, Replication and critique, names this paper and says its own result "qualifies the claim in an important way"; its map section says it "Opposes the second half of the claim". The finding: several contacts from one cluster did worse than the same number spread over separate clusters. This note's Replication and critique lists two theoretical challenges (eckles-2024, wan-2025) and no empirical one.
- Correction. Add to Replication and critique: "An empirical qualification is [[ugander-2012-structural-diversity]]. In observational Facebook data the chance of joining tracked the number of separate clusters among a person's contacts, not the number of contacts. That runs against reinforcement from clustered ties. It is one product and it is observational."
- Why a judgement call: Ugander 2012 is a contrary study, not a reply to this paper. All other content passes: abstract, and the Wan 2025 sentences (5% margin, 22% of the parameter space) against https://api.openalex.org/works/doi:10.1073/pnas.2422892122.

### 27. covington-2016-youtube-recommendations: fail (W54, judgement call)

- Evidence. Full text opened at the URL the note names (https://research.google.com/pubs/archive/45530.pdf, which redirects to static.googleusercontent.com). Line 29 of the note shares a 7-word run with the paper's ranking section ("function of expected watch time per impression"), and the bullet follows the source sentence part by part (ranking objective, tuned, live A/B tests, function of ...).
- The wording tool has no text for this note (dl.acm.org 403), so its 0 hits is not a clean result.
- Correction. Line 29: "The ranking objective is retuned from live A/B results. It depends mostly on how much watch time each impression is expected to produce."
- Why a judgement call: the run is exactly at the threshold and 5 of its 7 words are the paper's name for its metric. All facts in the note match the full text ("clickbait" reason, watch-time weighting of training examples, two-stage design).

## Minor units

### 7. banas-2010-inoculation-meta
- Line: "The two-week decay matches later findings in [[maertens-2021-long-term-inoculation]] and [[maertens-2025-booster-shots]]."
- Those notes report decay over 2 months without retesting, and text and video effects lasting one month. Direction matches; the timescale does not.
- Correction: "Later work also finds decay, on longer timescales: about two months without retesting in [[maertens-2021-long-term-inoculation]], and about one month for text and video in [[maertens-2025-booster-shots]]."
- Advisory: lu-2023-inoculation-meta and simchon-2026-inoculation-sdt-meta are later meta-analyses held in the library and not linked here.

### 8. banuazizi-1975-methodological-analysis
- Line: "I did not open either" (DeJong comment and the authors' reply).
- https://api.openalex.org/works/doi:10.1037/0003-066x.30.10.1013 carries an abstract: DeJong argues that the prisoners' passivity, depression and helplessness were not just a performance for the experimenters. That is a counter to this critique, and it confirms that the critique was read at the time as a demand-characteristics argument, which Key findings bullet 3 marks "not verified".
- Correction: add the DeJong sentence to Replication and critique; in bullet 3 add "DeJong's 1975 comment describes the argument the same way (abstract, OpenAlex)". The reply's record has no abstract.
- The misfiled passage on OpenAlex W1898777271 was re-opened: it is this article's opening, as the note says. Bartels "two of the 14" matches.

### 19. chen-2014-stock-opinions-social-media
- `library/frontier-2020s/dim-2025-social-media-analysts-skill.md` line 137 says its result fits this paper and that both use Seeking Alpha. This note lists only later evidence that cuts against it and says the abstract does not name the platform.
- Correction: add "[[dim-2025-social-media-analysts-skill]], on Seeking Alpha articles to 2019, fits this result" to the later-evidence sentence.
- Cross hit (line 46, "social media platforms in the united states", 7 words, shared with two unrelated full texts): a common phrase, not a copy.

### 24. clement-2005-analyst-herding
- `library/bench/jegadeesh-2010-do-analysts-herd.md` line 45: analysts at larger brokerages herd more in recommendations, which "sits badly" with this paper's brokerage-size result. Not mentioned here.
- Correction: add a bullet "[[jegadeesh-2010-do-analysts-herd]] finds more herding in recommendations at larger brokerages, the opposite sign for brokerage size on a different outcome."

### 25. cohen-cole-2008-implausible-network-effects
- Line 38: "the method behind [[christakis-2007-spread-obesity]] and [[fowler-2008-spread-happiness]], which appeared in the same BMJ issue".
- Crossref: fowler-2008 is BMJ 337, issue "dec04 2", the same as this paper. christakis-2007 is a 2007 NEJM paper.
- Correction: "... and [[fowler-2008-spread-happiness]]. The happiness paper appeared in the same BMJ issue."
- All numbers (1.62, 0.91 to 2.89; 1.47, 0.93 to 2.33; 0.18, 0.15 to 0.26; 4300 to 5400) match the abstract.

### 26. cohen-cole-2008-obesity-contagious
- Line: "Crossref also lists an SSRN rejoinder ... not opened."
- https://api.crossref.org/works/10.2139/ssrn.1262249 carries the abstract: the authors grant that some of Fowler and Christakis's points may be valid, and hold that the original estimates are not causal because the reflection problem is not solved.
- Correction: replace "not opened" with that one-sentence summary. The Fowler and Christakis reply has no abstract on OpenAlex; "did not read the reply" stands. Same issue, 27(5), pp. 1400-1405: confirmed.

### 30. dechene-2010-truth-effect-meta
- Line: later work "were not opened, so their results are not reported here".
- https://api.openalex.org/works/doi:10.1038/s41467-026-70041-x (Ye and colleagues, Nature Communications, 2026) has an open abstract: 182 studies, 366 effect sizes, 31,184 participants; after correction for small-study effects g = 0.37 (95% CI 0.30 to 0.44), with large heterogeneity.
- Correction: add that sentence; it supplies the pooled size this note marks "not verified". No library note exists for it (outside find, W40).

## Not re-opened

- **cftc-sec-2010**: `verified_via` https://www.sec.gov/news/studies/2010/marketevents-report.pdf returned 403 today. Not worked around. The same report on the CFTC's own site (https://www.cftc.gov/sites/default/files/idc/groups/public/@otherif/documents/ifdocs/staff-findings050610.pdf) was opened and every figure and clock time in the note is in its executive summary.
- **Details in a note that are not on the page the note says it read** (W44; none contradicted by an opened page):
  - bond-2012, Thesis: "Managers, lenders and regulators" (abstract names no actors; the ECGI copy returned HTML).
  - clement-2005, Method: the rule that sorts revisions into bold and herding.
  - anderson-2015, Method: the list of criteria taken from Baumeister and Leary.
  - centola-2007, Method: small-world networks and rewiring.
  - cross-2013, Method: "a special journal issue on reflexivity".
  - chen-2014: "hosted long-form written analysis".
  - dechene-2010, Method: "rated at the same session".
  - christakis-2013: "This is the reply to" four named critiques.
  - abeliuk-2017: the reading that Music Lab unpredictability "came from showing counts together with popularity ranking" (not in either abstract, nor in the salganik-2006 note).
  - choi-2009: "[[bikhchandani-2000-herd-behavior-financial-markets]] calls that case spurious herding" (that note's findings do not record the term).
  - blackhart-2009: "that paper pools need-threat scales" (the hartgerink note also lists other outcome types).
  - banuazizi-1975: "The earliest published" critique; chertkoff-1999: "the one comparative treatment". Superlatives with no search behind them.
- Chapter texts of campbell-2010 and chertkoff-1999: not open; both notes say so.
- No abstract on OpenAlex: Tope, Pickett and Chiricos 2015; Fowler and Christakis 2008 (JHE reply); Movahedi and Banuazizi 1975 reply.

## Outside finds (W40, no library note)

- Bruch and Mare 2009, reply, doi 10.1086/597599, PMC4214614 (see unit 15). Needs recording in five files.
- Ye and colleagues 2026, doi 10.1038/s41467-026-70041-x (see unit 30). Henderson, Simons and Barr 2021 (doi 10.5334/joc.161) and the 2021 systematic map (doi 10.3758/s13423-021-01995-w): titles seen, not opened.
- DeJong 1975, doi 10.1037/0003-066x.30.10.1013 (see unit 8).
- Cohen-Cole and Fletcher 2008 rejoinder, doi 10.2139/ssrn.1262249 (see unit 26).
- Already named in the notes, still without a note: Gerber and Wheeler 2009; Lachanski and Pav 2017; Fazio and colleagues 2015.

## W42, listed once

Free-text "Cards that depend on it" in 29 notes (all but abrams-1990). Eight of them are cited by no card, only by a claim or a case: alevy-2007, arceneaux-2012, banuazizi-1975, campbell-2010, chertkoff-1999, christakis-2013, cohen-cole-2008-implausible-network-effects, cohen-cole-2008-obesity-contagious.

## Tool coverage note

`wording_check.py --offline` reported 0 prose hits for all 30, but it held no text for choi-2009 (abstract only on EconPapers), campbell-2010 and chertkoff-1999, and no full text for covington-2016 (ACM 403). Both W54 fails sit in those gaps.
