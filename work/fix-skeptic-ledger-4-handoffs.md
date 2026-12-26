# Skeptic, ledger claims that failed the countersign (phase 8, step 3): decisions and handoffs

Written by the skeptic, 2026-12-26. Sources of the task: `work/countersign-ledger-fails.md` items 1 and 2, `work/fix-librarian-D-handoffs.md` (For the skeptic, item 1), `work/recheck-r4-part1-fails.md` (twin of the evidence-literacy fix). Record key in every changed claim: `skeptic_fix_p8` (a new `pass_N` entry where the key existed; no duplicate keys). Not a repo note.

## Grade decisions

No grade changed. No row is owed to `ledger/changelog.md`.

| claim | old | new | reason |
|---|---|---|---|
| `institutional-herding-is-modest` | contested | contested | The working paper reports a second analysis that confirms the bias (Bellando 2010, footnote 8, p. 7; footnote 5, p. 4). That paper has no note and is read in abstract only, so the first test for dead is reported as met and not verified. The same working paper reports that she disputes the corrected measure (footnote 25, pp. 16-17). No corrected measure has been applied to the United States samples. |
| `us-elite-outparty-posts-draw-more-engagement` | contested | contested | Supporting: 2 independent units by the notes' text (the validator counts 3). Likes, non-politician accounts and the attack-against-praise contrast each rest on one unit. brady-2026 measures engagement under a randomized feed but not this claim's contrast; it joins neither list. |
| `social-media-harms-teen-mental-health` | contested | contested | The Ferguson null is now read in the paper's own abstract. Scope is users, not adolescents; the erratum text is unread. The grade rests on evidence on both sides, not on a count. |
| `loss-aversion` | contested | contested | Wording only. |

## Claims changed (4)

All four: `status: draft`, `reviewer_agent` empty, `last_checked: 2026-12-26`.

1. `institutional-herding-is-modest` (`skeptic_fix_p8.pass_4`). Frey bullet limits; first reason of the re-decision rewritten; a new reason on the dispute over the corrected measure; a second dated re-decision paragraph; the first test for dead says what is reported and when it would count; the second test is tightened; status line rewritten; one `grade_history` row (grade kept).
2. `us-elite-outparty-posts-draw-more-engagement` (`skeptic_fix_p8.pass_2`). Ranking bullet rewritten; co-author chain of the 2025 study made exact; a dated re-decision paragraph with the unit count; the chronological-feed test names the nearest design; one `grade_history` row (grade kept).
3. `social-media-harms-teen-mental-health` (new `skeptic_fix_p8`). The Ferguson sentence rewritten from the note and the abstract, with three limits; the LeMahieu outcomes named; the Thrul sentence corrected; the unread erratum placed against the rule; one `grade_history` row (grade kept). Was `verified`, now `draft`.
4. `loss-aversion` (`skeptic_fix_p8.pass_2`). The superlative on the pooled dataset is cut and replaced by what the two notes and the Brown abstract hold. Was `verified`, now `draft`.

## Two findings that go beyond the fails file

1. **The fails file's own correction for item 2 was also an undercount.** It proposed "Two studies in the library do" (separate what users choose from what the feed shows). The library holds six comparisons of a ranked feed with a time-ordered one: `milli-2025-engagement-divisive-content`, `huszar-2022-algorithmic-amplification-politics`, `bandy-2023-marginally-abusive-exposure`, `guess-2023-feed-algorithms`, `gauthier-2026-x-feed-algorithm` and `brady-2026-redesigning-algorithms-norms`. Search: library grep for reverse-chronological, chronological, time-ordered, newest-first, holdback, algorithmic feed, ranked feed, engagement-based, engagement-ranked and engagement ranking, 22 notes, the matching line of each read. The claim now sorts the six by what they measure: exposure only (3), overall activity (2), engagement by type of content (1, the Brady study). The Huszar study is the only one on politicians' posts; it reports reach, not likes or shares.
2. **The Bellando abstract can be read.** The fails file records "no abstract served" from OpenAlex. Crossref serves one for the same DOI (`https://api.crossref.org/works/10.2139/ssrn.1622700`, 200), and the HAL record halshs-00517610 carries the same text. In my words: the paper credits the Frey team with showing the bias by simulation, gives a formal explanation and its own correction, says the Frey measure holds only under strong assumptions, and puts the true level between the old measure and the Frey measure. It gives no size and no trade counts. In the claim this is an outside find: named, not linked, in no list, counted for nothing.

## For the theorist: card `institutional-herding` (map/6-markets/herding/institutional-herding.md)

`python3 tools/twins.py --slug frey-2014-measuring-fund-herding`, run 2026-12-26: 8 files. Outside `library/` and the claim, the only copy is this card, Best counter-evidence, Frey bullet (line 80). No copy in `cases/` or `frontier/`.

