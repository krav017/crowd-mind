# Red-team round 2, part F4

Date: 2026-12-28. Auditor: skeptic. Round = 2. Scope: the three units under "## F4 (3)" in `work/redteam-r2-parts.md`, each re-audited from scratch. Earlier review blocks were not used as evidence. No repo file was edited.

## Counts

- Units: 3
- Pass: 0
- Minor: 2
- Fail: 1 (firm 1, JC 0 as the deciding reason; the failed unit also carries one JC finding)
- Fail rate: 33% (1 of 3)

## Table

| # | unit | verdict | class | finding |
|---|---|---|---|---|
| 1 | `frontier/hypothesis-science-trust-fall-is-partisan.md` | minor | W44 (detail word), stale log line | Line 303 says the three Pew reports share authors; the 2026 report is by Kennedy and Kikuchi. Line 360 still lists the Pew January 2026 chapter under "near finds without notes"; it has a verified note, cited at lines 303 and 361. |
| 2 | `frontier/hypothesis-superspreader-supply-substitution.md` | fail (firm) | W49 | Lines 160 and 182 say engagement rose "on Gab" / "on another platform" after "the same removals". The cited note section says engagement with Gab, counted on Twitter, Reddit and Google search, not on Gab, after a wider wave of bans. Two sibling files already carry the corrected wording. |
| 3 | `frontier/hypothesis-synthetic-majority-perception.md` | minor | pointer to card | Lines 148 and 199 call the changed sense of the majority the "first link" of the `synthetic-consensus` chain; in the card it is step 5 of 7, and the card's first link is cheap machine text. |

## What was run on every unit

- `python3 tools/carryback.py --unit <slug> --min-score 3`; every candidate and inline lead read.
- `python3 tools/wording_check.py --offline --cross --paths <file>`: 0 prose hits and 0 long quotes for all three.
- Every body number against the cited note at the stated section; the "Replication and critique" section of every cited note.
- Grade labels beside links against the linked files: all match. "No ledger claim grades it" (units 2 and 3) holds by listing `ledger/claims/`.
- Every outside DOI the units call note-less: grep over `library/` finds no own note for any. None of the 14 notes added on 2026-12-27 and 2026-12-28 is called note-less in these units.
- Every absence, "only" and "none" line tried by grep over `library/`; two or three OpenAlex searches per unit for a direct test.
- Power and sample arithmetic re-derived by hand or by simulation.

## Unit 1: `frontier/hypothesis-science-trust-fall-is-partisan.md` (minor)

Checked and holding: every Ireland 2026 figure against the note; the Pew figures against the three notes and against the Pew pages opened today (2024 report text and party chart image; 2026 chapter); Cologna 2025, Gallup 2019, Brady 2022 and Ruggeri 2024 against their notes; the Yang and Ma reanalysis abstract (OpenAlex) against the unit's description; ten outside abstracts named in Searched (OpenAlex). OpenAlex record of the Ireland preprint: not retracted, 0 citing works. No held note and no outside find tests the cross-country party-gap slope; the hypothesis is still open (no W51). Power arithmetic consistent. Siblings (`frontier/frontier-pandemic-collective-behaviour.md` lines 287, 288, 303, 313, 319; `frontier/review.md` rows; `ledger/claims/trust-migration-from-institutions-to-in-groups.md`) agree with the unit.

Minor 1 (detail word, W44). Line 303: "The three reports share panel, question and authors, so they are one source". Frontmatter of the three notes: `kennedy-2023-trust-scientists-decline` (Kennedy, Tyson), `tyson-2024-trust-scientists-policymaking` (Tyson, Kennedy), `kennedy-2026-confidence-scientists-2025-wave` (Kennedy, Kikuchi). The cited section of the tyson-2024 note says "same two authors" of the 2023 and 2024 reports only. The conclusion (one source) stands.
- Correction: "The three reports share panel and question, and Brian Kennedy is an author of all three, so they are one source".
- Twin with the same wording: `frontier/frontier-pandemic-collective-behaviour.md` line 288.

