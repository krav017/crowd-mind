# Red-team round 2, part L6 (20 library source notes)

Date: 2026-12-28. Auditor: skeptic. Round 2. Each note audited from scratch against pages fetched today. Earlier review records were not used as evidence. No repo file was edited.

**Counts: units 20; pass 9; minor 9; fail 2; fail rate 10.0% (2 of 20).**

- Fails by class and firmness: W44 with W49 and W50, 1, **firm** (reicher-2007). W50 with W49, 1, **JC** (rost-2016). Firm only: 1 of 20, 5.0%. With the judgement call: 2 of 20, 10.0%.
- Minor by class: held item not linked (W49 or W50, secondary point), 5 (ranehill, reicher-2012, salganik-2009, selb, stein). W53, open full text answers a line written from the abstract, 2 (tannenbaum, van-de-rijt-2014). W44, unsupported detail word, 2 as the main class (vakili) or a second class (stein). Wrong small provenance line, 1 (reicher-2012).
- All 20 audited. Nothing left unaudited. Pages I could not open are listed at the end.

## How each note was checked

1. Record: Crossref and OpenAlex by DOI, fetched today, for all 20 DOIs (20 of 20 answered 200 on both). Title, authors, year, venue, volume, issue and pages compared. PubMed opened for ranehill (PMID 25810452) and sheppard (PMID 17042122), the two notes whose `verified_via` is PubMed.
2. Every sentence under Thesis, Method and Key findings against the abstract. Open full text opened today for: rost (PLOS manuscript XML), tannenbaum (PMC5789790 by NCBI efetch), van-de-rijt-2014 (PMC4024896 page), and for side items the Gorringe 2012 author copy (pure.ed.ac.uk) and the Voigtländer and Voth 2022 reply (EconStor).
3. Later items: Crossref `update-to`, `updated-by` and `relation`; OpenAlex `is_retracted`; OpenAlex citing works filtered by 30 title words (replication, erratum, corrigendum, correction, retraction, reanalysis, meta-analysis, comment, reply, rejoinder, critique, revisited, null, registered and others); library grep on each topic.
4. Four-place search (addendum item 3): `python3 tools/carryback.py --unit <slug> --min-score 3` for all 20; the "Replication and critique" section of every note each unit links; the sibling card, claim and case; every absence, "no note" and "only" line tried by grep over `library/` and by OpenAlex search.
5. Wording: `python3 tools/wording_check.py --offline --notes <20 slugs>` found no cached abstract (0 of 20), so it tested nothing. I ran it again online with a private cache in the scratch folder: 19 abstracts and 1 full text compared, 0 prose hits, 0 quote-rule hits. `--cross --paths <20 files>` offline from the shared cache: 0 hits, but against a 21-text index only. Run again from the private cache after an online fetch: 1,345 source texts in the index (988 abstracts, 298 full texts, 59 short open pages, from 1,057 of 1,200 notes), 0 prose hits, 0 long quotes. The online fetch was stopped at its 30-minute limit near 700 of 829 full-text tries; the offline pass used what had been cached. Quotes by eye: one per note at most; the longest is 12 words (selb).
6. `python3 tools/dependents.py --check --paths <20 files>`: 0 stale. The generated "Cited by" line exists in all 20.
7. Every wikilink in the 20 notes resolves and every linked library note is `verified: true`. No second note holds any of the 20 DOIs. No note names one of the 14 new notes as missing.

## How two rules were applied

- **Held item omitted (W49, W50).** Fail when the omitted held item bears on the note's own headline finding, or when a sentence in the note says something a held file denies. Minor when the held item bears on a secondary point, a different outcome, or a neighbouring claim, and nothing the note says about its own study is wrong. Under this rule rost-2016 fails (JC) and five notes are minor.
- **W53.** A line scoped to the abstract ("the abstract does not say") that an open full text answers is minor, not a fail, unless the page contradicts a number or direction in the note. None did.

## Table

