# Cross-source wording triage: cases

- Date: 2026-12-26
- Agent: skeptic
- Brief: `work/brief-cross-triage.md` (phase 8, step 2, item R5)
- Input: `work/wording-cross-report.md`, every hit under a heading `### cases/...`
- Hits read: 136 of 136, in 33 case files (115 in the body, 21 in frontmatter records)
- Could not judge: 0
- No repo file was changed. This file holds no source text: a hit is named by file, line and the opening words of the case's own sentence, or by its record key.

## Counts by class

| class | body | frontmatter record | total |
|---|---|---|---|
| `generic` | 24 | 7 | 31 |
| `fact-string` | 25 | 0 | 25 |
| `quote` | 0 | 0 | 0 |
| `reword` | 66 | 14 | 80 |
| total | 115 | 21 | 136 |

All 21 frontmatter hits are of the `frontmatter-record` kind. Following the brief, each is classed `reword` (replace the stored wording by a pointer) or `generic`.
The 66 body `reword` hits sit in 65 sentences, so there are 65 replacement sentences: two runs in `london-bombings-2005` line 39 share one sentence. The 14 frontmatter `reword` hits need 9 pointer edits.
No hit sits inside quotation marks: the tool removes quoted spans before matching, and its report lists 0 long quotes for cases.

## Counts by folder

| folder | files with hits | hits | generic | fact-string | quote | reword (body) | reword (frontmatter) | files that need a reword |
|---|---|---|---|---|---|---|---|---|
| cases/digital | 8 | 47 | 13 | 8 | 0 | 20 | 6 | 7 |
| cases/markets | 9 | 20 | 3 | 4 | 0 | 8 | 5 | 6 |
| cases/movements | 7 | 23 | 4 | 6 | 0 | 12 | 1 | 7 |
| cases/physical | 9 | 46 | 11 | 7 | 0 | 26 | 2 | 8 |
| all | 33 | 136 | 31 | 25 | 0 | 66 | 14 | 28 |

- Files with a body reword: 25.
- Files where only a frontmatter record needs a pointer: 3 (`silicon-valley-bank-run-2023`, `gezi-park-2013`, `mina-hajj-crush-2015`).
- Files with no action: 5 (`covid-infodemic-2020`, `crypto-cycle-2021`, `south-sea-bubble-1720`, `tulip-mania-1637`, `hillsborough-1989`).

## How the classes were applied

- `generic`: a name, a list of names or parties, an office or place, a legal procedure, a survey item or answer scale, a statistical or method phrase, a duration or date string, or a run found in 2 or more sources.
- `fact-string`: the run is a figure with its unit and object, joined by at most one plain verb, and the rest of the sentence is the case's own.
- `reword`: the run carries a clause of the source (subject, verb and object in the source's order), or the sentence around a figure also follows the source's sentence. Case procedure 2 does not excuse this: the time, the number and the located citation must stay, the clause around them need not.
- Frontmatter records: `reword` when the record keeps a clause in the source's words (an old wording, a paragraph's opening words, a restated abstract); `generic` when it keeps a figure and its object.

## How the replacements were checked

- Each of the 136 hits was read in the case file beside the matched passage of the cached source text (abstract, open page or full text), so every replacement was written against the passage it must not follow. The 36 source notes cited in the replacements were then opened by script: all exist and all are `verified: true`. Every number in a replacement appears in the cached text or the note of the source it cites.
- All 65 replacement sentences were run through `tools/wording_check.py --offline --cross` as a scratch file outside the repository, against the full index of 1,461 source texts: 0 prose hits. One exempt number run remains (the range of percentage points in `ira-troll-farm-2016` line 212).
- A script compared each replacement with the sentence it replaces: the same numbers, times and units, and the same located citations in the same order. 0 differences.
- Every replacement keeps the case sentence's meaning and hedges. One adds a hedge the abstract has and the case lacked: "on average" in `facebook-emotional-contagion-2014` line 50.
- One claim was checked for substance on the way: `capitol-january-6-2021` line 92 says none of 26 sources was authorised. The report says so of all 26 (the passage on the first 3 is repeated for the other 23). The claim stands.
- A second: `tiktok-tics-2021` line 48 says girls aged 12 to 17 and cites the abstract, while the matched full-text passage is a different sentence, on girls aged 5 to 11. The cached abstract was re-read: it gives 12 to 17. The bullet stands.

## For the orchestrator

