# Red-team round 1, part L2 (30 library source notes)

Date: 2026-12-26. Auditor: skeptic. Each note audited from scratch against pages fetched today.

**Counts: units 30; pass 14; minor 12; fail 4; fail rate 13.3% (4 of 30).**

Fails by class: W54 copied run, 2 (efferson-2008, frye-2017). W50 later item omitted, 1 (hagger-2010). Duplicate record, one paper held as two notes with two independence groups, 1 (drury-2016).

How each note was checked: Crossref and OpenAlex record by DOI (Open Library for the two books, the San Francisco Fed page for the letter, DataCite and Europe PMC where OpenAlex has no abstract); every Thesis, Method and Key findings sentence against the abstract or page; every DOI named inside a note opened; every wikilink opened in the library; OpenAlex citing-works search for comment, reply, replication, erratum, correction, retraction, critique, rejoinder, reanalysis; library grep for later items; absence lines tried; `tools/wording_check.py --offline --notes` and `--cross --paths` (0 prose hits, 0 quote-rule hits), plus my own shared-run check against every page I opened, which covers the 4 notes the tool reports as unchecked and the outside abstracts the tool does not index.

## Table

| # | unit | verdict | class | finding |
|---|---|---|---|---|
| 1 | `library/bench/dejong-2009-dual-listed-arbitrage.md` | pass | | Record, 12 companies, 1980-2002, almost 10% a year, Froot and Dabora sentence all match. |
| 2 | `library/bench/dellavigna-2007-fox-news.md` | minor | hedge | The Kalla sentence drops "in United States general elections". |
| 3 | `library/bench/diprete-2006-cumulative-advantage-review.md` | pass | | Matches the abstract; inference is marked as the note's own. |
| 4 | `library/bench/doyen-2012-behavioral-priming.md` | minor | stale line | "Planned ledger claim" is stale: `ledger/claims/behavioural-priming.md` cites it. |
| 5 | `library/bench/drury-2000-new-social-identities.md` | pass | | Matches the abstract. See class note on group labels. |
| 6 | `library/bench/drury-2015-chile-earthquake.md` | minor | duplicate, W49 | Content right. It is one of two notes for DOI 10.1002/ejsp.2146 and lacks the critique lines its twin carries. |
| 7 | `library/bench/drury-2016-chile-earthquake.md` | **fail** | duplicate record | Second note for the same DOI, with a different `independence_group` and year. One paper counts as two units. |
| 8 | `library/bench/eade-1991-contesting-the-sacred.md` | pass | | Open Library, publisher text, Di Giovine and Coleman all match. Only shared run is a list of church names. |
| 9 | `library/bench/efferson-2008-conformists-mavericks.md` | **fail** | W54 | A Key findings bullet is a 10-word sentence copied from the abstract. The tool does not check this note. |
| 10 | `library/bench/elinder-2012-maritime-disasters.md` | pass | | Matches the abstract; no reanalysis found today either. |
| 11 | `library/bench/elliott-1993-football-stadia-disasters.md` | pass | | Matches the abstract. |
| 12 | `library/bench/fischer-2011-bystander-meta-analysis.md` | minor | W44 wording | "merely imagined others" is not what the abstract says ("only virtually present persons"). |
| 13 | `library/bench/flaxman-2016-filter-bubbles.md` | pass | | Matches the abstract. |
| 14 | `library/bench/fowler-2008-spread-happiness.md` | pass | | All eight figures match; Cohen-Cole is in the same BMJ issue (Crossref issue "dec04 2" on both). |
| 15 | `library/bench/fruin-1971-pedestrian-planning.md` | minor | W44 | "doctoral" thesis and "later papers treat the book as a standard reference" are on no opened page. |
| 16 | `library/bench/frye-2017-putin-popularity.md` | **fail** | W54 | A 7-word run copied from the DeSisto 2026 abstract. All numbers are right. |
| 17 | `library/bench/fuller-1998-organizational-tonypandy.md` | minor | stale line | "Planned ledger claim on groupthink" is stale: a claim and a card cite it. |
| 18 | `library/bench/gaby-2012-occupy-online.md` | pass | | 1,500 pages and over 400,000 users match. |
| 19 | `library/bench/gal-2018-loss-of-loss-aversion.md` | pass | | Matches the abstract; Mrkva line matches (five samples, status quo bias, risk aversion). Outside finds below. |
| 20 | `library/bench/gargano-2018-pay-attention.md` | minor | cross-reference | "followed by weak returns" is credited to barber-2008, whose note holds no return finding. |
| 21 | `library/bench/gee-2017-paradox-weak-ties.md` | minor | cross-reference | The line on kim-2023 says something neither its abstract nor its note says. |
| 22 | `library/bench/goel-2016-structural-virality.md` | pass | | Matches the abstract. |
| 23 | `library/bench/gorringe-2012-facilitating-ineffective-protest.md` | minor | W44, W40 | "independent of the social identity group" is on no opened page; first two authors co-published with Stott in 2012. |
| 24 | `library/bench/granovetter-1973-weak-ties.md` | pass | | Matches the abstract; Park 2018 figures match. |
| 25 | `library/bench/griggs-2015-genovese-textbooks.md` | pass | | 21 textbooks and the three features match; Bartels line matches. |
| 26 | `library/bench/grimm-2013-european-disasters.md` | pass | | Matches the abstract; institutions match OpenAlex. |
| 27 | `library/bench/grinberg-2019-fake-news-twitter.md` | minor | W49 | Both percentages right. The note lists only agreeing studies and omits the held 2026 Meta study, which says its skew is weaker than the Twitter one. |
| 28 | `library/bench/gronau-2017-power-pose-felt-power.md` | minor | stale line | "Planned ledger claim on power posing" is stale: `ledger/claims/power-posing.md` cites it. |
| 29 | `library/bench/hagger-2010-ego-depletion-meta-analysis.md` | **fail** | W50 | Omits two held multi-lab replications, vohs-2021 (null) and dang-2021 (small). Its three sibling notes all list them. |
| 30 | `library/bench/hale-2018-futures-bitcoin-prices.md` | minor | stale line | Every figure matches the letter. "None yet" is stale: the 2017 case cites it. |

