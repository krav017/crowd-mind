# Red-team round 2, part L7: 20 library source notes

Date: 2026-12-28. Agent: skeptic. Round: 2. No repo file edited except this one. Scratch files are in the auditor's own scratch folder (`rt2-L7/`).

Counts: units 20, pass 5, minor 8, fail 7, fail rate 35% (7 of 20). Fails by firmness: 2 firm, 5 JC.

Each note was audited from scratch against pages fetched today. Earlier review records were not used as evidence. For every unit: record re-fetched (Crossref, OpenAlex, Open Library, Gutenberg or the cited page); abstract or page compared sentence by sentence; Crossref `update-to`, `updated-by`, `relation` and OpenAlex `is_retracted` read; `tools/carryback.py --unit <slug> --min-score 3`; every library note that links the unit read for contrast lines; `wording_check.py --offline --notes` (20 notes: 0 prose hits, 0 quote-rule hits) and `--cross --paths` (20 files: 0 prose hits, 0 long quotes); generated dependents line present in all 20.

Rule used for the held-item class, from the brief ("a later item that the library already holds in another note and that this note does not mention is a fail"). Firm: the unit's own sentence is wrong on an opened page or is contradicted by a held study, or a held failed replication is missing from the unit's own list of them. JC: a held note says in its own text that it contrasts with, qualifies or cuts against this unit and the unit is silent, or an absence line scoped to "this batch" ("not opened", "not verified here", "no source checks") is answered by held notes today. Minor: the note states the substance of the held item and only the link is missing, or a sentence has no opened page behind it.

