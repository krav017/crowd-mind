# Red-team round 2, part F2

Date: 2026-12-28. Agent: skeptic. Round: 2. Units: 1.

**Counts: units 1, pass 0, minor 0, fail 1. Fail rate 100% (1 of 1).** One fail finding is firm, one is JC.

No repo file was edited. Earlier review records were not used as evidence.

| unit | verdict | class | finding |
|---|---|---|---|
| `frontier/review.md` | fail | W48/W49 (firm); W50/W49 (JC) | L860 counts "three newer studies ... none of the five" on force and later protest; the library holds a fourth, `siddiqui-2025-bangladesh-repression-backfire`, which the file's own L888 and the movements theme name. L868 states the exchange result with no network condition and drops the held reanalysis and the same lab's centralised-network result that the theme carries. |

## Failed unit: `frontier/review.md`

### What was checked (every bin of every section)

- Links: 402 distinct wikilinks in the body. Every target exists. Every library note cited is `verified: true` and `status: verified`. All 55 grade labels in parentheses equal the linked file's current grade.
- Numbers: every figure in the body was traced to the cited note or to the theme, hypothesis or ledger file it is attributed to. The only figures not found are three search-record counts (L717, L827, L946).
- Hypothesis table: 24 hypothesis files exist, 24 rows, all `status: verified`. Every figure in the 24 rows is in its hypothesis file.
- The 14 new notes: no line says any of them has no note. Dworschak, Crabtree, the Chenoweth reply, Sun 2025, den Elzen, Haroon and Horta Ribeiro 2020 are carried with links.
- Absence lines tried by grep over `library/`: accuracy prompts, watermarks, prediction markets after 2020, trust in friends or in-groups, cluster-randomised feed tests, non-US feed experiments, lasting effect of short video on attention, resuscitation after a crush, policy effects of the 2020 protests, displaced users past six weeks, episodes after March 2023, game features over months, brokerage accounts in the GameStop episode, detection meta-analysis. All hold.
- `tools/carryback.py --unit review --min-score 3`: 53 candidates read. Two lead to the findings below; the rest are advisories or do not bear.
- Later items: the Replication and critique section of all 310 cited notes was scanned. The review carries every correction or reply that changes a result it states.
- `tools/wording_check.py --offline --cross --paths frontier/review.md`: 0 prose hits, 0 long quotes.
- Sentence checks against notes: sections 1, 2, 3, 4, 5 (Shown), 6 (detection, bots, exposure), 7, 8, 9 (witness item, force item), 10 (Shown), 11 (Shown), 12 (Shown), the part-run bullets and the map list. All matched except the two findings.

### Finding A (firm; W48 held study against an "N studies" line, W49 twin drift)

- Where: `frontier/review.md` L860, section 9 Suspected: "three newer studies count later protest, not violence, and disagree: more protest after force in Chile ([[castro-2022-deterrence-or-defiance]]), more after mild and less after severe force in five countries ([[steinert-threlkeld-2021-state-protester-violence]]), and longer waits after arrests in 149 countries ([[onursal-2026-arrests-delay-protest]], abstract only). Two older counted studies ... and none of the five assigned tactics at random".
- Evidence: `library/frontier-2020s/siddiqui-2025-bangladesh-repression-backfire.md` is `verified: true`, `verified_on: 2026-12-13`. Its Key findings: ACLED events for 8 divisions by day, 1 June to 5 August 2024; prior-day local deaths have a positive coefficient on protest events, 0.2221 (robust SE 0.0489), two-way fixed effects, Section IV.B, Table II. It is a fourth held study with later protest as the outcome. The review does not link it anywhere (0 hits), yet its own L888 says the question is "tested so far only in Chile, Bangladesh and pooled other countries". `frontier/frontier-movements-and-mobilization.md` L200 lists it with the other three. `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md` and `frontier/hypothesis-police-force-next-week-turnout.md` cite it. The same wrong count sits in `frontier/frontier-crowd-safety-and-dynamics.md` L198 ("Three newer studies count later protest").
- Effect on the reader: the count is wrong by one and the tally of signs changes from one study for backfire, one mixed, one against, to two for (one a preprint on 8 divisions), one mixed, one against. "Disagree" still stands.
- Correction (exact): "four newer studies count later protest, not violence, and disagree: more protest after force in Chile ([[castro-2022-deterrence-or-defiance]]), more protest events the day after deaths in the same division in Bangladesh in 2024, a preprint on 8 divisions ([[siddiqui-2025-bangladesh-repression-backfire]], Key findings, Section IV.B, Table II), more after mild and less after severe force in five countries ([[steinert-threlkeld-2021-state-protester-violence]]), and longer waits after arrests in 149 countries ([[onursal-2026-arrests-delay-protest]], abstract only). ... none of the six assigned tactics at random". Make the same change in `frontier/frontier-crowd-safety-and-dynamics.md` L198: "Four newer studies count later protest, not violence, and they disagree", with one added sentence for Bangladesh 2024 after the Chile sentence.