Minor 2 (stale log line). Line 360, the 2026-12-14 search log, lists "(7) Pew Research Center, 15 January 2026, chapter on confidence in scientists" under "Near finds without notes, so not cited as support". That report has a verified note, `kennedy-2026-confidence-scientists-2025-wave`, cited as support at line 303 and named at line 361. The next bullet repairs the sense, so no meaning changes.
- Correction: add to item (7) "(no note on that date; it now has one, [[kennedy-2026-confidence-scientists-2025-wave]], cited under What is already tested)".

## Unit 2: `frontier/hypothesis-superspreader-supply-substitution.md` (fail, firm, W49)

Checked and holding: the Jaidka 2026 preprint PDF and supplement opened today at Research Square (5.92 and 5.75 points; 586, 433 and 350; Results 2.1 and Fig. 2C; Methods 4.1 and 4.4; Table 2; supplement D.1, E.4, Table E5, Fig. E4A; 648 of 1,214); the Meta study full text opened today at Europe PMC (PMC13418747: 8,164 and 7,764; two or more strikes; 0.64 and 0.82 or 0.81 s.d.; 5.6 to 2.6 and 22.9 to 10.6 views a day; 15,214 and 20.5%; 1,154 and 928); Thomas 2023, DeVerna 2024, Beknazar-Yuzbashev 2025, Guess 2020, Mitts 2022, Rathje 2025 against their notes; five outside abstracts. "Six studies" is the right count of the bullets. Power arithmetic consistent. No held study hides the top originators and counts replacement inside one platform, and three OpenAlex searches from 2026 found none; the hypothesis is still open (no W51).

Firm fail (W49, a location that does not hold the line).
- Line 160: "The note records a separate report that engagement on Gab rose after the same removals (same note, section Replication and critique)."
- Line 182: "After the 2021 removals, heavy sharers left Twitter, and engagement rose on another platform ([[mccabe-2024-deplatforming-january-6]], sections Key findings and Replication and critique)."
- The cited section, `library/frontier-2020s/mccabe-2024-deplatforming-january-6.md` lines 67 to 73: the Buntain abstract speaks of several large platforms banning thousands of accounts, "so their event is wider than the one McCabe and colleagues study"; "Engagement with Gab rose and stayed up after the removals. It is counted in three outside places: Twitter, Reddit and Google search. The abstract does not report activity on Gab itself for this measure."; it "does not show that the removed accounts or their followers were the ones who moved".
- Source re-opened today: https://api.openalex.org/works/doi:10.51685/jqd.2023.004 (Buntain, Innes, Mitts and Shapiro 2023). The abstract reports a lasting rise in engagement with Gab as seen across Twitter, Reddit and Google search, and a steep fall for Parler.
- Two errors in the unit's sentence: the venue (on Gab, against counted on three other services) and the event (the same removals, against a wider wave of bans). The second line uses the misread fact as support under "Why it is plausible".
- Twins already corrected: `frontier/frontier-movements-and-mobilization.md` line 208 and `cases/digital/qanon-2017-2021.md` line 169. This unit was left behind.
- Correction, line 160: "The note records a separate abstract (Buntain and colleagues 2023, no note of its own): after the wider wave of bans that followed 6 January 2021, engagement with Gab, counted on Twitter, Reddit and Google search and not on Gab itself, rose and stayed up (same note, section Replication and critique)."
- Correction, line 182: "After the 2021 removals, heavy sharers left Twitter, and engagement with Gab, counted on Twitter, Reddit and Google search, rose. That is interest in another platform, not activity on it, and no panel shows who moved ([[mccabe-2024-deplatforming-january-6]], sections Key findings and Replication and critique)."

JC finding (held near-test omitted from the inventory). `horta-ribeiro-2023-parler-deplatforming`, Key findings: after Parler went offline, its earlier users' daily chance of visiting another fringe site rose by 10.9 points on desktop and 15.9 on mobile, and net fringe activity did not fall by a significant amount; a matched panel followed for about six weeks. This is a held study that follows the same people after a supply removal. The unit cites the note only as the container for Buntain and Snegovaya (line 160) and in Searched (line 233). It is not among the "Six studies" under What is already tested, and line 160 says "Neither follows the same person across platforms" without saying that a held study does. The parent theme (`frontier/frontier-misinformation-and-correction.md` lines 259 and 274) and `frontier/review.md` line 903 name the Parler result beside this hypothesis.
- Correction: add it as a seventh near-test, with its limits: a whole platform removed, not accounts hidden; visits a day, not views of a content class; fringe sites, not low-credibility accounts; about six weeks; cross-platform, not replacement inside one platform. Change "Six studies" to "Seven studies".

