# Phase 8, step 4: the synthesis (theorist)

Read `CLAUDE.md`, `HANDOFF.md` section 6 and W22, W27, W30, W49, W55, `frontier/review.md`, `mind/00-identity.md` to `mind/08-ethics-line.md`, `ledger/LEDGER.md`, `cases/CASES.md` and `INDEX.md`. You do not run git. Use today's date.

You write `synthesis/unified-model.md` (frontmatter: `type: note`, `id: unified-model`, `author_agent: theorist`, `status: draft`). This is the main deliverable of the whole repository.

## The reader

Someone who wants to understand, predict and act on crowds, and who has not read the repo. After this one file they can: name the mechanism behind a crowd event and its two strongest rivals; say what to measure to forecast the next move; design an honest intervention and say how it fails. Write it for that reader, not for a reviewer.

## Hard rules

1. Build only from cards with `status: verified`. Every causal link in the model cites its `[[card-slug]]` with the card's grade right beside it, in the form `[[slug]] (contested)`. Take each grade from the card's frontmatter as it stands today; the validator warns when a label beside a link differs from the linked file's grade. Where a ledger claim covers the link, cite the claim too with its grade.
2. A link is only as strong as its grade. Say `solid` things flatly. Say `contested` things with the limit that makes them contested, in one clause. Never use a `dead` claim as a mechanism; the dead claims get their own section, as traps. A `hypothesis` is named as a guess with its proposed test.
3. Every number comes from a verified library note, cited `[[source-slug]]`, and is written from the note, not from another file's paraphrase (W55). No number, no effect size and no date from memory. Fewer numbers, each one located, beats many.
4. No new sources, no new library notes, no new cards. If the model needs a link the map does not hold, say so in the "Weakest points" section as a gap.
5. For each link name at least one case in `cases/` that tests it (`[[case-slug]]`), and say in a clause what the case showed: supported, mixed, or against. Use only cases whose `mechanisms` list or body names that card.
6. Frontier: use `frontier/review.md`'s three bins as they stand: Shown, Suspected, Unknown. Do not promote anything.
7. Ethics and scope: honest persuasion only (CLAUDE.md rule 6); market material describes mechanisms and probabilities, never an instruction to buy or sell (rule 7).
8. Plain writing: short sentences, concrete nouns, numbers with units. English only. No run of 7 or more words from any source. No filler, no hedging beyond the grade.
9. Length: about ten pages, 4,500 to 6,500 words. Dense. Tables where a table is clearer.

## Shape (adapt it where the evidence forces a better one; keep every part)

1. **The model in one page.** The whole causal chain in about 12 numbered sentences, each with its card links and grades. A reader who stops here still has the model.
2. **The chain, link by link.** Suggested links; merge or split them as the verified cards require:
   - Who "we" are: shared identity and self-categorisation turn an aggregate into a crowd.
   - What "we" think others think and do: perceived norms, pluralistic ignorance, social proof.
   - How one person updates: informational and normative influence, heuristics under uncertainty, preference falsification.
   - Thresholds and heterogeneity: who moves first, who moves last, why the same average gives different outcomes.
   - Network structure: simple against complex contagion, clustering, hubs, bridges, the limits of "influencers".
   - Emotion and arousal: what spreads, how far the evidence goes.
   - Amplifiers by setting: feeds and ranking; market microstructure, leverage and flows; physical density and flow.
   - Feedback: prices, counts and coverage that feed back into belief (reflexivity, cascades, runs).
   - Organisation and leadership: movements, entrepreneurs of identity, resources, repression and backfire.
   - How authorities and out-groups respond: legitimacy, policing, escalation.
   - How it ends: saturation, exhaustion, coordination failure, the last buyer, the dispersal.
   For each link give: the claim in one sentence; mechanism in two or three; cards and grades; what it predicts that a rival does not; the case test; what would break it.
3. **Four regimes, one table.** Physical crowds, markets, digital crowds, movements: for each, the dominant links, the usual first mover, the observable that leads, the typical failure of prediction, the strongest verified case.
4. **What is dead.** The popular claims graded `dead` in the ledger (mass panic, the mad mob, contagion as disease, and the rest), one line each: what people say, what the evidence shows, what to say instead. Link the claim and the card.
5. **How to explain.** A five-step procedure tied to `mind/01-reasoning-protocol` and `mind/04-rival-explanations`: mechanism plus two rivals, and the observation that separates them.
6. **How to predict.** What is forecastable (base rates, structure, thresholds near tipping, flows) and what is not (timing, the spark, the single hit). Tie to `mind/05-forecasting-protocol` and the simulations. State honestly that `forecasts/log.csv` has 12 forecasts and none resolved, so the mind's calibration is untested.
7. **How to act.** Honest intervention design tied to `mind/06-intervention-design` and `mind/08-ethics-line`: which links can be moved, with what, at what expected size, and how each move backfires.
8. **Frontier.** Shown, Suspected, Unknown, each with the three or four items that matter most for the model and the test that would settle each.
9. **Weakest points.** Where the model rests on contested cards, single studies, one lab or one country, missing links, and the red-team's residual defect classes (HANDOFF section 4). Be specific; name the cards.
10. **What would falsify the model.** Dated, checkable observations that would force a rewrite of a link.

## Method

- Before writing, list the verified cards per branch with grade (`grep -l '^status: verified' -r map` and each card's `grade:`), the 83 ledger claims with grade, and the verified cases with their `mechanisms`. Cards that are `draft` today are off limits; if a link needs one, name it in your final message so the orchestrator can schedule the link after its re-sign.
- Open each card you cite and read at least Claim, Boundary conditions and Best counter-evidence before you write its sentence.
- Run `python3 tools/twins.py --slug <source-slug>` for any number you restate, and keep the repo's wording of that fact consistent.
- Finish with `python3 tools/build_index.py && python3 tools/validate.py` (0 errors; no "labelled" warning on your file) and `python3 tools/wording_check.py --offline --cross --paths synthesis` (0 prose hits).

Final message under 250 words: word count, number of card links by grade, cases cited, links you could not build and why, draft cards you needed, validator result.