1. The rewords touch Timeline bullets and who-moved-first claims in cases that are `verified` under procedure 2. Each replacement keeps its numbers and locator, so the located check should hold, but the two-key rule applies: the analyst applies them, the skeptic re-signs the changed lines.
2. Priority, if the work must be split. As far as I know, text written by the US federal government carries no copyright in the United States. That covers the matched passages of the Special Counsel report, the CFTC-SEC report and CFTC release, the FSOC report, the Senate review, the Justice Department reports, the House resolution, the 9/11 Commission report and the NIST investigation. Rule 3 asks for own words whatever the licence, so those hits stay `reword`, but the exposure is lowest there. It is highest for the news features, essays and journal abstracts: `war-of-the-worlds-1938`, `ice-bucket-challenge-2014`, `kony-2012`, `qanon-2017-2021` (lines 72, 73, 81, 111, 119), `dot-com-bubble-2000`, `gamestop-2021`, `tea-party-2009`, `london-riots-2011`, `the-who-cincinnati-1979`, `tahrir-square-2011`, `occupy-wall-street-2011`, `itaewon-crush-2022`. This is my reading of the law, not a checked fact.
3. Outside the hit list, seen while reading: `ira-troll-farm-2016` line 100 (`skeptic_fix_r7 > reasons`) holds two quoted spans from the Special Counsel report in one record. Rule 3 allows one quote per source. If line 109 gets its pointer, line 100 can point too.

## Tables

The `action` cell starts with the opening words of the case's sentence (or the record key), then gives the reason or the replacement. A replacement swaps in for the whole sentence or clause named, up to and including its citation.

### cases/digital/covid-infodemic-2020.md (3)

| line | class | action |
|---|---|---|
| 26 | `generic` (frontmatter-record) | `review > fixes`, item "omitted counter-evidence added from the Altay". Two percentages and their objects; the verb and the outlet label are the record's own. No action. |
| 59 | `fact-string` | "Seen: per Altay and colleagues, untrustworthy". Two percentages with their objects, as the cited abstract gives them. No action. |
| 91 | `fact-string` | "Published in 2019: per Grinberg and". Two percentages joined by one plain verb; the words around them are the case's own. No action. |

### cases/digital/facebook-emotional-contagion-2014.md (1)

| line | class | action |
|---|---|---|
| 50 | `reword` | "Twitter data did: per Ferrara and". Replace with: Twitter data did: per Ferrara and Yang's abstract, what users saw before posting was on average 4.34% more negative than baseline ahead of a negative post, and 4.50% more positive ahead of a positive post ([[ferrara-2015-measuring-emotional-contagion]], abstract). |

### cases/digital/ice-bucket-challenge-2014.md (4)

| line | class | action |
|---|---|---|
| 40 | `reword` | "It then travels through established fundraising". Replace with: From there it reaches Pete Frates of Boston, who used to play baseball and has many followers on social media, by way of fundraising networks that already existed. |
| 42 | `reword` | "Per Ni and colleagues, citing another". Replace with: Per Ni and colleagues, citing another report, Facebook alone carried more than 17 million challenge videos, and those drew more than 10 billion views from more than 440 million people ([[ni-2014-ice-bucket-transmissibility]], introduction, para 1). |
| 60 | `generic` | "Per Sohn's feature, an analysis of". Method phrase with a sample size and a company name; the findings after it are in the case's words. No action. |
| 64 | `generic` | "Per Ni and colleagues, higher net". Confidence interval and adjustment phrase: statistical wording. No action. |

### cases/digital/ira-troll-farm-2016.md (10)

| line | class | action |
|---|---|---|
| 31 | `generic` (frontmatter-record) | `review > reaudit`, item "Fixed, omitted counter-evidence from Eady's full". A count and its object. No action. |
| 93 | `generic` (frontmatter-record) | `skeptic_fix_r7 > opened`, the OpenAlex entry for the Bail abstract. A count of measures and what they measure. No action. |
| 99 | `generic` (frontmatter-record) | `skeptic_fix_r7 > reasons`, item "Rival 1: 'at least 29 million". The figure, its object and the one verb the fix turns on. No action. |
| 109 | `reword` (frontmatter-record) | `skeptic_fix_r7 > changed`, the `old:` value at location Timeline, 16 February 2018 (run 1 of 2: the court). Replace the stored wording by a pointer: `old: first wording of the bullet; it shared two runs of 7 or more words with p. 174 (see reasons)`. The `old:` field keeps the very wording this fix removed from the body. |
| 109 | `reword` (frontmatter-record) | same `old:` value (run 2 of 2: the count of people and entities charged). Covered by the pointer above. |
| 130 | `generic` (frontmatter-record) | `second_key_r7 > checked`, item "Rival 1: p. 26 says the". Same figure string as line 99. No action. |
| 131 | `reword` (frontmatter-record) | `second_key_r7 > checked`, item "Timeline, 16 February 2018: p. 174" (run 1 of 2: the court). Replace the stored wording by a pointer: `Timeline, 16 February 2018: p. 174 gives the date, the court and the count of people and organisations charged, the IRA one of them. Bullet matches; locator p. 174 is right.` |
| 131 | `reword` (frontmatter-record) | same item (run 2 of 2: the count). Covered by the pointer above. |
| 204 | `fact-string` | "The Special Counsel report gives Facebook's". A count and its object; the run only forms across a comma between two list items. No action. |
| 212 | `reword` | "Per DellaVigna and Kaplan, Republicans gained". Replace with: Per DellaVigna and Kaplan, in towns whose cable systems carried Fox News the Republican vote share rose by 0.4 to 0.7 percentage points ([[dellavigna-2007-fox-news]], abstract). |