| # | unit | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | `library/bench/ranehill-2015-power-posing-robustness.md` | minor | W49 | na | Says the reply list "carried no evidential value" (Simmons) and stops. The held reply `cuddy-2018-postural-feedback-p-curve` is linked by all four sibling notes and the claim, not by this note. |
| 2 | `library/bench/reicher-2007-knowledge-based-policing.md` | **fail** | W44, W49, W50 | firm | Line 37 says Maguire 2015 "reaches a similar policy conclusion". The Maguire note says its findings are not verified and must not be cited; the claim says it is a record only. The held caution `gorringe-2012` is omitted. |
| 3 | `library/bench/reicher-2012-working-toward-experimenter.md` | minor | provenance line | na | "Crossref gives only the short title" is wrong: Crossref carries the subtitle in its `subtitle` field. `caspar-2016-coercion-agency` (held, cites this note) is not linked. |
| 4 | `library/bench/rost-2016-online-firestorms.md` | **fail** | W50, W49 | JC | Says the result "fits the meta-analysis" (Postmes 1998) and that removing anonymity "is therefore a weak remedy". The held 2026 pool `chu-2026-anonymity-cyber-aggression` (r = .463, 80 studies) points the other way and is not mentioned; card, claim and case all carry it. |
| 5 | `library/bench/rubin-2005-london-bombings-stress.md` | pass | | na | 1010, 10%, 31%, 32%, odds ratios, 12 (1%), 18 to 20 July and the 7-month follow-up (574; 11%; 19%) all match the two abstracts. |
| 6 | `library/bench/salganik-2009-web-experiments-cultural-markets.md` | minor | W49 | na | "Independent attempts are epstein and fox, both small" counts two; the claim and the 2006 note count three outside reuses, with `macy-2019-opinion-cascades` at 4,581. `van-de-rijt-2019-self-correcting` is not linked. |
| 7 | `library/bench/satyanath-2017-bowling-for-fascism.md` | pass | | na | 229 towns, 15 percent, stable-government null match. Hoffman and Guinnane 2025 and the 2022 reply match; the reply's text (EconStor) names this paper. |
| 8 | `library/bench/sawaoka-2018-paradox-viral-outrage.md` | pass | | na | Six studies, N = 3,377, match. No independent replication found today either. |
| 9 | `library/bench/schweingruber-2005-crowd-myths.md` | pass | | na | 20 textbooks, seven myths, one to five per book match. |
| 10 | `library/bench/selb-2018-hitler-speeches.md` | minor | W49 | na | Cites radio evidence "in another setting" (Rwanda). The library holds `adena-2015-radio-nazis`: radio and the Nazi vote in the same elections. Not linked. |
| 11 | `library/bench/sheppard-2006-panic-prone-public.md` | pass | | na | Every sentence matches the PubMed abstract. Guillemin commentary confirmed, pp. 246-249. |
| 12 | `library/bench/sparkman-2017-dynamic-norms.md` | pass | | na | Five experiments, doubling, 3 weeks match. The replication and the 79-study meta-analysis (r = .03 to .10) match. |
| 13 | `library/bench/stein-2009-sophisticated-investors.md` | minor | W44, W49 | na | "Capital can overshoot" is not in the abstract, the only text read. Lou and Polk 2022, held inline in the barroso note and used in the card, supports the crowding half and is missing here. |
| 14 | `library/bench/sturmer-2004-collective-identification-panel.md` | pass | | na | Two waves, 12 months, three motives, three-year follow-up match. |
| 15 | `library/bench/tannenbaum-2015-fear-appeals-meta.md` | minor | W53 | na | Warns that d = 0.29 "should not be read as a behavior-change effect". The open full text gives behaviour alone: d = 0.27 (95% CI 0.13 to 0.42). |
| 16 | `library/bench/tetlock-1992-groupthink-test.md` | pass | | na | 10 episodes, Q sort, LISREL and all six findings match. |
| 17 | `library/bench/tetlock-2007-media-sentiment.md` | pass | | na | All findings match. Garcia 2013 matches. No failed replication found today either. |
| 18 | `library/bench/tsikata-2015-subaltern-speaks-back.md` | pass | | na | Matches the abstract. OpenAlex still lists 2 citations. |
| 19 | `library/bench/vakili-2016-mina-news-discourse.md` | minor | W44 | na | "The coding is by one analyst" is not in the abstract; it is inferred from sole authorship. |
| 20 | `library/bench/van-de-rijt-2014-success-breeds-success.md` | minor | W53, access field | na | `access: paywalled`, but PMC4024896 is open. It names the four platforms and sample sizes the note says are not given. |

