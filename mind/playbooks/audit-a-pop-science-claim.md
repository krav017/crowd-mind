---
id: audit-a-pop-science-claim
type: playbook
title: "Audit a pop-science claim about crowds"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: three Checks bullets added, nothing else in the body. Each bullet compared with tools/README.md and with the --help of tools/twins.py (--slug: every statement that cites the slug or sits in its note), tools/absence_check.py (--report PATH; pairs untested, unknown and no-study lines with studies the repository records) and tools/wording_check.py (--offline, --cross, --paths; shortest run reported 7). Commands and descriptions match. No grade, number or source statement changed. validate.py: no grade-label warning. wording_check --offline --cross --paths mind/playbooks: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "All 18 grades beside links opened and matched (debunking and dense-crowds-move-collectively-without-intent solid; the-38-genovese-witnesses, backfire-effect, le-bon-group-mind, the-group-mind and war-of-the-worlds-mass-panic dead; the rest contested)."
    - "The working prior was counted in ledger/claims: 51 contested, 14 dead, 9 solid, 6 hypothesis. Le Bon is treated as history and graded dead. The worked example refuses to promote the debunk and keeps both halves at contested."
    - "Grading rule in step 12 equals the rule in CLAUDE.md. No number in the file beyond that rule. Six sections present with content; steps are concrete and ordered. No buy or sell instruction."
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'tools/README.md; python3 tools/twins.py --help.'
  changes:
  - 'tools: Checks, three bullets added naming tools/twins.py, tools/absence_check.py and tools/wording_check.py once each, with what each one does. No step or grade changed.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
r6_p8: {date: 2026-12-27, changed: "Worked example, step 12: the verdict on the strong form now says what the held sources on each side do and do not show, with its search, and names the one held study that lists panic among the causes of a crush. Step 13: the wished-for dataset is worded as the ledger claim words it, and the one held coding of incident footage is named with its counts and its limit (per video, no panic or helping code). Working prior recounted in ledger/claims: 57 contested, 14 dead, 7 solid, 6 hypothesis; wording holds. The three tool commands in Checks re-run with --help; they hold. No grade label changed."}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read with work/r6-mind-d.md; steps 12 and 13 of the worked example changed, whole body re-read. Step 12 against the claim mass-panic-in-disasters-is-rare as it stands today (no source gives a frequency of panic; supporting lines; the two shipwreck studies count who lived; the conceptual paper on bank runs and hoarding) and against the liang-2024 note (panic inferred from calls to the police, one crush; the claim crowd-crushes-come-from-density-not-panic words it the same way). The absence line on panic flight tried: 43 held notes with panic, stampede, escape, evacuation, crush or flight in the title read at the thesis, none has panic flight as the common response to physical danger. Step 13 against the claim (What would change the grade; follow-up search) and the van-der-wal-2021 note: 126 videos, 107 incidents, running by at least one person in 48%, delay in 35%, per video, no panic or helping code. M1 observation on step 13: cured. One wording fix in place: the file said one coding of footage is held; a second video database is held (bernardini-2021-terrorist-acts-videos, abstract only, no rates), so the line now says the nearest held coding, as the claim does. All 21 linked files exist and every grade label equals today's grade; working prior recounted, 57 contested, 14 dead, 7 solid, 6 hypothesis. Unchanged glosses re-read in automatic-obedience, obedience-to-authority, panic-myth, collective-resilience, backfire-effect and debunking. The three tool commands checked with --help. No contradiction with the synthesis as signed. carryback at 3: one candidate, no bearing. wording_check --offline --cross: 0 prose hits. validate.py: 0 errors.", verdict: minor}
---
# Audit a pop-science claim about crowds

## When to use

Use this when a book, talk, article or colleague states a confident fact about how crowds behave, and you are about to rely on it.

Working prior from the verified ledger: most graded claims are `contested`. `solid` claims are a small minority, and `dead` claims outnumber them. Fame tells you little.

## Inputs needed

- The claim in the exact words used.
- The source given for it, if any.
- Access to the repository ledger, map and library.
- Web access to Crossref, OpenAlex, PubMed or the publisher page.

## Steps

1. **Write the claim as one testable sentence.** Strip the story. "Crowds are irrational" becomes "people in crowds act against their own stated goals more than people alone".
2. **Split it into halves.** Many ledger claims hold in a weak form and fail in the strong form. Mark the words that carry the strong form: "always", "automatically", "reliably", "most".
3. **Check the ledger and the map first.** If the claim or its card is graded, read the reasons. For classic crowd theory start at [[what-died-and-why]] (`contested`).
4. **Trace the claim to a primary source.** Follow citations back to a study, a dataset or an archive. A trail that ends nowhere is grounds for `dead`.
5. **Open the primary source.** Read at least the abstract and the method. Record the URL opened.
6. **Compare the claim with the finding.** List what the retelling changed: the population, the size, the conditions, the direction.
7. **Classify the design.** Anecdote, case study, lab experiment, field experiment, observational data or model. See [[evidence-literacy]].
8. **Search for replications.** Look for direct replications, large preregistered studies and meta-analyses. The same lab repeating itself is not independent.
9. **Search for the case against.** Search the study name with "replication", "critique", "reanalysis", "retraction" and "archive".
10. **Check the story's facts.** If the claim rests on a famous event, look for archival or historical work on that event.
11. **List rival explanations.** At minimum: independent people responding to the same signal, and selection instead of influence. See [[04-rival-explanations]].
12. **Assign the grade by rule, per half.** `solid` needs two verified independent sources, one of them a replication, meta-analysis or large preregistered study. One famous study is `contested` at best. Failed replication, archival refutation or no traceable source is `dead`.
13. **Write what would change the grade.** Pass the result to the skeptic for the ledger.