### cases/digital/kony-2012.md (3)

| line | class | action |
|---|---|---|
| 30 | `reword` | "Per Gregory's essay, the US group". Replace with: Per Gregory's essay, over about seven years the US group Invisible Children shows documentaries about northern Uganda in thousands of American schools, puts out roughly one major film a year, and builds a student base through screenings and public actions ([[gregory-2012-kony-video-advocacy]], opening section). |
| 33 | `reword` | "Pew's journalism project counts nearly 5". Replace with: Pew's journalism project counts nearly 5 million tweets on the video during its first week online ([[pew-2012-viral-kony-video]], para 11). |
| 40 | `reword` | "Pew's methodology page gives the survey" (the clause after the semicolon). Replace with: the report page itself gives nearly 5 million tweets for the video's first week online ([[pew-2012-viral-kony-video]], methodology page; para 11). |

### cases/digital/qanon-2017-2021.md (15)

| line | class | action |
|---|---|---|
| 38 | `generic` (frontmatter-record) | `review > fixes`, change "(4) Added from the opened full". Two percentages and their object. No action. |
| 72 | `reword` | "Per Papasavva and colleagues, an anonymous". Replace with: Per Papasavva and colleagues, an anonymous user called Q starts a thread on 4chan's /pol/ board and claims to work inside government with a high security clearance ([[papasavva-2022-gospel-according-to-q]], section 2.1). |
| 73 | `reword` | "Per Zadrozny and Collins, two moderators". Replace with: Per Zadrozny and Collins, in November 2017 two people who moderated the 4chan board Q used got in touch with a YouTube creator, by her own blogs and videos; |
| 81 | `reword` | "Per Papasavva and colleagues, Reddit bans". Replace with: Per Papasavva and colleagues, Reddit bans r/greatawakening, whose highest volume was twice the highest that r/CBTS_Stream reached ([[papasavva-2022-gospel-according-to-q]], section 5.3). |
| 83 | `generic` | "Per Pew, the share of US". The survey's answer categories; they must be named as asked. No action. |
| 84 | `reword` | "Per Enders and colleagues, more than". Replace with: Per Enders and colleagues, more than 80 candidates for Congress who back QAnon run in 2020 primaries ([[enders-2021-who-supports-qanon]], abstract). |
| 85 | `reword` | "Its preamble quotes an FBI assessment". Replace with: Its preamble quotes an FBI assessment second hand and says Facebook, Twitter and Google had already taken down or barred groups and material tied to QAnon ([[us-house-2020-hres-1154-qanon]], para 6; para 11). |
| 86 | `generic` | "Per the NPR/Ipsos release, 1,115 US". Wording of the poll item, which the release itself gives as the item put to respondents. No action. |
| 88 | `generic` | "Per PRRI, in a survey of". Wording of a survey item; found in 2 sources. No action. |
| 99 | `fact-string` | "Per the same section, 20% of". Two percentages and their object. No action. |
| 111 | `reword` | "Per Papasavva and colleagues, dissemination on". Replace with: Per Papasavva and colleagues, the drops at first spread on Reddit through only a handful of subreddits, and after the bans volume fell but the drops persisted elsewhere on the web ([[papasavva-2022-gospel-according-to-q]], abstract; section 5.3). |
| 113 | `fact-string` | "Per Papasavva and colleagues, 20% of". Same figure string as line 99. No action. |
| 113 | `fact-string` | "Per Pew, in December 2019, 11". The sample the count is taken from. No action. |
| 119 | `reword` | "Their related-work section reports, from another". Replace with: Their related-work section reports, from another team's study, that from January to May 2020 the QAnon community on Twitter grew to almost twice its size ([[papasavva-2022-gospel-according-to-q]], section 2.3). |
| 134 | `generic` | "Per PRRI, believers were 48% of". Label of a survey subgroup. No action. |

### cases/digital/tiktok-tics-2021.md (3)