## Failed units

### 2. `library/bench/reicher-2007-knowledge-based-policing.md`: fail, firm (W44, W49), with a W50 judgement call

Record and abstract: correct. Title, six authors, 2007, Policing 1(4), 403-415 match Crossref and OpenAlex. Thesis, Method and Key findings match the abstract.

Defect 1, firm. Line 37, last sentence: "The independent reviewer [[maguire-2015-protest-policing]] reaches a similar policy conclusion for the United States."

- `library/bench/maguire-2015-protest-policing.md`, Method: neither opened page carries an abstract, and the full text was not read. Key findings: "Findings and any numbers: not verified. Do not cite this note for a specific claim until the full text has been read." What it changes: "nothing beyond confirming that an independent American review exists."
- `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md` line 39: "[[maguire-2015-protest-policing]] exists as a record only. Its text was not read, so it is not counted."
- Tried today: https://scholarship.law.slu.edu/plr/vol35/iss1/6/ opened (200), no abstract on the page. The PDF link answered 403; not worked around.

So the note states the content of a source that no opened page supports, and two repo files say that content is unread. The sentence may be true; it is not traceable.

Defect 2, judgement call (W50). The section lists only friendly follow-ups (Stott 2008, Adang 2015, Maguire). The library holds `gorringe-2012-facilitating-ineffective-protest`, whose note names this paper: it "shows that the remedy proposed in [[reicher-2007-knowledge-based-policing]] is fragile under operational pressure" and calls itself "the strongest caution found from outside the model's core authors". The claim lists it as opposing (line 35) and the policing-legitimacy card carries it (line 71). The note does not mention it. Opened today: the Gorringe author copy (pure.ed.ac.uk, 200). It cites Reicher and colleagues 2004 and Stott and colleagues 2008, not the 2007 paper, so the link to this note is the library's own reading; that is why this part is a judgement call.

Correction:
- Replace the Maguire sentence with: "An American law review article by an author outside this network exists ([[maguire-2015-protest-policing]]). Its text has not been read, so its conclusion is not recorded here."
- Add: "A caution from outside the core authors: [[gorringe-2012-facilitating-ineffective-protest]] studied a force that set out to facilitate protest in Edinburgh in 2009. It opened with negotiators and often fell back on containment. The protests were small, so the study cannot test escalation, and it does not show that tough policing calms crowds."

### 4. `library/bench/rost-2016-online-firestorms.md`: fail, JC (W50, W49)

Record and abstract: correct. 532,197 comments, 1,612 petitions, three years, named users more aggressive, selective incentives and intrinsic motivation all match the abstract and the PLOS full text (openpetition.de, May 2010 to July 2013). Roesner and Kraemer 2016 and Rost and Stahel 2022 match their OpenAlex records; neither has a note, as the note says.

Defect. Line 42: "The result fits the meta-analysis [[postmes-1998-deindividuation]]". Line 45: "Removing anonymity is therefore a weak remedy." The note names no pooled result on the other side. The library holds one:

