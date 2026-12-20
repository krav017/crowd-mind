# Absence triage, part T2

Skeptic, 2026-12-20. Read-only: no knowledge-base file was edited. Input: `work/absence-report.md`, section 3 (28 hits, X0248 to X0275) and section 4 (80 Unknown-bin items with a candidate), plus the 19 Unknown-bin items the tool listed without a candidate, read in their files because two of them fail.

## Counts by verdict

| group | items | holds | not-an-absence | already-tested | contradicted | too-wide | stale-no-note |
|---|---|---|---|---|---|---|---|
| Section 3, hypothesis that may already be tested | 28 | 22 | 6 | 0 | 0 | 0 | 0 |
| Section 4, Unknown-bin with a candidate | 80 | 73 | 0 | 0 | 1 | 6 | 0 |
| Unknown-bin without a candidate (extra) | 19 | 17 | 0 | 0 | 1 | 1 | 0 |
| Total | 127 | 112 | 6 | 0 | 2 | 7 | 0 |

Live statements (total less not-an-absence): 121. Not holding: 9, or 7.4%. Within the Unknown bin: 9 of 99, or 9.1%. Section 3: 0 of 22.

Section 3 detail. Not an absence (the file's own wording, no claim about the literature): X0248, X0254, X0255, X0260, X0266, X0269. All other hits hold: each candidate note the tool pairs with a hypothesis is cited in that file's "What is already tested" section, and the Hypothesis sentence is scoped past it. X0271 to X0273 (ledger claim `short-form-video-shortens-attention`) hold: the library has no longitudinal or randomized lasting-effect test. X0274 and X0275 (`synthetic-consensus` card) hold: the paired note, spiro-2026, is about model error correlation and does not test the card's claim.

Dutta lines: none of the 127 items is a Dutta line. The related lines (`synthetic-consensus` line 115, gen-AI theme line 321, `frontier/review.md` lines 742 and 895) are handled in `work/dutta-twins.md`.

No `stale-no-note`: about 50 authors named as "no note" in these bullets were grepped in `library/`; none has a note today.

## Owner: theorist (`frontier/`)

Every non-holding item is in `frontier/`. No card, ledger claim, exam answer or case needs a change (twin check by `tools/twins.py --line` and by grep, listed per item).

### T2-1. A0957 (no-candidate item) and A0454. Votes under platform access. Verdict: contradicted

Files and lines:
- `frontier/review.md:654`
- `frontier/frontier-feeds-and-polarization.md:210` (twin, A0454)

Current sentences.
- review.md:654: "One test of votes exists, and it changes access to the platform, not its ranking." and "votes outside the United States, since the two non-US deactivation trials above report no vote outcome in their notes (searched: library grep for Bosnia, Cyprus and deactivation, 2026-12-14; the asimovic-2021 and asimovic-2023 notes, Method and Key findings)".
- feeds theme:210: "One test of platform access, not of ranking, did measure votes." and, in the search record, "for turnout across library/, which finds the deactivation note as the only platform experiment with a turnout result."

Evidence. `[[enikolopov-2020-social-media-protest]]` is in the library, verified, and is cited in `frontier/review.md:835` for protest only. Key findings: VK penetration raised pro-government support; the 2023 corrigendum lowers the coefficient on the 2012 Putin vote from 0.152 to 0.100, still significant (Section 2; Table IX, column 1). Replication and critique: one instrument, one country; with both corrected distance controls the effective F falls to about 0.7; the authors' road-distance fix gives 14.41; no outside re-run. I opened the corrigendum PDF today (Econometric Society, 24 pages): Table IX, panel "Voting Share for Putin, 2012", IV column 1 is 0.100, and the text gives the fall from 0.152. The OpenAlex abstract, opened today, says penetration raised pro-government support. So the library holds a second vote result under platform access, and it is outside the United States. It is a natural experiment on platform reach across cities, not a trial and not a feed change. The earlier fix to this sentence (review.md frontmatter, line 18, and the change log at line 375) added allcott-2024 and missed this note. Library scan today: Key findings that mention vote, voting, turnout or electoral, in notes that mention a platform: 9 notes; two report a vote outcome under a change in platform access, allcott-2024 and enikolopov-2020.

Replacement, review.md:654.
- For the first sentence: "One randomized test of votes exists, and it changes access to the platform, not its ranking."
- For the non-US clause: "votes outside the United States in a randomized or ranking design, since the two non-US deactivation trials above report no vote outcome in their notes; the library's one non-US vote result is a natural experiment on platform reach, not a trial or a feed change: across Russian cities, by an instrumental-variable estimate, wider VK use raised pro-government support, and the coefficient on the 2012 Putin vote stays positive and significant after the 2023 corrigendum, at 0.100, down from 0.152 ([[enikolopov-2020-social-media-protest]], Key findings; corrigendum Section 2, Table IX, column 1); it rests on one instrument in one country, its first stage is weak with both corrected distance controls (effective F about 0.7) and returns under the authors' road-distance fix (14.41), and no outside team has re-run it (same note, Replication and critique) (searched: library grep for Bosnia, Cyprus and deactivation, 2026-12-14; the asimovic-2021 and asimovic-2023 notes, Method and Key findings; skeptic, 2026-12-20: Key findings of every library note that mentions a platform, scanned for vote, voting, turnout and electoral, 9 notes, two with a vote outcome under a change in platform access)".

Replacement, feeds theme:210.
- For "One test of platform access, not of ranking, did measure votes.": "Two studies of platform access, not of ranking, measured votes: one randomized trial and one natural experiment."
- After "That is one company, one US election and heavier users." add: "The natural experiment is outside the United States: across Russian cities, by an instrumental-variable estimate, wider VK use raised pro-government support, and the coefficient on the 2012 Putin vote stays positive and significant after the 2023 corrigendum, at 0.100, down from 0.152 ([[enikolopov-2020-social-media-protest]], Key findings; corrigendum Section 2, Table IX, column 1). It rests on one instrument in one country; its first stage is weak with both corrected distance controls (effective F about 0.7) and returns under the authors' road-distance fix (14.41); no outside team has re-run it (same note, Replication and critique)."
- At the end of the search record add: "skeptic, 2026-12-20: Key findings of every library note that mentions a platform, scanned for vote, voting, turnout and electoral, 9 notes; besides the deactivation trial, one vote result under platform access, the enikolopov-2020 natural experiment."

Notes for the fixer. Word the sentence from the note, not from this block. The note does not give the unit of the coefficient, so give none. Optional for the librarian (an edit to an existing note, not a new note): Table IX also prints a weak-instrument-robust 95% interval of 0.002 to 0.34 for that coefficient and an OLS coefficient of -0.017; the note records neither.

Twins checked. `tools/twins.py --line frontier/review.md:654` and `--line frontier/frontier-feeds-and-polarization.md:210`: the two lines are each other's only twin. Grep for "only platform experiment", "One test of votes", "did measure votes", "vote outcome" in map, ledger, mind, exams, cases, applications, synthesis, methods: no other copy.

### T2-2. A0413. Language models added to a human crowd. Verdict: too-wide (finds list omits the nearest recorded study)

File and line: `frontier/frontier-collective-intelligence-and-forecasting.md:208`.

Current sentence: "Nearest finds without notes, so not cited as support: Berger and colleagues 2026 (...) classification tasks rather than forecasts; Husu 2026 (...) a quasi-experiment."

Evidence. `frontier/hypothesis-model-ensembles-share-errors.md:237` records Tiwari, Bandaru and Ji 2026 (arXiv 2609.12101). I opened its abstract on the arXiv API today: 4,974 resolved binary questions, four language models; the best model alone has a Brier loss 24.94% above the calibrated outside forecast (market, forecasting crowd or statistical model); a gated pool improves that outside forecast by 3.35% (95% interval 1.80% to 4.90%); larger corrections in thinner markets and crowds; not randomized. That is nearer to the bullet than either listed find: forecasts, not classification, and models added to a crowd or market forecast. It has no note. The Unknown as scoped (a randomized test on one platform) still holds.

Replacement. After the Husu sentence and before "With a note:", add: "Nearest of all on the question itself, recorded in the Searched section of [[hypothesis-model-ensembles-share-errors]]: Tiwari, Bandaru and Ji 2026 (arXiv 2609.12101, abstract read on the arXiv API, 2026-12-20), where on 4,974 resolved binary questions the best of four language models alone scored a Brier loss 24.94% worse than the calibrated outside forecast (a market, a forecasting crowd or a statistical model), yet a gated pool of model and outside forecast beat the outside forecast by 3.35% (95% interval 1.80% to 4.90%); it is not randomized, and the outside forecast is not always a human crowd. So the open part is the randomized test on one platform, not whether any study has added models to crowd forecasts."

Twins. `frontier/review.md:828` (A0998) carries the clause "whether language models, as members, add accuracy to a well-weighted human crowd in a randomized test on one platform" with no finds list; it defers to the theme file and needs no change. `frontier/hypothesis-model-ensembles-share-errors.md:237` is the source record.

### T2-3. A0412. "One near-test has no note". Verdict: too-wide (count wrong against the twin)

File and line: `frontier/frontier-collective-intelligence-and-forecasting.md:206` (sub-bullet of the item at line 200).

Current sentence: "One near-test has no note, so it is not cited as support. Aitchison and colleagues 2026 (arXiv 2606.29661, abstract read on the arXiv API): ... It reports no human panel."

Evidence. `frontier/hypothesis-model-ensembles-share-errors.md`, section "Searched for a direct test" (lines 221 to 237) and line 151, lists at least eight near-tests without notes (Aitchison 2026, Csaszar 2026, Husu 2026, Peng 2026, Tiwari 2026 among them). "One" is not true. I opened the Peng abstract on the arXiv API today: 70 language-model forecasters on ForecastBench, 16 groups; a learned linear pool of two weaker models matches or beats the strongest single model in 11 of 16 groups; more models do not consistently help. The absence at line 207 (no equal-panel, matched-accuracy comparison) holds.

Replacement for line 206: "Near-tests on the model side have no notes, so none is cited as support; the full list is in the Searched section of [[hypothesis-model-ensembles-share-errors]]. Two examples, abstracts read on the arXiv API. Aitchison and colleagues 2026 (arXiv 2606.29661): on binary Metaculus AI Benchmark questions, many frontier models gave highly correlated forecasts, so more forecasts from similar models added little, and the best ensembles mixed accurate models whose forecasts differed. Peng and colleagues 2026 (arXiv 2609.33257): among 70 model forecasters on ForecastBench, a learned pool of two weaker models matched or beat the strongest single model in 11 of 16 groups, and adding more models did not consistently help. Neither reports a human panel."

Twin and a name slip. `frontier/hypothesis-model-ensembles-share-errors.md:236` writes "Peng, Luo, Zhi and Tang 2026". The arXiv record lists Cheng Peng, Ruixi Luo, Zhi Chen and Wei Tang. Mechanical fix: "Peng, Luo, Chen and Tang 2026". `frontier/review.md:828` needs no change.

### T2-4. A0524 and A0965. Who bought. Verdict: too-wide

Files and lines:
- `frontier/frontier-retail-investors-and-social-finance.md:177` (A0524)
- `frontier/review.md:703` (A0965, twin)

Current sentences.
- theme:177: "Who bought. No source links forum accounts to brokerage accounts (searched: library grep for brokerage and Reddit; OpenAlex 2022 onward, ...; nearest find, Betzer and Harries 2022, doi 10.1007/s11408-022-00407-w, links post counts to trading in 30-minute windows, not accounts to accounts)."
- review.md:703: "Who bought. No source in the library links forum accounts to brokerage accounts (searched: ...)."

Evidence. Two things in the repo bear on "who bought" and neither is named.
1. `[[sec-2021-gamestop-staff-report]]`, Key findings, line 31: unique accounts trading GME per day rose from under 10,000 early in January to nearly 900,000 by 27 January. The note is cited in the theme file (line 155) for the halt only.
2. `library/frontier-2020s/lucchini-2022-reddit-committed-minorities.md:70` and `HANDOFF.md:388` name a study of brokerage accounts in the frenzy: Hasso, Müller, Pelster and Warkulat 2022, "Who participated in the GameStop frenzy? Evidence from brokerage accounts", Finance Research Letters 45, 102140, doi 10.1016/j.frl.2021.102140. Record confirmed today at Crossref and OpenAlex. No abstract was served by Crossref, OpenAlex, Semantic Scholar or Europe PMC, so its design and findings are unread. It is nearer to "who bought" than Betzer and Harries, and the bullet's "nearest find" is therefore wrong.

The narrow absence (no library note links forum accounts to brokerage accounts) holds on my grep.

Replacement, theme:177: "Who bought. The library counts buyers but does not identify them: unique accounts trading GameStop per day rose from under 10,000 early in January 2021 to nearly 900,000 by 27 January ([[sec-2021-gamestop-staff-report]], Key findings). No source note links forum accounts to brokerage accounts. One outside study of brokerage accounts in the episode exists and is unread here: Hasso, Müller, Pelster and Warkulat 2022, Finance Research Letters 45, 102140, doi 10.1016/j.frl.2021.102140; the record was opened at Crossref and OpenAlex on 2026-12-20, no abstract was served, so what it finds, and whether it links forum accounts to trades, is not known; no note, not cited as support (searched: library grep for brokerage and Reddit; OpenAlex 2022 onward, "WallStreetBets users brokerage account holdings matched" and "who bought GameStop brokerage account data 2021"; another find, Betzer and Harries 2022, doi 10.1007/s11408-022-00407-w, links post counts to trading in 30-minute windows, not accounts to accounts)."

Replacement, review.md:703: "Who bought. The library counts accounts but does not identify buyers ([[sec-2021-gamestop-staff-report]], Key findings), and no source note links forum accounts to brokerage accounts; one outside study of brokerage accounts in the episode, Hasso and colleagues 2022, is named in the theme file and is unread (searched: [[frontier-retail-investors-and-social-finance]], Unknown, Who bought, with its library grep and OpenAlex queries)."

Twins checked. `tools/twins.py --line` on theme:177: review.md:703 is the only twin. `map/6-markets/retail-era/meme-stocks.md:58` ("Posts are not trades, so it cannot say who bought") is a statement about one source and holds.

### T2-5. A0463 (no-candidate item). AI-written accounts and perceived majority. Verdict: too-wide (finds list stale against its twins)

File and line: `frontier/frontier-generative-ai-and-synthetic-crowds.md:346`.

Current sentence (end of the search record): "The skeptic's red-team searches of 2026-12-13 found Go 2026 and nothing closer."

Evidence. `frontier/hypothesis-synthetic-majority-perception.md:175` (skeptic, 2026-12-19, read in full) and `frontier/review.md:760` record a nearer find the theme bullet lacks: Jovancevic, Smith and Quayle 2026, Acta Psychologica 266, 106811, doi 10.1016/j.actpsy.2026.106811. I opened its abstract at OpenAlex today: two preregistered studies, groups of five (N = 718) and pairs (N = 633), scripted bot strategies, perceived normativity among the outcomes. The result on the perceived-share item is from the full text as read on 2026-12-19; I did not re-open the full text. The absence about AI-written accounts holds.

Replacement. After "found Go 2026 and nothing closer." add: "A later search, 2026-12-19, recorded in the Searched section of [[hypothesis-synthetic-majority-perception]], found one nearer study, read in full there, no note, not cited as support: Jovancevic, Smith and Quayle 2026 (Acta Psychologica, doi 10.1016/j.actpsy.2026.106811), two preregistered experiments with scripted bots, not language-model accounts; with one bot in a simulated group of five, an exploratory item on how many people in society share one's view stayed stable across conditions. It has one bot, no varied number of accounts and no AI-written text, so it does not test this item."

Twins. `frontier/review.md:760` already carries the find. `map/7-media-digital-crowds/ai/synthetic-consensus.md:112` ("No cited source tests ...") is scoped to cited sources and holds. Theme line 360 ("still untested ... see Unknown, first bullet") holds.

### T2-6. A0468. Troll or bot exposure off Twitter. Verdict: too-wide (search record has no library search)

File and line: `frontier/frontier-generative-ai-and-synthetic-crowds.md:351`.

Current sentence: "Troll or bot exposure on Facebook, Instagram, video and closed messaging apps, and outside the United States (searched 2026-12-13: OpenAlex, 2020 onward, two queries; nearest find, [[bergeron-boutin-2026-untrustworthy-sources-meta]] ...)."

Evidence. The bullet records two OpenAlex queries and no library search, and it does not say what the library holds. Its twin, `frontier/review.md:764` (A0987), does: aggregate counts only ([[mueller-2019-russian-interference-report]]; [[howard-2018-ira-polarization-report]], Key findings), with a library grep of 2026-12-19. My grep today for Internet Research Agency, troll farm, troll account and state-sponsored returns 8 notes (the 7 of 2026-12-19 plus dutta-2021-ira-contact-behavior, which is Twitter contact, not exposure off Twitter). The absence holds.

Replacement for the bullet's opening: "Measured individual exposure to troll or bot accounts on Facebook, Instagram, video and closed messaging apps, and outside the United States. Beyond Twitter the library holds only aggregate counts: a platform estimate of Facebook reach ([[mueller-2019-russian-interference-report]]) and a count of users who shared the operation's Facebook and Instagram posts ([[howard-2018-ira-polarization-report]], Key findings) (searched 2026-12-13: OpenAlex, 2020 onward, ... [keep the two queries and the nearest find]; library grep, 2026-12-20, for Internet Research Agency, troll farm, troll account and state-sponsored, 8 notes, none with per-user exposure off Twitter)."

Twins. `frontier/review.md:764`: its "7 notes" is a dated count (2026-12-19) and may stay; if the fixer re-dates the grep, the count is 8. `ledger/claims/troll-farms-shift-opinion.md:123` ("Needed in the library: any study of troll exposure on Facebook or Instagram") holds. Dutta lines are in `work/dutta-twins.md`.

### T2-7. A0993. Trust moving to peers. Verdict: too-wide (search record cites a location that does not hold the item)

File and line: `frontier/review.md:802`.

Current sentence (search record): "(searched: library grep for neighbours, friends and in-group trust, 2026-12-14; [[frontier-pandemic-collective-behaviour]], Unknown; that ledger claim; ...)".

Evidence. The Unknown list of `frontier/frontier-pandemic-collective-behaviour.md` (lines 284 to 290) has no bullet on trust in peers or in-groups. The trust material is at line 299, under "What changed since 2020", and it points to the ledger claim. The absence itself ("No note measures trust in friends or one's own group") holds on my grep; the neighbours figures match the ireland-2026 note as cited.

Replacement: change "[[frontier-pandemic-collective-behaviour]], Unknown" to "[[frontier-pandemic-collective-behaviour]], What changed since 2020, trust bullet".

Twins: none. `ledger/claims/trust-migration-from-institutions-to-in-groups.md` was read and is consistent.

## Not checked, or checked only in part

- Hasso 2022: record only. No abstract from Crossref, OpenAlex, Semantic Scholar or Europe PMC.
- Jovancevic 2026: abstract only today; the full-text result rests on the 2026-12-19 reading recorded in the hypothesis file.
- The 13 hypothesis files in section 3 were checked for scope and for a body citation of each paired note. Their numbers were not re-traced to re-fetched abstracts.
- The other noteless near-tests in the model-ensembles hypothesis file (Csaszar, Husu, Sun, Barrera-Lemarchand, Brenne and Meske, Abolghasemi) were not opened.
- The searches recorded inside each holding bullet were not all re-run. I ran my own library greps per bullet, two or three key terms each, and re-ran the prediction-market grep (5 notes, as the bullet says).