### Finding B (JC; W50 held reanalysis omitted, W49 twin drift)

- Where: `frontier/review.md` L868, section 10 Shown, first item: "Seeing peers' averaged answers after a private first estimate lowers the error of the crowd mean." Support: becker-2019 (35% in all 24 networks), jayles-2017. Against: lorenz-2011 and the farrell-2011 reply only.
- Evidence: the becker-2019 note says the result holds "in evenly connected networks" (What it changes in the map) and that no outside replication of the exact design was found. `almaatouq-2022-initial-estimates` is a pooled reanalysis of four data sets, 2,885 people, that include the Becker and Lorenz experiments; its finding is that accuracy after exchange depends on network centralisation together with the spread of first estimates. It is listed under `opposing` in `ledger/claims/exchange-after-first-estimates-helps.md`. The theme file's own Shown item (`frontier/frontier-collective-intelligence-and-forecasting.md`, first Shown item) says "evenly connected networks", carries `becker-2017-network-dynamics-wisdom` under Against (centralised networks tended to raise error) and states the limit "no outside replication of the exact design"; the theme also has a Suspected bullet on almaatouq-2022. The review body has no mention of centralisation or network shape; the condition appears only at L951 ("evenly spread exchange").
- Why JC: the review says the theme files hold the full limits, and the direction of the item is right. The omission misleads only a reader who takes the unconditional heading at its word.
- Correction (exact): heading "Seeing peers' averaged answers after a private first estimate lowers the error of the crowd mean, in evenly connected networks." Add to the Against sentence: "in the 2019 lab's earlier study, centralised networks tended to raise error where even ones lowered it ([[becker-2017-network-dynamics-wisdom]]); a pooled reanalysis of four data sets, 2,885 people, not independent of them, finds the result depends on network centralisation and on how first estimates are spread ([[almaatouq-2022-initial-estimates]]). No outside replication of the exact design."

### Minor points inside the failed unit (no meaning changed)

- L717 search record: "library grep for short-form video, short video and TikTok, 16 notes then and 19 on 2026-12-27". Today the same grep gives 26 files case-insensitive (14 case-sensitive), because the generated "Cited by" lines now add hits; 16 note bodies match when those lines are left out. The substance holds: none tests a lasting effect on attention. Correction: "16 note bodies on 2026-12-28, generated Cited-by lines excluded".
- L946 search record: "library grep for group mind, 12 notes". Today: 10 files for "group mind". The three post-2020 notes named (a 2022 book, a fact-check, a 2026 review) are right.
- L907: "All were revised in the frontier pass of that date" (2026-12-27). Two files now show `last_checked: 2026-12-28` (`hypothesis-ai-persuasion-attention-cap`, `hypothesis-synthetic-majority-perception`). Their rows and part-run bullets still match the files.

### Advisories (not fails)