| line | class | action |
|---|---|---|
| 27 | `reword` (frontmatter-record) | `review > notes`, item "Fixed half-done audit items: the review" (the clause on the German index creator). Replace the stored wording by a pointer: put `(by the creator's rank among German YouTube creators; see the Timeline)` in place of the bracketed description. The record says in terms that it copies the abstract's description. |
| 48 | `generic` | "Per the CDC report, weekly United". Name of the measure and the group counted. No action. |
| 62 | `reword` | "Per the Hartung follow-up of 30". Replace with: Per the Hartung follow-up of 30 patients, outcome did not depend on how a patient's daily time on social media had changed ([[hartung-2025-msmi-tic-followup]], abstract). |

### cases/digital/war-of-the-worlds-1938.md (8)

| line | class | action |
|---|---|---|
| 24 | `reword` (frontmatter-record) | `review > fixes`, fixes "(15) to (18) wording too close". Replace the stored wording by a pointer: the list names the removed phrases in the sources' own words. Put `the growth of the claimed audience` in place of the fourth list item, or cut the list to `four passages, see the body at the cited paras`. |
| 28 | `reword` | "Pooley and Socolow say several important". Replace with: Pooley and Socolow say several major CBS member stations, Boston's WEEI among them, dropped the play to air local programmes ([[pooley-2013-panic-myth]], para 10). |
| 31 | `reword` | "Socolow reports telephone lines jammed in". Replace with: Socolow reports that telephone lines were overloaded in New York City and in a handful of other cities ([[socolow-2008-hyped-panic]], opening section). |
| 31 | `fact-string` | "Potter reports that the New York". A named switchboard and its call count. No action. |
| 35 | `fact-string` | "Potter counts 1,770 letters to the". Two counts and the named recipients. No action. |
| 57 | `reword` | "Potter reports that 1,086 of the". Replace with: Potter reports favourable mail at all three addresses: 1,086 of the 1,770 letters to WABC, 91 percent of what the Mercury Theatre received, and roughly 40 percent of what reached the FCC ([[potter-2003-letters-fcc-war-worlds]], para 14). |
| 59 | `reword` | "Potter summarises what Cantril's interviewees said:". Replace with: Potter summarises what Cantril's interviewees said: to some it sounded like something other than a play; real news bulletins on the Munich crisis had lately been on the radio; and the fictional speakers were professors, astronomers and officials ([[potter-2003-letters-fcc-war-worlds]], para 11). |
| 65 | `reword` | "So did a Washington Post reader". Replace with: So did a Washington Post reader who was out on F Street while the play was on air and saw no hysteria, per Pooley and Socolow (para 13). |

### cases/markets/bitcoin-bubble-2017.md (1)

| line | class | action |
|---|---|---|
| 40 | `reword` | "Per the letter, the fall is". Replace with: Per the letter, the fall is clearly larger than the two earlier falls of 2017, and as of late April 2018 the price was still below the peak it reached before futures trading began ([[hale-2018-futures-bitcoin-prices]], para 10). |

### cases/markets/crypto-cycle-2021.md (1)

| line | class | action |
|---|---|---|
| 95 | `generic` | "Per the FSOC report, the hedge". Name of a legal procedure and its jurisdiction. No action. |

### cases/markets/dot-com-bubble-2000.md (4)

| line | class | action |
|---|---|---|
| 42 | `reword` | "Per the Griffin abstract, technology stocks". Replace with: Per the Griffin abstract, technology stocks went up more than five-fold in price, and institutions took up more of the new supply of technology shares than individuals did ([[griffin-2011-tech-bubble]], abstract). |
| 50 | `fact-string` | "Per the Ofek and Richardson abstract,". A return figure with its statistical name. No action. |
| 56 | `reword` | "Per the Griffin abstract, from 1997". Replace with: Per the Griffin abstract, from 1997 to March 2000 institutions took up more of the new supply of technology shares than individuals did; among institutions hedge funds bought hardest, while the most capital, net of flows, came from mutual funds and independent investment advisors ([[griffin-2011-tech-bubble]], abstract). |
| 58 | `reword` | "First, hedge funds, which cut positions". Replace with: First, hedge funds, which sold down their holdings of stocks shortly before those stocks fell ([[brunnermeier-2004-hedge-funds-bubble]], abstract), within a broad institutional sell-off at the March 2000 reversal ([[griffin-2011-tech-bubble]], abstract). |

### cases/markets/flash-crash-2010.md (6)