The card does not say the result is unconfirmed, so no sentence in it is false. It gives the bias as a result under the authors' model and names neither the reported second analysis nor the dispute over the corrected measure. Both are on the working paper's pages, read by the skeptic on 2026-12-26 (`http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf`, 200, 36 pages; pp. 4, 7, 16 and 17).

Current sentence (line 80, last but one):

> The limits: this is a model result, the paper does not re-run the United States samples, the size of the shortfall in the United States samples was not read, and a different model of herding could give a different correction.

Proposed, written from the working paper:

> The limits: this is a model result. The working paper reports that a second author, Bellando (2010, a working paper with no note here, not read in full), confirms the bias with a slightly different approach (footnote 8, p. 7; footnote 5, p. 4). The same working paper reports that she finds the authors' new measure biased in her more general model, and that the authors answer that she defines herding differently (footnote 25, pp. 16-17). So the German ratio of 2.8 rests on a disputed measure. The paper does not re-run the United States samples, the size of the shortfall in the United States samples was not read, and a different model of herding could give a different correction.

The first sentence of the same bullet ("shows the standard same-quarter measure is biased under a simple trading model") can stay.

Also on this card, not a ledger matter: the frontmatter record `skeptic_recheck_p8` says the working paper has "37 PDF pages". `pdfinfo` gives 36, and the frey-2014 note was corrected from 37 to 36 on 2026-12-26. The record belongs to the skeptic who rechecked the card.

Other files that link the claim were read and need no change: `mind/playbooks/explain-a-market-move.md` line 52 and `mind/07-failure-modes.md` line 60 give the grade label only; `applications/trading/crowd-patterns-in-markets.md` line 97 says "The standard measure is biased", which the note holds under the authors' model; `cases/markets/dot-com-bubble-2000.md` line 122 gives the label only.

## For the librarian

Countersign owed on the four claims above (two-key rule).

1. `frey-2014-measuring-fund-herding`, Replication and critique. On the working paper's pages and not in the note:
   - Footnote 8, p. 7, and footnote 5, p. 4: Bellando (2010) reported as a complementary analysis that confirms the bias with a slightly different approach, inside a slightly different theoretical model.
   - Footnote 25, which starts on p. 16 and ends at the foot of p. 17: Bellando is reported to find the authors' new measure biased in her more general model. The authors answer that she defines herding differently, and that her numerical results show their measure captures the variance of buy probabilities in her model. The fails file read this footnote only to the page break; the end is on p. 17.
   - Footnote 10, p. 7: the authors read a worked example in Wylie (2005) as fitting their numerical results, and say Wylie does not state the bias outright.
   - pp. 3-4: the Wylie (2005) critique that runs the other way (already requested in the fails file).
2. A note for Bellando (2010), doi 10.2139/ssrn.1622700. Crossref serves the abstract; HAL holds the record halshs-00517610 and may serve the text. With a verified note, the first test for dead in the claim can be judged on a read page, and the dispute over the Frey measure can be stated from both sides.
3. `kyrychenko-2024-social-identity-ukraine`: add `shares_authors_with: [rathje-2021-outgroup-animosity]` (van der Linden is in both author fields; the note's own text says the two share a co-author). The validator then counts the supporting list of `us-elite-outparty-posts-draw-more-engagement` as 2 units, which is what the claim now says. Check the same link for other claims that list rathje-2021 beside a `cambridge-sdml` note.
4. `brady-2026-redesigning-algorithms-norms`, Method: the nature.com article page answered 503 on 2026-12-26. The abstract is served by Europe PMC (search API, query `DOI:10.1038/s41586-026-10536-1`; PubMed id 42203878). OpenAlex and Semantic Scholar serve none. A second address for the abstract could be recorded.
5. `ferguson-2025-social-media-experiments`: read again against the OpenAlex abstract and the chapter page while fixing the claim. Every line the claim uses matches. The skeptic countersign of the note itself is a separate task and was not done here.

## For the orchestrator

- `ledger/changelog.md`: no row; no grade moved.
- `work/countersign-ledger-fails.md`, item 2, proposes a sentence with the count "Two studies in the library do". The claim does not use it; see the first finding above.
- Validator: see the final message for the result.

## Unread

- Bellando (2010) beyond its abstract.
- Wylie (2005).
- The published Frey, Herbst and Walter article (2014) beyond its abstract.
- The Brady and colleagues main text (paywalled); the nature.com page was not reachable today.
- The Ferguson erratum text (10.1037/ppm0000586) and p. 205 of the paper.
- Crossref answered 429 for 10.1037/ppm0000541, 10.1037/ppm0000574, 10.1073/pnas.2025334119 and 10.1126/science.abp9364 today; each was read at OpenAlex instead and not retried.
