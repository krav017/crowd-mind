# O3 apply: bubbles, analyst (owner part)

Date: 2026-12-27. Worklist: `work/o3-impact-bubbles.md`. New note: `library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md` (verified, abstract only).

## Pages opened today

- `https://api.openalex.org/works/doi:10.3386/w34903`: the 2026 abstract. It matches the note sentence by sentence. It names no episode, gives no count, rate, trading volume, session, loan total, margin call, trigger, seller, motive, forecast, Nasdaq level, offering count or failure count.
- `https://econpapers.repec.org/article/eeejfinec/v_3a131_3ay_3a2019_3ai_3a1_3ap_3a20-43.htm` and `https://api.openalex.org/works/doi:10.3386/w23191`: the 2019 industry study, journal abstract and working-paper abstract. Neither gives any of the 1929 facts in the four wide lists. Turnover is named there as a trait of run-ups in general, not as a 1929 trading volume.
- `https://api.openalex.org/works/doi:10.3386/w21693`: the 2015 abstract (about 10% of doublings given back; unchanged in my files).

Full text of the 2026 paper: not opened, not tried again (the note records a 403 at NBER and SSRN).

## Changed files

All three: `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, one `o3_p8` record. Grade labels untouched.

### cases/markets/wall-street-crash-1929.md

- `sources`: `goetzmann-2026-bubbles-booms-crashes` added.
- Rival 4 (line 107). The unlinked sentence about "a 2026 paper, recorded in both notes" is replaced by a passage written from the note (Method, Key findings, Replication and critique) and the abstract: working paper, not peer reviewed, abstract only; United States shares 1792 to 2024, whole market and industry portfolios; a bubble needs a large boom and then a crash that takes back the gains; such bubbles extremely rare; the 2019 findings repeated on industry data from 1871 to 1938, "which they call out of sample", without saying which findings; booms no reliable predictor of crashes, only of higher volatility, large rises and large falls both more likely. Located citation `([[goetzmann-2026-bubbles-booms-crashes]], abstract)`. Then: same first author as the world count, so one source; neither confirms nor refutes the 2019 crash-probability finding; the abstract gives no count or rate and names no single boom or crash, so it carries no verdict on 1929, with `(searched: [[goetzmann-2026-bubbles-booms-crashes]], abstract)`. The case does not say whether the paper counts 1929 as a bubble.
- Four wide `searched:` lists (lines 65, 69, 91, 121): each gains `[[goetzmann-2026-bubbles-booms-crashes]], abstract` and `[[greenwood-2019-bubbles-for-fama]], abstract` (the side finding). Both abstracts were opened by me today; the four absence claims hold with them added.
- Lesson 5 (line 130) and `## Sources` (line 142): the second count is named next to the 2015 one, as the same first author's United States count, abstract only.
- Not changed: the narrow lists at the essay-only and 1929-paper-only claims.

### cases/markets/dot-com-bubble-2000.md

- `sources`: note added.
- What was foreseeable, third bullet (line 120). "Its library note records a 2026 working paper" is gone. The 2019 study now carries a located citation (`abstract`). The 2026 paper is cited at `abstract` with both statements, "without saying which findings", the weight sentence, and an absence line with its `searched:` list (how the two fit together; no count or rate). "That study was published later" now covers both papers: neither existed in 2000.
- Wide `searched:` list (line 67): gains `[[goetzmann-2026-bubbles-booms-crashes]], abstract`. The absence claim holds.
- `## Sources` (line 146): one line for the note.
- Not changed: the trigger list at line 125 (its own short list, as the impact file says).

### applications/trading/crowd-patterns-in-markets.md

- Row t01-r01 (line 79), Move cell. "That note also records a 2026 working paper" is gone. The row now gives, linked to the note: the same first author's United States count (definition of a bubble, extremely rare, no rate read, one unit with the 2015 count), then the test of the 2019 study with both halves and "without saying which findings", then "neither confirms nor refutes the industry crash result".
- Same row, How it fails cell: for a share-price boom on its own, the 2026 abstract says a large fall and a further large rise both become more likely, and the boom alone does not say which. A statement about probabilities; no buy, sell, hold, short, size or timing word.
- Row checked against the card `minsky-kindleberger-anatomy` as it stands today (Boundary conditions, Best counter-evidence, How to use it: all three now link the note and say the same things). Labels stay `contested` for card and claim.
- Line 150 (the claim's one-line summary): unchanged, as ruled.
- One `o3_p8` record for the file, `rows: [t01-r01]`.

## Bullets declined

None. Every bullet for my three files was applied. One wording point where I followed the note over the earlier text: the dot-com line used to say the 2026 paper repeats the findings "on data from outside the sample". The 1871 to 1938 data overlap the 2019 sample's first years (1926 to 1938), and the note says the abstract does not settle the overlap. Both cases now say "which they call out of sample".

## Absence and thinness lines tried (step 7)

- "One outside team has tested" the 2019 study (both cases, the manual): library grep for the slug, the title and "replic / out of sample / test" next to it. Only `goetzmann-2026-bubbles-booms-crashes` is such a test. Holds.
- 1929 wide lists: library grep for 1929, brokers' loans and margin call. Every held note with 1929 facts is already in the case's `sources`. Holds.
- Dot-com wide list: library grep for Nasdaq. The six notes that name it are all in `sources` and in the list. Holds.
- No "no note / outside find / without weight / not in the library" line about any of the 14 papers remains in the three files (grep).

## Advisory, not changed

- `cases/markets/wall-street-crash-1929.md`: `bree-2013-lppl-testing` and `chang-2006-bayesian-log-periodic` are in `sources` and in none of the four wide lists. They are tests on the Hang Seng index and on 1987, and the case already says neither covers 1929, so I did not add them. If the second key reads rule 9 strictly, they can join as `abstract`.

## Twins in other owners' files

Already routed in `work/r6-o3-leads.md`; read again today and still as described.

- `synthesis/unified-model.md:147`: gives the 2019 industry crash result with no word on the outside test. Needs [[goetzmann-2026-bubbles-booms-crashes]] with both halves, abstract only.
- `synthesis/unified-model.md:204`: "Most national-market booms do not crash" now has a second count by the same first author (United States, 1792 to 2024, abstract only); one unit.
- `mind/07-failure-modes.md:44`: "The count behind that line is of national markets" is stale, since the card now also links the United States count; "itself disputed" can cite the note with both halves.
- `mind/playbooks/detect-a-late-stage-mania.md:51` and `:81`: same two points; the worked example must not treat the in-sample objection as answered.
- `exams/exam-predict-and-forecast.md:151`: the base-rate sentence lacks the unresolved outside test.

New lead for the librarian (not a fix I can make):

- `library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md:57`: the "one tension" paragraph covers only the crash half. The 2019 journal abstract (EconPapers, opened today) says a run-up predicts a crash "but not" a further boom, and the held 2019 note records this ("and not of a further boom"). The 2026 abstract says large gains become more likely too. That is a second open tension between the two abstracts; the 2026 note does not state it.

## Changelog rows owed

None. No claim file is mine and no grade moved.

## Validator

`python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s), 394 warning(s)`. The warnings on my files are the expected "verified file links a draft" lines until the second key signs. `wording_check.py --offline --cross --paths`: 0 prose hits in each of the three files (one 8-token run against the 2026 abstract was reworded in the 1929 case and in the manual row).