- `library/frontier-2020s/chu-2026-anonymity-cyber-aggression.md`: 71 articles, 80 independent studies, 57,725 participants; anonymity and cyber aggression r = .463, 95% CI .342 to .568. Abstract re-opened today at https://api.openalex.org/works/doi:10.1177/15248380261476605; the figures match. The note's own cited source points at it: `postmes-1998-deindividuation.md` line 38. `carryback.py` lists it at score 5.
- Siblings already pair the two. `map/7-media-digital-crowds/online-collectives/pile-ons.md` line 64: "Anonymity may matter more than this card's claim allows", and line 81: removing anonymity "looks like a weak remedy, though the 2026 correlation leaves that open". `ledger/claims/anonymity-makes-crowds-antisocial.md` lists chu-2026 as supporting and rost-2016 as opposing. `cases/digital/justine-sacco-2013.md` line 103 names the 2026 pool as cutting the other way.

The note is the one file in this chain that still states the remedy line without the qualifier. Why a judgement call: Chu 2026 is not a reply to or a replication of this study. It pools correlations, mostly self-report, and does not code group norms. The omission misleads on a strict reading of "fits the meta-analysis" and of the remedy line.

Correction:
- Add to Replication and critique: "A later pool points the other way. [[chu-2026-anonymity-cyber-aggression]] combined 80 studies with 57,725 participants and found that anonymity and cyber aggression go together, r = .463 (95% CI .342 to .568). It pools correlations, so aggressive users seeking anonymity is not ruled out, and its abstract does not say whether group norms were coded. [[huang-2016-anonymity-conformity-meta]] (13 articles, r = 0.16) agrees with the 1998 pool on conformity to group norms."
- Change line 45 to: "On these data, removing anonymity looks like a weak remedy; the 2026 correlation leaves that open."

## Minor units

### 1. ranehill-2015-power-posing-robustness (W49; a judgement call between minor and fail)

Record correct (PubMed PMID 25810452: Psychol Sci 26(5), 653-656; comment on the 2010 paper; "Comment in" 26(5), 657-663, DOI 10.1177/0956797614566855, by Carney, Cuddy and Yap). No abstract exists, as the note says. Line 42 reports the Simmons p-curve verdict on the reply list and does not say that the verdict was answered in print. The held note `cuddy-2018-postural-feedback-p-curve` is that answer. It is linked from `carney-2010`, `carney-2016`, `gronau-2017`, `simmons-2017` and the claim `power-posing`; this note is the only one in the thread without it. Minor, not a fail: the reply answers Simmons, not this replication, and the cuddy-2018 note itself says no held source restores the hormone or risk results.
Correction: add "The second original author answered that p-curve with one over a wider set of studies: [[cuddy-2018-postural-feedback-p-curve]]. It does not restore the hormone or risk results."

### 3. reicher-2012-working-toward-experimenter (provenance line; held item not linked)

