# Final mind pass, second key, part A: fails

Date: 2026-12-26. Reviewer: skeptic. Diff base: `6cdd6ba`. Record key: `skeptic_mind_final_p8`.

Files: `mind/00-identity.md` to `mind/07-failure-modes.md` (8).

| file | verdict |
|---|---|
| 00-identity | pass |
| 01-reasoning-protocol | pass |
| 02-diagnostic-questions | pass |
| 03-mechanism-selector | **fail** (one sentence) |
| 04-rival-explanations | pass |
| 05-forecasting-protocol | **fail** (one sentence) |
| 06-intervention-design | minor (one word fixed in place) |
| 07-failure-modes | pass |

Both fails are the same defect: a count of measured cases that the library does not bear out (class W48). Everything else in the two files passed, including the two sign-off points (the dissenting-ally row in 03, the tipping sentence in 05).

## The defect

The pass wrote "the price effect of forced flows ... in the one measured case, fund outflows". The forced-selling card supports a narrower line: it holds one data study of forced **selling** ([[coval-2007-asset-fire-sales]], corrected by [[wardlaw-2020-flow-pressure]]) and no data study of leveraged holders facing margin calls.

"Forced flows" is wider than forced selling. The repository uses it for forced buying too, and the library holds measurements of forced buying:

- [[allen-2021-volkswagen-short-squeeze]] (`verified: true`, status verified), Method and Key findings: a case study with hand-collected data; market efficiency was significantly worse during the squeeze.
- [[schultz-2024-short-squeezes]] (`verified: true`, status verified), Method and Key findings: share recalls and forced closures in the lending market, with what they cost short sellers.
- [[gamestop-2021]] (verified), Mechanisms, short-squeezes paragraph: per the SEC staff report, short covering likely added to the price in discrete periods and was a small part of buy volume ([[sec-2021-gamestop-staff-report]], pp. 25-26).
- `synthesis/unified-model.md`, link 7, case test (line 104): the synthesis itself tests forced flows on that short covering.

The first two are sources of the card [[short-squeezes]], Evidence: "one case study, one lending-market study and theory".

Searched: library grep for margin call, fire sale, liquidation, deleveraging, forced sale, forced closure, short covering, price pressure and lockup (body lines); the cards `forced-selling`, `short-squeezes`, `liquidity-cascades` and `positioning-and-crowding`; the seven market cases that mention margin or forced sales. No note or case measures margin calls forcing sales by leveraged holders, so that absence stands when it is worded as the card words it.

## F1. mind/03-mechanism-selector.md, branch 7, first bullet (body line 99)

- **Text now.** "These leaves are thinly measured. The price effect of forced flows is very small in the one measured case, fund outflows, and untested in this library for leveraged holders, so a named constraint is a lead and not yet a cause."
- **Why it fails.** The bullet names [[short-squeezes]] as one of "these leaves", and that card holds two data studies of forced buying. "The one measured case" is contradicted in the same bullet. "Untested in this library for leveraged holders" also drops the card's scope (facing margin calls, forced to sell); squeezed short sellers are leveraged holders.
- **Exact correction.** Replace the two sentences with:

  "These leaves are thinly measured. For forced selling, the one data study on the [[forced-selling]] card is of fund outflows, where the fall is very small once the measure is corrected, and the library has no data study of leveraged holders forced to sell by margin calls. For forced buying, the [[short-squeezes]] card rests on one case study and one lending-market study. So a named constraint is a lead and not yet a cause."

- No other line in the file needs a change. The ally row matches the Mori note, the normative-conformity card, the claim and the fixed synthesis sentence.

## F2. mind/05-forecasting-protocol.md, "Why crowds are hard to forecast", markets paragraph (body line 57)

- **Text now.** "The price effect of forced flows is not forecastable from this map either. [[forced-selling]] (`contested`) expects it in theory for leveraged holders, the library holds no test of that case, and in the one measured case, fund outflows, the effect was very small."
- **Why it fails.** Same count, same subject. "The library holds no test of that case" is also wider than the card's line (no data study of leveraged holders facing margin calls).
- **Exact correction.** Replace the two sentences with:

  "The price effect of forced selling is not forecastable from this map either. [[forced-selling]] (`contested`) expects it in theory for leveraged holders, the library holds no data study of leveraged holders facing margin calls, and in the one data study on the card, of fund outflows, the effect was very small once the measure was corrected."

  Optional second sentence, if forced buying is to be covered: "Forced buying by short sellers rests on one case study and one lending-market study: [[short-squeezes]] (`contested`)."

- No other line in the file needs a change. The tipping sentence says "in principle only" and matches synthesis sections 6 and 9 as fixed in `a2c3bc2`. The Scoring paragraph matches `forecasts/log.csv` (12 rows, none resolved).

## Twins, not mine to edit (W49)

- `synthesis/unified-model.md`, section 6, "Not forecastable", last bullet (line 210): "The price effect of forced flows. Expected in theory for leveraged holders, untested in this library, and very small in the one measured case, fund outflows". Same defect, and it sits against the file's own link 7 case test (line 104). It survived the sign-off and commit `a2c3bc2`. Suggested text: "The price effect of forced selling. Expected in theory for leveraged holders facing margin calls, with no data study of that case in the library, and very small in the one data study on the card, of fund outflows: [[forced-selling]] (contested)."
- `mind/playbooks/detect-capitulation.md`, step 3: "the one measured case, fund outflows". Its subject is forced sellers, so it holds if read on the card; "the one data study on the card" would make that plain. For the playbook reviewer.
- `mind/02-diagnostic-questions.md`, question 34, and `mind/playbooks/explain-a-market-move.md`, step 4, give no count and scope the absence to margin calls. Question 34 passed as it stands.

## Minor, fixed in place

- `mind/06-intervention-design.md`, pointer sentence after the lever table: "The same levers" became "Most of these levers". Of the 14 rows, 12 appear in synthesis section 7; the social-proof row and the row for stronger arguments or simple cues do not, and section 7 adds venue design and policing. No lever, grade or claim changed.

## Noted, no change asked

- `mind/07-failure-modes.md`, mode 9: "one team's model says that measure reads low". True of the verified note ([[frey-2014-measuring-fund-herding]]). The claim file also reports a second analysis (Bellando 2010), which has no note and is unread, so mind cannot cite it. If the librarian adds that note, this sentence must be re-read.
- `mind/00-identity.md`: "The whole model on one page" points at a file of about 300 lines whose section 1 is the one-page model. Read as "in one file"; left.
- `cases/README.md` ends "Current count: 41"; there are 40 case files. For the orchestrator (generated line).

## To re-sign

Apply F1 and F2 from the cards, not from this file's wording alone (W55). The recheck is then two sentences.
