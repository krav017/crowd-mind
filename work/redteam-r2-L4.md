# Red-team round 2, part L4

Date: 2026-12-28. Auditor: skeptic. Round = 2.

**Counts: units 20, pass 12, minor 5, fail 3, fail rate 15% (3 of 20).**

Fails by class: W50 two (both JC), W54 one (firm).

Checks run on every unit: record at Crossref or OpenAlex (Open Library for the book, the open PDF or scan for the three reports); every Thesis, Method and Key findings line against the abstract or open page; later-item search (record flags, OpenAlex title and cited-by search, library grep); `tools/carryback.py --unit <slug> --min-score 3`; `tools/dependents.py --check` (20 notes, 0 stale); `tools/wording_check.py` online against each note's own source (16 with abstract, 5 with full text: 0 prose hits, 0 quote-rule hits at 7 tokens); my own 7-token run check against the abstract of every other DOI a note names and against 1,254 cached library source texts; `tools/absence_check.py` filtered to the 20 files; `tools/validate.py` (0 errors).

## Table

| # | unit | verdict | class | finding |
|---|---|---|---|---|
| 1 | library/bench/hess-2013-emotional-mimicry-social-regulation.md | pass | | Record and abstract match every line. |
| 2 | library/bench/hommes-2013-reflexivity-expectations-feedback.md | pass | | Record, abstract and open discussion paper match. |
| 3 | library/bench/house-of-commons-1721-committee-of-secrecy.md | pass | | Every figure found in the Internet Archive scan at the stated pages. |
| 4 | library/bench/howard-2018-ira-polarization-report.md | pass | | Repository page and OpenAlex record match; held IRA notes described correctly. |
| 5 | library/bench/iyengar-2012-affect-not-ideology.md | minor | W44 | Method says partisans' ratings of "their own side" are tracked; the opened abstract speaks only of dislike of opponents. |
| 6 | library/bench/jayles-2017-social-information.md | pass | | Record and abstract match; "prediction, not a tested result" is true of this paper. |
| 7 | library/bench/jiang-2016-lying-or-believing.md | pass | | Record and abstract match; both later list-experiment abstracts match. |
| 8 | library/bench/jimenez-2019-prestige-bias-review.md | minor | W49 | Held same-group test brand-2021 and held critique chellappoo-2020 not named; no independence label, while brand-2020 points back at this note. |
| 9 | library/bench/johnson-1987-who-concert.md | pass | | Both DOIs resolve; abstract matches. |
| 10 | library/bench/jussim-2015-stereotype-accuracy.md | fail | W54 | Line 44 repeats a 7-word run from the Bian and Cimpian abstract. Also one W44 sentence at line 39. |
| 11 | library/bench/kassin-2017-killing-kitty-genovese.md | pass | | Record and abstract match every finding. |
| 12 | library/bench/kelley-2013-how-wise-are-crowds.md | pass | | OpenAlex record and abstract match (Crossref 429). |
| 13 | library/bench/khan-2016-collective-participation-identity.md | minor | W49 | "Treat the two as one source", but three notes carry the group label magh-mela-project. |
| 14 | library/bench/kruglanski-2014-significance-quest.md | fail | W50 | Held outside-lab meta-analysis da-silva-2023 of this theory is not mentioned. |
| 15 | library/bench/leung-2014-systematic-trading-omxh.md | pass | | Record and abstract match. |
| 16 | library/bench/levine-2008-responsive-bystander.md | pass | | OpenAlex record and abstract match (Crossref 429). |
| 17 | library/bench/london-assembly-2006-7-july-review.md | minor | W44 | Every report figure found at its paragraph; "different survivor accounts" for Drury 2009 is on no opened page or held note. |
| 18 | library/bench/lowenthal-1949-prophets-deceit.md | minor | W44 | "Psychoanalytic reading of the audience" is not on the one content page the note says it read. |
| 19 | library/bench/luskin-2002-considered-opinions.md | fail | W50 | Held luskin-2022 (21 Deliberative Polls, direct polarization test) is not mentioned; two "not verified here" lines are answered by held notes. |
| 20 | library/bench/mandel-2014-strategic-intelligence-forecasts.md | pass | | Record, abstract and affiliations match. |