## Checks

- You opened the primary source yourself, and the URL is recorded.
- The one-sentence claim and the source's actual finding are written side by side.
- A search for failed replications and critiques was run, and its terms are noted.
- The grade follows the rule, not the fame of the author.
- Every number you repeat appears on a page you opened.
- Before changing what the repository says about a source, `python3 tools/twins.py --slug <source-slug>` was run. It lists every statement tied to that source, so the fix reaches each copy.
- Before writing "no replication", "untested" or "no study", `python3 tools/absence_check.py --report <path>` was run. It pairs each such line with studies the repository already records.
- Before handing the text over, `python3 tools/wording_check.py --offline --cross --paths <folder>` was run. It flags any run of seven or more words shared with a source.

## Common errors

- **Treating "the behaviour replicates" as "the explanation holds".** In [[obedience-to-authority]] (`contested`) the behaviour has partial replications, while the ledger claim [[automatic-obedience]] is `contested` because "automatically" has no support.
- **Promoting the debunk.** A dead myth does not make its opposite `solid`. See [[what-died-and-why]].
- **Splitting the difference.** If the archive refutes the story, the story is `dead`, even when a weaker neighbouring claim survives. [[the-38-genovese-witnesses]] is `dead`; [[bystander-apathy]] is `contested`. Grade them separately.
- **Believing the correction backfires.** The ledger grades [[backfire-effect]] as `dead`, and [[debunking]] is `solid` for direction only: corrections move belief toward the facts, and the gain often fades.
- **Ignoring your own liking.** Claims you find flattering need the audit most. See [[07-failure-modes]].

## Worked example

Claim heard in a workshop: "When disaster strikes, crowds panic and trample each other. That is human nature."

Step 1: testable form: "In emergencies, most people in crowds respond with uncontrolled, selfish flight." Step 2: two halves. One is about conduct: panic is the usual response. One is about cause: crush deaths come from panic.

Step 3: the ledger grades [[mass-panic-in-disasters-is-rare]] as `contested`. Many independent lines agree, but none is a replication, a meta-analysis or a large preregistered study. The card [[panic-myth]] is `contested`. The ledger grades [[crowd-crushes-come-from-density-not-panic]] as `contested`, and the card [[crowd-crush]] is `contested`.

Step 4: the workshop slide cites no study. The idea traces to classic crowd theory. [[le-bon-group-mind]] and the ledger claim [[the-group-mind]] are `dead`.

Step 9: the fair counter-evidence is real. Per [[panic-myth]], panic has no agreed definition, so "rare" is hard to test. Flight occurs when escape routes seem to be closing. Per [[collective-resilience]] (`contested`), shipwreck survival records sit badly with general cooperation. Step 10: one famous panic story fails in the archive. [[war-of-the-worlds-mass-panic]] is `dead`.

Step 11: rivals for an apparent stampede: people independently reacting to the same alarm, and physical pressure at high density that no individual chose. The second is covered by the `solid` ledger claim [[dense-crowds-move-collectively-without-intent]].

Step 12: two halves, two verdicts. "Panic is the usual response": the slide's trail ends at classic theory. No held note has panic flight as the common response to physical danger (searched: library/ on 2026-12-27 for panic and stampede; the thesis of each of the 112 notes returned was read). The claim file says none of its sources gives a frequency of panic. Its supporting case studies, interviews and reviews lean against the slide. Its opposing sources do not show the slide's claim either: the shipwreck studies count who lived, not what people did, and one conceptual paper defends the word for bank runs and hoarding without a case count. The ledger does not grade this strong form as `dead`, so the audit does not either. It holds the opposite claim at `contested`. "Crush deaths come from panic": the evidence points to density and design, also at `contested`. One held study does name escalating panic among the causes of a single crush, inferred from emergency calls to the police ([[liang-2024-seoul-crowd-crush]]).

Step 13: the conduct grade would rise with a dataset of many events, taken from video or official records, that sets its definition of panic flight in advance and codes behaviour per person. The nearest held coding of footage falls short of that. [[van-der-wal-2021-incident-videos]] coded 126 public videos of 107 incidents: at least one person ran in 48% of the videos, and most people in view were slow to leave in 35%. The count is per video, with no code for panic and none for helping, so it gives no panic rate.
