# O3 apply: nonviolence, skeptic (owner part)

Date: 2026-12-27. Impact file: `work/o3-impact-nonviolence.md`. Two files, both changed. Both are now `status: draft`; the librarian signs.

## Sources opened today

- The three new notes, whole: `dworschak-2023-civil-resistance-streetlight`, `crabtree-2026-peaceful-resistance-evidence`, `chenoweth-2026-evidence-surprisingly-strong`. The Dworschak note was read twice: before and after the librarian added the eight manuscript facts (N1 to N8 of the impact file). The claims agree with the later text.
- The Dworschak accepted manuscript, downloaded again from White Rose Research Online (eprint 196441, 34 PDF pages), converted to text and read: pp. 2-13, appendix A.1 to A.5. Table 1 (p. 5) and Table A.3 (p. A-9) were rendered as images and the tick marks read by eye. Every number in the two claims was compared with it. A text search finds no participation threshold and no registration.
- Crossref records of 10.31235/osf.io/pbrej, 10.2139/ssrn.7357040 and 10.2139/ssrn.7357058 (abstracts), and the OpenAlex record of the Dworschak article (abstract, not retracted, 19 citing works). The sentences on the preprint and the reply match the abstracts.

## ledger/claims/nonviolent-campaigns-succeed-more-often.md (changed)