| # | unit | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | `library/bench/van-knippenberg-2011-embodying.md` | minor | wrong small detail | na | Record matches; the "no abstract" line holds at OpenAlex, Crossref and Semantic Scholar. Line 39 says Steffens 2021 was written "with the authors of" haslam-2020; only two of the three book authors (Platow, Haslam) are on it. |
| 2 | `library/bench/vanzomeren-2008-simca.md` | minor | W44 | na | Every Thesis, Method and Key findings line matches the abstract (182 effects). Line 55 "Most pooled studies measure intentions or self-reported participation" is not in the abstract, and Method says the full text was not read. |
| 3 | `library/bench/von-rueden-2016-status-reproductive-success.md` | pass | | na | All figures match the abstract (288, 46, 33, r = 0.19, 0.80, -0.08, 0.15). No correction at Crossref. |
| 4 | `library/bench/walter-2019-continued-influence-meta.md` | minor | stale line | na | Abstract figures match (32 studies, 6,527, r = -.05, p = .045); six shared reference DOIs with Chan 2017 confirmed. Line 124 "No other card cites this note" is stale: `source-credibility` cites it (card line 52). |
| 5 | `library/bench/wermers-1999-mutual-fund-herding.md` | fail | W50, W49 | JC | Abstract and the Frey working paper (pp. 6-8, footnote 9) match. The held `sias-2004-institutional-herding` line 45 says its result "contrasts with the weak herding in" this study; the note's Replication and critique never names it. |
| 6 | `library/bench/white-1990-boom-crash-1929.md` | pass | | na | Matches the abstract at Crossref and OpenAlex; the three linked notes exist and are verified. |
| 7 | `library/bench/wilson-1993-source-effects-meta.md` | minor | W44, not re-opened | na | Record and the Pornpitakpan summary match. The abstract could not be opened today (Springer 503 on six tries; no abstract at Crossref, OpenAlex, Semantic Scholar), so 9% and 16% are not re-opened. Line 44 "It measures persuasion soon after exposure" names no opened page. |
| 8 | `library/bench/yamagishi-2008-shared-group-membership.md` | fail | W50, W49 | JC | Matches the abstract. The held `romano-2021-national-parochialism` (shares authors with this note; line 40: bias under private choice "fits less easily with a pure reputation account") is not named; card `social-identity-theory` line 78 says it "cuts the other way" on this study's point. |
| 9 | `library/bench/zadrozny-2018-three-conspiracy-theorists-qanon.md` | pass | | na | Every Key findings line found on the NBC page opened today (byline, 14 August 2018, 3 November 2017, "in November", Reddit then Facebook, the 8chan owner's account). No correction on the page. |
| 10 | `library/core-50/aliber-2023-manias-panics-crashes.md` | fail | wrong fact; W50, W48 | firm | Line 37 gives "five stages from displacement to revulsion" from the Saqib abstract; that abstract lists displacement, boom, overtrading, revulsion and tranquility. The same line says Garber's counter-argument was "not opened" and "not summarised here"; the library holds `garber-2000-famous-first-bubbles` and the abstract is on the Crossref record. |
| 11 | `library/core-50/asch-1956-minority-of-one.md` | fail | W50, W49 | firm | Line 48 lists one failed replication. The library holds a second (`lalancette-1990-asch-fails-again`) and `mori-2010-asch-without-confederates`, which found unanimity made almost no difference, against line 53 "one dissenter breaks most of the effect". Both sibling claims carry them. |
| 12 | `library/core-50/bak-coleman-2021-stewardship.md` | minor | W52 (narrow) | na | Matches the abstract; 17 authors; both PNAS letters confirmed. Line 38 "Neither record carries an abstract" holds at Crossref; the OpenAlex record of the authors' reply now carries its opening paragraph. |
| 13 | `library/core-50/bernays-1928-propaganda.md` | fail | W48 | JC | Line 51: "I did not open a source that measures those effects in this batch, so the size of the effect stays 'not verified' here." The library holds measured effects in notes that cite this one (`mercier-2017-how-gullible`, `shapiro-2021-tv-advertising`) and in `kalla-2018`, `coppock-2020`; the ledger grades the claim dead. |
| 14 | `library/core-50/bond-1996-culture-conformity.md` | minor | W44 | na | Abstract matches (133 studies, 17 countries, three surveys). Line 48 "Samples are mostly students, and study procedures differ between countries" is on no opened page; the note says the full text was not opened. |
| 15 | `library/core-50/brady-2017-moral-contagion.md` | fail | W50, W49 | JC | Line 49 "around 13% per word" and "for political elites it was found for negative moral language only". The held `candia-2026-moral-saturation` finds engagement falls with moral density; Brady 2019, cited at line 46, found the elite effect for moral-emotional language in general. |
| 16 | `library/core-50/haslam-2020-leadership.md` | pass | | na | Publisher abstract, Steffens (k = 128, N = 32,834), Barreto (35, 6,678, .49, .60, .35) and the 2025 third edition all match. |
| 17 | `library/core-50/kahneman-2011-thinking-fast-slow.md` | minor | W49, missing link | na | Open Library record, the blog post (31 studies, 12 articles, R-Index 14) and the 14 February 2017 comment match. Line 38 states the two-systems critique without linking the held `melnikoff-2018-mythical-number-two` and `evans-2013-dual-process-theories`, which both name this book. |
| 18 | `library/core-50/kuran-1995-private-truths.md` | minor | W44 | na | Record and the three held studies match. Line 49 "A standing objection is that the theory is hard to falsify" has no source; the orienting page the note names records Kuran's own answer that the prediction is falsifiable. |
| 19 | `library/core-50/mackay-1841-delusions.md` | fail | W48, W50 | JC | Line 41: "No source in this batch checks his South Sea or Mississippi chapters"; line 44 holds them "until checked against modern financial history". The library holds `hoppit-2002-myths-south-sea-bubble` (says it cuts against this book) and `garber-2000-famous-first-bubbles` (both episodes). |
| 20 | `library/core-50/osc-2015-reproducibility.md` | pass | | na | All six figures match the abstract; the comment, the response and Camerer 2018 (21, 13, 62%) match their abstracts. |

## Failed units

### 5. `library/bench/wermers-1999-mutual-fund-herding.md` (fail, JC)

The note's Replication and critique (lines 63 to 68) names lakonishok-1992, dasgupta-2011, frey-2014 and the six-month limit. It does not name `library/bench/sias-2004-institutional-herding.md` (verified), whose line 45 reads: "The result contrasts with the weak herding in [[lakonishok-1992-institutional-trading]] and [[wermers-1999-mutual-fund-herding]]. The difference is the measure: same-quarter clustering there, cross-quarter following here." The generated dependents line lists sias-2004 as a citer; the body is silent.

JC because the note already warns, through Frey, that its measure reads low, so the reading is not one-sided. A reader of this note alone still does not learn that a held study with another measure finds clear institutional herding.

Correction: add a bullet: "[[sias-2004-institutional-herding]] measures whether institutional demand follows last quarter's demand and finds that it does. The same-quarter measure used here cannot see that following, so 'little herding in the average stock' is a statement about this measure."

Confirmed and correct: OpenAlex and Crossref record (Journal of Finance 54(2)); abstract (1975 to 1994, little herding in the average stock, more in small stocks and among growth funds, 4 percent over the next six months); Frey working paper opened at the Stirling repository (36 pages): section 2.2.1 pp. 6-7, footnote 9 p. 7, the Table 3 remark p. 8.

### 8. `library/bench/yamagishi-2008-shared-group-membership.md` (fail, JC)

Line 41 backs the finding with balliet-2014 and sets tajfel-1971 against it. It does not name `library/frontier-2020s/romano-2021-national-parochialism.md` (verified; 42 nations), whose line 40 says it shares authors with this note and that "The bias under private choice fits less easily with a pure reputation account." The card `map/1-foundations-history/modern-turn/social-identity-theory.md` line 78 puts the two side by side: "The 42-nation study cuts the other way on this point: favouritism appeared under private choice too."

JC because the note already says reciprocity "does not explain everything". The held study is the direct later test of this note's knowledge condition by an overlapping team, and the card carries it while the note does not.

Correction: add after the Balliet sentence: "A later 42-nation study by an overlapping team found in-group favouritism under private as well as public choice, which fits a pure reputation account less well ([[romano-2021-national-parochialism]]; nations, not arbitrary groups)."

Confirmed and correct: record and abstract (dictator game, common against unilateral knowledge of membership, group heuristic model supported, no sample size in the abstract); balliet-2014 note (stronger under common knowledge; d = 0.19 with no interdependence).

### 10. `library/core-50/aliber-2023-manias-panics-crashes.md` (fail, firm)

1. **Wrong fact, line 37.** "with five stages from displacement to revulsion; that label was read in the abstract of Saqib (2001, doi 10.1590/0101-31572001-1462)". Opened today at `https://api.openalex.org/works/doi:10.1590/0101-31572001-1462` and at Crossref: the abstract lists "the five stages of displacement, boom, overtrading, revulsion, and tranquility". Revulsion is the fourth stage, tranquility the fifth. Twin: `map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md` line 22 (glossary: "revulsion: The final stage of a mania").
   Correction: "with five stages: displacement, boom, overtrading, revulsion and tranquility (abstract of Saqib 2001)". Check the card glossary line against the same abstract.
2. **Held note not linked, and a "not opened" line that is answered (W50, W48), line 37.** "Garber's 'Famous First Bubbles' (Journal of Economic Perspectives 1990, doi 10.1257/jep.4.2.35; MIT Press book 2000) is the usual counter-source ... its text and abstract were not opened, so its argument is not summarised here." The library holds `library/bench/garber-2000-famous-first-bubbles.md` (verified; publisher abstract read) and `garber-1989-tulipmania`. The 1990 article's abstract is on the Crossref and OpenAlex records opened today: it proposes market-fundamental explanations for the tulip, Mississippi and South Sea episodes.
   Correction: link `[[garber-2000-famous-first-bubbles]]` and give its thesis in one sentence; drop "not opened ... not summarised here".
3. **Held rivals that name this note, not mentioned.** `gorton-2020-good-booms-bad-booms` line "It rivals the psychological reading in ... [[aliber-2023-manias-panics-crashes]]"; `goetzmann-2015-bubble-investing` line 50 "the case histories in [[aliber-2023-manias-panics-crashes]] ... sample on the crashes". The note's own "cases are chosen and told to fit the pattern" has the second as its held evidence.
   Correction: add both links to Replication and critique.

Confirmed and correct: Crossref record (three authors, 2023, Springer); Open Library subtitle "Eighth Edition"; all 15 chapter titles at Crossref (`_1` to `_15`); 2005 edition has 13 chapters and no Bitcoin chapter; 1978 edition under 10.1007/978-1-349-04338-5 with Kindleberger alone; Morck 2022 abstract.

### 11. `library/core-50/asch-1956-minority-of-one.md` (fail, firm)

- Line 48 has one "Failed replication" bullet, `perrin-1981-asch-child-of-time`. The library holds `library/bench/lalancette-1990-asch-fails-again.md` (verified; "No conformity was observed"; its note calls itself "a second one after Perrin and Spencer"). The perrin note line 44 names it. `carryback.py`: score 7.
- Line 42 "One ally who gave the correct answer cut yielding sharply" and line 53 "The correct reading is mixed: ... one dissenter breaks most of the effect". The library holds `library/bench/mori-2010-asch-without-confederates.md` (verified): "Whether the majority was unanimous made almost no difference ... That contradicts Asch's unanimity result"; minority men did not conform. `carryback.py`: score 8.
- Both are in the sibling claims: `asch-minority-yields-to-wrong-majority` (opposing list and lines 25, 31) and `conformity-under-ambiguity-and-unanimity` (opposing list, line 61). The note is behind its claims.

Correction: add to Replication and critique: "A second failed replication is held: [[lalancette-1990-asch-fails-again]] made the stimuli more ambiguous and observed no conformity. [[mori-2010-asch-without-confederates]] rebuilt the situation with sincere majorities in Japan (104 students): minority women conformed, minority men did not, and unanimity made almost no difference." Change line 53 to say the dissenter result is Asch's own, known here from a secondary summary, and that one held study did not find it.

Confirmed and correct: record (Psychological Monographs 70(9), 1-70); every Key findings line is in the secondary summary the note names (about one third, 26% never, 12% nearly always, the partner, the three kinds of yielding, 123 male students from three universities); perrin (1 of 396), franzen (210, 33%, 25%), friend (99 accounts) match their notes; "Swiss sample" in the Bond note is on the open PLOS ONE text.

### 13. `library/core-50/bernays-1928-propaganda.md` (fail, JC)

Line 51: "Third, the book assumes strong, reliable effects of persuasion on mass behaviour. I did not open a source that measures those effects in this batch, so the size of the effect stays 'not verified' here."

The library holds the measurements, and two of the notes link this one:
- `library/bench/mercier-2017-how-gullible.md` line 49: "the modern position against the hypodermic picture in [[lebon-1895-crowd]] and [[bernays-1928-propaganda]]".
- `shapiro-2021-tv-advertising`: "Belief in advertising power outruns the evidence, which is itself a fact about the persuasion industry described in [[bernays-1928-propaganda]]".
- `kalla-2018-minimal-persuasive-effects`, `coppock-2020-political-advertising` and 11 more in the opposing list of `ledger/claims/mass-persuasion-is-easy.md` (grade dead; its line 21 names this book as asserting the claim).

JC because the line is scoped to "this batch" and is true as a record of that batch. Read today it says the repository has no measured effect to set against the book.

Correction: replace the two sentences with: "Third, the book assumes strong, reliable effects of persuasion on mass behaviour. Measured effects are small: see [[kalla-2018-minimal-persuasive-effects]], [[coppock-2020-political-advertising]], [[shapiro-2021-tv-advertising]] and the review [[mercier-2017-how-gullible]]; the ledger claim [[mass-persuasion-is-easy]] is graded dead."

Confirmed and correct: Gutenberg text (imprint Horace Liveright 1928, chapter list, "invisible government", Trotter and Le Bon with Wallas and Lippmann, the candour and labelled-source passage); Open Library 1928 H. Liveright; Murphree, Topic and Jansen abstracts; no note for Topic or Jansen (grep).

### 15. `library/core-50/brady-2017-moral-contagion.md` (fail, JC)

1. **Held study that qualifies the note's main reading (W50).** Line 49: "Moral-emotional wording is a real but modest correlate of sharing, around 13% per word in the pooled estimate." `library/frontier-2020s/candia-2026-moral-saturation.md` (verified; four authors, none on this paper; 1,621,147 observations on three platforms): engagement rose with moral loading and fell with moral density, peak at density 0.30; its note says it "partly opposes the per-word reading" and "A card should not say 'more moral words, more spread'". The card `virality-drivers` line 56 and the claim `moral-outgroup-content-spreads-further` carry it; this note does not.
2. **Own sentence against a study the note cites.** Line 49: "for political elites it was found for negative moral language only." That is Wang and Inbar 2022. Brady 2019 (doi 10.1037/xge0000532, abstract opened today at OpenAlex), cited at line 46, found the effect for elites' moral-emotional language in general, with expressions tied to religion and patriotism more impactful for conservative elites. The two elite studies disagree on valence as well as on side.
3. **Held conceptual critique that names this note, not mentioned.** `batson-2007-anger-at-unfairness`: "Studies such as [[brady-2017-moral-contagion]] count moral-emotional words. This paper says such expression may reflect group loyalty".

Correction: line 49 to "Moral-emotional wording is a real but modest correlate of sharing, about 13% per word in the lab's own pooled estimate. An outside study finds a ceiling: engagement rises with moral relevance and falls when moral words are packed densely ([[candia-2026-moral-saturation]]). The boost is mostly in-group. For political elites one study found it for negative moral language only and another found it for moral-emotional language in general." Add the Candia and Batson links to Replication and critique.

Confirmed and correct: abstract (563,312; 20% per word; within against between); Crossref has no update; replication abstract (849,266; 1.17; 27 studies, 5 labs, 4,821,006; 1.13, 1.06 to 1.20; XYZ model); Wang and Inbar abstract; Brady 2019 (286,255; conservative elites gained more).

### 19. `library/core-50/mackay-1841-delusions.md` (fail, JC)

Line 41: "No source in this batch checks his South Sea or Mississippi chapters." Line 44: "holds the South Sea and Mississippi accounts loosely until checked against modern financial history."

Held today:
- `library/bench/hoppit-2002-myths-south-sea-bubble.md` (verified) line 43: "it cuts against the colourful narrative in [[mackay-1841-delusions]]". `carryback.py`: critique, route back, score 6.
- `library/bench/garber-2000-famous-first-bubbles.md` (verified): sets out fundamentals accounts of the Mississippi and South Sea episodes.
- `temin-2004-riding-south-sea-bubble`, `dale-2005-south-sea-irrational`, `house-of-commons-1721-committee-of-secrecy` (the case `south-sea-bubble-1720` uses all of them).
- Also unmentioned, both naming this note: `mcclure-2017-tulipmania-timing` ("nothing in this abstract supports the ruin story in [[mackay-1841-delusions]]") and `goetzmann-2015-bubble-investing` line 50.

JC because the line is scoped to "this batch", and because the Hoppit abstract tests popular accounts in general and does not name Mackay. No held source checks Mackay's chapters line by line. Read today the two lines say the library holds no modern check on those episodes, and it does. Twin: `cases/markets/south-sea-bubble-1720.md` line 82 repeats the note's line.

Correction: replace the last sentence of line 41 with: "For the South Sea chapter the library holds [[hoppit-2002-myths-south-sea-bubble]], which argues that much of the popular account is later myth, and for both the South Sea and Mississippi chapters [[garber-2000-famous-first-bubbles]], which gives fundamentals readings. Neither traces Mackay's text line by line." Change line 44 "until checked against modern financial history" to name those notes.

Confirmed and correct: Gutenberg 24518 (1852 text, contents order), Open Library first publication 1841, Beckmann cited in the tulip chapter (open text line 3664), the Jonker notice in the Economic History Review (small circle, satirical pamphlets, same older accounts).

## Minor units

- **1. van-knippenberg-2011-embodying**, line 39. Steffens 2021 authors: Steffens, Munt, van Knippenberg, Platow, Haslam (OpenAlex, opened today). Reicher is not among them. Correction: "which he wrote with two of the three authors of [[haslam-2020-leadership]] (Platow and Haslam)".
- **2. vanzomeren-2008-simca**, line 55. "Most pooled studies measure intentions or self-reported participation in surveys and experiments." Not in the abstract (OpenAlex). The repository copies answered 403 (bot challenge) and were not worked around. The card `social-identity-model-of-crowds` line 74 repeats it ("They measure intentions and reported participation"). Correction: add "(not read in this paper; full text not opened)" or cite the page once it is read.
- **4. walter-2019-continued-influence-meta**, line 124. Stale hand-written line under the generated one. Correction: delete "No other card cites this note (searched: map/ for the slug, 2026-12-19)".
- **7. wilson-1993-source-effects-meta**, line 44. "It measures persuasion soon after exposure" has no opened page behind it (Method: only the abstract was read). Correction: cut the clause or mark it as not read. Figures not re-opened, see below.
- **12. bak-coleman-2021-stewardship**, line 38. "Neither record carries an abstract and I did not read the letter text, so its argument is not summarised here." True of both Crossref records. `https://api.openalex.org/works/doi:10.1073/pnas.2114477118` (opened today) now carries the opening paragraph of the authors' reply: current technologies were built to keep people engaged, not to improve information quality or well-being. The OpenAlex record of the Cheong and Jones letter carries an abstract from an unrelated paper on STEM PhDs, so the letter's own argument is still not open. Correction: "Neither Crossref record carries an abstract. OpenAlex shows the first paragraph of the reply (restating the paper's case); the letter's text was not read, so its argument is not summarised here."
- **14. bond-1996-culture-conformity**, line 48. No opened page for "Samples are mostly students, and study procedures differ between countries". Correction: mark as the note's own caution, not a finding of the paper, or cite the page.
- **17. kahneman-2011-thinking-fast-slow**, line 38. Correction: end the last sentence with "([[melnikoff-2018-mythical-number-two]]; the careful academic statement is [[evans-2013-dual-process-theories]])".
- **18. kuran-1995-private-truths**, line 49. The falsifiability objection has no source. The page the note names (`https://en.wikipedia.org/wiki/Preference_falsification`, opened today, section "Generating surprise") says Kuran argued in a 1995 article that his unpredictability prediction is falsifiable. Correction: name a source for the objection or mark it as the note's own, and add Kuran's answer. Advisory, not counted: `blair-2020-sensitivity-bias` and `frye-2017-putin-popularity` are held and sit in the critique sections of all three studies this note cites.

## Not re-opened

- van Zomeren 2008: full text (repository copies at VU, Groningen, Cardiff and the handle resolver, 403 bot challenge). The outcome-measure sentence rests on it.
- Walter 2019: accepted manuscript at Chapman (403 today, as the note says).
- Wilson and Sherrell 1993: the abstract. Springer answered 503 ("Backend is unhealthy") on six tries; Crossref, OpenAlex and Semantic Scholar carry none. 9 percent, "significant findings only", 16 percent and "benchmarks" are not re-opened. The "no abstract" lines for those three indexes hold.
- van Knippenberg 2011: no abstract anywhere tried; article type not confirmed (the note says so).
- Bond and Smith 1996, Asch 1956, Wermers 1999, White 1990: full texts closed. Asch findings rest on the secondary summary, as the note says.
- Bak-Coleman 2021: the five disciplines of the authors; the text of the Cheong and Jones letter (Europe PMC full-text endpoint 500).
- Aliber 2023: the book text; the Thesis is the standard summary and rests on chapter titles only.
- Kuran 1995: the four Crossref review records (no DOIs given in the note); the book.
- Kahneman 2011: the book; the 2020 Schimmack post (the 2017 post links it; not opened).
- Mackay: Garber 1989 "price series for single bulb varieties" (read in the held note only).
- Burton 2021: no abstract on OpenAlex; read in the held note and in the replication's abstract only.

## Outside finds (no note; not fails)

- Brown, Wei and Wermers 2013, Management Science 60(1), 1-20, doi 10.1287/mnsc.2013.1751 (abstract opened at OpenAlex): fund herds that follow analyst revisions show same-quarter price impact and then a sharp reversal from the mid-1990s. Bears on the Wermers note's "speeds up price adjustment".
- De Long and Shleifer 1991, Journal of Economic History 51(3), 675-700, doi 10.1017/S0022050700039619 (abstract opened at OpenAlex): closed-end fund premia put stocks at least 30 percent above fundamentals in late summer 1929. Bears on the White note and the 1929 case.
- Garber 1990, Journal of Economic Perspectives 4(2), 35-54, doi 10.1257/jep.4.2.35: abstract open at Crossref; the library holds the 2000 book, not the article.
- Already named inside the notes, still without notes: Carey 2022 (Walter note), Pornpitakpan 2004 (Wilson note), Topic 2021 and Jansen 2013 (Bernays note), Wang and Inbar 2022 and Brady 2019 (Brady note), Gilbert 2016, Anderson 2016 and Camerer 2018 (OSC note), Morck 2022 and Saqib 2001 (Aliber note), Cheong and Jones 2021 and the reply (Bak-Coleman note). The reply's OpenAlex record now carries its opening paragraph; the Cheong and Jones OpenAlex record carries an abstract from an unrelated paper.
- Griggs 2015 (doi 10.1177/0098628315569939), textbook coverage of Asch, cited on the secondary page the Asch note uses.

## Could not audit

None in full. `wilson-1993-source-effects-meta`: Key findings could not be compared with the abstract (see Not re-opened); it is given minor, not pass.