| line | class | action |
|---|---|---|
| 19 | `reword` (frontmatter-record) | `review > checks`, item "Re-check, procedure 2: re-opened CFTC release", sentence "Counted from the Washington, DC paragraph" (opening words of para 3). Replace the stored wording by a pointer: name each paragraph by its subject, not by its opening words: `para 3 is the paragraph on the five-year course of conduct (the sentence beginning In particular sits inside it), para 4 is the paragraph on switching the layering algorithm on and off, para 5 is the only paragraph on 6 May 2010`. |
| 19 | `reword` (frontmatter-record) | same sentence (opening words of para 4). Covered by the pointer above. |
| 40 | `reword` | "Per the joint report, US trading". Replace with: Per the joint report, worrying news on the European debt crisis met the US open, the cost of insuring against a Greek government default went up, and the euro started to drop steeply against the dollar and the yen at about 1 p.m. ([[cftc-sec-2010-flash-crash-findings]], p. 1). |
| 42 | `fact-string` | "Per the joint report, the Dow". Dollar figures, a percentage and the market they describe. No action. |
| 44 | `fact-string` | "Per the joint report, high-frequency traders,". A contract count and its object. No action. |
| 47 | `reword` | "Per the joint report, many cross-market". Replace with: Per the joint report, many firms that trade across markets said that by this time abnormal price moves had led them to switch those strategies off ([[cftc-sec-2010-flash-crash-findings]], p. 17). |

### cases/markets/gamestop-2021.md (1)

| line | class | action |
|---|---|---|
| 131 | `reword` | Second sentence of the bullet "Chance and outcome selection" (it ends with the Schultz citation). Replace with: Most stocks carry only a very small chance of a short squeeze ([[schultz-2024-short-squeezes]], abstract). |

### cases/markets/silicon-valley-bank-run-2023.md (4)

| line | class | action |
|---|---|---|
| 28 | `generic` (frontmatter-record) | `analyst_fix > changes`, item "Liquidity cascades: removed", sentence "The June 2026 revision reports no". A null finding named in the paper's technical terms. No action. |
| 45 | `reword` (frontmatter-record) | `critscan_fix > changed`, sentence "The revised framing of Richmond Fed" (run 1 of 3: where the deposits went). Replace the stored wording by a pointer: the sentence restates the revised abstract clause by clause. Put `The revised framing of Richmond Fed WP 24-10 (September 2024) is added: who ran and where the deposits went (line 67); the abstract's list of run drivers; where survivors borrowed; the count of runs against failures (line 58).` |
| 45 | `reword` (frontmatter-record) | same sentence (run 2 of 3: the list of run drivers). Covered by the pointer above. |
| 45 | `reword` (frontmatter-record) | same sentence (run 3 of 3: the two lenders). Covered by the pointer above. |

### cases/markets/south-sea-bubble-1720.md (1)

| line | class | action |
|---|---|---|
| 48 | `generic` | "Witnesses also said Secretary Craggs proposed". A list of named persons. No action. |

### cases/markets/tulip-mania-1637.md (1)

| line | class | action |
|---|---|---|
| 36 | `fact-string` | "French, citing Garber (1989, p. 556),". A fraction, its object and the interval. No action. |

### cases/markets/wall-street-crash-1929.md (1)

| line | class | action |
|---|---|---|
| 37 | `reword` | "The New York Fed asks several". Replace with: The New York Fed's repeated requests for a higher discount rate meet several refusals from the Board ([[richardson-2013-stock-market-crash-1929]], para 9). |

### cases/movements/black-lives-matter-2020.md (2)

| line | class | action |
|---|---|---|
| 45 | `fact-string` | "ACLED logs over 7,750 movement demonstrations". Counts and their places; a data sentence with no other plain form. No action. |
| 58 | `reword` | "The fact to explain is the" (the clause that starts "and, with one student walkout"). Replace with: and, together with one student walkout, a wider geographic reach than any other protest on record in United States history ([[pressman-2022-protests-under-trump]], abstract). |

### cases/movements/capitol-january-6-2021.md (4)

| line | class | action |
|---|---|---|
| 44 | `reword` | "Per the Senate report, a Capitol". Replace with: Per the Senate report, a Capitol Police update estimates 25,000 to 30,000 people at the Ellipse and records the rally organisers' plan for a march on the Capitol once the speech ends ([[us-senate-2021-capitol-attack-security-review]], p. 22). |
| 63 | `reword` | "Per the Senate report, only four" (the clause after the first citation). Replace with: and no threat assessment or bulletin warning of violence came from the FBI or from DHS ([[us-senate-2021-capitol-attack-security-review]], p. 1). |
| 92 | `reword` | "Of 26 FBI confidential sources in". Replace with: Of 26 FBI confidential sources in Washington for the events, none was authorised to go into the Capitol or into a restricted area, and none was told to encourage illegal acts ([[doj-oig-2024-fbi-sources-january-6]], pp. 4-5). |
| 98 | `reword` | "A Capitol Police update at 10:30". Replace with: A Capitol Police update at 10:30 a.m. already recorded the organisers' plan for a march on the Capitol once the speech ended ([[us-senate-2021-capitol-attack-security-review]], p. 22). |