Record and abstract correct. Le and Caspar 2026 matches PubMed 42174339 (26(5), 2205-2228; real, mildly painful shocks; median split; no effect on refusal; preregistered). Haslam, Loughnan and Perry 2014 matches (21 conditions, N = 740, 43.6%, eight factors).
- Line 44: "Crossref gives only the short title; the subtitle is from the OpenAlex record." The Crossref record opened today (https://api.crossref.org/works/10.1177/1745691612448482) holds the subtitle in its `subtitle` field. Correction: "Crossref gives the short title and the subtitle in separate fields."
- `caspar-2016-coercion-agency` is held, cites this note, and its note says it "keeps the agentic state alive as a rival to engaged followership". This note rejects the responsibility reading and does not link it. Correction: add one sentence with the link.
- The proponents' published answer to Hollander and Turowetz (Haslam and Reicher 2018, doi 10.1111/bjso.12247) and the critics' reply (doi 10.1111/bjso.12252) are recorded in `hollander-2017-normalizing-trust`, one link away. The note's "although this account predicts that they would" is contested by that answer. A pointer would help.

### 6. salganik-2009-web-experiments-cultural-markets (W49)

Record and abstract correct (2,930 participants, 48 songs, similar results at both levels). Line 43: "Independent attempts are [[epstein-2021-local-trends]] and [[fox-2021-academic-literature-market]], both small." `ledger/claims/social-influence-makes-hits-unpredictable.md` line 53 says "Three independent labs reused the design" and names `macy-2019-opinion-cascades` (n = 4,581) as the third; `salganik-2006-music-lab.md` calls it an independent conceptual replication and names `van-de-rijt-2019-self-correcting` as the main critique. Neither is linked here. Minor, not a fail: the two named are the only outside tests on products, which is the count the fox-2021 note gives, and OpenAlex does not list van de Rijt 2019 as citing this paper.
Correction: "Two small outside tests on products are [[epstein-2021-local-trends]] and [[fox-2021-academic-literature-market]]. A larger outside reuse of the design on political positions is [[macy-2019-opinion-cascades]] (4,581 participants). The main critique of the result is [[van-de-rijt-2019-self-correcting]]."

### 10. selb-2018-hitler-speeches (W49)

Record and abstract correct. The quote is 12 words. Buggle and Vlachos 2022 matches (about one percentage point). No reanalysis found today. Line 43 lists other studies of the period and adds "for radio in another setting, [[yanagizawa-drott-2014-propaganda-rwanda]]". The library holds `adena-2015-radio-nazis` (verified): radio and Nazi vote share in Germany in the same years, with effects in both directions. The demagoguery and propaganda cards and the claim `mass-persuasion-is-easy` cite it; this note does not.
Correction: "For radio in the same setting see [[adena-2015-radio-nazis]]: pro-government radio slowed Nazi growth before 1933 and Nazi-controlled radio helped the party afterwards."

### 13. stein-2009-sophisticated-investors (W44, W49)

Record and abstract correct. Sias, Turtle and Zykaj matches (Management Science 62(3), 764-784).
- Line 35: "Capital can overshoot." The note says only the abstract was read; the abstract does not say this. Correction: cut the sentence or mark it as the note's inference.
- Lou and Polk 2022 (doi 10.1093/rfs/hhab117) is recorded inline in `barroso-2022-crowding-momentum.md` line 44 and used in the positioning-and-crowding card (line 62): momentum returns revert strongly when their crowding measure is high. It is the held support for the crowding half. This note gives only the two results against that half. Correction: add the Lou and Polk sentence from the barroso note.

### 15. tannenbaum-2015-fear-appeals-meta (W53)

Record and abstract correct (127 articles, 9% unpublished, 248 samples, N = 27,372, d = 0.29). Kok and colleagues matches (Health Psychology Review 12(2), 111-125). `access: open`. Line 40: "The abstract does not say how long effects last or what share of outcomes were behavior, so the d of 0.29 on a composite index should not be read as a behavior-change effect." The open full text (PMC5789790, opened today by NCBI efetch) gives the effect by outcome: attitudes d = 0.23 (95% CI 0.11 to 0.34), intentions d = 0.31 (0.24 to 0.38), behaviours d = 0.27 (0.13 to 0.42), with 70 behaviour effects (Q(69)). It also codes the delay between message and measure in three bands: same day, 1 to 14 days, more than 14 days. The caution is true of the abstract and wrong as a guide to the paper.
Correction: replace the sentence with the three figures and their source (PMC5789790, Results). Then recheck `map/3-emotion-identity/collective-emotion/collective-fear.md` lines 62 and 71, which rest on this note.

### 19. vakili-2016-mina-news-discourse (W44)

Record and abstract correct (24 reports; the "24 to 31 September 2015" range is in the abstract; Crossref has an empty second author entry; OpenAlex gives Razi University, Iran). Line 43: "the coding is by one analyst". The abstract does not say who coded. Correction: "The paper has one author; the abstract does not say who coded the texts." The open PDF could not be reached today (see below).

### 20. van-de-rijt-2014-success-breeds-success (W53, access field)

Record and significance statement correct. `access: paywalled` is wrong: https://pmc.ncbi.nlm.nih.gov/articles/PMC4024896/ opened today (200) with the full text, and OpenAlex marks the paper open (bronze). Line 26 says the source "does not name the platforms or give sample sizes". The open text does: kickstarter.com, 200 new projects, 100 given a donation; epinions.com, 305 new reviews; wikipedia.org, 521 editors from the top 1% by output; change.org, 200 early campaigns, 100 given a dozen signatures.
Correction: set `access: open` and add the four platforms and sizes with the PMC locator.

## Not re-opened

- Ranehill 2015: sample size, effect sizes and the felt-power result. The note marks them not verified. The ZORA repository copy (zora.uzh.ch) reset the connection.
- Maguire 2015 full text: 403 on the PDF link at scholarship.law.slu.edu.
- Sheppard 2006 full text: the Lincoln repository answered 202 with an empty body; the figshare record (api.figshare.com/v2/articles/24375460) opened and shows the file under embargo. The five incidents stay unnamed.
- Vakili 2016 full text: ijal.khu.ac.ir, tunnel closed twice. Not retried.
- Cuddy 2018 abstract: none on the record.
- Full texts not opened, notes written from the abstract: reicher-2007, reicher-2012, sawaoka, schweingruber, sparkman, stein, sturmer, tetlock-1992, tetlock-2007 (SSRN copy exists), tsikata, selb (SocArXiv copy exists), satyanath (ZORA copy exists), salganik-2009 and rubin (PMC copies exist). No number in these notes goes beyond its abstract.

## Outside finds (no note; not fails)

- White and Albarracín 2018, "Investigating belief falsehood. Fear appeals do change behaviour in experimental laboratory studies. A commentary on Kok et al. (2018)", Health Psychology Review 12(2), 147-150, doi 10.1080/17437199.2018.1448292. The meta-analysis's senior author answers the rebuttal the tannenbaum note records. Same issue: Brewer, Hall and Noar (doi 10.1080/17437199.2018.1445544), Malouff (doi 10.1080/17437199.2018.1445541), Roberto, Mongeau and Liu (doi 10.1080/17437199.2018.1445546).
- Bigsby and Albarracín 2022, "Self- and Response Efficacy Information in Fear Appeals: A Meta-Analysis", Journal of Communication, doi 10.1093/joc/jqab048. Conteh and Miller 2026, fear appeals and climate, doi 10.1016/j.jenvp.2026.103110.
- Sawaoka and Monin 2019 (doi 10.1177/1948550619853595; the sawaoka note records it with "abstract not read"). The abstract is on OpenAlex: seven studies, N = 3,406; more outrage raised both condemnation of the offender and sympathy for the offender, and the two cancelled in part.
- Aldoh and colleagues 2024, Royal Society Open Science, doi 10.1098/rsos.240407 (N = 1,294), held inline in the aldoh-2021 note only. Weikertova and Urban 2023, doi 10.31234/osf.io/qfn6y, held inline in the reintgen-kamphuisen note only. Both bear on sparkman-2017.
- Sias, Turtle and Zykaj 2018, "Reconsidering Hedge Fund Contagion", doi 10.3905/jai.2018.21.1.027 (cites Stein 2009).
- Lachana and Schröder 2025, Journal of Financial Markets, doi 10.1016/j.finmar.2025.100970: sentiment from Seeking Alpha predicts market returns better than sentiment from the Wall Street Journal. Bears on tetlock-2007.
- Al-Rawafi 2016, critical discourse analysis of Arab News and Tehran Times on Mina (OpenAlex W2757199607, no DOI, no open copy). The vakili note already names it as unopened.
- Garrison, Tang and Schmeichel 2016, preregistered power-pose replication, doi 10.1177/1948550616652209; Credé and Phillips 2017, doi 10.1177/1948550617714584; Credé 2019 comment on Cuddy 2018, doi 10.15626/mp.2019.1723; Elkjær and colleagues 2020 meta-analysis, doi 10.1177/1745691620919358. All cite Ranehill 2015.

## Twins to carry when the owners fix

- The Maguire sentence: no other copy. A grep of `library/` for the Maguire slug finds the claim about its conclusion in this note only; the claim file already says the text is unread.
- The Tannenbaum behaviour figure: `collective-fear` card lines 62 and 71.
- The Rost remedy line: already qualified in the pile-ons card; the note is the last copy.
