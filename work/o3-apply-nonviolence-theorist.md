# O3 apply: nonviolence, theorist (owner part)

Date: 2026-12-27. Worklist: `work/o3-impact-nonviolence.md`. Files in the task: two cards. Both changed. No grade moved.

## What I opened

- Note `library/frontier-2020s/dworschak-2023-civil-resistance-streetlight.md`, whole, as it stands after the librarian's N1 to N8 additions (`verified: true`; `status: draft` until its second key).
- The accepted manuscript, downloaded by me today: `https://eprints.whiterose.ac.uk/id/eprint/196441/` (200, repository page) and `https://eprints.whiterose.ac.uk/id/eprint/196441/1/Dworschak2023_ComparativePolitics_PreCopyEdited.pdf` (200, 34 pages). Read: section 2 opening, Table A.1, appendix A.5 with Table A.3, the conclusion lines. Text search of the whole manuscript, with line-break hyphens joined.
- Sibling claims as they stand now: `ledger/claims/nonviolent-campaigns-succeed-more-often.md` (contested) and `ledger/claims/the-3-5-percent-rule.md` (dead).
- Notes `chenoweth-2011-why-civil-resistance-works` and `chenoweth-2020-three-point-five-rule` (for the dataset each card leans on).
- `tools/carryback.py --unit <slug> --min-score 3` for both cards.

## map/8-movements-physical-crowds/mobilization/political-opportunity.md (changed)

- `sources`: `dworschak-2023-civil-resistance-streetlight` added.
- Evidence, book bullet: one clause says the book's regressions were re-run by an outsider and points to the next bullet.
- Evidence, new bullet for the re-analysis. Written from the note's Method (one outside author, eight models, authors' files, 323 campaigns, 134 in Models 7 and 8) and Key findings (coefficients reproduce; Model 8 no significant effect, Model 7 at the 10% level only; one simulated failed campaign pushes most p-values above 0.1; 0.963 against 1.620, Table A.3, the larger estimate significant and open to an unmeasured confounder; logged participation 0.387 (0.123) and 0.520 (0.166), Table A.1; size as path and as common cause, appendix A.5; verdict with both hedges; limits). Numbers checked by me in the manuscript at Tables A.1 and A.3.
- One sentence is mine, from the source and not from the note: the manuscript tests no defection by officials or security forces. Text search for defect, loyal, security force, soldier, army, elite: no hit. This matters because the card uses the book for that step.
- Grade paragraph (was L58): the no-replication line is narrowed to the opportunity model, with the grep stated (six notes name political opportunity; none is typed replication, meta-analysis or large-preregistered). The one replication among the sources is named with what it concerns. A pointer to the sibling claim `[[nonviolent-campaigns-succeed-more-often]]` (contested) is added, saying it also weighs two 2026 preprints. "No ledger claim covers this model" tried by grep over `ledger/claims/`: still true.
- Frontmatter: `status: draft`, `reviewer_agent:` cleared, `o3_p8` record.

## map/4-collective-dynamics/thresholds-tipping/critical-mass.md (changed)

- `sources`: `dworschak-2023-civil-resistance-streetlight` added.
- Best counter-evidence, protest-threshold bullet (was L89). "The recoding" now reads "That recoding", so it stays tied to Anisin. Added from the note: an outside peer-reviewed re-analysis on the team's files; the same 323 campaigns from 1900 to 2006 that the 3.5% figure was computed from (the `chenoweth-2020-three-point-five-rule` note names NAVCO 1.1 for the figure, the Dworschak note names it for the re-run); failed nonviolent campaigns argued to be the likeliest missing cases, tested with simulated cases; in the two fullest models, 134 campaigns, logged peak participation is the firm predictor (0.387 and 0.520, Table A.1) and the nonviolence marker is significant at 10% in one and not in the other; a graded effect of size; no threshold tested.
- "Does not mention the rule": my text search of the manuscript for 3.5, percent rule, critical mass and tipping. The only "3.5" is an axis label in a figure.
- Grade paragraph (was L83): a clause says the one replication among the sources concerns success regressions and tests no threshold. The line "No held note on this question is typed as a replication, meta-analysis or large preregistered study" tried by grep over `library/`: the typed notes that match tipping or threshold words are about significance thresholds or other subjects. It holds.
- Frontmatter: `status: draft`, `reviewer_agent:` cleared, `o3_p8` record.

## Bullets declined or changed

- None declined. Every bullet for the two cards was applied.
- One addition beyond the bullets, in `political-opportunity`: the pointer sentence to the sibling claim and its two 2026 preprints. The impact file says the preprints are not needed in the card. They are not cited or added to `sources`. The pointer is there so the card does not read as if one re-analysis were all the library holds on the book.
- I did not write that the missing-cases argument explains the clean record above 3.5% (the impact file's caution for the claim; applied to the card too).

## Sibling agreement

- `critical-mass` and `the-3-5-percent-rule`: both give the participation coefficients, both say no threshold is tested and the rule is not mentioned. Grades as labelled: dead (claim), contested (card).
- `political-opportunity` and `nonviolent-campaigns-succeed-more-often`: both say same data, no new sample, lead not robust, not shown absent, significant without the participation covariate. Neither card states the two-to-one ratio.

## Checks

- `python3 tools/wording_check.py --offline --cross --paths <both files>`: 0 prose hits, 0 long quotes.
- My own run check of the added sentences against the manuscript text, 6-word runs: 0 shared.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s)`. Warnings only: verified files that link the two cards now see them as `draft`, as expected until the second key.

## Twins for other owners (not touched)

- `library/frontier-2020s/dworschak-2023-civil-resistance-streetlight.md:81`: "Cards that depend on it: None yet". Now cited by the cards `political-opportunity` and `critical-mass` (and linked by both claims).
- `exams/exam-evidence-and-dead-claims.md:179`: says the claim is not dead "because the raw gap over armed campaigns reappears in a critic's recount". The claim's reasons now are: the lead is unproven, not shown absent; coefficients reproduce; the adjusted lead is not robust. Link the Dworschak note. (My folder, outside this task.)
- `exams/exam-predict-and-forecast.md:133`: broad reference class cites one recount at 48%. The recorded list probably under-counts failed nonviolent campaigns, so a recorded rate is an upper bound. "Large size is a reason to move up a little" can cite the reproduced participation coefficient. (My folder, outside this task.)
- `frontier/frontier-movements-and-mobilization.md:201`: heading still says "smaller than first reported" as I read it at the end of this task; the re-analysis shows a lead that is less firm, not smaller. (Another task.)
- `frontier/review.md:882`: the re-analysis disputes statistical firmness, not only size. (Another task.)
- `methods/forecasting.md:96` and `:100`: the campaign list favours recorded successes; uneven recording of failures is a third caution on base rates. (Modeler.)
- `methods/evidence-literacy.md:65`: held example of two re-analyses on one dataset: Dworschak and the 2026 preprint. (Modeler.)

## Not verified

- The journal's typeset version. Table and appendix locators are those of the accepted manuscript.
- The 2011 book. What the cards say about its regression table comes through the re-analysis.
- The two 2026 preprints: not opened by me; the cards cite neither.

## Requests

- Skeptic: second key on both cards.
- Librarian: regenerate the "Cards that depend on it" line of the Dworschak note.
- Changelog rows owed: none (no claim in this task, no grade moved).