- L767 tailoring item: the theme carries the Salvi 2026 Author Correction (personalised against plain GPT-4, +48.7%, P = 0.07, not significant; Crossref record 10.1038/s41562-026-02588-0 opened today, issued 2026-09-03). The review omits it. Same direction as the heading.
- L792: the theme carries `mehdizadeh-2026`; the review omits it.
- L886 nonviolence item: `lehoucq-2016` (held critique) is not named.
- L888: "who the 6 January participants were (a library gap)". The library holds official reports and one theory paper (`select-committee-2022-january-6-final-report`, `haslam-2023-dual-agency-capitol`), no participant-level study. The line could say so.
- L894 concentration item: `baribi-bartov-2024-supersharers` (2020 election, 2,107 voters shared 80% of fake news in the panel) is held and not named; it shares an author with grinberg-2019 and points the same way.
- L686 cross-cutting exposure item (section 2, Suspected): `guess-2020-counter-attitudinal-backlash` (no backlash in three survey experiments) is held and bears loosely; it is not a feed study.
- Section 8: the ledger claim's institutional series (`gallup-2026-confidence-institutions`, `pew-2025-public-trust-government`, `valgardsson-2025-crisis-political-trust`, the last ending in 2019) are summarised through the claim and not named.

## Not re-opened

- Opened today (Crossref API): `https://api.crossref.org/works/10.1038/s41586-026-10098-2` (X feed study, no update notice); `https://api.crossref.org/works/10.1126/science.abp9364` (two corrections listed, 10.1126/science.adu8261 dated 2024-12-05 and 10.1126/science.aeh2575 dated 2026-03-19, as the review says); `https://api.crossref.org/works/10.1038/s41562-026-02588-0` (Salvi Author Correction).
- No other outside page was opened. All other checks are against the held notes. No 403 or bot check was met.
- Texts the review itself marks as unread stay unread: the sun-2023 BMJ correction; the text of the two Science errata to guess-2023; the Madigan letter and reply; the two Loomba errata; the boxell-2017 correction text; main-text effect sizes of brady-2026; gauthier Supplementary Table 2.16; the Nature Communications version of dahlke-2026; the full text of onursal-2026; the full texts of Crabtree 2026 and the Chenoweth 2026 reply.
- W51 for the 24 hypothesis files was checked through the table rows and the part-run bullets only. The hypothesis files are separate units.

## Outside finds (no note; never a fail)

Named by the review as outside the library and confirmed to have no note by DOI or arXiv grep: Fuller-Rowell 2025; Jarvis 2024; Chua and Tsiaplias 2024; Enriquez 2024; Oswald 2025; Hotham 2026; Ludwig 2025; Fujiwara, Muller and Schwarz; Arouch 2026; Cavanna 2023; Hasso 2022; Xiang 2026 (arXiv 2612.14298); Wang and Yang 2026; Cheng, Lin and Zhao 2025; Diel 2024 (10.1016/j.chbr.2024.100538, recorded inside two notes); Jovancevic 2026; Carter 2026; Swarbrick and Vuoskoski 2023; Ungar 2012 (AAAI Technical Report FS-12-06); Pierri 2022 (10.1038/s41598-022-10070-w); Zoizner 2025, Gilardi 2026 and Valenzuela 2026 (named in `hypothesis-ai-persuasion-attention-cap`); Komlos 2023 and Wippell and Towers 2024 (theme file). No new outside find was made in this part.

## Second look

Date: 2026-12-28. Agent: skeptic (second, did not audit this part). No repo file was edited. The auditor's record was checked against the files and pages named below, not taken as evidence.

| unit | auditor | ruling | firmness |
|---|---|---|---|
| `frontier/review.md` | fail (A firm, B JC) | confirmed-fail | firm (A firm confirmed; B JC confirmed) |

### Finding A: confirmed, firm (W48, W49)

Opened:

