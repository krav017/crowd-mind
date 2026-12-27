# O3 apply: bubbles, skeptic (owner part)

Date: 2026-12-27. Impact file: `work/o3-impact-bubbles.md`. One file, changed.

## ledger/claims/bubbles-are-identifiable-in-advance.md (changed; now `status: draft`, librarian signs)

Written from `library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md` (Method, Key findings, Replication and critique, What it changes in the map). The abstract was opened again today at `https://api.openalex.org/works/doi:10.3386/w34903` and matches the note: 1792 to 2024, whole market and industry portfolios, the definition of a bubble, "extremely rare", the 2019 analysis carried to 2024 and repeated out of sample on Cowles data 1871 to 1938, booms no reliable predictor of crashes, higher later volatility with large gains and large losses both more likely. OpenAlex: type report, not retracted, 0 citing works.

| place | change | note section |
|---|---|---|
| `opposing` | `goetzmann-2026-bubbles-booms-crashes` added after the 2015 note | What it changes in the map; ruling in the impact file |
| Against, 2015 bullet | names the second count by the same first author: United States shares, 1792 to 2024, working paper, abstract only, definition of a bubble, bubbles extremely rare, no count or rate read, one unit with the 2015 count; points to the paragraph that carries the test of the 2019 paper | Method (definition), Key findings, Independence |
| paragraph after the list | the "no source note yet" line and the bare URL are gone. The paragraph links the note and keeps every earlier fact: analysis carried through 2024, test on 1871 to 1938 data, 2019 findings repeated, booms no reliable predictor of crashes, higher volatility, which findings not stated, full text not read, same first author as 2015, neither a confirmation nor a refutation of the crash-probability result. Added from the note: not peer reviewed, February 2026; large rises and large falls both more likely; the abstract does not say whether the crash and volatility statements come from the market, the industries or both; why it is filed under opposing and what it grants to the other side; no independent unit; the abstract calls only the 1871 to 1938 part out of sample | Method (Record, Independence), Key findings, Replication and critique |
| Why not solid | links the note; says it is typed primary study and cannot count as a replication for the supporting side | Method (Type) |
| Down to dead | asks for the full text read and the note updated from it, plus a second independent test | Method |
| `grade_history` | row dated 2026-12-27, contested, grade unchanged | impact file, Grade rulings |
| frontmatter | `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, record `o3_p8`; `carryback_p8` and `librarian_carryback_p8` kept as history | brief |

Checks run:

- Units with `independent_groups` from `tools/validate.py` over the whole library: supporting 8 notes, 7 units (unchanged); opposing 7 notes, 6 units (6 before). The 2026 note joins the unit of goetzmann-2015 through `shares_authors_with`.
- Grade rule: all 8 supporting notes are `primary-study` (6) or `book` (2). None is a replication, meta-analysis or large preregistered study. Contested stands.
- Absence lines in the touched paragraphs, by library grep: "one test of the 2019 industry analysis from outside its team" (notes that link greenwood-2019: delong-1990, fama-2014, goetzmann-2015, greenwood-2022, goetzmann-2026; only the last tests it; a grep for "Greenwood" and for crash-probability wording finds no other test). "No supporting source is a replication, a meta-analysis or a large preregistered study" (evidence types read from the 8 notes).
- No "no note / outside find / without weight" line about the paper is left in the file.
- `python3 tools/wording_check.py --offline --cross --paths ledger/claims/bubbles-are-identifiable-in-advance.md`: 0 hits. The first run had one 8-token hit on the definition sentence against the abstract; the sentence was reworded.
- Frontmatter parsed with the validator's unique-key loader: no duplicate key.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: 3 errors, all in `work/r6-o3-leads.md` (broken link to the slug `mental-effort-lowers-later-self-control`, three times). Not my file. No error in the claim. The claim being `draft` raises 23 warnings in verified files that link it; they clear when the librarian signs.

## Bullets declined or applied differently

- L43, "The one outside test of the crash-probability result is right and stays": applied with a narrower wording. The file now says "the one outside test of the 2019 analysis held here". Reason: the abstract says the industry analysis was extended and its findings repeated, and does not name the findings, so calling the paper a test of the crash-probability result in particular says more than the note does (Method, "A test of that study's findings"; Key findings, "does not list which findings"). The reason for the grade is unchanged.
- `grade_history` row: the suggested text is kept in substance and extended with the unit count and the grade-rule reason. Same date, same grade.

Nothing else declined.

## Sibling check

Read as they stood when I wrote (the theorist and analyst had not yet changed them): `minsky-kindleberger-anatomy.md:60` ("no source note yet"), `market-reflexivity.md:62`, `collective-euphoria.md:51` and `:73`, `crypto-cycles.md:71`, `dot-com-bubble-2000.md:119`, `wall-street-crash-1929.md:106`, `crowd-patterns-in-markets.md:78`. All are on the impact file's worklist. Card and claim agree on weight once the cards scope "counted neither way" to the 2019 crash-probability finding: the claim says the same and files the paper under opposing by its stated conclusions, with no new unit.

## Twins for other owners

- `library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md:73`: says the paper "can now be linked" and sits in the unit of the 2015 paper "which the claim already lists as opposing". Since today the claim links the note and lists it under `opposing` itself (6 units before and after).
- `library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md:81`: lists the claim among files that name the study without a link. The claim now links it four times and carries it in `opposing`; it belongs under "Cards that depend on it".
- `mind/playbooks/detect-a-late-stage-mania.md:81` and `mind/07-failure-modes.md:44`: "the claim file records that the result is disputed" stays true; the dispute in the claim now rests on a linked note, abstract only, both halves stated (already an R6 lead).
- `exams/exam-predict-and-forecast.md:151`: summarises the claim with the 2015 count and the 2019 result only; the claim now also carries the outside test, unresolved (already an R6 lead).

## Changelog rows owed

None. No grade changed.

## Not verified

The full text of the 2026 working paper. The claim says so in three places.