Minor (missing window). Line 159 sits under the heading "3 months" and gives the Facebook exposure figures with no window. The note (Key findings, "Time window") and the full text say Facebook exposure was measured for 19 to 31 October 2020 only, because of logging faults; Instagram for the whole period.
- Correction: add "on Facebook, exposure was measured for 19 to 31 October 2020 only".

## Unit 3: `frontier/hypothesis-synthetic-majority-perception.md` (minor)

Checked and holding:
- Go 2026: note, OpenAlex abstract, and the ACL Anthology PDF opened today (https://aclanthology.org/2026.emnlp-main.1862.pdf). 1,000 adults and six conditions (pp. 42363-42364); 400-account persona pools (p. 42363); +0.29, +0.27, +0.02, p = .781, 55.2% against 48.2%, variance down 11.9% (p. 42366); 33.2% to 32.7% (p. 42367); the two majority-alignment items QPost.6 and QPost.7 listed at p. 42386, with no result for them anywhere in the text. OpenAlex: not retracted, 0 citing works.
- Monsted 2017: PLOS ONE full text opened today (journals.plos.org, doi 10.1371/journal.pone.0184148). 39 bots; about 25,000 followers; 15 November to 2 December 2014; retweets as the outcome; better BIC for the source-count model at every assumed viewing probability (Fig. 4); follow-backs and a shared list, not assignment; viewing modelled, not logged; hashtags for positive behaviours such as vaccination. All match.
- Lewandowsky 2019, Velez 2026, Ye 2021, Mlakar 2026, Centola 2018, Rauchfleisch 2026, Kreps 2023, Sparkman 2022, Andre 2024 and Ehret 2022 against their notes: all figures match.
- "Eight experiments" is the right count; "three with more or fewer planted voices" (Ye, Centola, Monsted) is right among the eight.
- Outside items in Searched re-opened at OpenAlex or Crossref: Duan 2026, Kim, Chung and Chung 2026, Olah and Erdey 2026, Yan 2023, Verginer 2025, Jovancevic 2026 (abstract). All match the unit's descriptions.
- Power: design effects 4.0 and 1.75; forum-mean s.d. 10 and 5.29; analytic 0.99, 0.85, 0.96; my simulation of 20,000 runs gives 0.994, 0.845, 0.959 and 0.823 jointly; sensitivity 0.95, 0.69, 0.86; 54 forums; 1.97; about 80 forums for the half-size test (0.83). All reproduce.
- Absence lines: library grep for perceived majority, consensus, norm or opinion climate; astroturf, sockpuppet, fake account, planted; bots with experiment; confederate. No held study measures a perceived majority after planted AI accounts or varies the number of planted accounts with an opinion or perceived share as outcome. The hypothesis is still open (no W51, no W48).
- Siblings agree: `frontier/frontier-generative-ai-and-synthetic-crowds.md` lines 359, 372, 386, 394; `frontier/review.md` lines 795, 806, 911, 940; card `synthetic-consensus` lines 108, 129 to 134.

Minor (pointer that does not match the card). Line 148: "[[synthetic-consensus]] (hypothesis) proposes the chain. Its first link, a changed sense of the majority, has support from planted comments written by people". Line 199: "Lewandowsky 2019 supports the first link". In the card (`map/7-media-digital-crowds/ai/synthetic-consensus.md` lines 108 to 115) the chain has seven steps; step 1 is cheap machine text, and the changed sense of the majority is step 5 ("Members count voices"). The card itself says "step 5 has support for planted accounts written by people" (line 133). The meaning is clear from the description, so this is a slip, not a wrong fact.
- Correction, line 148: "Its fifth step, members counting voices and inferring a majority, has support from planted comments written by people". Line 199: "supports step 5 of the card's chain, a changed sense of what others think".

Advisory, not counted in the verdict (my judgement: below the JC bar, because no line of the unit is made false and the items sit one link away in the cards the unit cites).
- Two held items vary the number of planted people with another outcome and are not in the unit: `bond-2005-group-size-conformity` (meta-analysis of 125 Asch-type studies: no single curve links majority size to conformity, and the curve differs between public and private answers) and `milgram-1969-drawing-power-crowds` (copying rose with the size of a planted street crowd; the 2012 repetition recorded in the note found it levelled off). Both bear on condition (2) and on the power line "P_2 = 4 ... a cautious choice since 2 accounts are 29% of 7", which assumes a dose curve no flatter than a straight line. Line 193 says the grep for "confederate" left two held experiments missing; that grep also returns the bond-2005 note. Suggested: one sentence under Why it is plausible, second bullet.
- The outside searches in Searched run "from 2023" and use bot, AI and fake-account terms. The older literature on user comments as cues to public opinion and on several sources against one was not searched. See outside finds 1 to 7; items 1, 6 and 7 fall inside the search window and were missed. Suggested: say so in the Searched section and narrow "Still untested" in line 144 to "no test found in these searches".

## Not re-opened

- Unit 1: the Ireland 2026 preprint PDF and its file list at OSF (`api.osf.io` returned HTTP 403 today; not retried, not worked around). So Table 2, Tables S9, S16 and S22, the "version 1, not withdrawn" line and the "archive not on OSF" line rest on the note. The Wellcome Global Monitor 2018 report (72%) and the Cologna 2025 full text: notes relied on.
- Unit 2: Thomas 2023 full text; the Meta study supplement tables (S64, S86, S87); SSRN 4365063; DeVerna 2024, Guess 2020, Mitts 2022 and Rathje 2025 full texts: notes relied on.
- Unit 3: Lewandowsky 2019 full text (Table 3, footnote 4); Ye 2021 supplement (Table 1, PDF p. 32); Mlakar 2026 full text; the Centola 2018 accepted manuscript pages; Velez 2026; Rauchfleisch 2026 SI C.4; the Jovancevic 2026 repository full text (pp. 3, 4, 8; abstract only re-opened). Search-log items not re-opened: doi 10.1609/icwsm.v19i1.35826, arXiv 2607.00854, arXiv 2606.05256, doi 10.31234/osf.io/76kmf_v1, doi 10.3389/fsoc.2026.2018911, doi 10.1145/3799682.3840957, doi 10.1080/22041451.2025.2531637, doi 10.63317/477ns4y77c92.

## Outside finds (no note; never a fail)

All abstracts opened at OpenAlex on 2026-12-28. None is in the library (grep by DOI).

For unit 3:
1. Song, Tan, Zhu, Feng and Lee 2025, Proceedings of the ACM on Human-Computer Interaction, doi 10.1145/3757633. Participants discussed social issues with one AI agent or several. Several agents raised felt social pressure and moved opinion further toward the agents' stance. The agents were known to be AI, and the abstract does not say whether message volume was held fixed. The nearest outside item to condition (2); worth a note.
2. Harkins and Petty 1987, Journal of Personality and Social Psychology 52(2), 260, doi 10.1037/0022-3514.52.2.260. The same information from several sources against one source, with agreement as the outcome. Several sources won with strong arguments and lost with weak ones, and the advantage went away when the sources were said to be a committee. Bears on condition (2) and on personas that look coordinated.
3. Zerback and Fawzi 2016, New Media and Society, doi 10.1177/1461444815625942. An experiment in which a small number of online exemplar opinions moved perceived public support and willingness to speak.
4. Zerback, Toepfl and Knoepfle 2020, New Media and Society, doi 10.1177/1461444820908530. N = 2,353; pro-Russian astroturfing comments changed opinions and raised uncertainty, also after inoculation.
5. Lee, Jang and Chung 2020, Digital Journalism, doi 10.1080/21670811.2020.1837638. Two experiments (N = 596 and N = 261) on user comments, perceived public opinion and personal opinion.
6. Chen and Xia 2024, Cyberpsychology, doi 10.5817/cp2024-5-8. Meta-analysis of 44 studies of comment valence; the number of comments moderated several outcomes.
7. de Jong and colleagues 2025, FAccT, doi 10.1145/3715275.3732217. N = 80; a language-model agent's rationale and a fabricated distribution of others' answers; conformity outcome.

For unit 1:
8. One work cites the Yang and Ma reanalysis of the 68-country data: doi 10.1111/pops.70191 (title only read). It concerns the `cologna-2025-trust-scientists-68-countries` note.
