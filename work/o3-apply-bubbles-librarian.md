# O3 apply: bubbles, librarian (owner part)

Date: 2026-12-27. Worklist: `work/o3-impact-bubbles.md`. New note: `library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md`.

Source opened today for every sentence written: `https://api.openalex.org/works/doi:10.3386/w34903` (record: report, 2026, three authors, `is_retracted` false, 0 citing works; abstract read whole). Each sentence was written from the note and compared with that abstract. No number was added: the abstract holds none beyond the years.

## Changed (5 files, all now `status: draft`, `reviewer_agent:` empty, `last_checked: 2026-12-27`, one `o3_p8` record each)

### library/bench/greenwood-2019-bubbles-for-fama.md
- Replication and critique, last bullet (impact L50, librarian lead 2). The inline record, the OpenAlex address, "on the NBER page", the 403 remark and "it has no note here" are gone. The bullet is now a link to [[goetzmann-2026-bubbles-booms-crashes]].
- Kept: carried on to 2024; tested on 1871 to 1938 industry data; both halves (findings repeated out of sample; booms no reliable sign of a crash, higher volatility with big gains and big losses both likelier); which findings not stated; how the two fit not stated; neither a confirmation nor a refutation of the crash-probability finding; no shared author.
- Added from the note: not peer reviewed and abstract only (Method, Record); no number read (Key findings, last bullet); the years to 2024 lengthen the 2019 window, only the 1871 to 1938 data are a new sample (Method, Independence).
- L49 "One outside team has tested the industry analysis on new data" stays. Tried by grep over `library/` for the slug and "Greenwood": the only other note that restates the 2019 result is delong-1990, which does not test it.

