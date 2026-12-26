# Phase 8, step 2, item R4: recheck of draft cases, part A, digital and markets (skeptic, 2026-12-26)

14 cases rechecked against `git diff ebc3b01`. Fails: none. Pass: 12. Minor, fixed in place: 2.

A work file, not a repo note. It holds no source text. Each verdict is recorded in the case's `skeptic_recheck_p8`.

| case | verdict | what was compared |
|---|---|---|
| `facebook-emotional-contagion-2014` | pass | Ferrara sentence against the cached abstract; the three places that give a Kramer d value (see below). |
| `ice-bucket-challenge-2014` | pass | 2 Timeline sentences against the Sohn feature and the Ni full text. |
| `ira-troll-farm-2016` | minor | Dutta sentences against the note and the arXiv v2 PDF, by printed page label; 8 absence lines; DellaVigna sentence; 3 frontmatter pointers. |
| `kony-2012` | pass | 3 sentences against the Gregory essay text and the Pew report page. |
| `meta-election-studies-2020` | pass | Asimovic sentences against both notes and the Bosnian abstract and full text; grade labels. |
| `qanon-2017-2021` | pass | 7 sentences against Papasavva, Zadrozny, Enders and the House resolution text. |
| `tiktok-tics-2021` | minor | Hartung sentence; the selection rival against the Hull and Martino notes and abstracts. |
| `war-of-the-worlds-1938` | pass | 5 sentences against the Pooley, Socolow and Potter pages. |
| `bitcoin-bubble-2017` | pass | 1 Timeline clause against the San Francisco Fed letter. |
| `dot-com-bubble-2000` | pass | 3 sentences against the Griffin and Brunnermeier abstracts. |
| `flash-crash-2010` | pass | 2 Timeline sentences against the joint report, pp. 1 and 17. |
| `gamestop-2021` | pass | 1 sentence against the Schultz abstract. |
| `silicon-valley-bank-run-2023` | pass | The split 9 to 10 March sentence against the Fed review note and PDF text. |
| `wall-street-crash-1929` | pass | 1 Timeline sentence against the Federal Reserve history essay. |

## Minor fixes made in place

1. `ira-troll-farm-2016`, frontmatter, `skeptic_fix_r7 > reasons`, Timeline item. The record still quoted one span from p. 174 of the Special Counsel report. The analyst kept it on the ground that the body holds no quote from that report. The body does hold one: four words in the 2013 Timeline bullet, cited to p. 14. Two quoted spans from one source break rule 3, so the span in the record is now described, not quoted. The analyst's `r5_2026_12_26` record still says one span was kept and that the body holds no quote; both statements are now out of date. I did not edit that record.
2. `tiktok-tics-2021`, Rival explanations, selection bullet. "Both patient sources that report exposure" is now "Both patient sources whose abstracts report exposure". Reason: the count was wider than what the case read. See the librarian request below. This is a narrowing and adds no fact. If the orchestrator counts it as substance under W34, it needs a second key.

## Could not check

- Kramer effect sizes (`facebook-emotional-contagion-2014`): d = 0.02 and d = 0.001 were not re-opened. The source note holds no effect size. One call to the Europe PMC REST API for PMC4066473 (`fullTextXML`) answered 500 on 2026-12-26; no second route was tried. All three places that give a d value are attributed, located and marked "not re-opened on 2026-12-26", which the brief accepts. Still open: whether d = 0.02 sits in para 10 or para 11.

## For the librarian

- `pringsheim-2021-functional-tic-like-behaviors`: the note says the registry figures were not in the part read. The wording cache holds the open full text (PubMed Central, PMC8441698). It gives figures for the Calgary registry, including the number of patients with functional tic-like behaviours, how many reported exposure to social media creators with tics, and a sentence saying that such exposure was not reported by every patient at the other centres. Extending the note would let `tiktok-tics-2021` name three patient sources on exposure, one of them with a comparison group of primary tic patients. Any extension needs the citer check of W30: `tiktok-tics-2021` cites this note at its opening section, title and record only.
- `kramer-2014-facebook-emotional-contagion`: the gap stands (the two d values and the paragraph for d = 0.02).
- `federal-reserve-2023-svb-review`, Key findings: the bullet that ends with the 85% sentence carries (pp. 4, 24); the note's own page record puts the 85% on p. 4 only. The case is now right; the note bullet could say so.

## For the analyst

- `ira-troll-farm-2016`: update the two out-of-date statements in `analyst_fix_p8 > r5_2026_12_26` (item 1 above), in a record only.
- `flash-crash-2010`, about 2:45 p.m.: the joint report gives this as what the firms reported to it. The case attributes it to the joint report, as the old sentence did. No error; a "firms told the agencies" hedge would be closer to p. 17.

## For the orchestrator

- `meta-election-studies-2020` does not link or name `time-ordered-feed-leaves-affective-polarization-unchanged`, so the downgrade to contested needed no label change there.
- `wall-street-crash-1929` (unchanged text, seen while reading): the locator rule in the Timeline lead names the first paragraph by its three opening words in quotation marks, and the counter-account holds a four-word quote from the same essay. The first is a period name used as a marker; I did not count it as a second quote. Naming the paragraph by subject would remove the question.
- The 14 cases now link cards, claims and notes that other agents hold in draft, so the validator's "verified file links ... draft" warnings for these cases stay until those files are re-signed.