## Failed units

### 7. drury-2016-chile-earthquake: fail, duplicate record

- Evidence. `library/bench/drury-2015-chile-earthquake.md` and `library/bench/drury-2016-chile-earthquake.md` both have `doi_or_url: 10.1002/ejsp.2146`. https://api.crossref.org/works/10.1002/ejsp.2146 returns one article: online 2015-08-31, print March 2016, EJSP 46(2), 209-223.
- The two notes carry different groups: `sussex-social-identity-crowds` (2015) and `sussex-st-andrews-social-identity` (2016). `tools/validate.py` line 387 keys independence on the group, so the same paper counts as two independent units.
- `library/BIBLIOGRAPHY.md` lines 264 and 265 list the paper twice.
- Citers are split. Still on the 2016 slug: `map/3-emotion-identity/identity/shared-fate.md` (`sources` and three body links) and `library/frontier-2020s/ntontis-2020-emergent-groups.md` line 40. Already repointed to 2015: `collective-resilience.md` and `drury-2009-london-bombings.md`.
- Rule: DECISIONS.md, 2026-12-26, Abrams 1990: "One paper must be one note and one unit under the solid rule."
- The content of the 2016 note is right. Every sentence matches the abstract, and the Guevara Beltran figures (N = 1,006, 14 time points, March to August 2020) match https://api.openalex.org/works/doi:10.1371/journal.pone.0307829.
- Correction. Merge into `drury-2015-chile-earthquake`. Move the 2016 note's Replication paragraph into it (the ntontis-2020 limit, aguirre-2011, dezecache-2021, drury-2018, the Guevara Beltran study). Delete `drury-2016-chile-earthquake`. Repoint `shared-fate.md` and `ntontis-2020-emergent-groups.md`. Give the merged note one group label, the same as `drury-2009-everyone-for-themselves`.
- No grade moves today: both citing cards are `contested`.

### 9. efferson-2008-conformists-mavericks: fail, W54

