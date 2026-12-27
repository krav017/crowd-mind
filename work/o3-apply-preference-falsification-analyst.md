# O3 apply: preference-falsification, analyst (owner part)

Date: 2026-12-27. Impact file: `work/o3-impact-preference-falsification.md`. Files in the brief: two manuals. Both changed. No grade label moved.

## Opened

- Note `library/frontier-2020s/tannenberg-2021-autocratic-bias.md`, read whole (`verified: true`; its `status` is `draft` today, second key owed after the librarian's O3 edit).
- The study's abstract, re-fetched today at `https://api.openalex.org/works/doi:10.1080/13510347.2021.1981867` (200, not retracted). It names the three answer families and the split by regime type, calls the bias substantial, gives no size, and does not state a direction in words; the direction is the author's reading (title and note Thesis).
- Card `map/2-social-influence/norms/preference-falsification.md`, read twice: before the theorist's O3 edit and after it. The rows below agree with the card as it stood at the end of my run (`o3_p8` record present, `status: draft`).
- Notes `blair-2020-sensitivity-bias` (scope of the pooled figure), and the How to use it and How it fails sections of cards `spiral-of-silence-model` and `normative-conformity`.
- Sibling claim `ledger/claims/preference-falsification-and-sudden-cascades.md` (working-tree diff), for agreement on what the study shows.

## applications/marketing/crowd-patterns-in-marketing.md

Row t05-r02, "A few loud fans or critics set the tone".

- Failure column. The small-gap line now carries its scope: list experiments pooled across survey topics (blair-2020 note, Thesis and Key findings; card, How it fails). Added from the card's own scope line: the pooled figure is not specific to autocracies and may understate the gap under acute threat (card, How it fails and Limits of this side). Added the held study, written from the note's Method and Key findings ("From the abstract") and its Replication and critique: surveys of 37 African countries (marked as the abstract's count); biased answers on trust, approval and perceived corruption among people who believed the government had ordered the survey, in more autocratic countries and not in more democratic ones; the direction given as the author's reading; observational, belief not assigned; the abstract calls the bias substantial and gives no size in percentage points; the note was written from the abstract and the supplement; the note records a null from an eight-country study on the same survey programme, with no note of its own.
- Move column. Added "ask also who the respondent thinks is asking", marked as carried over from a state survey setting, with the condition (more autocratic countries) and the limit that the transfer to customers is the note's suggestion and not a tested result (note, What it changes in the map, last bullet; card, How to use it, marketing and research).
- Frontmatter: `status: draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, record `o3_p8` with `rows: [t05-r02]`.

## applications/sales/crowd-patterns-in-sales.md

Row t02-r04, "The room says yes to a senior sponsor".

- Failure column. Same scope fix. The cell now says the pooled figure is no general reassurance for this row, because the row starts from an asker with power over the answerer (impact bullet; the card's scope line supports it). The held study is described without figures, because this manual states that it quotes none: "one large observational study of surveys across African countries". Direction, condition, hedges, the abstract's word for size, the note's basis and the recorded null are as in the marketing row. "A state setting, not a firm" added.
- Move column. Added "ask also who the members think is asking", same marking and limit, with "firms" for "customers".
- L180 (limits section) left as the impact file says.
- Frontmatter: same four changes, record `o3_p8` with `rows: [t02-r04]`.

## Bullets declined or changed against the note

- Impact file, card L29 and R6 lead for synthesis: "that belief goes with more favourable answers". Not applied in that form. The abstract opened today says the belief induces a bias and does not state its direction; the note's supplement lines support the direction for trust only if a higher score means more trust, and the coding of the corruption items sits in the unopened article. Both rows say "biased answers" and give the direction as the author's reading. The card and the claim do the same today.
- Impact file, card L94: "no size in points is held for the autocratic case". Not carried in that form. A held note gives a size for one autocracy: `frye-2017-putin-popularity` (list estimates within 10 points of direct polls in Russia). Both rows say instead that this study's abstract gives no size in percentage points, which is what the note shows. The card's line 101 still carries the wider wording; see twins.
- The eight-country null (Calvo and others 2019) is named only as "the note records", without a link and without weight, as rule 3 of the red-team brief and the impact file's Notes 1 require together.

## Absence and thinness lines tried

- "has no note of its own" (the contrary study): grep of `library/` for calvo, razafindrakoto and 104609 finds it only inside five notes, never as a file. Holds.
- "the transfer to customers / firms is ... not a tested result": grep of `library/` and `map/` for customer survey, employee survey, sponsor, Afrobarometer and acquiescence finds no held study of answers by perceived asker outside the state setting. Holds.
- "the silence effect is small" (marketing row, unchanged): card `spiral-of-silence-model`, How it fails, says the average effect is small. Holds.

## Checks

- `python3 tools/wording_check.py --offline --cross --paths <both files>`: 0 prose hits, 0 long quotes. The cache holds no text for the new note, so both rows were also compared with the abstract by script: no shared run of 5, 6 or 7 words.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s)`. No mislabelled-grade warning for either manual.
- Ethics: both moves use anonymous or indirect questions; "never expose a dissenter" kept in both rows. No buy or sell instruction. No figure added to the sales manual.

## Twins in other owners' files

- `mind/playbooks/break-pluralistic-ignorance.md:60` (theorist): "most measured gaps are small" without scope. The scope is list experiments pooled across survey topics; the pooled figure is not specific to autocracies.
- `exams/exam-intervene-ethically.md:88` (theorist): carries the same line from the card; same scope.
- `map/2-social-influence/norms/preference-falsification.md:101` (theorist): "no size in percentage points is held for that case" is wider than the library. `frye-2017-putin-popularity` holds a size for Russia. The sentence should be about the African study: its abstract gives no size in percentage points.

## Changelog rows owed

None. No claim edited, no grade moved.

## For the second key

- The note linked in both rows is `status: draft` today. A manual signed `verified` while the note is still draft will draw the validator's lower-status warning.
- The card is `status: draft` today (theorist's O3 edit). Both rows were written to the card text as it stood after that edit; if the skeptic's recheck changes the card's How to use it or How it fails lines, these two rows follow.