| place | change | written from |
|---|---|---|
| `supporting` | `chenoweth-2026-evidence-surprisingly-strong` added; group `navco`, no new unit | impact ruling; reply note, Independence |
| `opposing` | `dworschak-2023-civil-resistance-streetlight` and `crabtree-2026-peaceful-resistance-evidence` added | impact ruling; both notes |
| first paragraph | the count for the 134-campaign regression sample (29 of 50 against 23 of 84; 58% against 27% by the note's arithmetic), named as a count for that sample; no held note gives a rate for all 323; the book was not read; Dworschak used the team's files and no other dataset | Dworschak note, Key findings (raw counts), Method (scope); manuscript Figure 1, Table A.2, appendix A.2 |
| Lehoucq bullet | the count relayed by Dworschak (13 missing, 11 nonviolent, 3 of 11 successful, p. 7), marked second-hand; the 2016 answer of the book's first author, marked not held | Dworschak note, Key findings; manuscript p. 7 |
| the three outside items | the "none has a note / no weight" lead-in is gone. Each paper is linked and weighed: Dworschak full weight, the preprint low weight, the reply no weight as evidence for the ratio | impact L28; the three notes |
| Dworschak | twelve bullets: data and sample; coefficients reproduce; three of eight printed marks do not, with the joint-test footnote; Models 7 and 8; which models hold participation constant (marked as the note's reading, with footnote 7); bootstrap; one added simulated failure and where the cases come from; estimates without participation, 1.620 and 1.339, with robustness values; why leaving participation out is no clean fix; the book's own stress test; verdict with both hedges; limits | Dworschak note, Method and Key findings; manuscript Table 1, pp. 5-13, Tables A.3 and A.5, appendix A.4 and A.5 |
| Crabtree and Holbein | linked; inline DOI dropped; stated as an abstract; names no dataset, sample, model or estimate; silent on missed cases and regime strength; four versions in 25 days | preprint note, Method, Key findings, Limits; Crossref abstract |
| reply | linked; inline DOI dropped; equal odds is the reply's reading, not the preprint's wording; the abstract neither defends the regression table nor restates the ratio; why it sits under supporting | reply note, Key findings, Replication and critique; Crossref abstract |
| Manekin and Mitts, Abbs and Gleditsch | lead-in reworded only; still outside finds with no note and no weight | impact L34 |
| why not solid | one sentence added: the re-analysis read in full is no second dataset | Dworschak note, Independence |
| why not dead, why weaker | rewritten as five reasons and one paragraph. The old line that Dworschak reproduces the raw gap is gone | impact L36, checked against the note and the manuscript |
| down to dead | trigger sentence untouched; scored part by part; Dworschak is not one of the two; the preprint cannot be scored; one line of evidence if it uses the book's files; what would count toward the two | impact L42 and Grade rulings; Table A.3 |
| last paragraph | the pending-notes line is replaced by a rule in force on quoting the ratio, with the grep that backs it | impact L44 |
| `grade_history` | row dated 2026-12-27, contested, grade unchanged | brief, rule 5 |
| frontmatter | `status: draft`, `reviewer_agent:` cleared, record `o3_p8`; earlier records kept | brief |

Units, computed with `independence_units` from `tools/validate.py` over the whole library: supporting 5 notes, 2 units (`navco`, onken); opposing 8 notes, 6 units (lehoucq, anisin, kadivar, `navco`, dworschak, crabtree). Was 2 and 4. Stricter test: every count of campaign success on either side comes from one dataset family. All 13 listed notes are `verified: true`.

## ledger/claims/the-3-5-percent-rule.md (changed)

| place | change | written from |
|---|---|---|
| lists | none. The three notes are text links only | impact ruling |
| paragraph on opposing sources | the stale sentence that the Lehoucq note records Dworschak is gone | impact L26 |
| new paragraph | Dworschak linked: same dataset as the rule (NAVCO 1.1, 323 campaigns, 1900 to 2006); coefficients reproduce; lead not robust; estimate 0.963 with participation and 1.620 without (Model 7); logged participation reproduces at 0.387 (0.123) and 0.520 (0.166), three stars; no test of a threshold, no mention of the rule | Dworschak note, Method and Key findings; three-point-five note, Method; manuscript Tables A.1 and A.3 |
| preprint paragraph | both 2026 notes linked, the two API URLs dropped, "abstract only" stated, the threshold sentence kept | impact L28; both notes |
| search record | one sentence added: two held notes are typed as replications of the book, and neither tests the threshold | library grep for `evidence_type: replication` |
| `grade_history` | row dated 2026-12-27, dead, grade unchanged | brief, rule 5 |
| frontmatter | `status: draft`, `reviewer_agent:` cleared, record `o3_p8` | brief |

The caution of the impact file is kept: the file does not say that the streetlight argument explains the clean record above 3.5%.

## Bullets declined or applied differently

- Impact, frontmatter bullet for the first claim: "No `grade_history` row". The brief (rule 5) asks for a row when a grade was examined and stays. The brief wins; the bubbles claim set the same precedent today. Both claims carry a row. No changelog row follows from it.
- Impact L36: "No held source shows equal odds or a violent lead." Narrowed to equal odds with armed campaigns, or a lead for them. Two held notes stand in the way of the wider wording: Anisin's recount has campaigns with unarmed violence at 61% against 48% for nonviolent ones, and Lehoucq argues equal failure for one outcome. Both are now said in the same bullet.
- Impact, Grade rulings: "One more held source would move it." Not written into the claim. The trigger asks for two independent re-analyses, the ruling says Dworschak is not one of them, and the bullet for L42 says not to reword the trigger. The claim says what would count toward the two. The orchestrator may want the impact file's sentence read in that light.
- Impact L26 (3.5% rule): "outside confirmation, on the same data". Written as an outside reproduction from the same files. A re-run of one team's files confirms the arithmetic, not the finding.
- Impact L30 (3.5% rule): "still holds", no change asked. One sentence added, because two notes typed `replication` now sit on this dataset and a reader of "no independent replication" should know why they do not count.
- Impact L44: the grep behind "no card quotes it" was widened from `map/` to `mind`, `cases`, `applications`, `synthesis`, `frontier`, `methods` and `exams`, with four phrasings. No hit outside the ledger.

Nothing else declined.

## Absence and thinness lines tried by grep over `library/`

- "No held note gives a success rate for all 323": grep for percentages in the ten `navco` and critic notes. Only Anisin's recount (his own extended list) and the 134-campaign count.
- "No source cited here is an outside team that built its own list and found the same lead": the held notes by the authors on this question were listed (`ls library/*/`) and their Method sections read; none built a campaign list of its own and found the lead.
- "His note records no reply, comment or correction addressed to his article": Dworschak note, Replication and critique.
- "No independent replication or meta-analysis of the threshold": grep for 3.5% in `library/`; the two replication-typed notes concern the success regressions.
- No "no note / outside find / without weight" line about the three papers is left in either file. The one remaining "no note" line is about Manekin and Mitts and Abbs and Gleditsch, which are not among the 14.

## Sibling check

Read as they stood when I wrote. The theorist had not yet changed `political-opportunity.md`, `critical-mass.md`, `frontier-movements-and-mobilization.md` or `review.md`; all four are on the impact worklist. After their bullets are applied, card and claim agree: neither card states the ratio, and both claims keep their grades. The three new notes, as the librarian left them, agree with the claims on weight, on the trigger ruling and on the supporting side for the reply.

## Twins for other owners

- `library/frontier-2020s/dworschak-2023-civil-resistance-streetlight.md:81`: "None yet" and "name the study without a link". Both claims link the note since today; the first lists it under `opposing`.
- `library/frontier-2020s/crabtree-2026-peaceful-resistance-evidence.md:77`: same. The first claim lists it under `opposing`; the second links it in the text.
- `library/frontier-2020s/chenoweth-2026-evidence-surprisingly-strong.md:67`: same. The first claim lists it under `supporting`, no unit added.
- `exams/exam-evidence-and-dead-claims.md:179`: "not dead, because the raw gap reappears in a critic's recount". The claim now gives five reasons; the held re-analysis reproduces the coefficients and finds the adjusted lead not robust (R6 lead, unchanged).
- `exams/exam-predict-and-forecast.md:133` and `methods/forecasting.md:96`: the claim now carries a rule that the two-to-one figure is a count for a named sample, never a base rate (R6 leads, unchanged).
- `map/8-movements-physical-crowds/mobilization/political-opportunity.md:56`, `map/4-collective-dynamics/thresholds-tipping/critical-mass.md:89`, `frontier/frontier-movements-and-mobilization.md:201`, `frontier/review.md:882`: not yet changed when I wrote; the impact bullets stand as written.

## Changelog rows owed

None. No grade changed.

## Checks run

- `python3 tools/wording_check.py --offline --cross --paths <both files>`: 0 prose hits, 0 long quotes. The cache holds few texts, so both files were also compared by script with the three Crossref abstracts, the OpenAlex abstract and the manuscript text: no shared run of 7 words.
- Frontmatter parsed; no duplicate key in either file.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: 0 errors. Both claims being `draft` raises warnings in the verified files that link them; they clear when the librarian signs.

## Not verified

- The full texts of the 2026 preprint and of the reply. Both claims say abstract only.
- The journal's typeset version of Dworschak. Page numbers are manuscript pages.
- The 2011 book, the Lehoucq essay and the 2016 answer to it. What the claims say about them is as relayed by Dworschak, and marked so.