- Evidence. Abstract at https://api.datacite.org/dois/10.5167/uzh-3943 (the page the note says it read): "The remaining social learners did not respond to frequency information."
- Note, Key findings, line 35: "- The remaining social learners did not respond to frequency information. The authors call them mavericks." The first sentence is the abstract's sentence, 10 words, unquoted.
- Why the tool missed it: OpenAlex has no abstract for this DOI, so `wording_check.py` lists the note under "neither abstract nor full text (unchecked)".
- Correction: "- The rest of the social learners ignored how common each choice was. The authors call them mavericks."
- Also close, under the limit: line 34 keeps a 6-word run ("A subset of social learners behaved"). Reword with the same fix: "- Some social learners copied the majority in the way the standard conformity model predicts."
- Everything else matches: record (Crossref, 29(1), 56-64, January 2008), design, the strict definition, the earnings finding.

### 16. frye-2017-putin-popularity: fail, W54

- Evidence. Abstract at https://api.openalex.org/works/doi:10.1017/s0007123426101768: "Both suggest that outright lying in Russia is limited, but many attitudes are weak".
- Note, Replication and critique, line 43: "...argue that such gaps partly reflect weak preferences and the list format, and that outright lying in Russia is limited."
- Shared run: "that outright lying in Russia is limited", 7 words, prose, unquoted. It sits exactly on the 7-word limit.
- Why the tool missed it: DeSisto 2026 has no note, so its abstract is not in the cross index.
- Correction: "...and that few Russian respondents lie outright."
- Everything else matches: about 80%, within 10 points, floor effects, placebo bias; Frye 2023 (10 to 20 points, artificial deflation, "cannot be definitive"); Chapkovski and Schaub (3,000; 71%; 61%); Crossref dates.

### 29. hagger-2010-ego-depletion-meta-analysis: fail, W50