### cases/movements/freedom-summer-1964.md (1)

| line | class | action |
|---|---|---|
| 51 | `reword` | "Per the federal report, COFO, one". Replace with: Per the federal report, COFO, which it ranks among Mississippi's most active civil rights groups, prepares a focused drive to register Black voters in the summer of 1964, publicised as Freedom Summer ([[us-doj-2016-neshoba-murders-report]], p. 5). |

### cases/movements/gezi-park-2013.md (2)

| line | class | action |
|---|---|---|
| 55 | `reword` (frontmatter-record) | `recheck_r6 > fixes`, item "Absence claim wider than its search", sentence "Demirel-Pegg p. 16 places a". Replace the stored wording by a pointer: `Demirel-Pegg p. 16 dates the clearing of the park only relative to a standing-man protest, two days earlier (the sentence can be read as 15 or 17 June)`. |
| 101 | `fact-string` | "Per Budak and Watts, in a". A sample size and its object. No action. |

### cases/movements/occupy-wall-street-2011.md (7)

| line | class | action |
|---|---|---|
| 45 | `fact-string` | "Per the Twitter study, more than". A percentage and the measure it applies to; the verb is the case's own. No action. |
| 48 | `generic` | "The city clears the park in". A common idiom of time after a two-word place. No action. |
| 50 | `generic` | "In Garcia v. Bloomberg, a federal". The list of defendants. No action. |
| 51 | `reword` | "Per the Twitter study, average Occupy". Replace with: Per the Twitter study, over 17 September 2011 to 31 August 2012 Occupy traffic averages 80.8% less in the later half of that span than in the earlier half. |
| 73 | `reword` | "The report says most protesters did". Replace with: The report says most protesters were at the camps for only part of the day, far more came for set marches, and the camps connected existing civil society groups ([[knuckey-2012-suppressing-protest]], p. 11). |
| 84 | `reword` | "The report says that within weeks". Replace with: The report says that within weeks the protests widened US political debate on the rich-poor gap, the bank bailouts and money in politics ([[knuckey-2012-suppressing-protest]], p. vi). |
| 91 | `generic` | "The court ruling cuts both ways:". The list of defendants, as in line 50. No action. |

### cases/movements/tahrir-square-2011.md (4)

| line | class | action |
|---|---|---|
| 26 | `reword` | "Per HRW, Egyptians begin peaceful street". Replace with: Per HRW, Egyptians begin peaceful street protests against Mubarak, in power for 30 years; they demand democracy, social justice and a stop to police abuse ([[hrw-2012-world-report-egypt]], introduction, para 1). |
| 30 | `reword` | "Per Hassanpour, a survey of protesters". Replace with: Per Hassanpour, a survey of protesters shows that Tahrir's share of all participation in Cairo fell significantly on day one of the disruption ([[hassanpour-2014-media-disruption]], abstract). |
| 35 | `fact-string` | "Per HRW, the military council refers". A count, its object and the legal venue. No action. |
| 56 | `fact-string` | "The fragility half fits the outcome:". Same figure string as line 35. No action. |

### cases/movements/tea-party-2009.md (3)

| line | class | action |
|---|---|---|
| 51 | `reword` | "Per the Williamson abstract, Tea Party". Replace with: Per the Williamson abstract, Tea Party activism reshapes many Republican primaries and raises turnout, but its results in the November general election are uneven ([[williamson-2011-tea-party-remaking]], abstract). |
| 68 | `generic` | "Per the study, in a survey". A date string. No action. |
| 70 | `fact-string` | "Nationally, that is the pattern: per". A percentage and its object. No action. |

### cases/physical/astroworld-2021.md (4)

| line | class | action |
|---|---|---|
| 38 | `generic` | "Per the task force, the festival". A place description with a venue name. No action. |
| 43 | `reword` | "Per the release, a police activity". Replace with: Per the release, a police activity log shows that police officers and firefighters had by then answered reports describing a mass casualty event ([[house-oversight-2021-astroworld-letter]], para 3). |
| 45 | `reword` | "Per the task force, ten attendees". Replace with: Per the task force, ten attendees die, one of them a boy aged ten, and hospitals take in hundreds more with critical injuries ([[texas-task-force-2022-concert-safety]], p. 4). |
| 77 | `reword` | "Under planning it says some artists". Replace with: Under planning it says there are artists on record as having urged attendees to disregard safety, and it calls for an attendee code of conduct with ejection rules ([[texas-task-force-2022-concert-safety]], p. 8; p. 9). |

