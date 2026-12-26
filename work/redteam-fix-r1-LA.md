# Red-team fix, round 1, librarian A

Date: 2026-12-26. Results files: `work/redteam-r1-L1.md` to `L4.md` (120 source notes, 18 failed).

## Totals

- Failed notes fixed: 18 of 18. One of them, `drury-2016-chile-earthquake`, was a duplicate and is deleted after a merge.
- Minor notes with a content finding fixed: 35.
- Minor notes whose only finding is the topic-only "Cards that depend on it" line (class W42): 20, left untouched, listed in section 6 for HANDOFF.
- Twins fixed in `library/`: 5 (`schelling-1971-dynamic-models-segregation`, `schelling-1978-micromotives`, `odonnell-2018-professor-priming-rrr`, `kuran-1995-private-truths`, `ntontis-2020-emergent-groups`).
- Carry-back sentences added: 3 (section 5).
- Files changed in `library/`: 58. Files deleted: 1. Every changed file has `status: draft`, an empty `reviewer_agent`, `last_checked: 2026-12-26` and one `redteam_fix_r1` record. A topic-only deps line in a changed file is replaced by the files that cite the note today.
- `python3 tools/build_index.py && python3 tools/validate.py`: 0 errors.
- `python3 tools/wording_check.py --offline --notes <58 slugs>`: 0 hits. `--cross --paths <58 files>`: 3 hits, all reworded, 0 on the re-run.

## 1. Failed notes: what changed and from which source

| note | change | source opened today |
|---|---|---|
| bruch-2006-neighborhood-choice | "Disputed" replaced by the authors' own correction. The 2009 reply reports an error in the simulation code, says the 2006 results for continuous preference functions were wrong, and accepts that realistic, measured preferences can give high segregation. Key findings bullets 1, 2 and 4 are marked withdrawn. Kept: the shape of the function still matters (mild preferences: threshold rule segregates more; strong preferences: both segregate). The authors reject the commenters' claim that continuous rules end more segregated. | PMC4214614 full text (eutils efetch XML) |
| berger-2012-viral-content | The line that Crossref lacks the SSRN DOI is corrected: Crossref holds it as posted content. `robertson-2023-negativity-news` added as an opposite-direction result on clicks. | Crossref record of the SSRN DOI |
| centola-2007-complex-contagions | `ugander-2012-structural-diversity` added as an empirical qualification of the clustering claim. | held note |
| choi-2009-industry-herding | Thesis and bullet 1 rewritten in own words. No fact changed. | EconPapers abstract |
| covington-2016-youtube-recommendations | Bullet 1 rewritten in own words. No fact changed. | open PDF |
| drury-2016-chile-earthquake | Duplicate of `drury-2015-chile-earthquake` (same DOI 10.1002/ejsp.2146). Merged into the older slug; newer file deleted. See section 2. | OpenAlex record (Crossref returned 429 twice) |
| efferson-2008-conformists-mavericks | Bullets 1 and 2 rewritten in own words. No fact changed. | DataCite abstract, open copy |
| frye-2017-putin-popularity | The DeSisto 2026 sentence rewritten in own words. | OpenAlex abstract |
| hagger-2010-ego-depletion-meta-analysis | `vohs-2021` (36 labs, 3,531 people, d = 0.06) and `dang-2021` (12 labs, 1,775 people, d = 0.10) carried in. | held notes |
| kim-2015-network-targeting-trial | `evidence_type` changed from `large-preregistered` to `primary-study`. See section 3. `alexander-2022` and `beaman-2021` carried in. | ClinicalTrials.gov API record NCT01672580, PubMed abstract, PMC4638320 |
| heath-2001-emotional-selection | Two later studies by another team (Eriksson and Coultas 2014; Eriksson, Coultas and de Barra 2016) summarised; absence line narrowed to exact replication with its search record. | OpenAlex abstracts and citing-works search |
| kross-2019-counting-emotion-words | `ferrara-2015` is no longer called a word-count study; it used a sentiment algorithm. | PLOS full text of Ferrara and Yang |
| maruyama-1963-second-cybernetics | The whole linked copy read. The line that the essay does not say when amplification stops is wrong and is corrected from pp. 7, 14 and 15. Two Key findings bullets added. | open copy (PDF, all pages) |
| mcadam-1986-high-risk-activism | `mcadam-1993` and `mcadam-1989` carried in; a 1973 paper no longer called later work; `independence_group: mcadam-freedom-summer-applicants`. | held notes |
| muchnik-2013-social-influence-bias | `glenski-2017` carried in as a partial failure to reproduce; map line limited to the one site. | held note |
| novelli-2013-crowdedness-identification | Method rewritten. Study 1 was not a field survey: it was an online questionnaire in March 2011 about an event on 13 July 2002, 48 people. Study 2: 112 marchers, London, 3 November 2007. Recall limit added. `shares_authors_with: [drury-2015-averting-disaster-music-event]`. | PLOS ONE full text |
| shanks-2013-priming-intelligent-behavior | "Independent team" removed. Shanks and Newell are authors of the registered report. `shares_authors_with: [odonnell-2018-professor-priming-rrr]`. | Crossref record of the report |
| sigelman-1986-birg-replication | Boen and others 2002 summarised: the effect appeared for political posters and lawn signs in Flanders. Map line now says the political tests disagree. | OpenAlex abstract; OpenAlex citing-works filter |

