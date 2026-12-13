# Decisions

Every judgment call, dated, newest last.

| date | decision | reason |
|---|---|---|
| 2026-12-13 | All work is committed to `main`. No feature branches. | Owner instruction for this build. |
| 2026-12-13 | `.claude/agents/` and `.claude/commands/` have no README.md. | Claude Code would load a README there as an agent or a command. Their purpose is stated in `CLAUDE.md`. |
| 2026-12-13 | Templates live in `CLAUDE.md` and the folder READMEs, not in a `templates/` folder. | The brief fixes the tree exactly. |
| 2026-12-13 | Source notes carry extra fields: `verified_via`, `verified_on`, `unverified_reason`, `evidence_type`, `independence_group`. Cards and cases carry `title`. Cases carry `domain`, `event_date`, `mechanisms`, `sources`. | The validator needs them to enforce "opened, not remembered", source independence, and mechanism links. |
| 2026-12-13 | "Independent sources" is enforced as: different first author, unless `independence_group` says otherwise. The skeptic applies the stricter human test (different lab, different data). | A machine-checkable floor. |
| 2026-12-13 | A `solid` grade needs one supporting source with `evidence_type` of replication, meta-analysis or large-preregistered. The validator enforces it. | Section 7 of the brief. |
| 2026-12-13 | Core-50 entries that pair two works get one note per work. The core-50 folder therefore holds more than 50 notes. | One source note per work. |
| 2026-12-13 | Sources are verified through Crossref, OpenAlex, PubMed, arXiv, Open Library and publisher pages. `doi.org` returns 403 to scripts in this environment. | The API record is the same registry record. |
| 2026-12-13 | Shared tool helpers live in `tools/validate.py`; other tools import from it. | The brief lists exactly three tools. |
| 2026-12-13 | Claims are written by the skeptic and verified by the librarian. | Two-key rule: the skeptic cannot sign its own work. |
| 2026-12-13 | The ledger holds 66 claims: the 40 seed claims plus 26 added from the literature (for example backfire effect, weak ties, echo chambers, limits to arbitrage, crowd crush causes). | The definition of done needs 60 graded claims; the seeds give 40. |
| 2026-12-13 | "Behavioural priming, ego depletion, power posing" is split into three claims. | Each has its own replication record. |
| 2026-12-13 | Sources added for the ledger go to `library/frontier-2020s/` when published in 2020 or later, otherwise to `library/bench/`. | One rule for where a note lives. |
| 2026-12-13 | Parallel agents never edit `ledger/changelog.md`; the orchestrator writes it from their reports. | Avoids lost updates. |
| 2026-12-13 | `mind/` v1 names mechanisms in plain text without wikilinks. Links are added when cards exist (phase 3 gate rewrite). | A link to a missing card fails the validator. |
| 2026-12-13 | The map is planned as 136 cards in 42 sub-branches, above the 80 minimum. | Every leaf in section 3 of the brief gets its own card. |
| 2026-12-13 | Card slugs that would collide with a claim slug get a suffix: `spiral-of-silence-model`, `identity-leadership-model`, `loss-aversion-model`, `social-media-induced-illness`. | Slugs are unique across the repo. |
| 2026-12-13 | Claims downgraded from solid keep the lower grade. Where the evidence supports a narrower statement under the solid rule, the narrow statement becomes a new claim linked to its parent. | The lower grade stands until new sources are added; a compound seed claim should not hide a solid core. |
| 2026-12-13 | One red-team pass covers gates 1, 2 and 3 together: a seeded 20% sample of all verified source notes, claims and cards. | Library, ledger and map finished within hours of each other; one sample over all three is the same audit. |
| 2026-12-13 | Phase 6 (simulations, methods, forecast machinery) runs while the phase 3 red-team is in flight. | It is independent of the map; the brief asks for parallel work where work is independent. |
| 2026-12-13 | Added tools/score_forecasts.py and simulations/forecast_scoring/ tests, beyond the three tools in the brief's tree. | Phase 6 requires a scoring script with tests. |
| 2026-12-13 | Phase 4 cases: physical: St Pauls 1980, London 2011, Hillsborough 1989, The Who Cincinnati 1979, Love Parade 2010, Astroworld 2021, Mina 2015, Itaewon 2022, London bombings 2005, World Trade Center evacuation 2001. Markets: tulip mania 1637, South Sea 1720, 1929, dot-com 2000, housing 2008, SVB 2023, bitcoin 2017, crypto 2021, GameStop 2021, Flash Crash 2010. Digital: War of the Worlds 1938, Facebook emotional contagion 2014, Kony 2012, Ice Bucket Challenge 2014, Sacco pile-on 2013, TikTok tics 2021, QAnon, COVID infodemic 2020, IRA troll farm 2016, Meta 2020 election studies. Movements: Freedom Summer 1964, Leipzig 1989, Tahrir 2011, Occupy 2011, Tea Party 2009, Gezi 2013, gilets jaunes 2018, Hong Kong 2019, Black Lives Matter 2020, Capitol 6 January 2021. | Covers every required case and each domain's main mechanisms. |
| 2026-12-13 | Phase 4 starts while the gate 3 red-team is still running. | Cards are already two-key verified; red-team fixes are in place and do not change slugs. |
| 2026-12-13 | Phase 4 reopen means: re-audit all 32 unsampled cases from scratch with the stricter red-team brief, then draw a second sample of 8 with a new seed (20261214) from all 40. Gate closes only on 0 fails in that sample. | The protocol says the whole phase reopens but not how. The first-pass skeptic missed attribution and omitted-counter-evidence errors, so every case gets the stricter check. |
| 2026-12-13 | Phases 5 and 7 run while phase 4 is reopened. | Their files link cases by slug; re-audit fixes are in place and do not rename files. The phase 7 gate is checked again after gate 4 closes. |