### cases/physical/hillsborough-1989.md (1)

| line | class | action |
|---|---|---|
| 37 | `generic` | "Liverpool play Nottingham Forest in an". Name of the fixture and the ground. No action. |

### cases/physical/itaewon-crush-2022.md (2)

| line | class | action |
|---|---|---|
| 38 | `reword` | "Per Liang, fifty personnel are sent". Replace with: Per Liang, fifty personnel are sent to police stations after the third call, officers go to the Itaewon Station exits after the sixth and eighth, and twenty military police officers are put on traffic duty at 21:34 ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", para 5). |
| 40 | `reword` | "Per Liang, the Yongsan police chief". Replace with: Per Liang, at 22:18 the Yongsan police chief orders everyone available to the scene, and the first emergency rescue team arrives at 22:28 ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", para 5 and list item 3). |

### cases/physical/london-bombings-2005.md (10)

| line | class | action |
|---|---|---|
| 34 | `generic` | "Three bombs explode on Underground trains:". Two station names; found in 2 sources. No action. |
| 36 | `generic` | "The first ambulance reached Edgware Road". A clock time and a connective; the matched passage is about a different event. No action. |
| 36 | `fact-string` | "The first fire engine reached King's". A clock time and its object. No action. |
| 38 | `reword` | "Two police officers then led them". Replace with: Two police officers then walked them down the track, back to King's Cross; per the review, that was the first contact with passengers outside the first carriage ([[london-assembly-2006-7-july-review]], para 4.7). |
| 39 | `reword` | "Per the review, some passengers left" (run 1 of 2). Replace with: Per the review, some passengers got out unaided and went on foot to Aldgate or Liverpool Street station, while others stayed until someone in authority told them what to do ([[london-assembly-2006-7-july-review]], para 5.1). |
| 39 | `reword` | same sentence (run 2 of 2). Covered by the replacement above. |
| 40 | `reword` | "Per the review, doctors and trained". Replace with: Per the review, doctors and others trained in first aid left the British Medical Association building beside the bus to treat the injured, and the first ambulance arrived at 9.57 am ([[london-assembly-2006-7-july-review]], paras 2.69, 2.70). |
| 42 | `reword` | "The review says hundreds of people". Replace with: The review says hundreds of people drifted away from the scenes with no one looking after them ([[london-assembly-2006-7-july-review]], para 11.6). |
| 59 | `generic` | "The Piccadilly Line testimony fits: passengers". A duration string. No action. |
| 63 | `generic` | "Per the survey abstract, 31% reported". An odds ratio after a two-word noun: statistical wording. No action. |

### cases/physical/london-riots-2011.md (3)

| line | class | action |
|---|---|---|
| 32 | `reword` | "In the borough of Haringey, which". Replace with: In the borough of Haringey, which contains Tottenham, the pattern of action moves from joint attacks aimed at the police to looting. |
| 39 | `fact-string` | "Per the Home Office report, summarising". A count and its object. No action. |
| 69 | `fact-string` | "Per the report, 88% of arrestees". A percentage and its object. No action. |

### cases/physical/mina-hajj-crush-2015.md (3)

| line | class | action |
|---|---|---|
| 24 | `reword` (frontmatter-record) | `review > fixes`, fix "(1) 'orders a fast investigation' corrected:". Replace the stored wording by a pointer: `(1) 'orders a fast investigation' corrected: the page has the minister repeat that a fast probe has been ordered and does not say by whom (minister's statement, para 1)`. |
| 32 | `fact-string` | "The Saudi health minister says a". A clock time and the act it dates. No action. |
| 46 | `fact-string` | "The minister says a state of". Same string as line 32. No action. |

### cases/physical/st-pauls-riot-1980.md (10)