## 2. The Drury merge (rule 8)

- Kept: `library/bench/drury-2015-chile-earthquake.md`. Deleted: `library/bench/drury-2016-chile-earthquake.md`. The record's online date is 2015 and the issue date is 2016 (EJSP 46(2), 209-223).
- Carried into the kept note: the Thesis chain, the collective-efficacy finding, the critique paragraph and the map line.
- Links repointed: `library/frontier-2020s/ntontis-2020-emergent-groups.md` (mine) and `map/3-emotion-identity/identity/shared-fate.md` (the theorist's file: 4 mechanical replacements of the slug, in `sources` and 3 body links; nothing else touched). No other file linked the deleted slug. `work/` files and three old review records still name it as history.
- Group: I did not relabel the group. I added `shares_authors_with: [drury-2009-everyone-for-themselves]`. This joins the two Sussex groups into one unit. Reason: Drury is an author of every note in both groups, and a link changes one file where a relabel would change every note in one of the groups (4 and 6 notes).

Unit counts that change because of the merge and the link:

- card `collective-resilience` (contested): 7 to 6 units of 8 verified sources.
- card `shared-fate` (contested): cites one Chile note where it cited the duplicate; its own unit count is unchanged by the merge.
- claim `mass-panic-in-disasters-is-rare`: no change in units.

## 3. kim-2015: type decision and its citers

Decision: `primary-study`. The registry record was first submitted on 20 August 2012. The PubMed abstract dates the interventions 4 to 14 August 2012. So registration came six days after the last village was treated. The record names one loosely worded primary outcome and holds no analysis plan. The full text says the protocol was registered and that the analytic plan was not changed; no dated plan was found. The registry's version history returned 403 and I did not work around it. Precedent: DECISIONS.md, 2026-12-19, kirk-2025.

`independence_group` changed from `christakis-fowler-honduras` to `christakis-lab`, the value `alexander-2022` carries.

No card or claim counts this note toward `solid`. It is in `sources` of one contested card and in `opposing` of one contested claim.

Files that call it registered or preregistered:

- `ledger/claims/influencers-start-cascades.md` line 30 (review record: "evidence_type large-preregistered"), line 38 (twins record), line 51 ("The one registered trial ... a registered cluster randomised trial"). Corrected fact: registered six days after the interventions ended; typed primary-study. The claim's `opposing` list now holds no strong-evidence note (1 to 0).
- `map/4-collective-dynamics/networks/network-degree-and-hubs.md` line 66: already corrected by its owner today. Its strong-evidence list is now empty (1 to 0); grade is contested, so no rule is broken.
- `methods/networks.md` line 31 ("In one registered trial").
- `synthesis/unified-model.md` line 81 ("in a registered trial in 32 villages").

## 4. Other frontmatter changes and their effect on unit counts

Method: `tools/validate.py` functions run on the current repo with each change reverted in turn.

| change | card or claim | effect |
|---|---|---|
| shanks-2013 linked to odonnell-2018 | claim `behavioural-priming` (dead) | opposing units 5 to 4 |
| novelli-2013 linked to drury-2015-averting-disaster | card `festival-crowds` (contested) | 8 to 7 |
| same | card `canetti-crowd-types` (hypothesis) | 9 to 8 |
| mcadam-1986 group set | case `freedom-summer-1964` | 4 to 3 |
| same | cards `arendt-mass-atomization`, `hoffer-true-believer` (contested) | 12 to 11; 8 to 7 |
| konvalinka-2011 group set to `fischer-bulbulia-ritual` | card `collective-effervescence` (contested) | 9 to 8 |
| martin-2016 group set to `watts-diffusion-group` | card `structural-virality` (contested) | 7 to 6 |
| kuran-1991 and kuran-1995 group set | none | same first author already joined them |

No `solid` card or claim loses a unit or a strong-evidence note.

## 5. Minor notes fixed, and carry-back

Minor notes (source in brackets):

- banas-2010-inoculation-meta: decay comparison now gives the Maertens notes' own timescales (held notes).
- banuazizi-1975-methodological-analysis: DeJong 1975 comment summarised (OpenAlex abstract); the reply has no abstract and is marked so.
- chen-2014-stock-opinions-social-media: `dim-2025` added (held note).
- clement-2005-analyst-herding: `jegadeesh-2010` added (held note).
- cohen-cole-2008-implausible-network-effects: same-issue line limited to the happiness paper (held notes).
- cohen-cole-2008-obesity-contagious: authors' SSRN rejoinder summarised (Crossref abstract).
- dechene-2010-truth-effect-meta: Ye and others 2026 summarised (OpenAlex abstract: 182 studies, g = 0.37).
- dellavigna-2007-fox-news: Kalla sentence scoped to United States general elections (held note).
- fischer-2011-bystander-meta-analysis: virtual-presence condition worded as in the abstract (OpenAlex).
- fruin-1971-pedestrian-planning: "doctoral" dropped; standard-reference line marked not verified.
- gargano-2018-pay-attention: weak-returns finding credited to `barber-2022` only (held notes).
- gee-2017-paradox-weak-ties: `kim-2023` sentence states the review's two questions (held note).
- gorringe-2012-facilitating-ineffective-protest: independence narrowed; two joint papers with Stott opened (OpenAlex); protest sizes located in the open author copy.
- grinberg-2019-fake-news-twitter: `bergeron-boutin-2026` and `deverna-2024` added (held notes).
- hale-2018-futures-bitcoin-prices: Augustin and others 2023 summarised (OpenAlex abstract); Hattori record has no abstract.
- hatfield-1994-emotional-contagion: Crossref dates given as print 1993, online 2012 (Crossref); pen-in-mouth result worded as in `coles-2022`.
- home-office-2011-disorder-overview: locator corrected to footnote 6 on page 10 (PDF).
- huang-2018-hard-propaganda: `shen-2025` added; Lutscher and Donnay 2025 summarised (OpenAlex abstract).
- isenberg-1986-group-polarization-meta: support line marked unread; venue completed (OpenAlex).
- jiang-2016-lying-or-believing: measures cut to the abstract; venue completed (OpenAlex).
- konvalinka-2011-synchronized-arousal-firewalking: group set; "Spanish village" cut to the abstract's wording.
- krumme-2012-quantifying-social-influence: link to `epstein-2021` stated as one shared author.
- kuran-1991-now-out-of-never: group set; Method and Key findings cut to the abstract (OpenAlex).
- luo-2018-agenda-setting-meta: cross-sectional line marked background; `barbera-2019` and `king-2017` added.
- martin-2016-limits-prediction: group set.
- mcphail-1994-dark-side-purpose: Waddington conclusion paraphrased with no quote marks (OpenAlex abstract); the social identity objection marked not verified.
- mercier-2020-not-born-yesterday: three details not in the publisher description marked as not read on an opened page (OpenAlex record); the article it expands and held counter-evidence linked.
- slovic-1987-perception-of-risk: dread factor recorded from the open typescript copy, pp. 8 to 9, with a warning that it is a typescript and not the printed article; `sjoberg-2006` and `finucane-2000` replace an unverified sentence.
- stott-1998-how-conflict-escalates: the clause about a crowd mind cut from the Thesis (OpenAlex abstract).
- drury-2015-chile-earthquake: merge target, section 2.
- Stale deps lines only ("none yet" or a planned file that now exists): doyen-2012-behavioral-priming, fuller-1998-organizational-tonypandy, gronau-2017-power-pose-felt-power, pressgrove-2017-what-is-contagious, sohn-2017-ice-bucket-delivers. I treated a stale line as a content finding, not as W42, because it states something false about the repo.

Carry-back (`python3 tools/carryback.py --paths library --min-score 7`: 73 candidates, 9 of my 120 notes had a lead):

- Added: `gal-2018-loss-of-loss-aversion` gets `ruggeri-2020-prospect-theory-replication`; `efferson-2008-conformists-mavericks` gets `acerbi-2016-conformity-signatures`; `kuran-1991-now-out-of-never` gets `blair-2020-sensitivity-bias`. One sentence each, from the held note.
- Not added, with reason: `van-de-rijt-2019-self-correcting` for krumme-2012, salganik-2009, abeliuk-2017 and martin-2016 (its held note says it reanalyses experiments with misleading start information, not these papers' data; not plainly a critique of them); `bond-2005` and `burger-2009` for abrams-1990 (not about that study); `hauenstein-2024` for mandel-2014 (a reanalysis of a different tournament).

## 6. Left untouched: W42-only minors (for HANDOFF)

L3: haslam-2014-happy-service, hertwig-2004-decisions-from-experience, hogg-2001-social-identity-leadership, hoppit-2002-myths-south-sea-bubble, house-of-commons-1721-committee-of-secrecy, hsieh-2009-human-stampedes-epidemiology, huang-2015-sentiment-aligned, johnson-1979-valence-of-cues, lakonishok-1992-institutional-trading, larson-2019-networks-protest, lurigio-2015-genovese-half-truths, mandel-2014-strategic-intelligence-forecasts, mawson-2005-mass-panic.

L4: mcadam-1989-biographical-consequences, newson-2018-football-warriors, pooley-2013-panic-myth, reicher-2001-crowd-dynamics, salamati-2016-mina-stampede-intervention, saudi-moh-2015-mina-statements, schroepfer-2014-research-at-facebook.

L1 and L2: the audits list W42 once for the batch (29 of 30 notes in L1). Notes there with no other finding were not opened.

## 7. Corrections declined or changed, with evidence

- Drury group label. The audit asked for the same label as drury-2009. I used `shares_authors_with` (section 2). Same result for unit counts, one file changed.
- krumme-2012. No `shares_authors_with` link to `epstein-2021`. The link is transitive in `validate.py` and would merge the whole Music Lab group with a paper by a different team that shares one of several authors. The shared author is stated in the text.
- kim-2015 group. Set to `christakis-lab` only. I did not join it to the Framingham group; see patterns below.
- fruin-1971. "Doctoral" dropped on the audit's reading of the catalogue record. I could not re-open that record: Open Library reset the connection three times and the Library of Congress search returned no hit. The narrower wording is safe either way.
- banuazizi-1975. The reply to the DeJong comment has no abstract on OpenAlex, so the note says what the comment argues and marks the reply unread.
- sigelman-1986 and heath-2001. The audit named outside studies. I opened each abstract and ran the citing-works search myself before writing; the notes cite those pages, not the audit.
- beaman-2021 in kim-2015. One sentence, narrower than the audit's wording, limited to what the held note states.

## 8. Twins in other folders (not mine to fix)

| path | line | corrected fact |
|---|---|---|
| `map/4-collective-dynamics/simulation/agent-based-models.md` | 45 | "High segregation needed threshold-shaped preferences" was withdrawn by Bruch and Mare in 2009 (code error). Corrected runs: strong continuous preferences also segregate. Only "functional form matters" stands. |
| same | 53 | "The authors replied": the reply concedes the error and most of the comment. It rejects only the claim that continuous rules end more segregated. |
| same | 63 | "Preferences alone did not segregate the simulated city ... a 2009 comment disputed that": the authors themselves withdrew it; their conclusion accepts that measured preferences are consistent with high segregation. |
| `methods/simulation.md` | 32, 88 | Same fact. "Later disputed" should read "later corrected by its authors". Line 80 (vignette test of the rule) still holds. |
| `map/2-social-influence/persuasion/social-proof.md` | 48, 59 | Muchnik results are from one site. A Reddit experiment held as `glenski-2017-rating-effects-reddit` found +11.02% for up-voted posts, no effect on comments, and lasting harm from a down-vote (posts -5.15%, comments -37.4%). The asymmetry did not reproduce there. |
| `map/4-collective-dynamics/diffusion/cumulative-advantage.md` | 51, 58 | Same. "Downward pushes are mostly corrected" holds for one site. |
| `ledger/claims/social-influence-makes-hits-unpredictable.md` | 51 | Same; `glenski-2017` is not cited. |
| `ledger/claims/behavioural-priming.md` | 17, 19 | "Independent teams": Shanks and Newell are among the authors of `odonnell-2018-professor-priming-rrr`. The two notes are one unit; opposing units 5 to 4. |
| `map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md` | 56 | A 2002 field study in Flanders (482 posters, 180 lawn signs) found the effect in political signs. Political tests disagree; no note holds the 2002 study. |
| `map/7-media-digital-crowds/online-collectives/fandoms.md` | 21, 41, 53 | Same. "It did not appear for political yard signs" is one study of two. |
| `ledger/claims/parasocial-crowds-synchronize-like-physical-ones.md` | 35 | "All three measure words in posts": `ferrara-2015` used a sentiment algorithm, not a word count. The Kross test bears directly on the two word-count studies only. |
| `map/7-media-digital-crowds/virality/virality-drivers.md` | 44 | Later work by another team re-tested the disgust bias on the choice to pass a story on, with a cross-cultural limit. See the heath-2001 note. |
| `ledger/claims/the-group-mind.md` | 7, 23 | `stott-1998` is listed under `opposing`. Its abstract argues against the hooligan-disposition account and does not mention a group mind. |
| `map/1-foundations-history/mass-society-propaganda/bernays-engineering-consent.md` | 81 | "Repetition and volume are weak", cited to the Mercier notes: not on an opened page. `dechene-2010-truth-effect-meta` points the other way. |
| `map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md` | 68 | Same. |
| `map/3-emotion-identity/collective-emotion/collective-effervescence.md` | 64 | "A Spanish village": the konvalinka-2011 abstract does not say this; check the card's source for the place. |
| `ledger/claims/influencers-start-cascades.md`, `methods/networks.md`, `synthesis/unified-model.md` | see section 3 | kim-2015 registration was not prospective. |
| `map/3-emotion-identity/identity/shared-fate.md` | 7, 35, 48, 57 | Repointed by me to `drury-2015-chile-earthquake`. Owner should confirm. |
| `map/1-foundations-history/mass-society-propaganda/canetti-crowd-types.md` | 64 | Already corrected by its owner today to match the PLOS text. No action. |

`python3 tools/twins.py` and a grep for each replaced wording found no other copy in `library/`.

## 9. Grade doubts for the skeptic

No grade was changed.

- `agent-based-models` card and any claim that uses bruch-2006 against Schelling: the simulation evidence is withdrawn. The vignette result stands.
- `behavioural-priming` (dead): the grade is safe; the count of independent opposing lines is 4, not 5.
- `sport-crowds` and `fandoms`: the failed political replication is now one of two political tests with opposite results.
- `influencers-start-cascades` and `network-degree-and-hubs` (contested): neither holds a strong-evidence note now.
- `the-group-mind` (dead): whether stott-1998 belongs in `opposing`.
- `collective-fear` and `affect-heuristic`: the dread-factor detail in slovic-1987 comes from a typescript copy, not the printed article.

## 10. Outside finds (no note written)

Opened today:

- Bruch and Mare 2009, reply, doi 10.1086/597599 (PMC4214614). Deserves a note.
- Ye and others 2026, truth-effect meta-analysis, doi 10.1038/s41467-026-70041-x.
- DeJong 1975, comment on Banuazizi and Movahedi, doi 10.1037/0003-066x.30.10.1013.
- Cohen-Cole and Fletcher, rejoinder, doi 10.2139/ssrn.1262249.
- Eriksson and Coultas 2014; Eriksson, Coultas and de Barra 2016 (disgust bias in transmission chains).
- Lutscher and Donnay 2025, doi 10.1017/s153759272400272x.
- Augustin and others 2023, doi 10.1287/mnsc.2023.4900.
- Gorringe, Stott and Rosie 2012, doi 10.1002/jip.1359; Stott, Scothern and Gorringe 2013, doi 10.1093/police/pat007.
- Boen and others 2002, doi 10.1207/s15324834basp2403_3. Deserves a note.
- Guevara Beltran and others 2024, doi 10.1371/journal.pone.0307829.
- ClinicalTrials.gov record NCT01672580.
- Slovic 1987 typescript copy at the University of Oregon repository.

Titles seen, not opened: doi 10.2466/pr0.102.2.623-629; 10.1111/bjop.12073; 10.1111/j.1530-2415.2009.01194.x; 10.1111/0162-895x.00286; Hattori and Ishida 2020 (no abstract on OpenAlex).

## 11. Patterns for the next round

- Group labels for one author network are split. The social identity crowd work carries five labels (`sussex-social-identity-crowds`, `sussex-st-andrews-social-identity`, `reicher-crowd-identity`, `social-identity-crowd-network`, `reicher-drury-social-identity`), and `drury-2018-emergency-identity` has none. Two links added today join three of them. A single pass by one agent should settle the rest.
- The Christakis notes carry a Framingham label and `christakis-lab`. They share a senior author and are counted as two units.
- `maier-2022-nudging-publication-bias` has Shanks among its six authors and is not linked to shanks-2013. The topics differ, so I left it; it matters only if one card cites both.
- 403 and unreachable pages, not worked around: ClinicalTrials.gov version history; Open Library.
- The scratchpad is shared by parallel agents. One overwrote a helper script of mine before any file was changed. Each agent should use its own sub-folder.