### library/bench/goetzmann-2015-bubble-investing.md
- Replication and critique, "Skeptic addition" bullet (impact L49, librarian lead 2). Inline record, address and "with the NBER page" are gone; the bullet links the note.
- Kept: United States, 1792 to 2024; bubbles extremely rare; booms no reliable predictor; the repeat of the 2019 industry findings on 1871 to 1938 data; which findings not stated; does not close the gap with greenwood-2019; same first author, not independent.
- Added from the note (the impact file's "may add"): whole market and industry portfolios (Method); the definition of a bubble (Method); the volatility finding in both directions (Key findings); no count or probability read; "one unit" (Method, Independence).
- L47 "No paper that reconciles the two was opened" stays: the 2026 abstract does not reconcile them, and the new bullet says so.
- Wording: one 8-token run shared with the abstract (the definition) was found by `wording_check` and reworded.

### library/frontier-2020s/greenwood-2022-predictable-financial-crises.md
- Replication and critique, greenwood-2019 bullet (impact L52, librarian lead 2). Inline record, address and "on the NBER page" are gone; the sentence links the note.
- Kept: extension through 2024, test on 1871 to 1938 data, both halves, how the two fit not explained, scope line (equity run-ups, not credit), "No independent out-of-sample test of this paper was opened".
- Added from the note: the abstract does not name the repeated findings; volatility rises in both directions; abstract only.
- Absence line tried: grep over `library/` for the slug, "credit boom", "financial cris" and "out of sample". The notes that cite this paper (minsky-1986, schularick-2012, gorton-2020) describe or qualify it; none tests it out of sample. The line holds.

### library/bench/fama-2014-two-pillars.md
- Replication and critique (impact L47 to L50): one bullet added after the greenwood-2019 bullet. It says the one outside test of the 2019 rejection is open, links [[goetzmann-2026-bubbles-booms-crashes]], and gives both halves (2019 industry findings repeated on 1871 to 1938 data, which findings not stated; booms no reliable predictor of crashes, higher volatility both ways). Abstract only; no number read.
- Beyond the bullet, two things from held notes, because the note's own claim is Fama's and both bear on it: the rarity finding with its definition (2026 note, Key findings and Method), and one clause linking [[goetzmann-2015-bubble-investing]] (its Key findings: a boom raises the chance of a crash only a little; its Replication section says it supports Fama's caution). The fama note did not name the 2015 count before. The two Goetzmann notes are stated as one unit. If the second key finds this over-corrected, the clause after "No number was read." can go without loss to the bullet the impact file asked for.
- Wording: the same 8-token run was reworded here.

### library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md (done last)
- Impact L67 (Replication and critique): "three notes name it, all as an outside find" replaced. It now says no held note answers or criticises the paper, and names the four held notes that link it (greenwood-2019, goetzmann-2015, greenwood-2022, fama-2014), by library grep today. All four are my files and were changed first, so the line is true as written.
- Impact L73 (What it changes in the map): the cards line no longer says the cards lack a link or that two of them say the paper has no note. It now says each card sets the paper beside the 2019 study. That wording is true before and after the theorist's edit, which was not yet in the tree when I wrote it.
- Impact L72: stays, as ruled.
- Impact L78 and L80 ("Cards that depend on it"): **left untouched**, as the task message says. See "Owed by the orchestrator".
- No statement about the paper changed. The `skeptic_o3` record is kept.

## Unchanged
None. All five files in the task message changed.

## Declined
- goetzmann-2026 L78 ("None yet") and L80 ("Files that name the study without a link to this note"): not applied. Reason: the task message reserves the "Cards that depend on it" section for the orchestrator's generated list.
- No bullet was wrong against the note.

## Owed by the orchestrator
- `library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md`, "Cards that depend on it" (L79 and L81 after my edit): stale now. L81 still lists greenwood-2019, greenwood-2022 and goetzmann-2015 as naming the study without a link; all three link it since today, and fama-2014 links it too. Until the generated list replaces these two lines, the section disagrees with the Replication line above it.
- The "Cards that depend on it" lines of the four held notes were not touched. greenwood-2019, goetzmann-2015, greenwood-2022 and fama-2014 are each cited by the new note; fama-2014 is now also cited from nothing new in the map, and goetzmann-2015 is newly cited by fama-2014 (library-to-library links are not in those lists today).

## Twins seen in other owners' files (not edited)
All were still unlinked when I finished (grep for the slug: 0 hits in each file).

- `map/3-emotion-identity/collective-emotion/collective-euphoria.md:51`: says the 2026 paper is "without a note of its own". The note exists: link [[goetzmann-2026-bubbles-booms-crashes]].
- `map/3-emotion-identity/collective-emotion/collective-euphoria.md:73`: gives one half of the abstract (higher volatility, no reliable sign of a crash). The same abstract says the 2019 industry findings were repeated on 1871 to 1938 data, without saying which.
- `map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md:60`: "no source note yet" is false; "those findings" must not be read as naming which findings were repeated.
- `map/6-markets/mania-anatomy/market-reflexivity.md:62`: names the paper without a link; the abstract does not say which findings were repeated.
- `map/6-markets/retail-era/crypto-cycles.md:71`: "logged in that note" goes; the 2026 paper is on United States shares, so none of the three papers there is a crypto study.
- `cases/markets/dot-com-bubble-2000.md:119`: "Its library note records a 2026 working paper" needs the located citation `([[goetzmann-2026-bubbles-booms-crashes]], abstract)`.
- `cases/markets/wall-street-crash-1929.md:106`: "recorded in both notes" needs the located citation; the abstract names no episode, so nothing may be said about 1929 itself.
- `applications/trading/crowd-patterns-in-markets.md:78`: row t01-r01 names the paper without a link and without "which findings not stated".
- `synthesis/unified-model.md:147`: gives the 2019 crash result with no word on the outside test (abstract only, both halves).
- `synthesis/unified-model.md:204`: "Most national-market booms do not crash" now rests on two counts by one first author (national markets 2015; United States 1792 to 2024, abstract only): one unit.
- `mind/07-failure-modes.md:44`: "The count behind that line is of national markets" is thinner than the library; "a result that is itself disputed" can cite the note with both halves.
- `mind/playbooks/detect-a-late-stage-mania.md:51` and `:81`: same two points; the 1871 to 1938 test excludes 1998 to 2000, but the abstract does not say which findings held there, so the worked example's objection is not answered.
- `exams/exam-predict-and-forecast.md:151`: the base-rate sentence gives the 2015 count and the 2019 result without the unresolved outside test.

The claim `ledger/claims/bubbles-are-identifiable-in-advance.md` already links the note (opposing list, body L35, L43, L45, L51) and agrees with the four library notes on weight: one unit with goetzmann-2015, abstract only, both halves.

## Changelog rows owed
None. No claim is mine and no grade moved.

## Advisories (not changed, outside the worklist)
- `library/bench/goetzmann-2015-bubble-investing.md` Method: "A journal version may exist; it was not looked up." This thin line was not on the worklist and I did not look the version up today. It is a candidate for the next library pass.
- `library/bench/delong-1990-positive-feedback-trading.md:40` restates the 2019 crash finding without the outside test. The impact file rules it not affected; I agree and did not touch it.

## Checks
- `python3 tools/wording_check.py --offline --cross --paths <file>` on each of the five files: 0 prose hits, 0 long quotes (after the two rewordings above).
- Frontmatter of the five files parses as YAML; no duplicated key.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: 6 errors at the last run, none in my files. Three are in `work/r6-o3-leads.md` and three in `ledger/claims/ego-depletion.md`, all the same broken link `[[mental-effort-lowers-later-self-control]]` (another topic's files, edited by other agents while I worked; the linked claim was not yet in the tree). Warnings of the kind "verified file links ... whose status is draft" for my four held notes are expected until the second key signs.
- Not run: `tools/build_index.py`, git writes.