| line | class | action |
|---|---|---|
| 28 | `generic` | "The dated sequence comes from one". An office title. No action. |
| 30 | `generic` | "Per the Home Secretary's statement, police". A place name; found in 2 sources. No action on this run. The rest of the bullet is close to column 659 in two shorter runs; reword it with line 45 if the analyst is in the file. |
| 32 | `reword` | "Per the statement, reinforcements arrive but" (two sentences, to the citation). Replace with: Per the statement, the reinforcements that arrive are far fewer than the crowd, by then between 200 and 300 strong, which throws bottles, bricks and stones at them. A running fight follows, and police cars are turned over and burned ([[house-of-commons-1980-bristol-disturbance]], column 659). |
| 34 | `reword` | "Per the statement, during the evening". Replace with: Per the statement, that evening shops and other premises suffer considerable damage, a bank is set alight, and there is looting. |
| 37 | `reword` | "A Bristol member says the disturbances" (to the first semicolon). Replace with: A Bristol member says that calling the events a race riot is too simple and that this was not one community attacking another, and asks for a public inquiry; |
| 39 | `reword` | "Per Peplow's abstract, it took the". Replace with: Per Peplow's abstract, a public inquiry was granted only after worse violence in Brixton a year later had alarmed establishment figures enough ([[peplow-2018-public-inquiries-bristol-riot]], abstract). |
| 45 | `reword` | "Per the Home Secretary's statement, the". Replace with: Per the Home Secretary's statement, it began with police officers arriving at a club with a search warrant to carry out; the first act on record is a police action ([[house-of-commons-1980-bristol-disturbance]], column 659). |
| 55 | `generic` | "A Bristol member told Parliament that". A plain phrase naming two parties, in reported speech. No action. |
| 67 | `reword` | "The Home Secretary placed great weight". Replace with: The Home Secretary placed great weight on the chief constable's operational judgment and said that the fact that no one was killed or seriously injured went some way to justify it ([[house-of-commons-1980-bristol-disturbance]], column 667). |
| 100 | `reword` | "In the sources read, how St". Replace with: In the sources read, how St Pauls ended comes down to one line: police carrying riot shields went in, and by midnight order was back ([[house-of-commons-1980-bristol-disturbance]], column 659). |

### cases/physical/the-who-cincinnati-1979.md (2)

| line | class | action |
|---|---|---|
| 60 | `reword` | "A simulation thesis finds that a". Replace with: A simulation thesis finds that when a few agents at the rear push, people close to the front can be injured and jammed, and that letting the front signal backwards lowers force and injuries ([[henein-2008-crowds-made-of-people]], abstract). |
| 64 | `reword` | "Johnson found that people did not". Replace with: Johnson found that those trying to get in did not stampede across other people, and judged panic and craze models of little use here ([[johnson-1987-who-concert]], abstract). |

### cases/physical/world-trade-center-evacuation-2001.md (11)

| line | class | action |
|---|---|---|
| 27 | `reword` (frontmatter-record) | `review > notes`, fix "(2) 'before or against the stay-put". Replace the stored wording by a pointer: `(2) 'before or against the stay-put announcement' now also cites the Commission's p. 317, on what a merely advisory announcement would have changed for people already set on leaving`. |
| 35 | `reword` | "Per the investigation, announcements in WTC" (run 1 of 2: the announcements). Replace with: Per the investigation, no announcement reached WTC 1 occupants because the impact damaged the hardware, and the median time to start was 3 minutes between the ground floor and floor 76, and 5 minutes on floors 77 to 91 ([[averill-2005-wtc-occupant-behavior]], p. xxxiii). |
| 35 | `fact-string` | same sentence (run 2 of 2: the two median times). Two durations and their floor ranges. No action needed; the replacement above happens to clear this run too. |
| 36 | `fact-string` | "In its analysis the Commission says". A duration and the event it runs from. No action. |
| 38 | `reword` | "The Commission gives 8:49 for a". Replace with: The Commission gives 8:49 for a radio exchange in which the South Tower's deputy fire safety director told his North Tower counterpart that he was holding off an evacuation order until word came from the fire department, and places the public-address announcement only loosely at about the same moment ([[national-commission-2004-911-report]], p. 287). |
| 38 | `reword` | "Per the Commission, the announcement said". Replace with: Per the Commission, the announcement said the incident was in the other building, the South Tower was safe, and tenants should stay on their floors or go back to them ([[national-commission-2004-911-report]], pp. 287-288). |
| 38 | `reword` | "Per the Commission, the stay-or-return advice". Replace with: Per the Commission, the stay-or-return advice matched no written protocol, and its reason is unknown: the deputy director thought to have given it died, as did the complex's fire safety director ([[national-commission-2004-911-report]], p. 288). |
| 40 | `reword` | "Per the Commission, a second South". Replace with: Per the Commission, a second South Tower announcement told civilians they were free to start leaving in an orderly way if conditions called for it, and it too matched no prewritten instruction ([[national-commission-2004-911-report]], p. 289). |
| 48 | `reword` | "Per the Commission, most whose way" (the clause after the first citation). Replace with: and per the investigation no building announcement reached WTC 1 occupants at all ([[averill-2005-wtc-occupant-behavior]], p. xxxiii). |
| 52 | `generic` | "An independent survey of 1444 evacuees". Name of one factor in the abstract's list. No action. |
| 58 | `generic` | "A survey of 1444 evacuees lists". Same factor name as line 52. No action. |