## Failed units

### 10. library/bench/jussim-2015-stereotype-accuracy.md: fail, W54, firm

- Evidence. Line 44 of the note: "... concludes that doubt remains about the rationality of social judgments either way." The Crossref abstract of Bian and Cimpian 2017 (https://api.crossref.org/works/10.1017/s0140525x15002307, opened 2026-12-28) ends "... skepticism remains about the rationality of social judgments." Shared run: "remains about the rationality of social judgments", 7 consecutive words, outside quotation marks. The repo tool misses it because it compares a note only with its own source, and this commentary has no note.
- Correction. Reword, for example: "Its abstract, read on Crossref, separates generic from statistical beliefs about groups and holds that, on either reading, it is still open whether people judge others rationally."
- Second finding, W44, would be minor alone. Line 39: "They argue that using group information when judging a person can be rational when individual information is thin." The opened abstract (https://api.openalex.org/works/doi:10.1177/0963721415605257) only lists whether stereotypic rather than individuating information can be used rationally as one of the disputes the article addresses. The authors' answer and the "thin information" condition are not on the opened page. Correction: "The article takes up whether using group information, as opposed to information about the individual, can be rational; the abstract does not give the answer."
- The rest holds: record, the 11-word quote, the Bian and Cimpian record, no retraction.

### 14. library/bench/kruglanski-2014-significance-quest.md: fail, W50, JC

- Evidence. `library/frontier-2020s/da-silva-2023-significance-quest-meta.md` is a verified meta-analysis of this theory by an outside team. Its own Replication section calls itself the main independent quantitative check on [[kruglanski-2014-significance-quest]]. The Kruglanski note's Replication and critique (4 bullets) names Jasko 2016 and wolfowicz-2021 only. It says most support is in-house and labels "predicts weakly on its own" as the librarian's assessment, while the held meta-analysis gives numbers for that point. The held restatement `library/frontier-2020s/kruglanski-2022-significance-quest-theory.md` (same group label) is not linked either. `tools/carryback.py` lists da-silva-2023 as a candidate, score 5, route back.
- Correction. Add to Replication and critique: "[[da-silva-2023-significance-quest-meta]], a meta-analysis by an outside team (17 reports, 42 studies), found the theory's links significant but uneven: weakest for the need for significance itself (r = .15), stronger for the quest (.34), narrative (.24) and network (.26). All outcomes were intentions or attitudes, not behaviour. The theory was restated in [[kruglanski-2022-significance-quest-theory]]." Drop "This is the librarian's assessment" or tie the weak-prediction point to the r = .15 figure. Figures are as written in the da-silva note; I did not re-open that paper.
- JC because no sentence in the note is contradicted; the omission misleads on the state of independent evidence.

### 19. library/bench/luskin-2002-considered-opinions.md: fail, W50 (with W44), JC

- Evidence. Line 40: "The abstract does not itself say that groups failed to polarize. That reading comes from later accounts and was not verified here." Line 43: "that detail was not read on an opened page." The library holds `library/frontier-2020s/luskin-2022-deliberative-distortions.md` (two of the same authors, same group label deliberative-polling): 2,601 group-issue pairs from 21 Deliberative Polls, no routine polarization, slight moderation. The sibling claim `ledger/claims/group-polarization-in-deliberation.md` line 47 carries that study beside this note. `library/frontier-2020s/fishkin-2021-america-one-room.md` states moderators and balanced briefings as read in the article PDF. The note names only fishkin-2021 as later work.
- W44. Line 35: "Many changed their policy views." The opened abstract (https://api.openalex.org/works/doi:10.1017/s0007123402000194) says the article reports how much and how views changed; it gives no "many".
- Correction. Replication: add "The direct test came later: [[luskin-2022-deliberative-distortions]] pooled 21 Deliberative Polls (2,601 group-issue pairs) and found no routine polarization and slight moderation. It is from the same programme, so it is not independent." Replace the two "not verified here" and "not read on an opened page" sentences with pointers to luskin-2022 and fishkin-2021. Line 35: "The article reports how much and in what direction participants changed their policy views; the abstract gives no share." Figures are as written in the luskin-2022 note.
- JC because the two lines describe the note's own reading and were true when written; they are stale against held notes.

## Minor units

### 5. library/bench/iyengar-2012-affect-not-ideology.md: minor, W44

- Method: "The authors track how partisans rate their own side and the other side". The note says its basis is the OpenAlex abstract (https://api.openalex.org/works/doi:10.1093/poq/nfs038). That abstract speaks of Republicans and Democrats increasingly disliking their opponents; it does not mention ratings of one's own side.
- Correction: "The authors track how partisans feel about the opposing side over time" or add a locator from the full text for the own-side ratings.
- All else holds: record, erratum 10.1093/poq/nfs059, boxell-2024 line, Druckman and Levendusky 2019 abstract, no held note for the latter.

### 8. library/bench/jimenez-2019-prestige-bias-review.md: minor, W49

- The Replication section names one direct test, brand-2020-prestige-online. The library also holds `library/frontier-2020s/brand-2021-domain-specific-prestige.md` (same group, later; its note says the group "also produced" this review) and `library/frontier-2020s/chellappoo-2020-rethinking-prestige.md` (a later critique of the prestige-bias concept). Frontmatter line 16 `independence_group` is empty and there is no `shares_authors_with`, while brand-2020 carries `shares_authors_with: [jimenez-2019-prestige-bias-review]`.
- Correction: add `shares_authors_with: [brand-2020-prestige-online, brand-2021-domain-specific-prestige]` (after opening the author lists) and one sentence: "A second test from the same group is [[brand-2021-domain-specific-prestige]]; a later conceptual critique is [[chellappoo-2020-rethinking-prestige]]."
- Not failed: neither held item is a reply to or a failed replication of this review, and no sentence of the note is undercut.

### 13. library/bench/khan-2016-collective-participation-identity.md: minor, W49

- Line 37: "treat the two as one source for grading." Three notes carry `independence_group: magh-mela-project`: tewari-2012, hopkins-2015-explaining-effervescence and this one. The frontmatter label is right, so grading is not affected; the sentence is short by one.
- Correction: "Same project and overlapping authors as [[tewari-2012-mass-gatherings-wellbeing]] and [[hopkins-2015-explaining-effervescence]]; the three count as one source for grading. Pooled evidence: [[pizarro-2022-collective-effervescence-meta]]."

### 17. library/bench/london-assembly-2006-7-july-review.md: minor, W44

- Line 50: the picture of mutual help "matches [[drury-2009-london-bombings]], which drew on different survivor accounts". The Drury abstract and the held Drury note give counts (over 90 survivors, 56 witnesses) but not where the accounts came from. "Different" is on no opened page. The Drury full text was not re-opened (Figshare record has no file; CiteSeerX reset the connection).
- Correction: "which analysed accounts from over 90 survivors and 56 witnesses; whether any overlap with the committee's witnesses was not checked."
- Every report figure was found: paragraphs 2.1, 2.2, 2.4, 2.5, 3.10 to 3.14, 4.3, 4.5 to 4.7, 5.18, 5.19, 1.5, 1.12, 1.14.

### 18. library/bench/lowenthal-1949-prophets-deceit.md: minor, W44

- Line 43: "The book itself does not test its psychoanalytic reading of the audience". Line 34 says the contents were read on the Wikipedia article only. That article (opened 2026-12-28) does not use the word; it calls the book a psychosocial analysis. "Psychoanalytic" comes from background knowledge.
- Correction: "The book itself does not test its reading of the audience" or cite a page that calls the reading psychoanalytic.
- Record (Open Library OL14350900M: Harper, 1949, 164 pages), the review record (10.1086/220725) and the three linked-note lines hold. No copied run against the article text beyond the four heading names.

## Not re-opened

- Hess 2013: "reports no pooled numbers" and "narrative, selection not systematic" (full text paywalled).
- Kelley 2013, Khan 2016, Levine 2008: Crossref returned 429; records confirmed on OpenAlex only.
- Lowenthal 1949: the book itself; "measures no audience effects" rests on the article, not the book.
- Drury 2009 full text (see unit 17).
- Kruglanski and Luskin corrections: the figures quoted from da-silva-2023 and luskin-2022 are those in the held notes; the papers were not re-opened in this pass.
- Hosts that refused the wording tool: doi.org 403, www.pnas.org 403, papers.ssrn.com 403, www.nature.com 503. Not worked around.
- `tools/wording_check.py --cross` over the whole library did not finish in the time available. Replaced by my own 7-token check against 1,254 cached abstracts and texts: no run for any of the 20 notes. The cache was not complete (1,049 of about 1,206 notes).

## Outside finds (no note in the library; not fails)

- Hess and Fischer 2022, Cognition and Emotion 36(5), 785-793, doi 10.1080/02699931.2022.2103522. Same authors' later restatement of the mimicry model.
- Jayles and colleagues 2020, J. R. Soc. Interface 17(170), 20200496, doi 10.1098/rsif.2020.0496. Same team tested the incorrect-information prediction by experiment. Bears on the "prediction, not a tested result" line in the Jayles note and in the wisdom-of-crowds card.
- Nicholson and Huang 2022, American Political Science Review, doi 10.1017/s0003055422000946. List experiments on trust in China. Bears on jiang-2016.
- Shamaileh 2024, Political Science Research and Methods, doi 10.1017/psrm.2024.29. Critique of nonresponse as a measure of self-censorship. Bears on shen-2021 and jiang-2016.
- Barardehi and colleagues 2025, JFQA, doi 10.1017/s0022109025000043. Bears on the retail-flag method cited from the Kelley note.
- Bouchat and colleagues 2024, meta-analysis, doi 10.1177/13684302231223897; Baral, Nellis and Weaver 2025, AJPS, doi 10.1111/ajps.12967 (Kumbh Mela). Bear on khan-2016.
- Rovira and colleagues 2021, doi 10.1177/21582440211040076; Slater and colleagues 2013, doi 10.1371/journal.pone.0052766. Virtual-reality tests of shared identity and bystander helping. Bear on levine-2008.
- Sturgis, Roberts and Allum 2005, Public Opinion Quarterly, doi 10.1093/poq/nfi005. Critical reanalysis of Deliberative Poll opinion change. Bears on luskin-2002.
- Mandel and Barnes 2018, doi 10.1002/bdm.2055; Mandel and Irwin 2021, doi 10.1002/ffo2.98. Later reports from the same Canadian forecast data. Bear on mandel-2014.
- Bian and Cimpian 2017 (doi 10.1017/s0140525x15002307) and Druckman and Levendusky 2019 (doi 10.1093/poq/nfz003) are named in notes with "no note yet"; both lines are true.

## Tool notes

- `tools/wording_check.py --offline` reports nothing when the cache is empty; it must be run online with `--cache`.
- The wording tool compares a note with its own source only. A run copied from the abstract of a second paper that the note describes (unit 10) is outside its reach unless that paper has a note and `--cross` is run.

## Second look

Date: 2026-12-28. Agent: skeptic (second, did not audit this part). No repo file was edited. Each finding was checked against the repo line and the page it rests on, not against the auditor's record.

| # | unit | auditor | ruling | firmness |
|---|---|---|---|---|
| 5 | library/bench/iyengar-2012-affect-not-ideology.md | minor, W44 | confirmed-minor | na |
| 8 | library/bench/jimenez-2019-prestige-bias-review.md | minor, W49 | confirmed-minor | na |
| 10 | library/bench/jussim-2015-stereotype-accuracy.md | fail, W54, firm | confirmed-fail | firm |
| 13 | library/bench/khan-2016-collective-participation-identity.md | minor, W49 | confirmed-minor | na |
| 14 | library/bench/kruglanski-2014-significance-quest.md | fail, W50, JC | confirmed-fail | JC |
| 17 | library/bench/london-assembly-2006-7-july-review.md | minor, W44 | confirmed-minor (auditor's correction itself carries a copied run; replaced) | na |
| 18 | library/bench/lowenthal-1949-prophets-deceit.md | minor, W44 | confirmed-minor | na |
| 19 | library/bench/luskin-2002-considered-opinions.md | fail, W50 with W44, JC | confirmed-fail | firm on line 43 (W48); JC on the rest |

Counts: 8 rulings; 3 fails confirmed (2 firm, 1 JC; the auditor had 1 firm, 2 JC); 5 minors confirmed; 0 refuted; 0 upgraded; 0 downgraded. Three of the auditor's corrections are changed below (units 14, 17, 19).

### 5. iyengar-2012-affect-not-ideology: confirmed-minor (W44)

- Opened: note L32; https://api.openalex.org/works/doi:10.1093/poq/nfs038 (200, not retracted). The abstract says both parties' supporters increasingly dislike "their opponents" and speaks of "partisan affect". It has no word on ratings of a partisan's own side. The note names this abstract as its basis.
- Not contradicted by any opened page, so minor on the round 1 precedent (gorringe-2012, stott-1998: an unsupported detail word, uncontradicted, is minor). The full text is paywalled and was not opened.
- Correction, L32, second sentence: "The authors track how partisans feel about the opposing party over time, then test how strongly that feeling is tied to policy attitudes and to campaign exposure. The abstract does not say whether ratings of a partisan's own side were also tracked."

### 8. jimenez-2019-prestige-bias-review: confirmed-minor (W49)

- Opened: note L16 and L41; the three held notes (brand-2020 L17 and L56, brand-2021 L43, chellappoo-2020 L45); abstracts at OpenAlex for 10.1057/s41599-019-0228-7, 10.1371/journal.pone.0255346, 10.1038/s41598-020-68982-4 and 10.1007/s11229-020-02565-8 (all 200, none retracted); `tools/validate.py` L360 to L395.
- Not a W50 fail. The Chellappoo abstract argues against the prestige-bias account in general and examines two unnamed studies; it does not name this review. Brand 2021 is a test, not a reply to a review. `tools/carryback.py` gives chellappoo-2020 score 6 by route "hop", not "back". The sibling card and claim already carry both notes.
- The frontmatter point changes no count: `independence_units` reads `shares_authors_with` in either direction, so brand-2020's link already joins this note to the group. Mesoudi is on all three papers (OpenAlex author lists).
- Correction. After "success cues are absent." in L41 add: "The same group extended that test in [[brand-2021-domain-specific-prestige]] (397 participants): people preferred prestige earned on the same quiz topic over general prestige. A later conceptual critique of the prestige-bias account, written outside the cultural-evolution labs, is [[chellappoo-2020-rethinking-prestige]]; its abstract does not name this review." Optional, for symmetry only: `shares_authors_with: [brand-2020-prestige-online, brand-2021-domain-specific-prestige]`.

### 10. jussim-2015-stereotype-accuracy: confirmed-fail, firm (W54; W44 second)

- Opened: note L39 and L44; https://api.crossref.org/works/10.1017/s0140525x15002307 (200); https://api.openalex.org/works/doi:10.1177/0963721415605257 (200, not retracted).
- W54. The Crossref abstract ends "skepticism remains about the rationality of social judgments". L44 has "doubt remains about the rationality of social judgments either way", outside quotation marks. My own token check: one shared run of 7 tokens, "remains about the rationality of social judgments". It is the closing clause of a three-sentence abstract, not a title, name, number string or stock phrase. Firm.
- W44. The Jussim abstract lists "whether stereotypic (vs. individuating) information can be used rationally" as a controversy the article addresses. It gives no answer and no "thin information" condition. L39 states both as the authors' argument. Confirmed; minor alone.
- Correction to the auditor's L44 wording: "still open whether" is weaker than the abstract's "skepticism remains". Use: "Its abstract, read on Crossref, separates generic from statistical beliefs about groups and holds that, on either reading, there is still reason to doubt that people judge others rationally." (No run of 5 or more tokens with either abstract.)
- L39: "They take up the dispute over whether it can be rational to judge a person from group information instead of information about that person. The abstract lists the dispute and does not give their answer."

### 13. khan-2016-collective-participation-identity: confirmed-minor (W49)

- Opened: note L16 and L37; tewari-2012 and hopkins-2015 (frontmatter and Replication sections); https://api.openalex.org/works/doi:10.1111/pops.12260 (200; six authors, abstract matches the note).
- `grep -rl magh-mela-project library`: three notes. hopkins-2015 has the same six authors as this note and says "the three count as one group". The label on L16 is right, so no count changes. The sentence is short by one.
- Correction, L37: "Same project and overlapping authors as [[tewari-2012-mass-gatherings-wellbeing]] and [[hopkins-2015-explaining-effervescence]]; treat the three as one source for grading." I would not add the auditor's "Pooled evidence: [[pizarro-2022-collective-effervescence-meta]]" as it stands: no opened page says that meta-analysis includes this study. If it is added, write: "A meta-analysis of collective-effervescence studies by another team is [[pizarro-2022-collective-effervescence-meta]]; whether it includes this study was not checked."
- Twin: tewari-2012, Replication and critique, names khan-2016 only as the same project; it has the same gap.

### 14. kruglanski-2014-significance-quest: confirmed-fail, JC (W50)

- Opened: note L45 to L49; `library/frontier-2020s/da-silva-2023-significance-quest-meta.md` (L45, L53, L57); `library/frontier-2020s/kruglanski-2022-significance-quest-theory.md` (L26, L36); https://api.openalex.org/works/doi:10.1177/15248380231176056 (200, not retracted): 17 reports, 42 studies, every pooled association significant, strong for the quest, moderate for narrative and network, low for the need; https://api.openalex.org/works/doi:10.1177/17456916211034825 (200). `tools/carryback.py --unit kruglanski-2014-significance-quest --min-score 3`: da-silva-2023, score 5, route back.
- The held note is a meta-analysis by an outside team of the model this paper states, and it names this note as its target. The 2022 restatement note already cites it; this note does not. That is a later item the library holds (source-note check 3). No sentence here is contradicted: "much of the supporting evidence comes from the authors' own group" stays true, and the weak-prediction point is supported, not undercut. JC stands.
- Correction to the auditor's correction: "intentions or attitudes" is not what the held note says. It says every one of the 42 studies measured extremism as an intention (da-silva note L57, preprint PDF p. 13). Drop "or attitudes".
- Exact text. New bullet after the Wolfowicz bullet: "An outside team later pooled the tests: [[da-silva-2023-significance-quest-meta]], a meta-analysis of 17 reports holding 42 studies. Every pooled link to violent extremism was statistically significant, but the links were uneven: low for the need for significance itself, moderate for the narrative and for the network, strong for the quest (abstract). That note records the pooled correlations from the authors' preprint (need r = .15, quest r = .34, narrative r = .24, network r = .26), that every one of the 42 studies measured extremism as an intention, not an act, and that many of the pooled studies come from the theory's own authors." New bullet: "The same group restated the theory as a general account of motivation in [[kruglanski-2022-significance-quest-theory]]; that is not an independent test." L49, last sentence: "The breadth argument is the librarian's assessment; the low pooled link for the need itself in [[da-silva-2023-significance-quest-meta]] points the same way."
- Not re-opened: https://osf.io/6muyd/download returned 403. The four correlations and the intention line rest on the held note, which two earlier red-team passes read in the preprint.

### 17. london-assembly-2006-7-july-review: confirmed-minor (W44)

- Opened: note L50; `library/bench/drury-2009-london-bombings.md`; https://api.openalex.org/works/doi:10.1177/028072700902700104 (200); https://api.figshare.com/v2/articles/23325218 (200, no file attached).
- The abstract and the held note give "over 90 survivors and 56 witnesses" and nothing on where the accounts came from. The held note says the split between interviews and archived statements is not in the abstract. "Different survivor accounts" is on no opened page. It is an independence claim, so it matters, but no opened page contradicts it; minor on the round 1 precedent (gorringe-2012, "independent of the social identity group").
- Correction to the auditor's correction: "accounts from over 90 survivors and 56 witnesses" is an 8-token run from the Drury abstract. Use: "Its picture of mutual help matches [[drury-2009-london-bombings]], which coded accounts from more than 90 survivors and 56 witnesses. The abstract of that study does not say where its accounts came from, so overlap with the committee's witnesses is not ruled out."
- The report figures were not re-ruled: the task lists one finding.

### 18. lowenthal-1949-prophets-deceit: confirmed-minor (W44)

- Opened: note L34 and L43. My own request to the Wikipedia API was refused twice (HTTP 429, a rate-limit notice) and I did not try another route. I read the auditor's saved copy of the article (scratch folder `rt2-L4/dl/wiki_pod.txt`, saved 2026-12-28, 13,155 bytes): "psychosocial" appears twice, "psychoanal" and "Freud" not at all.
- The adjective is on no page the note says it read and is not contradicted. Minor.
- Correction, L43: "The book itself does not test its reading of the audience; no later test was searched for."

### 19. luskin-2002-considered-opinions: confirmed-fail, firm on line 43 (W48), JC on the rest (W50, W44)

- Opened: note L35, L40, L43; `library/frontier-2020s/luskin-2022-deliberative-distortions.md`; `library/frontier-2020s/fishkin-2021-america-one-room.md` (L36, L45); `ledger/claims/group-polarization-in-deliberation.md` L47; abstracts at OpenAlex for 10.1017/s0007123402000194, 10.1017/s0007123421000168 and 10.1017/s0003055421000642 (all 200, none retracted); the two open article PDFs at the cambridge.org locations OpenAlex lists (both 200).
- Line 43 is a false absence line today. It says the moderated, balanced-briefing design "was not read on an opened page". fishkin-2021 L45, a held note this note links at L40, says moderated small groups and vetted, balanced briefings were "read in the article PDF". I read that PDF: its section "Deliberative Poll" (pp. 1465 to 1466) describes the general design, with moderated small groups and briefing materials vetted for balance. The Luskin 2022 PDF, Data section, p. 1214, lists the design's features (random sample, random assignment to small groups, balanced briefing materials sent in advance, lightly moderated small-group discussion) and cites this 2002 article for the description. The addendum puts a false absence line under firm; "true when written" is the round 1 failure class, not an exemption.
- Line 40 and the omission stay JC. "That reading ... was not verified here" is still true of this poll alone: the 2022 abstract reports 2,601 group-issue pairs from 21 polls with no routine or strong polarization and faint moderation, and its Table 1 (p. 1215) lists the 1994 British crime poll among the 21, but no result is given for that poll by itself. The omission of the held direct test is real (the claim L47 carries it beside this note; the 2022 note links back here).
- W44 confirmed: "Many" is not in the abstract, which says only that the article reports how much and how views changed.
- Exact text, replacing the auditor's outline. L35: "Participants changed their policy views. The article reports the size and the kind of change; the abstract gives no share and no direction." L40, in place of the last two sentences: "The abstract does not itself say that groups failed to polarize. A direct test came 20 years later from the same programme. [[luskin-2022-deliberative-distortions]] pooled 2,601 group-issue pairs from 21 Deliberative Polls and found that polarization was neither routine nor strong; the faint drift was toward moderation (abstract). Its open full text lists the 1994 British poll on crime among the 21 (Table 1, p. 1215) and reports no result for that poll alone, so the reading is shown for the pooled polls, not for this one. Luskin and Fishkin are authors of both papers, so this is not an independent check." L43, in place of the sentence on moderation and briefings: "Deliberative Polls are moderated and supplied with balanced briefings. The 2022 paper points to this article for the design and names its features: a random sample, random assignment to small groups, balanced briefing materials sent beforehand and lightly moderated small-group talk ([[luskin-2022-deliberative-distortions]], open full text, Data section, p. 1214). [[fishkin-2021-america-one-room]] records the same features from its article PDF. The 2002 article itself was read only as an abstract."
- The fixer must open the 2022 PDF before writing the page locators (W55): https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A558DD331DA27A083672F5670316E936/S0007123421000168a.pdf/div-class-title-deliberative-distortions-homogenization-polarization-and-domination-in-small-group-discussions-div.pdf
- Twins that go stale with this fix (W49, W30): luskin-2022 note L36 ("Full text not read"), L45 ("That detail is not in this abstract and is also unverified in [[luskin-2002-considered-opinions]]"), L48 ("Which design features matter was not read") and its review line "not in ... any opened page in the library".

### Not re-opened

- https://osf.io/6muyd/download (Da Silva preprint): 403. Not worked around.
- The Wikipedia article "Prophets of Deceit": API returned 429 twice. Read only in the auditor's saved copy.
- Full texts of Iyengar 2012, Jussim 2015, Drury 2009 and Luskin 2002: paywalled or no file; abstracts only.
- The London report PDF and its paragraph figures: not part of the finding under review.