- `frontier/review.md` L860: the text is as the auditor quotes it ("three newer studies count later protest ... none of the five assigned tactics at random"). `grep siddiqui frontier/review.md`: 0 hits. L888 of the same file says the question is "tested so far only in Chile, Bangladesh and pooled other countries". The file contradicts itself.
- `library/frontier-2020s/siddiqui-2025-bangladesh-repression-backfire.md`: `verified: true`, `status: verified`, `verified_on: 2026-12-13`. Method: ACLED, 1 June to 5 August 2024, panel of 8 divisions by day; the outcome is a daily count of protest, riot and violent-demonstration events. Key findings: prior-day local deaths, coefficient 0.2221 (robust SE 0.0489), Section IV.B, Table II. Replication and critique: the death count covers all political-violence deaths, not only killings by the state.
- OpenAlex record W4415314392 (`https://api.openalex.org/works?search=...`, title search, opened today): same title, two authors, 2025, arXiv 2510.06264. The abstract reports a two-way fixed effects panel and a local backfire effect that was absent early and appeared around 16 July. Direction matches the note. The arXiv API returned HTTP 429 twice and was not re-opened; 0.2221 and "8 divisions" are read from the note only.
- `frontier/frontier-movements-and-mobilization.md` L200 lists four related tests by name (Chile, five countries, Bangladesh, 149 countries) plus the Gezi series. `frontier/hypothesis-police-force-next-week-turnout.md`, What is already tested: "Five studies with source notes bear on this claim" (the four and Gezi). `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md` cites the Bangladesh preprint and says of the Gezi study "It counts protest events, not violence".
- `frontier/frontier-crowd-safety-and-dynamics.md` L198 carries the same "Three newer studies count later protest" and has 0 links to the Bangladesh note or the Gezi note. The review's line copies this theme file, which is itself behind the library.
- Library grep for repression, crackdown, police force and state violence, crossed with protest outcomes in Key findings: 18 notes. No further held study models later protest after force beyond the four and the Gezi series.

Ruling: the count is wrong on a held, verified note, the review's own L888 and two sibling files say so, and "none of the five" enumerates the wrong set. This is a held study against the unit's own sentence. Firm.

Correction to the auditor's correction. "Four newer studies count later protest" would be off again. The held Gezi series (2018, newer than the two "older" studies) also counts protest events, and the hypothesis file's tally is five. The Bangladesh outcome includes riots and violent demonstrations, and its exposure is deaths from political violence, not force by police alone; both must show. Exact replacement for L860, from "where three newer studies" to "assigned tactics at random":

> where five held studies count later protest, not escalation at the policed event, and disagree. Four fit a model: more protest after force in Chile ([[castro-2022-deterrence-or-defiance]]); more protest and riot events in a division the day after deaths from political violence there, in Bangladesh in 2024, a preprint on 8 divisions whose death count is not limited to killings by the state ([[siddiqui-2025-bangladesh-repression-backfire]], Method; Key findings, Section IV.B, Table II; Replication and critique); more after mild and less after severe force in five countries ([[steinert-threlkeld-2021-state-protester-violence]]); and longer waits after arrests in 149 countries ([[onursal-2026-arrests-delay-protest]], abstract only). The fifth is a descriptive daily series from Gezi 2013 with no model, where crowd policing went with more protest and targeted arrests away from protest sites with less ([[demirel-pegg-2018-gezi-escalation]], Method, pp. 6-7; Key findings, pp. 12-15). Two older counted studies have violence or disorder as the outcome ([[pinckney-2016-nonviolent-discipline]], [[stott-2008-tackling-hooliganism]]), and none of the seven assigned tactics at random

Twin, to be fixed in the same commit or the review's "(searched: [[frontier-crowd-safety-and-dynamics]] ...)" pointer will not hold: `frontier/frontier-crowd-safety-and-dynamics.md` L198. Replace "Three newer studies count later protest, not violence, and they disagree." with "Four newer studies model later protest, not violence at the policed event, and they disagree." After the Chile sentence add: "In Bangladesh in 2024, across 8 divisions by day, more deaths from political violence in a division went with more protest and riot events there the next day; this is a preprint, and its death count is not limited to killings by the state ([[siddiqui-2025-bangladesh-repression-backfire]], Key findings, Section IV.B, Table II; Replication and critique)." After the 149-countries sentence add: "A descriptive daily series from Gezi 2013, with no model, splits by tool: crowd policing went with more protest, targeted arrests away from protest sites with less ([[demirel-pegg-2018-gezi-escalation]], Key findings, pp. 12-15)."

### Finding B: confirmed, JC (W50, W49)

Opened:

- `frontier/review.md` L868: as quoted. The body has no "centralis", "evenly connected", `almaatouq-2022` or `becker-2017` (grep: only L951, "evenly spread exchange"). So the review's own summary point 6 carries a condition that its Shown item drops.
- `library/bench/becker-2019-wisdom-partisan-crowds.md`: networks were "random and evenly connected"; Replication and critique names `becker-2017` (same lab), the pooled reanalysis `almaatouq-2022` and "No outside replication of this exact design was found".
- OpenAlex abstracts re-fetched today by DOI. 10.1073/pnas.1615978114 (Becker 2017): gains in decentralised networks; in centralised networks group estimates were more likely to increase in error. 10.1038/s41598-022-20551-7 (Almaatouq 2022): reanalysis of four data sets, 2,885 people; crowd accuracy depends on network centralisation together with the distribution of first estimates. 10.1073/pnas.1817195116 (Becker 2019): exchange in politically homogeneous networks raised accuracy. None retracted. All three notes match.
- `ledger/claims/exchange-after-first-estimates-helps.md`: the claim sentence is conditioned on "evenly connected networks or small-group discussion"; `almaatouq-2022-initial-estimates` is under `opposing`, `becker-2017` under `supporting`.
- `frontier/frontier-collective-intelligence-and-forecasting.md` L194 (the theme item the review summarises): carries `becker-2017` under Against, the limit "no outside replication of the exact design", and at L206 a Suspected bullet on `almaatouq-2022`.
- `library/bench/jayles-2017-social-information.md`: a lab design with averaged information from others; no network shape is varied.
- Absence line tried: library grep for Becker, 22 notes; none is an outside replication of the 2019 design.

Ruling: the defect is real. The becker-2019 note's own Replication and critique section holds two items the review omits, and the addendum's four-place search (point 3) exists to catch exactly this. It is not a minor: a dropped scope condition changes what the sentence claims. It is not firm: the direction is right for every design the item cites, the intro says the theme files hold the full limits, and the 2017 centralised result is a hedged tendency read from an abstract. JC stands.

Correction to the auditor's correction. The heading "in evenly connected networks" does not fit the Jayles design, which has no network. Use the review's own L951 wording. "Not independent of them" had no referent. Exact replacement for the first three sentences of the L868 item (up to "Ledger:"):

> **Seeing peers' averaged answers after a private first estimate lowers the error of the crowd mean when influence is spread evenly.** By 35% on average in all 24 networks of one preregistered experiment, all evenly connected ([[becker-2019-wisdom-partisan-crowds]], Method and Key findings); an unrelated lab agrees ([[jayles-2017-social-information]]). Against: in one study of 144 people, exchange narrowed the answers with no gain in collective error, a reading a published reply disputes ([[lorenz-2011-social-influence-wisdom]], [[farrell-2011-social-influence-letter]]); in an earlier study from the 2019 lab, centralised networks tended to raise error where decentralised ones lowered it ([[becker-2017-network-dynamics-wisdom]], Key findings, abstract only); and a pooled reanalysis of four data sets, 2,885 people, three of them the 2011, 2017 and 2019 experiments named here, so not independent of them, finds that the result depends on network centralisation together with how first estimates are spread ([[almaatouq-2022-initial-estimates]], Method and Key findings). Limit: no outside replication of the exact 2019 design (searched: [[becker-2019-wisdom-partisan-crowds]], Replication and critique; [[frontier-collective-intelligence-and-forecasting]], Shown, first item).

The rest of the item (the Ledger sentence) stays.

### The auditor's minor points and advisories

Not re-ruled: the task lists two findings. One note for the fixer: the three search-record counts (L717, L827, L946) are dated records of past greps, so add today's count beside them, do not overwrite the dated one.

### Not re-opened

- `export.arxiv.org/api/query?id_list=2510.06264`: HTTP 429 ("Rate exceeded") twice; not retried further and the PDF was not fetched. The Bangladesh coefficient and the count of divisions rest on the held note.
- Full texts of Becker 2017, Almaatouq 2022 and Becker 2019 were not opened; abstracts only.