- Evidence. The library holds two preregistered multi-lab replications of the effect this meta-analysis supports, both published later:
  - `library/frontier-2020s/vohs-2021-ego-depletion-multisite.md`: confirmatory d = 0.06, not significant (re-opened at https://api.openalex.org/works/doi:10.1177/0956797621989733).
  - `library/frontier-2020s/dang-2021-ego-depletion-multilab.md`: d = 0.10, small and significant, 12 labs, N = 1,775 (re-opened at https://api.openalex.org/works/doi:10.1177/1948550619887702).
- The note's Replication and critique names carter-2015 and hagger-2016 only. `grep -c "vohs-2021\|dang-2021"` on the note gives 0.
- Twin drift: `carter-2015-depletion-meta-analysis`, `hagger-2016-ego-depletion-rrr`, `vohs-2021` and `dang-2021` each list all three multi-lab tests. `ledger/claims/ego-depletion.md` cites all three. This note is the one copy left behind.
- Correction, add after the hagger-2016 sentence: "Two later preregistered multi-site tests used other tasks. [[vohs-2021-ego-depletion-multisite]] found d = 0.06 in its confirmatory test, not significant. [[dang-2021-ego-depletion-multilab]] found d = 0.10, small and significant. All three multi-lab estimates are far below the d = 0.62 pooled here."
- Also stale: "Planned ledger claim on ego depletion. Planned methods note on publication bias". Both exist: `ledger/claims/ego-depletion.md` and `methods/evidence-literacy.md` line 68.
- Everything else matches: 83 studies; the outcome list; moderators; d = 0.62 from Carter and McCullough 2014; 23 labs and d = 0.04 from the 2016 abstract.

## Minor units

### 2. dellavigna-2007-fox-news
- Line: "Field experiments on campaign contact find average effects of zero, see [[kalla-2018-minimal-persuasive-effects]]."
- `kalla-2018` Thesis limits this to United States general elections and records two exceptions.
- Correction: "Field experiments on campaign contact in United States general elections find average effects of zero".
- All else matches: 20% of towns, 9,256 towns, 0.4 to 0.7 points, 3% to 28%; Martin and Yurukoglu 0.3 points and 2.5 minutes.

### 4. doyen-2012-behavioral-priming
- "Cards that depend on it: Planned ledger claim on behavioural priming." The claim exists and lists this note under `opposing`: `ledger/claims/behavioural-priming.md`. No methods file cites the note.
- Correction: "`behavioural-priming` (ledger claim, opposing)."
- Observation, not a defect: the note is `access: open` and was written from the abstract. The open full text (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3261136/fullTextXML) gives what the note says the abstract lacks: 120 participants in Experiment 1, 50 in Experiment 2. It also confirms the stopwatch detail, which is not in the abstract.

### 6. drury-2015-chile-earthquake
- Content matches the abstract (N = 1240; paths; moderation). "21 interviews" matches the Drury 2009 abstract (21 survivors, 11 emergencies).
- It is the kept half of the duplicate in unit 7. Its Replication section lacks what the 2016 twin holds: the ntontis-2020 limit and the Guevara Beltran study.
- Its group `sussex-social-identity-crowds` differs from `drury-2009-everyone-for-themselves` (`sussex-st-andrews-social-identity`), though the note itself says "Same lead author".
- Correction: as in unit 7.

### 12. fischer-2011-bystander-meta-analysis
- Note: "naive participants instead of passive confederates or merely imagined others".
- Abstract (https://api.openalex.org/works/doi:10.1037/a0023304): "naive rather than passive confederates or only virtually present persons".
- "Imagined" is a reading the abstract does not give. Correction: "or persons who were only virtually present".
- All else matches: 105 effect sizes, over 7,700 participants, g = -0.35, the three attenuating conditions.

### 15. fruin-1971-pedestrian-planning
- "doctoral thesis": https://openlibrary.org/books/OL5706190M.json says "Based on the author's thesis". Drop "doctoral".
- "Later papers treat the book as a standard reference for the speed and density relation": neither the Seyfried nor the Chattaraj note, nor the Vanumu abstract opened today, names the book. Correction: cut the sentence, or mark it "not verified".
- All else matches the Open Library record: 206 pages, bibliography pp. 199-203, thesis title, publisher, two subject headings.

### 17. fuller-1998-organizational-tonypandy
- "Cards that depend on it: Planned ledger claim on groupthink." Stale. Citers today: `ledger/claims/groupthink-causes-fiascos.md` (opposing) and `map/2-social-influence/group-decisions/groupthink.md`.
- All else matches the Europe PMC abstract and the Aldag and Fuller 1993 abstract. "That paper has no note yet" is true.

### 20. gargano-2018-pay-attention
- Line: "the usual reading of [[barber-2008-all-that-glitters]] and [[barber-2022-attention-induced-trading]], in which attention-driven buying is followed by weak returns".
- `barber-2008-all-that-glitters` says: "The abstract reports the buying pattern. It gives no figure for later returns." Only barber-2022 holds a return finding.
- Correction: "This runs against [[barber-2022-attention-induced-trading]], where heavy attention-driven buying is followed by poor returns. [[barber-2008-all-that-glitters]] shows the buying pattern; its abstract reports no later returns."

### 21. gee-2017-paradox-weak-ties
- Line: "[[kim-2023-weak-ties-review]] reviews why per-tie and aggregate results differ."
- Abstract at https://api.openalex.org/works/doi:10.1146/annurev-soc-030921-034152 raises two other questions: whether weak ties are bridges, and whether they pass information well enough. The library note says the same.
- Correction: "[[kim-2023-weak-ties-review]] asks whether weak ties are in fact bridges and whether enough information passes over them."
- All else matches: almost 17 million ties, 55 countries, inequality finding.

### 23. gorringe-2012-facilitating-ineffective-protest
- "by sociologists independent of the social identity group" and "The strongest independent caution" are on no opened page.
- Outside find: https://api.openalex.org/works/doi:10.1002/jip.1359 is Gorringe, Stott and Rosie (2012), "Dialogue Police, Decision Making, and the Management of Public Order During Protest Crowd Events". Stott, Scothern and Gorringe (2013, doi 10.1093/police/pat007) is a second joint paper. Stott is in the library's `reicher-crowd-identity` and `social-identity-crowd-network` groups.
- This paper itself has no author from that group, so the statement is not wrong for this paper. It is too strong for the team.
- Correction, Method: "by sociologists at Edinburgh and Sheffield Hallam. No author of this paper is in the social identity group; the first two authors co-wrote a paper with Stott in 2012 (DOI 10.1002/jip.1359), so the team is not fully separate." What it changes: "The strongest caution found from outside the model's core authors."
- "small protest numbers" is not in the abstract but holds in the open author copy (https://www.pure.ed.ac.uk/ws/files/9305962/GORRINGE_2012_Facilitating_ineffective_protest.pdf): "some 30-40 people", "approximately 14 protesters". Add the locator.
- Author spelling "Kominou" matches Crossref and the paper; OpenAlex spells it "Komninou".

### 27. grinberg-2019-fake-news-twitter
- Both percentages, the audience profile and the mainstream finding match the abstract.
- The note says "Independent teams using other data reach the same conclusion" and lists three agreeing studies. It omits `library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md` (verified 2026-12-13, typed large-preregistered).
- That study's full text, re-opened today at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13418747: 23% of Facebook users and 11% of Instagram users accounted for 80% of exposure; the authors write that this is "less concentrated than prior studies found on Twitter".
- Twin drift: both ledger claims and the Meta note carry the comparison. The anchor note does not.
- Not graded W50: the Meta study is a different platform, not a failed replication or critique of this study.
- Correction, add to Replication and critique: "On Facebook and Instagram in 2020 the skew was weaker: 23% and 11% of users accounted for 80% of exposure, and the authors say this is less concentrated than the Twitter result ([[bergeron-boutin-2026-untrustworthy-sources-meta]]). A third team finds top-heavy supply on Twitter in 2020 ([[deverna-2024-superspreaders-low-credibility]])."

### 28. gronau-2017-power-pose-felt-power
- "Cards that depend on it: Planned ledger claim on power posing." Stale: `ledger/claims/power-posing.md` lists it under `opposing`.
- All else matches: six preregistered studies, very strong and moderate evidence, model averaging; Jonas editorial has 28 authors, Carney among them, and a stub abstract.

### 30. hale-2018-futures-bitcoin-prices
- "Cards that depend on it: None yet." Stale: `cases/markets/bitcoin-bubble-2017.md` cites it in `sources` and in the Timeline.
- Every figure matches the page opened today: 1,150 dollars, 22 February 2017, 19,511 dollars, 17 December, 10 December, six times, 12,000 against 200,000, 7 May 2018.

## Class-wide observations (not counted as verdicts)

1. **Dependency lines name topics, not files: 30 of 30.** No "Cards that depend on it" line names a file by slug. I graded `minor` only where the line is false today ("Planned" or "None yet" with a live citer: units 4, 17, 28, 29, 30). If the orchestrator reads "thin" more widely, the other 25 are minor on this point too. Real non-library citers today:
   - dejong-2009: `limits-to-arbitrage` (card), `limits-to-arbitrage-let-mispricing-persist` (claim)
   - dellavigna-2007: `bernays-engineering-consent`, `mass-persuasion-is-easy`, `ira-troll-farm-2016`, `frontier-misinformation-and-correction`
   - diprete-2006: `cumulative-advantage`
   - drury-2000: `elaborated-social-identity-model`, `riot-escalation`, `fieldwork`
   - eade-1991: `pilgrimage-crowds`
   - efferson-2008: `conformist-transmission`, `voter-model`, `conformist-and-prestige-biased-learning`
   - elinder-2012: `collective-resilience`, `mass-panic-in-disasters-is-rare`
   - elliott-1993: `hillsborough-1989`
   - fischer-2011: `bystander-intervention`, `bystander-apathy`, `the-38-genovese-witnesses`
   - flaxman-2016: `echo-chambers`, `echo-chambers-enclose-most-users`, `frontier-feeds-and-polarization`, `review`
   - fowler-2008: `network-contagion-of-obesity-and-happiness`
   - fruin-1971: `crowd-density-and-flow`, `fieldwork`
   - frye-2017: `preference-falsification`, `preference-falsification-and-sudden-cascades`
   - gaby-2012: `occupy-wall-street-2011`
   - gal-2018: `loss-aversion-model`, `loss-aversion`
   - gargano-2018: `attention-driven-trading`
   - gee-2017: `clustering-and-weak-ties`, `weak-ties-carry-novel-opportunities`
   - goel-2016: `structural-virality`, `narrative-economics`, `influencers-start-cascades`, `networks`, `unified-model`
   - gorringe-2012: `policing-legitimacy`, `elaborated-social-identity-model`, `indiscriminate-policing-escalates-crowd-conflict`
   - granovetter-1973: `clustering-and-weak-ties`, `weak-ties-carry-novel-opportunities`, `evidence-literacy`, `simulations/contagion/README`
   - griggs-2015: `the-38-genovese-witnesses`
   - grimm-2013: `mass-panic-in-disasters-is-rare`
   - grinberg-2019: `misinformation-spread`, two ledger claims, `covid-infodemic-2020`, `computational-social-science`, `unified-model`, two frontier files
2. **One research network carries five `independence_group` labels.** `social-identity-crowd-network` (12 notes), `reicher-crowd-identity` (8), `sussex-social-identity-crowds` (6), `sussex-st-andrews-social-identity` (5), `reicher-drury-social-identity` (1). Drury is first author under three of them; `drury-2018-emergency-identity` has none. `validate.py` treats each label as a separate unit. Four files cite across two labels (`collective-resilience`, `festival-crowds`, `riot-escalation`, `elaborated-social-identity-model`). All four are `contested`, so no grade moves today. A future `solid` could pass on it. Fix: one label, or `shares_authors_with` links.
3. **Wording tool blind spots.** It reports 4 of the 30 notes as unchecked (eade, efferson, fruin, hale). One of them holds the 10-word run. It also cannot see abstracts of papers that a note summarises but the library has no note for (the frye run). Both fails came from a manual check.
4. `dejong-2009` has `access: paywalled`; OpenAlex today lists `oa_status: bronze` with a publisher PDF. Not opened; no change asked.

## Not re-opened

- Hattori and Ishida 2020 (doi 10.1016/j.najef.2020.101322), named in hale-2018: OpenAlex and Crossref hold no abstract; Semantic Scholar returned 404. Not re-opened.
- Bargh's 2012 reply to Doyen: the note says it was not opened; not found on any index today.
- Kim and Fernandez 2023 full text, Fischer 2011 full text, Fruin's book: not opened. The three minor findings on them rest on the abstract or catalogue record only.
- Crossref for doi 10.1080/23743603.2017.1342447 answered 429 twice; the record was read on OpenAlex.
- Figures inside linked notes that I did not re-open: none used in a verdict. Re-opened today: Martin 2017, Frye 2023, Chapkovski 2022, DeSisto 2026, Park 2018, Guevara Beltran 2024, Aldag 1993, Bartels 2015, Carter 2014, Hagger 2016, Vohs 2021, Dang 2021, Mrkva 2020, Brown 2024, Philpot 2020, Drury 2009, Froot 1998, Bergeron-Boutin 2026.

## Outside finds (W40, no note held, not fails)

- gal-2018: two items in the same journal issue. Simonson and Kivetz 2018, a comment (doi 10.1002/jcpy.1046). Gal and Rucker 2018, the reply to Simonson and Kivetz and to Higgins and Liberman (doi 10.1002/jcpy.1044). The note calls Mrkva 2020 the direct reply and does not mention these.
- gronau-2017: Elkjaer et al. 2020, meta-analysis of expansive and contractive postures (doi 10.1177/1745691620919358). Crede 2019, comment that a contractive-pose effect is not evidence for an expansive-pose effect (doi 10.15626/mp.2019.1723). Both bear on the felt-power result.
- hale-2018: Augustin, Rubtsov and Shin 2023 (doi 10.1287/mnsc.2023.4900). The note says it was not opened. Its abstract is on OpenAlex today: after futures began, price synchronicity, efficiency and liquidity of the dollar pair rose. It should be summarised.
- frye-2017: "Fear of punishment as a driver of survey misreporting and item non-response in Russia and its neighbors", Post-Soviet Affairs 2022 (doi 10.1080/1060586x.2022.2150490). Title only; not opened.
- hagger-2010: "Revisiting Ego Depletion: Evidence from Multi-Lab Collaborations", 2025 (doi 10.1177/18344909251386084). Title only; not opened.
- gorringe-2012: the two Gorringe and Stott papers named in unit 23.
- diprete-2006: "The Matthew effect and early-career setbacks in research funding, a replication study", eLife 2025 (doi 10.7554/elife.109042). It concerns `bol-2018-matthew-effect-funding`, which this note links.
