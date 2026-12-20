# Wording check, cross-source mode: token runs a file shares with another source

- Date: 2026-12-20
- Command: `python3 tools/wording_check.py --offline --quiet --cross --paths library map ledger cases frontier mind applications exams methods --report work/wording-cross-report`
- Minimum run: 7 tokens
- Files scanned: 1587
- Source texts in the index: 1461 from 1072 of 1188 library notes (abstracts 982, full texts 405, short open pages 74; `--cross-texts all`)
- Files with prose hits: 170
- Prose hits: 332 (body 268, frontmatter 64; shared with an abstract 138, with a full text or page only 194)
- Prose hits whose matched source the file links: 283; not linked: 49
- Prose hits found in 3 or more sources (likely a common phrase): 4
- Exempt runs: names 52, numbers 64, reference 11, title 22
- Quoted spans with 15 or more words from another source: 0
- Files left out (generated indexes, open texts): 6

## Counts by folder

| folder | files | files with prose hits | prose hits | in body | in frontmatter | shared with an abstract | matched source is linked | exempt runs | long quotes |
|---|---|---|---|---|---|---|---|---|---|
| applications | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| cases | 45 | 33 | 136 | 115 | 21 | 30 | 136 | 34 | 0 |
| exams | 6 | 2 | 4 | 3 | 1 | 2 | 1 | 0 | 0 |
| frontier | 34 | 14 | 39 | 18 | 21 | 12 | 35 | 36 | 0 |
| ledger | 86 | 17 | 29 | 19 | 10 | 20 | 28 | 8 | 0 |
| library | 1192 | 43 | 47 | 43 | 4 | 5 | 12 | 51 | 0 |
| map | 187 | 57 | 73 | 66 | 7 | 65 | 68 | 20 | 0 |
| methods | 7 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 |
| mind | 23 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |

## How to read this
A hit is a maximal run of consecutive tokens (lower-case letters and digits) that a file shares with the abstract or open full text of a library source. For a source note, its own source is left out: the plain mode reports those runs, and a run the plain mode already finds is not repeated here. `matched` names the library note the text is filed under. `linked` says whether the file links that note. A run found in 3 or more sources is likely a common phrase, not a copy.
The tokeniser, quote removal, run classes and matcher are those of the plain mode. A library title counts as a `title` run in any file. Candidates are found through one index of 7-token shingles, read after end-of-line hyphenation is undone, so a run that a source splits inside a word is missed here. Sources with no cached text are not compared. Runs are cut to 14 tokens. No source text is stored here.

## Prose hits

### cases/digital/covid-infodemic-2020.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 26 | frontmatter: review > fixes | 11 | 1 4 of web traffic and 6 8 of facebook engagement | tokens | 1 | yes | `altay-2022-quantifying-infodemic` abstract; `altay-2022-quantifying-infodemic` open page |
| 59 | body: Mechanisms that fired | 11 | 2 3 of web traffic and 14 0 of facebook engagement | tokens | 1 | yes | `altay-2022-quantifying-infodemic` abstract; `altay-2022-quantifying-infodemic` open page |
| 91 | body: What was foreseeable | 7 | 1 of individuals accounted for 80 of | tokens | 1 | yes | `grinberg-2019-fake-news-twitter` abstract |

### cases/digital/facebook-emotional-contagion-2014.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 50 | body: Mechanisms that fired | 9 | exposure to 4 34 more negative content than baseline | tokens | 1 | yes | `ferrara-2015-measuring-emotional-contagion` abstract; `ferrara-2015-measuring-emotional-contagion` full text |

### cases/digital/ice-bucket-challenge-2014.md (4)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 40 | body: Timeline | 12 | established fundraising networks to pete frates a former baseball player in boston | tokens | 1 | yes | `sohn-2017-ice-bucket-delivers` full text |
| 42 | body: Timeline | 12 | viewed more than 10 billion times by more than 440 million people | tokens | 1 | yes | `ni-2014-ice-bucket-transmissibility` full text |
| 60 | body: Mechanisms that fired | 8 | an analysis of 1 500 videos by the | tokens | 1 | yes | `sohn-2017-ice-bucket-delivers` full text |
| 64 | body: Mechanisms that fired | 10 | 1 06 to 2 50 adjusted for age and sex | tokens | 1 | yes | `ni-2014-ice-bucket-transmissibility` full text |

### cases/digital/ira-troll-farm-2016.md (10)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 31 | frontmatter: review > reaudit | 7 | at least 32 million us twitter users | tokens | 1 | yes | `eady-2023-ira-exposure-2016` full text |
| 93 | frontmatter: skeptic_fix_r7 > opened | 7 | measures of political attitudes and behaviors over | tokens | 1 | yes | `bail-2020-ira-twitter-attitudes` abstract; `bail-2020-ira-twitter-attitudes` full text |
| 99 | frontmatter: skeptic_fix_r7 > reasons | 9 | posts reached at least 29 million u s persons | tokens | 1 | yes | `mueller-2019-russian-interference-report` full text |
| 109 | frontmatter: skeptic_fix_r7 > changed > old | 9 | a federal grand jury in the district of columbia | tokens | 1 | yes | `mueller-2019-russian-interference-report` full text |
| 109 | frontmatter: skeptic_fix_r7 > changed > old | 7 | 13 russian nationals and three russian entities | tokens | 1 | yes | `mueller-2019-russian-interference-report` full text |
| 130 | frontmatter: second_key_r7 > checked | 9 | posts reached at least 29 million u s persons | tokens | 1 | yes | `mueller-2019-russian-interference-report` full text |
| 131 | frontmatter: second_key_r7 > checked | 9 | a federal grand jury in the district of columbia | tokens | 1 | yes | `mueller-2019-russian-interference-report` full text |
| 131 | frontmatter: second_key_r7 > checked | 7 | 13 russian nationals and three russian entities | tokens | 1 | yes | `mueller-2019-russian-interference-report` full text |
| 204 | body: Rival explanations | 7 | reached at least 29 million us persons | compact | 1 | yes | `mueller-2019-russian-interference-report` full text |
| 212 | body: What was foreseeable | 9 | republicans gained 0 4 to 0 7 percentage points | tokens | 1 | yes | `dellavigna-2007-fox-news` abstract |

### cases/digital/kony-2012.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 30 | body: Timeline | 9 | documentaries on northern uganda to thousands of us schools | tokens | 1 | yes | `gregory-2012-kony-video-advocacy` abstract |
| 33 | body: Timeline | 14 | nearly 5 million tweets about the video in the week after it was posted | tokens | 1 | yes | `pew-2012-viral-kony-video` open page |
| 40 | body: Timeline | 11 | nearly 5 million tweets about the video in the week after | tokens | 1 | yes | `pew-2012-viral-kony-video` open page |

### cases/digital/qanon-2017-2021.md (15)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 38 | frontmatter: review > fixes | 8 | that 20 of users made over 90 of | tokens | 1 | yes | `papasavva-2022-gospel-according-to-q` full text |
| 72 | body: Timeline | 7 | claiming to be a government insider with | tokens | 1 | yes | `papasavva-2022-gospel-according-to-q` full text |
| 73 | body: Timeline | 9 | two moderators of the 4chan board where q posted | tokens | 1 | yes | `zadrozny-2018-three-conspiracy-theorists-qanon` full text |
| 81 | body: Timeline | 9 | twice the volume of the r cbts stream peak | tokens | 1 | yes | `papasavva-2022-gospel-according-to-q` full text |
| 83 | body: Timeline | 9 | had heard a lot or a little about qanon | tokens | 1 | yes | `pew-2020-qanon-five-facts` open page |
| 84 | body: Timeline | 7 | more than 80 pro qanon congressional candidates | tokens | 1 | yes | `enders-2021-who-supports-qanon` abstract |
| 85 | body: Timeline | 7 | removed or blocked qanon groups and content | tokens | 1 | yes | `us-house-2020-hres-1154-qanon` open page (title not confirmed) |
| 86 | body: Timeline | 8 | a child sex ring are trying to control | tokens | 1 | yes | `ipsos-2020-npr-misinformation-poll` open page |
| 88 | body: Timeline | 7 | will sweep away the elites in power | tokens | 2 | yes | `prri-2021-qanon-american-politics` full text; `prri-2022-persistence-of-qanon` full text |
| 99 | body: Who moved first | 12 | 20 of users made over 90 of the comments on qanon subreddits | tokens | 1 | yes | `papasavva-2022-gospel-according-to-q` full text |
| 111 | body: Mechanisms that fired | 7 | limited to a few sub communities and | tokens | 1 | yes | `papasavva-2022-gospel-according-to-q` abstract; `papasavva-2022-gospel-according-to-q` full text |
| 113 | body: Mechanisms that fired | 7 | 20 of users made over 90 of | tokens | 1 | yes | `papasavva-2022-gospel-according-to-q` full text |
| 113 | body: Mechanisms that fired | 7 | the 100 most viewed youtube news channels | tokens | 1 | yes | `pew-2020-qanon-five-facts` open page |
| 119 | body: Strongest counter-account | 9 | almost doubled in size between january and may 2020 | tokens | 1 | yes | `papasavva-2022-gospel-according-to-q` full text |
| 134 | body: Rival explanations | 7 | of those who most trust far right | tokens | 1 | yes | `prri-2021-qanon-american-politics` full text |

### cases/digital/tiktok-tics-2021.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 27 | frontmatter: review > notes | 8 | the second most successful youtube creator in germany | tokens | 1 | yes | `mueller-vahl-2022-social-media-illness` abstract; `mueller-vahl-2022-social-media-illness` full text |
| 48 | body: Timeline | 7 | visits for tic disorders among girls aged | tokens | 1 | yes | `radhakrishnan-2022-pediatric-ed-mental-health` full text |
| 62 | body: Mechanisms that fired | 9 | in daily social media time had no influence on | tokens | 1 | yes | `hartung-2025-msmi-tic-followup` abstract; `hartung-2025-msmi-tic-followup` full text |

### cases/digital/war-of-the-worlds-1938.md (8)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 24 | frontmatter: review > fixes | 7 | more people claimed to have heard it | tokens | 1 | yes | `pooley-2013-panic-myth` full text |
| 28 | body: Timeline | 10 | several important cbs affiliates including boston s weei pre empted | tokens | 1 | yes | `pooley-2013-panic-myth` full text |
| 31 | body: Timeline | 9 | in new york city and a few other cities | tokens | 1 | yes | `socolow-2008-hyped-panic` open page |
| 31 | body: Timeline | 8 | the new york times switchboard counted 875 calls | tokens | 1 | yes | `potter-2003-letters-fcc-war-worlds` open page |
| 35 | body: Timeline | 7 | letters to the main cbs station wabc | tokens | 1 | yes | `potter-2003-letters-fcc-war-worlds` open page |
| 57 | body: Mechanisms that fired | 9 | were positive and roughly 40 percent of the letters | tokens | 1 | yes | `potter-2003-letters-fcc-war-worlds` open page |
| 59 | body: Mechanisms that fired | 8 | did not sound like a play radio had | tokens | 1 | yes | `potter-2003-letters-fcc-war-worlds` open page |
| 65 | body: Mechanisms that fired | 9 | reader who walked down f street during the broadcast | tokens | 1 | yes | `pooley-2013-panic-myth` full text |

### cases/markets/bitcoin-bubble-2017.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 40 | body: Timeline | 9 | price had not returned to its pre futures peak | tokens | 1 | yes | `hale-2018-futures-bitcoin-prices` open page |

### cases/markets/crypto-cycle-2021.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 95 | body: Timeline | 9 | for chapter 15 bankruptcy protection in the united states | tokens | 1 | yes | `fsoc-2022-digital-asset-risks` full text |

### cases/markets/dot-com-bubble-2000.md (4)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 42 | body: Timeline | 7 | technology stocks rose more than five fold | tokens | 1 | yes | `griffin-2011-tech-bubble` abstract |
| 50 | body: Timeline | 8 | average long run excess returns as low as | tokens | 1 | yes | `ofek-2003-dotcom-mania` abstract |
| 56 | body: Who moved first | 9 | independent investment advisors and mutual funds net of flows | tokens | 1 | yes | `griffin-2011-tech-bubble` abstract |
| 58 | body: Who moved first | 8 | positions in stocks that were about to decline | tokens | 1 | yes | `brunnermeier-2004-hedge-funds-bubble` abstract |

### cases/markets/flash-crash-2010.md (6)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 19 | frontmatter: review > checks | 8 | according to the complaint for over five years | tokens | 1 | yes | `cftc-2015-sarao-spoofing-complaint` open page |
| 19 | frontmatter: review > checks | 7 | the complaint alleges that defendants often cycled | tokens | 1 | yes | `cftc-2015-sarao-spoofing-complaint` open page |
| 40 | body: Timeline | 10 | at about 1 p m the euro began a sharp | tokens | 1 | yes | `cftc-sec-2010-flash-crash-findings` full text |
| 42 | body: Timeline | 7 | in the e mini had fallen from | tokens | 1 | yes | `cftc-sec-2010-flash-crash-findings` full text |
| 44 | body: Timeline | 9 | a net long position of about 3 300 contracts | tokens | 1 | yes | `cftc-sec-2010-flash-crash-findings` full text |
| 47 | body: Timeline | 7 | their cross market strategies because of the | tokens | 1 | yes | `cftc-sec-2010-flash-crash-findings` full text |

### cases/markets/gamestop-2021.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 131 | body: Rival explanations | 7 | for most stocks the probability of a | tokens | 1 | yes | `schultz-2024-short-squeezes` abstract; `schultz-2024-short-squeezes` full text |

### cases/markets/silicon-valley-bank-run-2023.md (4)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 28 | frontmatter: analyst_fix > changes | 7 | no change in run banks securities holdings | tokens | 1 | yes | `cipriani-2024-tracing-bank-runs` full text |
| 45 | frontmatter: critscan_fix > changed | 8 | to the largest banks and out of the | tokens | 1 | yes | `cipriani-2024-tracing-bank-runs` full text |
| 45 | frontmatter: critscan_fix > changed | 9 | solvency liquidity deposit concentration and coordination through public signals | tokens | 1 | yes | `cipriani-2024-tracing-bank-runs` full text |
| 45 | frontmatter: critscan_fix > changed | 8 | federal home loan banks and the discount window | tokens | 1 | yes | `cipriani-2024-tracing-bank-runs` full text |

### cases/markets/south-sea-bubble-1720.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 48 | body: Who moved first | 10 | of kendal her two nieces and the countess of platen | tokens | 1 | yes | `house-of-commons-1721-committee-of-secrecy` full text (title not confirmed) |

### cases/markets/tulip-mania-1637.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 36 | body: Timeline | 8 | one twentieth of its peak price a week | tokens | 1 | yes | `french-2006-dutch-monetary-tulipmania` abstract |

### cases/markets/wall-street-crash-1929.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 37 | body: Timeline | 7 | to raise its discount rate the board | tokens | 1 | yes | `richardson-2013-stock-market-crash-1929` full text |

### cases/movements/black-lives-matter-2020.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 45 | body: Timeline | 12 | more than 2 440 locations in all 50 states and washington dc | tokens | 1 | yes | `kishi-2020-acled-summer-demonstrations` full text |
| 58 | body: Who moved first | 7 | the broadest geographic spread of any reported | tokens | 1 | yes | `pressman-2022-protests-under-trump` abstract |

### cases/movements/capitol-january-6-2021.md (4)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 44 | body: Timeline | 7 | to march to the capitol after the | tokens | 1 | yes | `us-senate-2021-capitol-attack-security-review` full text |
| 63 | body: Who moved first | 10 | neither the fbi nor dhs issued a threat assessment or | tokens | 1 | yes | `us-senate-2021-capitol-attack-security-review` full text |
| 92 | body: Rival explanations | 8 | to enter the capitol or a restricted area | tokens | 1 | yes | `doj-oig-2024-fbi-sources-january-6` full text |
| 98 | body: What was foreseeable | 8 | planned to march to the capitol after the | tokens | 1 | yes | `us-senate-2021-capitol-attack-security-review` full text |

### cases/movements/freedom-summer-1964.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 51 | body: Timeline | 11 | cofo one of the most active civil rights groups in mississippi | tokens | 1 | yes | `us-doj-2016-neshoba-murders-report` full text |

### cases/movements/gezi-park-2013.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 55 | frontmatter: recheck_r6 > fixes | 7 | brutal clearance of the area two days | tokens | 1 | yes | `demirel-pegg-2018-gezi-escalation` full text |
| 101 | body: Mechanisms that fired | 8 | a panel of over 30 000 twitter users | tokens | 1 | yes | `budak-2015-spirit-of-gezi` abstract |

### cases/movements/occupy-wall-street-2011.md (7)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 45 | body: Timeline | 7 | on average 64 of their attention to | tokens | 1 | yes | `conover-2013-digital-evolution-occupy` full text |
| 48 | body: Timeline | 8 | the park in the middle of the night | tokens | 1 | yes | `knuckey-2012-suppressing-protest` full text |
| 50 | body: Timeline | 10 | claims against the city the mayor and the police commissioner | tokens | 1 | yes | `knuckey-2012-suppressing-protest` full text |
| 51 | body: Timeline | 10 | occupy traffic in the second half of the period from | tokens | 1 | yes | `conover-2013-digital-evolution-occupy` full text |
| 73 | body: Mechanisms that fired | 11 | most protesters did not stay in the camps around the clock | tokens | 1 | yes | `knuckey-2012-suppressing-protest` full text |
| 84 | body: Strongest counter-account | 8 | gap between rich and poor bank bailouts and | tokens | 1 | yes | `knuckey-2012-suppressing-protest` full text |
| 91 | body: Strongest counter-account | 8 | claims against the city the mayor and the | tokens | 1 | yes | `knuckey-2012-suppressing-protest` full text |

### cases/movements/tahrir-square-2011.md (4)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 26 | body: Timeline | 8 | social justice democracy and an end to police | tokens | 1 | yes | `hrw-2012-world-report-egypt` full text |
| 30 | body: Timeline | 10 | of total participation across cairo on the first day of | tokens | 1 | yes | `hassanpour-2014-media-disruption` abstract |
| 35 | body: Timeline | 8 | more than 12 000 civilians to military tribunals | tokens | 1 | yes | `hrw-2012-world-report-egypt` full text |
| 56 | body: Mechanisms that fired | 9 | referred more than 12 000 civilians to military tribunals | tokens | 1 | yes | `hrw-2012-world-report-egypt` full text |

### cases/movements/tea-party-2009.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 51 | body: Timeline | 8 | a mixed record in the november general election | tokens | 1 | yes | `williamson-2011-tea-party-remaking` abstract |
| 68 | body: Mechanisms that fired | 7 | about two weeks before election day 2010 | tokens | 1 | yes | `madestam-2013-tea-party-protests` full text |
| 70 | body: Mechanisms that fired | 8 | 86 of registered voters had heard of the | tokens | 1 | yes | `pew-2011-tea-party-religion` open page |

### cases/physical/astroworld-2021.md (4)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 38 | body: Timeline | 8 | in a parking lot structure at nrg stadium | tokens | 1 | yes | `texas-task-force-2022-concert-safety` full text |
| 43 | body: Timeline | 7 | to reports of a mass casualty event | tokens | 1 | yes | `house-oversight-2021-astroworld-letter` open page |
| 45 | body: Timeline | 7 | a ten year old boy and hundreds | tokens | 1 | yes | `texas-task-force-2022-concert-safety` full text |
| 77 | body: Strongest counter-account | 7 | some artists have a documented history of | tokens | 1 | yes | `texas-task-force-2022-concert-safety` full text |

### cases/physical/hillsborough-1989.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 37 | body: Timeline | 7 | an fa cup semi final at hillsborough | tokens | 1 | yes | `scraton-2013-legacy-hillsborough` abstract |

### cases/physical/itaewon-crush-2022.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 38 | body: Timeline | 7 | at 21 34 twenty military police officers | tokens | 1 | yes | `liang-2024-seoul-crowd-crush` full text |
| 40 | body: Timeline | 9 | all available personnel to the scene at 22 18 | tokens | 1 | yes | `liang-2024-seoul-crowd-crush` full text |

### cases/physical/london-bombings-2005.md (10)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 34 | body: Timeline | 7 | between king s cross and russell square | tokens | 2 | yes | `home-office-2006-london-bombings-account` full text; `london-assembly-2006-7-july-review` full text |
| 36 | body: Timeline | 7 | at 9 12 am and the first | tokens | 1 | yes | `london-assembly-2006-7-july-review` full text |
| 36 | body: Timeline | 7 | the first ambulance at 9 19 am | tokens | 1 | yes | `london-assembly-2006-7-july-review` full text |
| 38 | body: Timeline | 8 | back along the track to king s cross | tokens | 1 | yes | `london-assembly-2006-7-july-review` full text |
| 39 | body: Timeline | 12 | the train by themselves and walked to liverpool street or aldgate station | tokens | 1 | yes | `london-assembly-2006-7-july-review` full text |
| 39 | body: Timeline | 8 | others waited for instructions from someone in authority | tokens | 1 | yes | `london-assembly-2006-7-july-review` full text |
| 40 | body: Timeline | 7 | trained first aiders came out of the | tokens | 1 | yes | `london-assembly-2006-7-july-review` full text |
| 42 | body: Timeline | 11 | hundreds of people were left to wander off from the scenes | tokens | 1 | yes | `london-assembly-2006-7-july-review` full text |
| 59 | body: Mechanisms that fired | 7 | for 25 minutes to half an hour | tokens | 1 | yes | `london-assembly-2006-7-july-review` full text |
| 63 | body: Mechanisms that fired | 7 | by mobile phone odds ratio 1 7 | tokens | 1 | yes | `rubin-2005-london-bombings-stress` abstract |

### cases/physical/london-riots-2011.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 32 | body: Timeline | 8 | from collective attacks on police targets to looting | tokens | 1 | yes | `stott-2018-normative-dimensions-riot` abstract |
| 39 | body: Timeline | 7 | 1 984 people had appeared in court | tokens | 1 | yes | `home-office-2011-disorder-overview` full text |
| 69 | body: Strongest counter-account | 7 | 26 with more than ten previous offences | tokens | 1 | yes | `home-office-2011-disorder-overview` full text |

### cases/physical/mina-hajj-crush-2015.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 24 | frontmatter: review > fixes | 7 | reiterated that a quick probe is ordered | tokens | 1 | yes | `saudi-moh-2015-mina-statements` open page (title not confirmed) |
| 32 | body: Timeline | 8 | state of emergency was declared at 9 am | tokens | 1 | yes | `saudi-moh-2015-mina-statements` open page (title not confirmed) |
| 46 | body: Who moved first | 8 | state of emergency was declared at 9 am | tokens | 1 | yes | `saudi-moh-2015-mina-statements` open page (title not confirmed) |

### cases/physical/st-pauls-riot-1980.md (10)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 28 | body: Timeline | 7 | the chief constable of avon and somerset | tokens | 1 | yes | `house-of-commons-1980-bristol-disturbance` full text |
| 30 | body: Timeline | 7 | the st paul s area of bristol | tokens | 2 | yes | `house-of-commons-1980-bristol-disturbance` full text; `peplow-2018-public-inquiries-bristol-riot` abstract |
| 32 | body: Timeline | 7 | grown to between 200 and 300 and | tokens | 1 | yes | `house-of-commons-1980-bristol-disturbance` full text |
| 34 | body: Timeline | 8 | done to shops and other premises a bank | tokens | 1 | yes | `house-of-commons-1980-bristol-disturbance` full text |
| 37 | body: Timeline | 9 | the disturbances were not a race riot in the | tokens | 1 | yes | `house-of-commons-1980-bristol-disturbance` full text |
| 39 | body: Timeline | 9 | violence in brixton the following year before establishment figures | tokens | 1 | yes | `peplow-2018-public-inquiries-bristol-riot` abstract |
| 45 | body: Who moved first | 9 | officers visited a club to execute a search warrant | tokens | 1 | yes | `house-of-commons-1980-bristol-disturbance` full text |
| 55 | body: Mechanisms that fired | 9 | trust between the police and the west indian community | tokens | 1 | yes | `house-of-commons-1980-bristol-disturbance` full text |
| 67 | body: Strongest counter-account | 7 | without loss of life or serious injury | tokens | 1 | yes | `house-of-commons-1980-bristol-disturbance` full text |
| 100 | body: Lessons | 7 | police moved in with riot shields and | tokens | 1 | yes | `house-of-commons-1980-bristol-disturbance` full text |

### cases/physical/the-who-cincinnati-1979.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 60 | body: Mechanisms that fired | 8 | can cause injuries and jamming near the front | tokens | 1 | yes | `henein-2008-crowds-made-of-people` abstract; `henein-2008-crowds-made-of-people` full text |
| 64 | body: Mechanisms that fired | 7 | that people did not stampede over others | tokens | 1 | yes | `johnson-1987-who-concert` abstract |

### cases/physical/world-trade-center-evacuation-2001.md (11)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 27 | frontmatter: review > notes | 8 | advisory announcement would not have dissuaded those who | tokens | 1 | yes | `national-commission-2004-911-report` full text |
| 35 | body: Timeline | 7 | announcements in wtc 1 were not heard | tokens | 1 | yes | `averill-2005-wtc-occupant-behavior` full text |
| 35 | body: Timeline | 10 | from the ground floor to floor 76 and 5 minutes | tokens | 1 | yes | `averill-2005-wtc-occupant-behavior` full text |
| 36 | body: Timeline | 7 | within 12 minutes of the north tower | compact | 1 | yes | `national-commission-2004-911-report` full text |
| 38 | body: Timeline | 7 | he would wait to hear from the | tokens | 1 | yes | `national-commission-2004-911-report` full text |
| 38 | body: Timeline | 7 | should remain on or return to their | tokens | 1 | yes | `national-commission-2004-911-report` full text |
| 38 | body: Timeline | 8 | director believed to have made it and the | tokens | 1 | yes | `national-commission-2004-911-report` full text |
| 40 | body: Timeline | 8 | could begin an orderly evacuation if conditions warranted | tokens | 1 | yes | `national-commission-2004-911-report` full text |
| 48 | body: Who moved first | 7 | announcements in wtc 1 were not heard | tokens | 1 | yes | `averill-2005-wtc-occupant-behavior` full text |
| 52 | body: Who moved first | 7 | following a group or an emergent leader | tokens | 1 | yes | `gershon-2012-wtc-evacuation-study` abstract |
| 58 | body: Mechanisms that fired | 7 | following a group or an emergent leader | tokens | 1 | yes | `gershon-2012-wtc-evacuation-study` abstract |

### exams/exam-evidence-and-dead-claims.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 102 | frontmatter: second_key_r7 > checked | 8 | for group b than group a 0 437 | tokens | 1 | yes | `katsagounos-2021-superforecasting-reality-check` full text |

### exams/exam-explain-markets-and-digital.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 75 | body: Q23 | 7 | 10 percent and borrowed the rest the | tokens | 1 | no | `richardson-2013-stock-market-crash-1929` full text |
| 187 | body: Q35 | 11 | 2 3 of web traffic and 14 0 of facebook engagement | tokens | 1 | no | `altay-2022-quantifying-infodemic` abstract; `altay-2022-quantifying-infodemic` open page |
| 196 | body: Q36 | 8 | 1 of users accounted for 70 of exposures | tokens | 1 | no | `eady-2023-ira-exposure-2016` abstract; `eady-2023-ira-exposure-2016` full text |

### frontier/frontier-collective-intelligence-and-forecasting.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 87 | frontmatter: recheck_r5 > checked | 9 | p 0 096 and 29 in the adapted periods | tokens | 1 | yes | `almaatouq-2020-adaptive-networks` full text |
| 206 | body: Suspected | 7 | true news from fact checked false news | tokens | 1 | yes | `pfander-2025-news-judgements-meta` full text |
| 225 | body: Unknown | 7 | at the end of each round the | tokens | 1 | no | `noth-2002-cascades-overconfidence` full text |

### frontier/frontier-feeds-and-polarization.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 207 | body: Suspected | 7 | points on a 100 point scale in | tokens | 1 | no | `rauchfleisch-2026-persuasive-intent-disclosure` abstract; `rauchfleisch-2026-persuasive-intent-disclosure` full text |
| 207 | body: Suspected | 8 | 5 4 points on a 101 point scale | tokens | 1 | yes | `holliday-2025-depolarization-hard` full text |

### frontier/frontier-generative-ai-and-synthetic-crowds.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 14 | frontmatter: redteam_round5 > reasons | 7 | climate change math anxiety and health misinformation | tokens | 1 | yes | `carrillo-2026-talk2ai-dataset` abstract; `carrillo-2026-talk2ai-dataset` full text |
| 250 | frontmatter: recheck_r7 > checked | 7 | applied only when social media came up | tokens | 1 | yes | `velez-2026-stealth-ai-persuasion` full text |
| 367 | body: Unknown | 7 | 0 03 s d and no longer | compact | 1 | yes | `velez-2026-stealth-ai-persuasion` full text |

### frontier/frontier-misinformation-and-correction.md (4)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 226 | body: Shown | 9 | 23 of facebook users and 11 of instagram users | tokens | 1 | yes | `bergeron-boutin-2026-untrustworthy-sources-meta` full text |
| 244 | body: Suspected | 7 | by 1 5 percentage points on average | tokens | 1 | yes | `allen-2024-vaccine-skeptical-facebook` full text |
| 258 | body: Unknown | 7 | the 100 most viewed youtube news channels | tokens | 1 | yes | `pew-2020-qanon-five-facts` open page |
| 258 | body: Unknown | 8 | visits among those exposed rose from 22 8 | tokens | 1 | yes | `dahlke-2026-ai-untrustworthy-websites-2024` full text |

### frontier/frontier-pandemic-collective-behaviour.md (7)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 61 | frontmatter: redteam > defects | 10 | had at least a fair amount of confidence in scientists | tokens | 3 | yes | `kennedy-2026-confidence-scientists-2025-wave` open page; `kennedy-2023-trust-scientists-decline` open page; `tyson-2024-trust-scientists-policymaking` full text |
| 62 | frontmatter: redteam > defects | 11 | 95 countries surveyed in the same mode in 2018 and 2025 | tokens | 1 | yes | `ireland-2026-science-versus-scientists-trust` abstract |
| 62 | frontmatter: redteam > defects | 13 | strong trust in science fell from 34 to 30 in the average country | tokens | 1 | yes | `ireland-2026-science-versus-scientists-trust` abstract |
| 62 | frontmatter: redteam > defects | 9 | with about 6 points higher strong trust in science | tokens | 1 | yes | `ireland-2026-science-versus-scientists-trust` abstract |
| 254 | body: Shown | 7 | visits for tic disorders among girls aged | tokens | 1 | yes | `radhakrishnan-2022-pediatric-ed-mental-health` full text |
| 275 | body: Suspected | 7 | by 1 5 percentage points on average | tokens | 1 | yes | `allen-2024-vaccine-skeptical-facebook` full text |
| 276 | body: Suspected | 7 | about one tenth of a standard deviation | tokens | 1 | yes | `sutin-2022-personality-change-pandemic` abstract; `sutin-2022-personality-change-pandemic` full text |

### frontier/hypothesis-exchange-helps-mean-hurts-vote.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 87 | body: What is already tested | 7 | in 72 55 and 68 of trials | tokens | 1 | yes | `becker-2021-crowd-classification` full text |

### frontier/hypothesis-forum-fame-dilutes-signal.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 27 | frontmatter: previous_review > reasons | 10 | niessner the social signal journal of financial economics 158 2024 | tokens | 1 | yes | `dim-2025-social-media-analysts-skill` full text |
| 214 | body: What is already tested | 7 | is significant only at the 10 level | tokens | 1 | no | `cohen-cole-2008-implausible-network-effects` full text |

### frontier/hypothesis-hostility-edge-from-ranking.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 17 | frontmatter: redteam_round5 > checked | 11 | increases of 480 408 and 508 in likes reposts and comments | tokens | 1 | yes | `gauthier-2026-x-feed-algorithm` full text |
| 59 | frontmatter: redteam > notes | 7 | accepted in principle on 17 september 2024 | tokens | 1 | yes | `brady-2026-redesigning-algorithms-norms` abstract |
| 217 | frontmatter: second_key_r7b > opened | 11 | the amount of content classified as uncivil or containing slur words | tokens | 1 | yes | `guess-2023-feed-algorithms` abstract |

### frontier/hypothesis-network-level-feed-effects.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 55 | frontmatter: recheck_r6 > checked | 7 | network effects are expected to be positive | tokens | 1 | yes | `stray-2026-prosocial-ranking-challenge` full text |

### frontier/hypothesis-science-trust-fall-is-partisan.md (7)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 26 | frontmatter: redteam > defects | 7 | wellcome global monitor microdata for 95 countries | tokens | 1 | yes | `ireland-2026-science-versus-scientists-trust` abstract |
| 26 | frontmatter: redteam > defects | 8 | in the same mode in 2018 and 2025 | tokens | 1 | yes | `ireland-2026-science-versus-scientists-trust` abstract |
| 26 | frontmatter: redteam > defects | 9 | strong trust in science fell from 34 to 30 | tokens | 1 | yes | `ireland-2026-science-versus-scientists-trust` abstract |
| 26 | frontmatter: redteam > defects | 9 | with about 6 points higher strong trust in science | tokens | 1 | yes | `ireland-2026-science-versus-scientists-trust` abstract |
| 148 | frontmatter: skeptic_fix_r7 > checked | 8 | with at least a fair amount of confidence | tokens | 3 | yes | `kennedy-2026-confidence-scientists-2025-wave` open page; `tyson-2024-trust-scientists-policymaking` full text; `kennedy-2023-trust-scientists-decline` open page |
| 148 | frontmatter: skeptic_fix_r7 > checked | 9 | is similar to levels seen prior to the pandemic | tokens | 1 | yes | `tyson-2024-trust-scientists-policymaking` full text |
| 169 | frontmatter: theorist_fix_r7 > checked | 8 | with at least a fair amount of confidence | tokens | 3 | yes | `kennedy-2026-confidence-scientists-2025-wave` open page; `tyson-2024-trust-scientists-policymaking` full text; `kennedy-2023-trust-scientists-decline` open page |

### frontier/hypothesis-staff-guidance-cuts-delay.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 32 | frontmatter: review > first_review_fixed_in_place | 7 | told people to return to their offices | tokens | 1 | yes | `averill-2005-wtc-occupant-behavior` full text |
| 176 | body: Proposed test | 7 | where σ is the standard deviation of | tokens | 1 | no | `kontalexi-2026-mean-vs-median` full text |

### frontier/hypothesis-stockpiling-follows-announcements.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 178 | body: What is already tested | 7 | to stop non essential contact and travel | tokens | 1 | yes | `institute-for-government-2021-lockdown-timeline` full text |

### frontier/hypothesis-tic-wave-recedes-with-restrictions.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 91 | frontmatter: redteam_r6 > reasons > contradicted_by | 7 | the end of the third national lockdown | tokens | 1 | yes | `jack-2023-tic-incidence-covid` full text |
| 207 | body: What is already tested | 7 | return to school for primary and secondary | tokens | 1 | yes | `institute-for-government-2021-lockdown-timeline` full text |

### frontier/review.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 805 | body: 7. Parasocial crowds | 7 | watching a video on a shared screen | tokens | 1 | yes | `wolf-2025-online-experience-sharing` full text |

### ledger/claims/anomaly-returns-persist-where-arbitrage-is-costly.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 42 | body: Why this grade | 9 | in stocks with high idiosyncratic risk and low liquidity | tokens | 1 | yes | `mclean-2016-academic-research-predictability` abstract |

### ledger/claims/anonymity-makes-crowds-antisocial.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 37 | body: Why this grade | 7 | the idea that anonymity and group immersion | tokens | 1 | yes | `spears-2016-deindividuation` full text |

### ledger/claims/backfire-effect.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 21 | body: Why this grade | 14 | three survey experiments two on mechanical turk and one on a nationally representative sample | tokens | 1 | yes | `guess-2020-counter-attitudinal-backlash` abstract |

### ledger/claims/ego-depletion.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 21 | body: Why this grade | 11 | the data were 4 times more likely under the null than | tokens | 1 | yes | `vohs-2021-ego-depletion-multisite` abstract |

### ledger/claims/exchange-after-first-estimates-helps.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 50 | frontmatter: skeptic_fix_r6c > changes | 7 | in 72 55 and 68 of trials | tokens | 1 | yes | `becker-2021-crowd-classification` full text |
| 64 | frontmatter: countersign_r6c > checked | 7 | in 72 55 and 68 of trials | tokens | 1 | yes | `becker-2021-crowd-classification` full text |
| 109 | body: Why this grade | 7 | in 72 55 and 68 of trials | tokens | 1 | yes | `becker-2021-crowd-classification` full text |

### ledger/claims/fake-news-exposure-is-concentrated.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 4 | frontmatter: claim | 7 | exposure to and sharing of fake news | tokens | 1 | yes | `grinberg-2019-fake-news-twitter` abstract |
| 31 | body: Why this grade | 8 | 5 2 of registered voters on the platform | tokens | 1 | yes | `baribi-bartov-2024-supersharers` abstract |
| 34 | body: Why this grade | 9 | 23 of facebook users and 11 of instagram users | tokens | 1 | yes | `bergeron-boutin-2026-untrustworthy-sources-meta` full text |

### ledger/claims/forecasting-skill-is-real-and-trainable.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 33 | frontmatter: ledger_edit_r7 > opened | 7 | 6 to 11 over the control condition | tokens | 1 | yes | `chang-2016-forecasting-training` abstract; `chang-2016-forecasting-training` full text |
| 44 | frontmatter: ledger_edit_r7 > changes > old | 7 | brier scores by 6 to 11 over | tokens | 1 | yes | `chang-2016-forecasting-training` abstract; `chang-2016-forecasting-training` full text |
| 46 | frontmatter: ledger_edit_r7 > changes > why | 8 | brier scores by 6 to 11 over the | tokens | 1 | yes | `chang-2016-forecasting-training` abstract; `chang-2016-forecasting-training` full text |

### ledger/claims/lasting-isolation-residue.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 38 | frontmatter: countersign > passed | 9 | data from march to april 2020 and late 2020 | tokens | 1 | yes | `sun-2023-mental-health-134-cohorts` abstract; `sun-2023-mental-health-134-cohorts` full text |
| 39 | frontmatter: countersign > passed | 7 | about one tenth of a standard deviation | tokens | 1 | yes | `sutin-2022-personality-change-pandemic` abstract; `sutin-2022-personality-change-pandemic` full text |
| 67 | body: Why this grade | 7 | about one tenth of a standard deviation | tokens | 1 | yes | `sutin-2022-personality-change-pandemic` abstract; `sutin-2022-personality-change-pandemic` full text |

### ledger/claims/parasocial-crowds-synchronize-like-physical-ones.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 32 | body: Why this grade | 7 | 62 114 twitter users after the paris | tokens | 1 | yes | `garcia-2019-collective-emotions-paris` abstract; `garcia-2019-collective-emotions-paris` full text |

### ledger/claims/pluralistic-ignorance-is-common-and-correctable.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 27 | body: Why this grade | 13 | more likely to have applied and interviewed for a job outside the home | tokens | 1 | yes | `bursztyn-2020-misperceived-norms` abstract |

### ledger/claims/prebunking-durability.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 62 | body: Why this grade | 7 | the effect was no longer significant after | tokens | 1 | no | `parkinson-2009-affecting-others` full text |

### ledger/claims/retail-attention-herds-predict-poor-returns.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 37 | body: Why this grade | 8 | stocks heavily sold by 4 4 percentage points | tokens | 1 | yes | `barber-2009-retail-trades-move-markets` abstract |
| 39 | body: Why this grade | 7 | russell 3000 stocks from 2004 to 2008 | tokens | 1 | yes | `da-2011-in-search-of-attention` abstract |

### ledger/claims/shorter-attention-wave-half-life.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 16 | body: Why this grade | 8 | top 50 for 17 5 hours on average | tokens | 1 | yes | `lorenz-spreen-2019-accelerating-attention` full text |

### ledger/claims/social-influence-makes-hits-unpredictable.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 46 | body: Why this grade | 7 | a more modest role for cumulative advantage | tokens | 1 | yes | `van-de-rijt-2014-success-breeds-success` abstract |

### ledger/claims/social-media-lowers-protest-coordination-costs.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 36 | body: Why this grade | 7 | vk penetration across russian cities in 2011 | tokens | 1 | yes | `enikolopov-2020-social-media-protest` full text |
| 36 | body: Why this grade | 15 | the probability of a protest by 4 6 and the number of protesters by ... [+1 tokens] | tokens | 1 | yes | `enikolopov-2020-social-media-protest` abstract; `enikolopov-2020-social-media-protest` full text |

### ledger/claims/troll-farms-shift-opinion.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 29 | frontmatter: ledger_edit_r7 > opened | 11 | social bots deployed to carry out coordinated attempts at spreading information | tokens | 1 | yes | `monsted-2017-twitter-bots` abstract; `monsted-2017-twitter-bots` full text |
| 113 | body: Why this grade | 8 | 1 of users accounted for 70 of exposures | tokens | 1 | yes | `eady-2023-ira-exposure-2016` abstract; `eady-2023-ira-exposure-2016` full text |

### ledger/claims/trust-migration-from-institutions-to-in-groups.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 28 | frontmatter: review > countersign_2 > opened | 7 | up slightly from 73 in october 2023 | tokens | 1 | yes | `tyson-2024-trust-scientists-policymaking` full text |
| 101 | body: Why this grade | 8 | in the same mode in 2018 and 2025 | tokens | 1 | yes | `ireland-2026-science-versus-scientists-trust` abstract |

### library/bench/aguirre-2011-station-fire.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 26 | body: Method | 7 | the station nightclub fire in rhode island | tokens | 1 | no | `van-der-wal-2021-incident-videos` full text |

### library/bench/alnabulsi-2014-hajj-density-safety.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 36 | body: Key findings | 8 | identification with the crowd moderated the effect of | tokens | 1 | yes | `novelli-2013-crowdedness-identification` full text |

### library/bench/balliet-2014-ingroup-favoritism-meta.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 28 | body: Thesis | 9 | people cooperate more with members of their own group | tokens | 1 | yes | `romano-2021-national-parochialism` full text |

### library/bench/celen-2004-cascades-vs-herds.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 28 | body: Thesis | 7 | is not the same thing as a | tokens | 1 | no | `beknazar-yuzbashev-2026-toxicity-mental-health` full text |

### library/bench/chen-2006-analysts-weighting.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 30 | body: Thesis | 7 | put too much weight on their own | tokens | 1 | no | `noth-2002-cascades-overconfidence` full text |

### library/bench/chen-2014-stock-opinions-social-media.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 46 | body: Method | 7 | social media platforms in the united states | tokens | 2 | no | `bail-2020-ira-twitter-attitudes` full text; `mosleh-2025-news-quality-seven-platforms` full text |

### library/bench/festinger-1952-deindividuation.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 41 | body: Replication and critique | 9 | a shift to group identity not a loss of | tokens | 1 | yes | `spears-2016-deindividuation` full text |

### library/bench/goldstein-2008-room-viewpoint.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | guests who stayed in the same room | tokens | 1 | yes | `bohner-2014-towel-reuse-revisited` full text |

### library/bench/henein-2008-crowds-made-of-people.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 50 | body: Replication and critique | 7 | not know what was happening at the | tokens | 1 | no | `london-assembly-2006-7-july-review` full text |

### library/bench/henrich-1998-conformist-transmission.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 31 | body: Thesis | 7 | a tendency to copy the most common | tokens | 1 | no | `chellappoo-2020-rethinking-prestige` full text |

### library/bench/kruglanski-2014-significance-quest.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 45 | body: Replication and critique | 8 | committed ideologically motivated crimes in the united states | tokens | 1 | no | `kruglanski-2022-significance-quest-theory` full text |

### library/bench/rosenthal-1964-thirty-eight-witnesses.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 28 | body: Thesis | 7 | the 1964 murder of kitty genovese in | tokens | 1 | yes | `kassin-2017-killing-kitty-genovese` abstract |

### library/bench/simoiu-2019-wisdom-at-scale.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 64 | body: Method | 7 | conditions each participant was randomly assigned to | tokens | 1 | no | `centola-2010-online-network-experiment` full text |
| 64 | body: Method | 8 | each participant was randomly assigned to one of | tokens | 1 | no | `go-2026-coordinated-llm-comments` abstract; `go-2026-coordinated-llm-comments` full text |

### library/bench/state-2015-equal-sign.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 34 | body: Method | 7 | their profile picture to an equals sign | tokens | 1 | no | `guilbeault-2018-complex-contagions-review` full text |

### library/bench/strandberg-2017-like-minded-deliberation-norms.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 37 | body: Key findings | 7 | group polarization in the like minded groups | tokens | 1 | yes | `gronlund-2015-enclave-deliberation` full text |

### library/bench/van-den-bulte-2004-contagion-income-heterogeneity.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 33 | body: Key findings | 8 | is higher in countries with more income inequality | tokens | 1 | no | `cologna-2025-trust-scientists-68-countries` full text |

### library/core-50/guess-2023-feed-algorithms.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 41 | body: Key findings | 7 | content from untrustworthy sources on both platforms | tokens | 1 | no | `bergeron-boutin-2026-untrustworthy-sources-meta` full text |

### library/core-50/vosoughi-2018-true-false-news.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 53 | body: Method | 7 | more than 4 5 million times by | tokens | 1 | no | `prollochs-2021-emotions-rumors` full text |

### library/frontier-2020s/andreoni-2021-social-tipping.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 30 | frontmatter: librarian_fix > checked | 8 | in cash at the end of the session | tokens | 1 | no | `ziegelmeyer-2010-fragility-cascades` full text |

### library/frontier-2020s/bail-2020-ira-twitter-attitudes.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > after | 7 | the authors found no evidence of a | tokens | 1 | no | `simoiu-2019-wisdom-at-scale` full text |
| 156 | body: Key findings | 7 | the authors found no evidence of a | tokens | 1 | no | `simoiu-2019-wisdom-at-scale` full text |

### library/frontier-2020s/ballot-2026-chatbots-conspiracy-ai-label.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 80 | body: Key findings | 7 | that they were talking to a human | tokens | 1 | no | `de-freitas-2025-ai-companions-loneliness` full text |

### library/frontier-2020s/barr-2023-bethnal-green.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 48 | body: Replication and critique | 7 | not know what was happening at the | tokens | 1 | no | `london-assembly-2006-7-july-review` full text |

### library/frontier-2020s/bentall-2021-pandemic-buying.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 61 | body: Method | 8 | from 1 not at all to 5 very | tokens | 1 | no | `bohner-2014-towel-reuse-revisited` full text |

### library/frontier-2020s/boulianne-2020-twenty-years-digital-media.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 30 | body: Thesis | 7 | the link between digital media use and | tokens | 1 | yes | `lorenz-spreen-2022-digital-media-democracy` abstract; `lorenz-spreen-2022-digital-media-democracy` full text |

### library/frontier-2020s/burton-2021-reconsidering-moral-contagion.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 30 | body: Key findings | 8 | the moral contagion model performed no better than | tokens | 1 | yes | `brady-2025-moral-contagion-replication` full text |

### library/frontier-2020s/carrillo-2026-talk2ai-llm-persuasion.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 40 | body: Method | 7 | linear mixed models with a random intercept | tokens | 1 | no | `rauchfleisch-2026-persuasive-intent-disclosure` full text |

### library/frontier-2020s/fang-2025-chatbot-psychosocial-rct.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 31 | body: Method | 7 | participants were assigned to one of three | tokens | 1 | no | `ballot-2026-chatbots-conspiracy-ai-label` full text |

### library/frontier-2020s/ferguson-2025-social-media-experiments.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 31 | body: Thesis | 8 | social media time would improve adolescent mental health | tokens | 1 | yes | `haidt-2026-social-media-harm` full text |

### library/frontier-2020s/gu-2025-collective-oscillations.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 29 | frontmatter: review > fixes | 7 | the finding is in line with the | tokens | 1 | no | `franzen-2023-asch-replication` full text |

### library/frontier-2020s/hosseinmardi-2021-radical-content-youtube.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 93 | body: Key findings | 7 | a small and stable share of news | tokens | 1 | no | `dahlke-2026-ai-untrustworthy-websites-2024` abstract; `dahlke-2026-ai-untrustworthy-websites-2024` full text |

### library/frontier-2020s/keane-2021-consumer-panic-covid.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 96 | body: Replication and critique | 8 | of household spending on staples and household supplies | tokens | 1 | yes | `oconnell-2021-pandemic-panic-buying-uk` full text |

### library/frontier-2020s/kennedy-2023-trust-scientists-decline.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 46 | body: Key findings | 7 | a great deal or a fair amount | tokens | 1 | yes | `tyson-2024-trust-scientists-policymaking` full text |

### library/frontier-2020s/kirk-2025-relationship-seeking-ai.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 101 | body: Method | 7 | in the study the data were collected | tokens | 1 | no | `cologna-2025-trust-scientists-68-countries` full text |

### library/frontier-2020s/lemahieu-2025-social-media-abstinence.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 33 | body: Key findings | 7 | had no significant effect on any of | tokens | 1 | no | `gruning-2026-nextdoor-filtering` full text |

### library/frontier-2020s/pew-2025-public-trust-government.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 29 | body: Thesis | 8 | can be trusted to do what is right | tokens | 1 | no | `jaidka-2026-elite-effect` full text |

### library/frontier-2020s/prollochs-2021-emotions-rumors.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 33 | frontmatter: review > checks | 8 | emotions in online rumor diffusion epj data science | tokens | 2 | no | `kasper-2025-ingroup-outgroup-sharing` full text; `robertson-2023-negativity-news` full text |

### library/frontier-2020s/prri-2021-qanon-american-politics.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 34 | body: Method | 8 | a margin of error of plus or minus | tokens | 1 | no | `hampton-2014-social-media-spiral` full text |

### library/frontier-2020s/prri-2022-persistence-of-qanon.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 32 | body: Method | 7 | for that subgroup is plus or minus | tokens | 1 | no | `hampton-2014-social-media-spiral` full text |

### library/frontier-2020s/rauchfleisch-2026-persuasive-intent-disclosure.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 79 | body: Method | 8 | were measured on a 0 to 100 scale | tokens | 1 | no | `eady-2023-ira-exposure-2016` full text |

### library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 81 | body: Method | 7 | and after the 2024 us presidential election | tokens | 1 | no | `brady-2026-redesigning-algorithms-norms` abstract |
| 100 | body: Key findings | 7 | on the 0 100 scale in the | tokens | 1 | no | `rauchfleisch-2026-persuasive-intent-disclosure` full text |

### library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 115 | body: Key findings | 8 | a fair amount or a great deal of | tokens | 1 | no | `groh-2024-political-deepfake-detection` full text |
| 118 | body: Key findings | 7 | with a great deal of confidence in | tokens | 1 | yes | `kennedy-2023-trust-scientists-decline` open page |

### library/frontier-2020s/valkenburg-2022-umbrella-review.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 34 | body: Key findings | 9 | association between social media use and adolescent mental health | tokens | 3 | no | `haidt-2026-social-media-harm` full text; `orben-2022-windows-developmental-sensitivity` full text; `tang-2026-short-form-video` full text |

### library/frontier-2020s/ye-2021-inertia-trend-seeking.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 86 | body: Key findings | 7 | does not rise with the number of | tokens | 1 | no | `ziegelmeyer-2010-fragility-cascades` full text |

### map/1-foundations-history/mass-society-propaganda/arendt-mass-atomization.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 93 | body: Best counter-evidence | 8 | in 229 towns and cities in interwar germany | tokens | 1 | yes | `satyanath-2017-bowling-for-fascism` abstract |
| 93 | body: Best counter-evidence | 7 | in federal states with more stable governments | tokens | 1 | yes | `satyanath-2017-bowling-for-fascism` abstract |

### map/1-foundations-history/mass-society-propaganda/canetti-crowd-types.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 51 | body: Evidence | 8 | identification with the crowd predicted feeling less crowded | tokens | 1 | yes | `novelli-2013-crowdedness-identification` abstract; `novelli-2013-crowdedness-identification` full text |

### map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 55 | body: Evidence | 7 | who grew up under the nazi regime | tokens | 1 | yes | `voigtlander-2015-nazi-indoctrination` abstract |

### map/1-foundations-history/modern-turn/social-identity-model-of-crowds.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 72 | body: Rival explanations | 9 | loosely based on the flashpoints model of public disorder | tokens | 1 | yes | `waddington-2008-madness-mob` abstract |

### map/1-foundations-history/modern-turn/social-identity-theory.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 60 | body: Best counter-evidence | 8 | for the self esteem hypothesis in its full | tokens | 1 | yes | `rubin-1998-self-esteem-hypothesis` abstract |

### map/1-foundations-history/what-died/what-died-and-why.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 56 | body: Evidence | 7 | interviews with 21 survivors of 11 emergencies | tokens | 1 | yes | `drury-2009-everyone-for-themselves` abstract |

### map/2-social-influence/norms/dynamic-norms.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 45 | body: Evidence | 7 | meta analysis 79 studies from 49 articles | tokens | 1 | yes | `reintgen-kamphuisen-2026-dynamic-norms-meta` abstract |
| 51 | body: Best counter-evidence | 11 | with three conditions dynamic norm n 276 static norm n 284 | tokens | 1 | yes | `aldoh-2021-dynamic-norms-replication` abstract; `aldoh-2021-dynamic-norms-replication` full text |

### map/2-social-influence/norms/pluralistic-ignorance.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 51 | body: Evidence | 7 | more likely to have applied and interviewed | tokens | 1 | yes | `bursztyn-2020-misperceived-norms` abstract |

### map/2-social-influence/norms/spiral-of-silence-model.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 44 | body: Evidence | 12 | 42 of facebook and twitter users were willing to post about it | tokens | 1 | yes | `hampton-2014-social-media-spiral` full text |
| 44 | body: Evidence | 9 | were about twice as likely to join a discussion | tokens | 1 | yes | `hampton-2014-social-media-spiral` full text |

### map/2-social-influence/obedience/engaged-followership.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 28 | body: Claim | 8 | to the extent that they identify with the | tokens | 1 | no | `haslam-2019-rethinking-cruelty` full text |
| 57 | body: Best counter-evidence | 7 | did not tend to explain themselves by | tokens | 1 | yes | `hollander-2017-normalizing-trust` abstract |

### map/2-social-influence/obedience/obedience-to-authority.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 41 | body: Boundary conditions | 7 | teacher and learner and the distance between | tokens | 1 | yes | `haslam-2014-meta-milgram` abstract; `haslam-2014-meta-milgram` full text |

### map/2-social-influence/persuasion/cialdini-principles.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 48 | body: Evidence | 10 | a meta analysis of 416 effect sizes from 131 studies | tokens | 1 | yes | `barton-2022-scarcity-meta` abstract |

### map/2-social-influence/persuasion/elaboration-likelihood-model.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 45 | body: Evidence | 7 | the data were generally consistent with the | tokens | 1 | yes | `carpenter-2014-elm-argument-quality-meta` abstract |

### map/3-emotion-identity/collective-emotion/collective-fear.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 62 | body: Evidence | 7 | 62 114 twitter users after the paris | tokens | 1 | yes | `garcia-2019-collective-emotions-paris` abstract; `garcia-2019-collective-emotions-paris` full text |

### map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 47 | body: Evidence | 9 | exposure to 4 34 more negative content than baseline | tokens | 1 | yes | `ferrara-2015-measuring-emotional-contagion` abstract; `ferrara-2015-measuring-emotional-contagion` full text |

### map/3-emotion-identity/emotional-contagion/emotional-contagion-mimicry.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 50 | body: Evidence | 7 | 0 82 units on a 10 point | tokens | 1 | yes | `wagenmakers-2016-facial-feedback-rrr` abstract |

### map/3-emotion-identity/identity/identity-fusion.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 51 | body: Evidence | 9 | meta analysis 90 studies from 55 reports 106 effects | tokens | 1 | yes | `varmann-2023-fusion-meta` abstract |

### map/3-emotion-identity/identity/shared-fate.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 46 | body: Evidence | 7 | interviews with 21 survivors of 11 emergencies | tokens | 1 | yes | `drury-2009-everyone-for-themselves` abstract |
| 47 | body: Evidence | 10 | survey of 1240 adults affected by the 2010 chile earthquake | tokens | 2 | yes | `drury-2015-chile-earthquake` abstract; `drury-2016-chile-earthquake` abstract |

### map/3-emotion-identity/leadership/identity-leadership-model.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 45 | body: Evidence | 7 | a moderate to large effect of prototypicality | tokens | 1 | yes | `steffens-2021-leader-prototypicality` abstract |

### map/3-emotion-identity/needs/status-seeking.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 40 | body: Evidence | 7 | from 46 studies in 33 nonindustrial societies | tokens | 1 | yes | `von-rueden-2016-status-reproductive-success` abstract |

### map/4-collective-dynamics/diffusion/bass-diffusion-model.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 50 | body: Best counter-evidence | 8 | is higher in countries with more income inequality | tokens | 1 | no | `cologna-2025-trust-scientists-68-countries` full text |

### map/4-collective-dynamics/diffusion/cumulative-advantage.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 40 | body: Boundary conditions | 12 | the best songs rarely did poorly and the worst rarely did well | tokens | 2 | yes | `simoiu-2019-wisdom-at-scale` full text; `salganik-2006-music-lab` abstract |

### map/4-collective-dynamics/networks/clustering-and-weak-ties.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 29 | frontmatter: theorist_fix_p8 > opened | 7 | more than 60 000 e mail users | tokens | 1 | yes | `dodds-2003-global-social-search` abstract |
| 77 | body: Real example | 9 | 2 billion new ties and 600 000 new jobs | tokens | 1 | yes | `rajkumar-2022-weak-ties-causal` abstract |

### map/4-collective-dynamics/networks/homophily.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 47 | body: Evidence | 8 | from potential exposure to actual exposure to engagement | tokens | 1 | yes | `gonzalez-bailon-2023-ideological-segregation` abstract |

### map/4-collective-dynamics/networks/network-degree-and-hubs.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 46 | body: Evidence | 7 | sample of 1 3 million facebook users | tokens | 1 | yes | `aral-2012-influential-susceptible` abstract |

### map/4-collective-dynamics/networks/simple-versus-complex-contagion.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 83 | body: Real example | 12 | 3 million facebook users changed their profile picture to an equals sign | tokens | 2 | yes | `guilbeault-2018-complex-contagions-review` full text; `state-2015-equal-sign` abstract |

### map/5-judgment-uncertainty/cultural-learning/prestige-bias.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 48 | body: Evidence | 7 | success and when direct success information was | tokens | 1 | yes | `brand-2020-prestige-online` abstract; `brand-2020-prestige-online` full text |

### map/5-judgment-uncertainty/forecasting-mimesis/forecasting-and-calibration.md (3)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 58 | frontmatter: skeptic_fix_r7 > changed > old | 7 | brier scores by 6 to 11 over | tokens | 1 | yes | `chang-2016-forecasting-training` abstract; `chang-2016-forecasting-training` full text |
| 71 | frontmatter: second_key_r7 > checked | 9 | improved accuracy brier scores by 6 to 11 over | tokens | 1 | yes | `chang-2016-forecasting-training` abstract; `chang-2016-forecasting-training` full text |
| 105 | body: Best counter-evidence | 7 | the first 2 years of the tournament | tokens | 1 | yes | `hauenstein-2024-teams-training` abstract |

### map/5-judgment-uncertainty/forecasting-mimesis/mimetic-desire.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 67 | body: Real example | 12 | the best songs rarely did poorly and the worst rarely did well | tokens | 2 | yes | `simoiu-2019-wisdom-at-scale` full text; `salganik-2006-music-lab` abstract |

### map/5-judgment-uncertainty/heuristics-prospect/affect-heuristic.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 63 | body: Real example | 7 | number of passengers killed on the four | tokens | 1 | yes | `gigerenzer-2004-dread-risk` abstract |

### map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 54 | body: Best counter-evidence | 7 | causal effect of time pressure on cooperation | tokens | 1 | yes | `bouwmeester-2017-rrr-time-pressure-cooperation` abstract; `bouwmeester-2017-rrr-time-pressure-cooperation` full text |

### map/5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 67 | body: Real example | 9 | fuel economy were less loss averse for that attribute | tokens | 1 | yes | `mrkva-2020-moderating-loss-aversion` abstract |

### map/6-markets/herding/analyst-herding.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 52 | body: Evidence | 7 | bold forecasts are more accurate than herding | tokens | 1 | yes | `clement-2005-analyst-herding` abstract |

### map/6-markets/herding/retail-herding.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 15 | frontmatter: glossary > correlated trading | 8 | ending up on the same side of the | tokens | 1 | no | `fishkin-2021-america-one-room` full text |

### map/6-markets/mania-anatomy/narrative-economics.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 85 | body: Real example | 7 | narratives shape how households form inflation expectations | tokens | 1 | yes | `andre-2026-narratives-macroeconomy` abstract |

### map/6-markets/microstructure/forced-selling.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 56 | body: Best counter-evidence | 7 | increased their holdings in the march 2020 | tokens | 1 | yes | `welch-2022-robinhood-crowd` abstract |

### map/6-markets/microstructure/short-squeezes.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 55 | body: Best counter-evidence | 7 | for most stocks the probability of a | tokens | 1 | yes | `schultz-2024-short-squeezes` abstract; `schultz-2024-short-squeezes` full text |

### map/6-markets/retail-era/crypto-cycles.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 53 | body: Evidence | 7 | traders are contrarian in stocks and gold | tokens | 1 | yes | `kogan-2024-cryptos-different` abstract |

### map/6-markets/retail-era/finfluencers.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 67 | body: Evidence | 7 | and 24 fewer bearish messages than bears | tokens | 1 | yes | `cookson-2023-echo-chambers` abstract; `cookson-2023-echo-chambers` full text |

### map/6-markets/retail-era/trading-apps.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 52 | body: Evidence | 7 | the same investor in the same month | tokens | 1 | yes | `kalda-2021-smartphone-investing` abstract |

### map/6-markets/sentiment/limits-to-arbitrage.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 49 | body: Evidence | 8 | 26 lower out of sample and 58 lower | tokens | 1 | yes | `mclean-2016-academic-research-predictability` abstract |
| 49 | body: Evidence | 9 | in stocks with high idiosyncratic risk and low liquidity | tokens | 1 | yes | `mclean-2016-academic-research-predictability` abstract |

### map/6-markets/sentiment/noise-traders.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 66 | body: Evidence | 8 | stocks heavily sold by 4 4 percentage points | tokens | 1 | yes | `barber-2009-retail-trades-move-markets` abstract |

### map/7-media-digital-crowds/attention-ranking/attention-economy.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 39 | body: Evidence | 8 | top 50 for 17 5 hours on average | tokens | 1 | yes | `lorenz-spreen-2019-accelerating-attention` full text |

### map/7-media-digital-crowds/attention-ranking/engagement-ranking.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 90 | body: Evidence | 7 | points on a 100 point scale in | tokens | 1 | no | `rauchfleisch-2026-persuasive-intent-disclosure` abstract; `rauchfleisch-2026-persuasive-intent-disclosure` full text |

### map/7-media-digital-crowds/misinformation/debunking.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 93 | body: Evidence | 7 | 1 33 and the persistence of misinformation | tokens | 1 | yes | `chan-2017-debunking-meta` abstract |

### map/7-media-digital-crowds/misinformation/misinformation-spread.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 31 | frontmatter: theorist_fix_r6 > changed > old | 7 | 0 15 of americans daily media diet | tokens | 1 | yes | `allen-2020-fake-news-ecosystem` abstract; `allen-2020-fake-news-ecosystem` full text |
| 74 | body: Best counter-evidence | 8 | 5 2 of registered voters on the platform | tokens | 1 | yes | `baribi-bartov-2024-supersharers` abstract |

### map/7-media-digital-crowds/online-collectives/parasocial-bonds.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 52 | body: Evidence | 8 | of 62 114 twitter users after the paris | tokens | 1 | yes | `garcia-2019-collective-emotions-paris` abstract; `garcia-2019-collective-emotions-paris` full text |

### map/7-media-digital-crowds/online-collectives/pile-ons.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 53 | body: Evidence | 7 | of an experiment and a content analysis | tokens | 1 | yes | `johnen-2018-digital-outcry` abstract; `johnen-2018-digital-outcry` full text |

### map/7-media-digital-crowds/polarization/affective-polarization.md (4)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 38 | frontmatter: crossfile_fix > resolved | 8 | more than 2 points on a 100 point | tokens | 1 | yes | `piccardi-2025-feed-reranking` abstract |
| 100 | body: Evidence | 10 | about twice as often as posts about the in group | tokens | 1 | yes | `rathje-2021-outgroup-animosity` abstract; `rathje-2021-outgroup-animosity` full text |
| 101 | body: Evidence | 8 | a meta analysis of 77 treatments from 25 | tokens | 1 | yes | `holliday-2025-depolarization-hard` abstract; `holliday-2025-depolarization-hard` full text |
| 101 | body: Evidence | 8 | 5 4 points on a 101 point scale | tokens | 1 | yes | `holliday-2025-depolarization-hard` full text |

### map/7-media-digital-crowds/polarization/echo-chambers.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 33 | frontmatter: theorist_fix_r6 > changed > old | 7 | in 2015 and roughly 50 in 2016 | tokens | 1 | yes | `guess-2021-online-media-diets` abstract |
| 72 | body: Evidence | 9 | analysis of more than 100 million pieces of content | tokens | 1 | yes | `cinelli-2021-echo-chamber-effect` abstract; `cinelli-2021-echo-chamber-effect` full text |

### map/7-media-digital-crowds/propaganda-agenda-framing/agenda-setting.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 48 | body: Evidence | 7 | grand mean effect size of 0 487 | tokens | 1 | yes | `luo-2018-agenda-setting-meta` abstract |

### map/7-media-digital-crowds/virality/virality-drivers.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 48 | body: Evidence | 7 | the click through rate by 2 3 | tokens | 1 | yes | `robertson-2023-negativity-news` abstract; `robertson-2023-negativity-news` full text |
| 75 | body: How it fails or backfires | 8 | more than half of the variance in cascade | tokens | 1 | yes | `martin-2016-limits-prediction` full text; `martin-2016-limits-prediction` abstract |

### map/8-movements-physical-crowds/emergencies/collective-resilience.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 53 | body: Evidence | 7 | 90 survivors and 56 witnesses of the | tokens | 1 | yes | `drury-2009-london-bombings` abstract |

### map/8-movements-physical-crowds/emergencies/panic-myth.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 75 | body: Real example | 8 | fire at the station nightclub in rhode island | tokens | 1 | yes | `aguirre-2011-station-fire` abstract |

### map/8-movements-physical-crowds/riots/policing-legitimacy.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 58 | body: Evidence | 7 | did not find a significant effect on | tokens | 1 | no | `stray-2026-prosocial-ranking-challenge` full text |

### map/8-movements-physical-crowds/ritual-crowds/festival-crowds.md (2)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 53 | body: Evidence | 7 | identification with the crowd predicted feeling safe | tokens | 1 | yes | `drury-2015-averting-disaster-music-event` abstract |
| 69 | body: Real example | 7 | show that people stumbled and piled up | tokens | 1 | yes | `helbing-2012-love-parade` abstract; `helbing-2012-love-parade` full text |

### map/8-movements-physical-crowds/ritual-crowds/pilgrimage-crowds.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 62 | body: Evidence | 8 | a month long hindu festival in north india | tokens | 1 | yes | `khan-2016-collective-participation-identity` abstract |

### methods/computational-social-science.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 55 | body: 3. What the large platform studies identified | 7 | the amount of political and untrustworthy content | tokens | 1 | yes | `guess-2023-feed-algorithms` abstract |

### methods/fieldwork.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 94 | body: 2. Interviews and surveys | 7 | 90 survivors and 56 witnesses of the | tokens | 1 | yes | `drury-2009-london-bombings` abstract |

### methods/forecasting.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 72 | body: 1. What the evidence supports | 7 | were on average no more accurate than | tokens | 1 | yes | `grossmann-2023-societal-change-forecasts` abstract; `grossmann-2023-societal-change-forecasts` full text |

### mind/playbooks/explain-a-viral-event.md (1)

| line | section | tokens | shared run | found by | sources | linked | matched |
|---|---|---|---|---|---|---|---|
| 64 | body: Worked example | 12 | 3 million facebook users changed their profile picture to an equals sign | tokens | 2 | no | `guilbeault-2018-complex-contagions-review` full text; `state-2015-equal-sign` abstract |

## Long quotes from another source

Quoted spans with 15 or more words in runs shared with one library source. Rule 3 allows one quote per source, under 15 words.

None.

## Exempt runs

| file | line | section | class | tokens | shared run | matched |
|---|---|---|---|---|---|---|
| cases/digital/covid-infodemic-2020.md | 47 | body: Timeline | title | 7 | the united kingdom and the united states | `knuckey-2012-suppressing-protest` full text; `cornelli-2023-crypto-shocks-retail-losses` full text; `ross-arguedas-2022-echo-chambers-review` full text |
| cases/digital/covid-infodemic-2020.md | 49 | body: Timeline | names | 7 | in the united states united kingdom france | `aslett-2023-online-search-misinformation` full text |
| cases/digital/ira-troll-farm-2016.md | 75 | frontmatter: analyst_fix_r7 > opened | names | 8 | proceedings of the acm on human computer interaction | `bak-coleman-2021-stewardship` full text; `bandy-2023-marginally-abusive-exposure` full text; `fang-2025-chatbot-psychosocial-rct` full text; `go-2026-coordinated-llm-comments` full text; `gruning-2026-nextdoor-filtering` full text; `holbling-2025-llm-persuasion-meta-analysis` full text; and 5 more sources |
| cases/digital/meta-election-studies-2020.md | 92 | body: Mechanisms that fired | names | 7 | meta s third party fact checking program | `gonzalez-bailon-2023-ideological-segregation` abstract |
| cases/digital/qanon-2017-2021.md | 88 | body: Timeline | names | 8 | section three components of the qanon conspiracy movement | `prri-2021-qanon-american-politics` full text |
| cases/digital/qanon-2017-2021.md | 89 | body: Timeline | names | 10 | 16 in july 17 in september and 17 in october | `prri-2022-persistence-of-qanon` full text |
| cases/digital/qanon-2017-2021.md | 107 | body: Mechanisms that fired | names | 8 | section three components of the qanon conspiracy movement | `prri-2021-qanon-american-politics` full text |
| cases/digital/qanon-2017-2021.md | 121 | body: Strongest counter-account | names | 8 | section three components of the qanon conspiracy movement | `prri-2021-qanon-american-politics` full text |
| cases/digital/qanon-2017-2021.md | 123 | body: Strongest counter-account | names | 8 | section three components of the qanon conspiracy movement | `prri-2021-qanon-american-politics` full text |
| cases/digital/qanon-2017-2021.md | 125 | body: Strongest counter-account | names | 8 | section three components of the qanon conspiracy movement | `prri-2021-qanon-american-politics` full text |
| cases/digital/qanon-2017-2021.md | 125 | body: Strongest counter-account | names | 8 | three components of the qanon conspiracy movement the | `prri-2021-qanon-american-politics` full text |
| cases/digital/war-of-the-worlds-1938.md | 28 | body: Timeline | title | 7 | adaptation of the war of the worlds | `potter-2003-letters-fcc-war-worlds` open page |
| cases/digital/war-of-the-worlds-1938.md | 92 | body: What stayed unpredictable | names | 8 | of lazarsfeld s bureau of applied social research | `pooley-2013-invasion-misremembered` open page; `katz-2006-rediscovering-tarde` full text; `van-den-bulte-2001-medical-innovation-revisited` full text |
| cases/markets/flash-crash-2010.md | 48 | body: Timeline | numbers | 8 | trading resumed at 2 45 33 p m | `cftc-sec-2010-flash-crash-findings` full text |
| cases/markets/flash-crash-2010.md | 50 | body: Timeline | numbers | 11 | 60 or more away from their 2 40 p m prices | `cftc-sec-2010-flash-crash-findings` full text |
| cases/markets/silicon-valley-bank-run-2023.md | 98 | frontmatter: review_gate5_recheck > checks | numbers | 8 | publicly traded 0 062 0 058 0 052 | `cipriani-2024-tracing-bank-runs` full text |
| cases/markets/silicon-valley-bank-run-2023.md | 111 | frontmatter: review_gate5_recheck > fixes | numbers | 7 | p m and 4 30 p m | `nyc-doi-2020-nypd-floyd-protests` full text |
| cases/markets/silicon-valley-bank-run-2023.md | 174 | frontmatter: librarian_countersign > opened | title | 7 | material loss review of silicon valley bank | `fed-oig-2023-svb-material-loss-review` open page |
| cases/markets/silicon-valley-bank-run-2023.md | 251 | body: Timeline | names | 8 | the california department of financial protection and innovation | `cipriani-2024-tracing-bank-runs` full text; `federal-reserve-2023-svb-review` full text; `kelly-2025-rushing-to-judgment` full text |
| cases/markets/silicon-valley-bank-run-2023.md | 351 | body: Sources | title | 7 | material loss review of silicon valley bank | `fed-oig-2023-svb-material-loss-review` open page |
| cases/markets/us-housing-bubble-2008.md | 24 | frontmatter: review > notes | numbers | 8 | dateissued 25 feb 2011 origdateissued 2011 02 25 | `fcic-2011-financial-crisis-inquiry-report` open page |
| cases/markets/us-housing-bubble-2008.md | 26 | frontmatter: review > notes | numbers | 8 | dateissued 25 feb 2011 origdateissued 2011 02 25 | `fcic-2011-financial-crisis-inquiry-report` open page |
| cases/markets/wall-street-crash-1929.md | 35 | body: Timeline | names | 8 | in august 1921 to 381 in september 1929 | `richardson-2013-stock-market-crash-1929` full text |
| cases/movements/black-lives-matter-2020.md | 37 | body: Timeline | names | 7 | the new york city department of investigation | `nyc-doi-2020-nypd-floyd-protests` full text |
| cases/movements/capitol-january-6-2021.md | 49 | body: Timeline | numbers | 7 | at 2 13 p m two minutes | `us-senate-2021-capitol-attack-security-review` full text |
| cases/movements/freedom-summer-1964.md | 53 | body: Timeline | names | 7 | mount zion methodist church in neshoba county | `us-doj-2016-neshoba-murders-report` full text |
| cases/movements/gezi-park-2013.md | 105 | body: Strongest counter-account | names | 7 | the european court of human rights the | `knuckey-2012-suppressing-protest` full text |
| cases/movements/hong-kong-protests-2019.md | 53 | body: Who moved first | names | 7 | on 31 march and 28 april the | `cheng-2022-total-mobilization-from-below` full text |
| cases/movements/tahrir-square-2011.md | 34 | body: Timeline | names | 7 | the supreme council of the armed forces | `hrw-2012-world-report-egypt` full text |
| cases/movements/tea-party-2009.md | 66 | body: Mechanisms that fired | names | 7 | donations to the tea party express pac | `madestam-2013-tea-party-protests` full text |
| cases/physical/london-riots-2011.md | 33 | body: Timeline | names | 7 | enfield wood green brixton walthamstow and islington | `home-office-2011-disorder-overview` full text |
| cases/physical/the-who-cincinnati-1979.md | 40 | body: Timeline | names | 9 | cincinnati s task force on crowd control and safety | `ventre-1981-crowd-ingress` full text |
| cases/physical/the-who-cincinnati-1979.md | 72 | body: Strongest counter-account | names | 9 | the port authority of new york and new jersey | `averill-2005-wtc-occupant-behavior` full text; `national-commission-2004-911-report` full text |
| cases/physical/world-trade-center-evacuation-2001.md | 34 | body: Timeline | numbers | 9 | in wtc 2 at 8 46 30 a m | `averill-2005-wtc-occupant-behavior` full text |
| frontier/frontier-generative-ai-and-synthetic-crowds.md | 149 | frontmatter: theorist_countersign_r5e > sources_opened | numbers | 7 | 2 1 2 2 and 2 3 | `cftc-sec-2010-flash-crash-findings` full text |
| frontier/frontier-generative-ai-and-synthetic-crowds.md | 282 | frontmatter: skeptic_fix_r7b > opened | names | 7 | proc acm hum comput interact 5 cscw1 | `milli-2025-engagement-divisive-content` full text |
| frontier/frontier-generative-ai-and-synthetic-crowds.md | 343 | body: Suspected | numbers | 8 | human persuaders from 7 3 to 0 4 | `hackenburg-2026-ai-out-persuades-experts` full text |
| frontier/frontier-misinformation-and-correction.md | 152 | frontmatter: theorist_fix_r6 > changed > new | numbers | 7 | 0 0 to 4 6 of participants | `chen-2023-youtube-subscriptions` full text |
| frontier/frontier-misinformation-and-correction.md | 164 | frontmatter: recheck_r6 > findings | numbers | 7 | 0 0 to 4 6 of participants | `chen-2023-youtube-subscriptions` full text |
| frontier/frontier-misinformation-and-correction.md | 230 | body: Shown | numbers | 8 | in 2020 down from 44 3 in 2016 | `moore-2023-untrustworthy-websites-2020` full text |
| frontier/frontier-misinformation-and-correction.md | 258 | body: Unknown | numbers | 7 | to 46 0 95 ci 23 4 | `dahlke-2026-ai-untrustworthy-websites-2024` full text |
| frontier/frontier-misinformation-and-correction.md | 259 | body: Unknown | numbers | 7 | 0 4 to 0 7 percentage points | `dellavigna-2007-fox-news` abstract |
| frontier/frontier-pandemic-collective-behaviour.md | 33 | frontmatter: review > notes | numbers | 7 | 13 1 per 10 000 person years | `jack-2023-tic-incidence-covid` full text |
| frontier/frontier-pandemic-collective-behaviour.md | 35 | frontmatter: review > recheck | numbers | 7 | 13 1 per 10 000 person years | `jack-2023-tic-incidence-covid` full text |
| frontier/frontier-pandemic-collective-behaviour.md | 52 | frontmatter: redteam_round1 > notes | numbers | 7 | 13 1 per 10 000 person years | `jack-2023-tic-incidence-covid` full text |
| frontier/frontier-pandemic-collective-behaviour.md | 106 | frontmatter: redteam_recheck > notes | numbers | 7 | 15 february 2020 to 6 february 2022 | `liang-2023-vaccine-mobility-107-countries` full text |
| frontier/frontier-pandemic-collective-behaviour.md | 189 | frontmatter: theorist_fix_r6 > changed > old | numbers | 9 | 2 5 per 10 000 person years in 2015 | `jack-2023-tic-incidence-covid` full text |
| frontier/frontier-pandemic-collective-behaviour.md | 254 | body: Shown | numbers | 7 | 2 5 per 10 000 person years | `jack-2023-tic-incidence-covid` full text |
| frontier/frontier-pandemic-collective-behaviour.md | 264 | body: Suspected | numbers | 8 | from 15 february 2020 to 6 february 2022 | `liang-2023-vaccine-mobility-107-countries` full text |
| frontier/frontier-retail-investors-and-social-finance.md | 93 | frontmatter: recheck_r5 > checked | numbers | 8 | publicly traded 0 062 0 058 0 052 | `cipriani-2024-tracing-bank-runs` full text |
| frontier/hypothesis-ai-persuasion-edge-fades.md | 169 | frontmatter: theorist_countersign_r5e > sources_opened | numbers | 7 | 2 1 2 2 and 2 3 | `cftc-sec-2010-flash-crash-findings` full text |
| frontier/hypothesis-forum-fame-dilutes-signal.md | 97 | frontmatter: crossfile_recheck > checked | numbers | 8 | 0 00 0 01 0 01 0 00 | `guess-2020-untrustworthy-websites` full text; `chang-2016-forecasting-training` full text |
| frontier/hypothesis-hostility-edge-from-ranking.md | 153 | frontmatter: recheck_r6 > checked | numbers | 7 | f 1 99998 7 779 p 005 | `gruning-2026-nextdoor-filtering` full text |
| frontier/hypothesis-identity-tags-block-tipping.md | 39 | frontmatter: redteam > notes | names | 7 | journal of the association for consumer research | `orben-2019-adolescent-wellbeing-digital-technology` full text |
| frontier/hypothesis-model-ensembles-share-errors.md | 99 | frontmatter: recheck_r6 > checked | numbers | 7 | t 60 0 19 p 0 850 | `schoenegger-2024-silicon-crowd` full text |
| frontier/hypothesis-model-ensembles-share-errors.md | 154 | body: What is already tested | numbers | 9 | 0 19 t 60 0 19 p 0 850 | `schoenegger-2024-silicon-crowd` full text |
| frontier/hypothesis-model-ensembles-share-errors.md | 158 | body: What is already tested | numbers | 7 | from 35 8 to 8 9 on | `douven-2026-llm-crowds` abstract |
| frontier/hypothesis-science-trust-fall-is-partisan.md | 320 | body: Proposed test | names | 7 | the oxford covid 19 government response tracker | `liang-2023-vaccine-mobility-107-countries` abstract; `liang-2023-vaccine-mobility-107-countries` full text; `rose-2023-walmart-lockdown-stringency` full text; `salanti-2024-mental-health-dose-response` full text |
| frontier/hypothesis-stockpiling-follows-announcements.md | 178 | body: What is already tested | numbers | 7 | 1 january 2019 to 9 august 2020 | `oconnell-2021-pandemic-panic-buying-uk` full text |
| frontier/hypothesis-stockpiling-follows-announcements.md | 231 | body: Searched | names | 8 | annals of the new york academy of sciences | `rost-2016-online-firestorms` full text; `gruning-2026-nextdoor-filtering` full text; `stray-2026-prosocial-ranking-challenge` full text |
| frontier/hypothesis-stockpiling-follows-announcements.md | 235 | body: Searched | names | 8 | journal of retailing and consumer services 57 102203 | `bentall-2021-pandemic-buying` full text |
| frontier/hypothesis-tic-wave-recedes-with-restrictions.md | 25 | frontmatter: previous_review > reasons | numbers | 10 | from 2 5 per 10 000 person years in 2015 | `jack-2023-tic-incidence-covid` full text |
| frontier/hypothesis-tic-wave-recedes-with-restrictions.md | 41 | frontmatter: review > notes | numbers | 7 | 13 1 per 10 000 person years | `jack-2023-tic-incidence-covid` full text |
| frontier/hypothesis-tic-wave-recedes-with-restrictions.md | 52 | frontmatter: redteam > defects | numbers | 7 | 13 1 per 10 000 person years | `jack-2023-tic-incidence-covid` full text |
| frontier/hypothesis-tic-wave-recedes-with-restrictions.md | 91 | frontmatter: redteam_r6 > reasons > contradicted_by | numbers | 10 | 2 0 per 10 000 person years in may 2020 | `jack-2023-tic-incidence-covid` full text |
| frontier/hypothesis-tic-wave-recedes-with-restrictions.md | 191 | body: Hypothesis | numbers | 7 | 13 1 per 10 000 person years | `jack-2023-tic-incidence-covid` full text |
| frontier/hypothesis-tic-wave-recedes-with-restrictions.md | 232 | body: Proposed test | numbers | 7 | 13 1 per 10 000 person years | `jack-2023-tic-incidence-covid` full text |
| frontier/review.md | 546 | frontmatter: skeptic_fix_r7b > opened | names | 7 | proc acm hum comput interact 5 cscw1 | `milli-2025-engagement-divisive-content` full text |
| frontier/review.md | 626 | body: 1. Lockdowns and isolation | numbers | 9 | 2 5 per 10 000 person years in 2015 | `jack-2023-tic-incidence-covid` full text |
| frontier/review.md | 874 | body: 12. Misinformation and correction (brief) | numbers | 8 | in 2020 down from 44 3 in 2016 | `moore-2023-untrustworthy-websites-2020` full text |
| ledger/claims/fake-news-exposure-is-concentrated.md | 31 | body: Why this grade | numbers | 7 | in 2020 and 44 3 in 2016 | `dahlke-2026-ai-untrustworthy-websites-2024` abstract; `dahlke-2026-ai-untrustworthy-websites-2024` full text |
| ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md | 21 | body: Why this grade | names | 8 | in germany and the united states from 1960 | `nassauer-2019-situational-breakdowns` abstract |
| ledger/claims/mass-persuasion-is-easy.md | 23 | body: Why this grade | numbers | 8 | 0 4 to 0 7 percentage points in | `dellavigna-2007-fox-news` abstract |
| ledger/claims/time-ordered-feed-leaves-affective-polarization-unchanged.md | 49 | body: Why this grade | numbers | 8 | by 0 12 s d 95 ci 0 | `gauthier-2026-x-feed-algorithm` full text |
| ledger/claims/troll-farms-shift-opinion.md | 16 | frontmatter: skeptic_fix_r7 > trigger | names | 8 | proceedings of the acm on human computer interaction | `bak-coleman-2021-stewardship` full text; `bandy-2023-marginally-abusive-exposure` full text; `fang-2025-chatbot-psychosocial-rct` full text; `go-2026-coordinated-llm-comments` full text; `gruning-2026-nextdoor-filtering` full text; `holbling-2025-llm-persuasion-meta-analysis` full text; and 5 more sources |
| ledger/claims/troll-farms-shift-opinion.md | 49 | frontmatter: countersign_r7 > opened | names | 7 | proc acm hum comput interact 5 cscw1 | `milli-2025-engagement-divisive-content` full text |
| ledger/claims/troll-farms-shift-opinion.md | 80 | frontmatter: countersign_r7b > opened | names | 7 | proc acm hum comput interact 5 cscw1 | `milli-2025-engagement-divisive-content` full text |
| ledger/claims/untrustworthy-source-volume-is-concentrated.md | 31 | frontmatter: skeptic_fix_p8 > opened | numbers | 7 | 0 0 to 4 6 of participants | `chen-2023-youtube-subscriptions` full text |
| library/README.md | 23 | body: File template | names | 7 | a b c d e f g | `papasavva-2022-gospel-according-to-q` full text |
| library/bench/brewer-1999-ingroup-love.md | 49 | body: Cards that depend on it | reference | 7 | in group love versus out group hate | `kasper-2025-ingroup-outgroup-sharing` full text; `martin-gutierrez-2024-in-party-love` full text; `yu-2024-partisanship-social-media` full text |
| library/bench/brown-2000-social-identity-theory.md | 51 | body: Cards that depend on it | reference | 7 | in group love versus out group hate | `kasper-2025-ingroup-outgroup-sharing` full text; `martin-gutierrez-2024-in-party-love` full text; `yu-2024-partisanship-social-media` full text |
| library/bench/chen-2014-stock-opinions-social-media.md | 26 | frontmatter: review > checked | numbers | 8 | review of financial studies 27 5 1367 1403 | `cookson-2026-social-media-bank-run` full text |
| library/bench/drury-2009-london-bombings.md | 32 | body: Thesis | names | 7 | the london bombings of 7 july 2005 | `london-assembly-2006-7-july-review` open page |
| library/bench/eade-1991-contesting-the-sacred.md | 28 | frontmatter: review > notes | names | 7 | journal for the scientific study of religion | `kruglanski-2022-significance-quest-theory` full text; `wolfowicz-2021-radicalization-risk-factors` full text |
| library/bench/eade-1991-contesting-the-sacred.md | 34 | body: Method | names | 7 | journal for the scientific study of religion | `kruglanski-2022-significance-quest-theory` full text; `wolfowicz-2021-radicalization-risk-factors` full text |
| library/bench/guess-2019-fake-news-facebook.md | 44 | body: Method | reference | 7 | during the 2016 united states presidential campaign | `lorenz-spreen-2022-digital-media-democracy` full text |
| library/bench/kim-2015-network-targeting-trial.md | 45 | body: What it changes in the map | reference | 7 | your friends have more friends than you | `alexander-2022-seeding-urban-india` full text |
| library/bench/lee-1991-closed-end-fund-puzzle.md | 42 | body: Replication and critique | numbers | 7 | journal of finance 48 2 795 800 | `gric-2023-sentiment-meta-analysis` full text |
| library/bench/matthes-2018-spiral-silence-meta.md | 26 | body: Thesis | title | 7 | of the spiral of silence is that | `hampton-2014-social-media-spiral` full text |
| library/bench/mclean-2016-academic-research-predictability.md | 42 | body: Method | title | 7 | predict the cross section of stock returns | `dasgupta-2011-trade-persistence` full text |
| library/bench/moscovici-1969-group-polarizer.md | 32 | body: Thesis | title | 7 | the group as a polarizer of attitudes | `flache-2017-models-social-influence` full text |
| library/bench/moscovici-1969-group-polarizer.md | 39 | body: Key findings | title | 7 | the group as a polarizer of attitudes | `flache-2017-models-social-influence` full text |
| library/bench/ruck-2019-ira-twitter-polls.md | 44 | frontmatter: librarian_fix_r7 > opened | names | 9 | proceedings of the acm on human computer interaction 5 | `bandy-2023-marginally-abusive-exposure` full text; `moore-2023-untrustworthy-websites-2020` full text; `bak-coleman-2021-stewardship` full text; `fang-2025-chatbot-psychosocial-rct` full text; `go-2026-coordinated-llm-comments` full text; `gruning-2026-nextdoor-filtering` full text; and 5 more sources |
| library/bench/tufekci-2017-twitter-tear-gas.md | 26 | body: Method | reference | 7 | is freely available under a creative commons | `haidt-2026-social-media-harm` full text |
| library/bench/tufekci-2017-twitter-tear-gas.md | 38 | body: Replication and critique | names | 7 | international journal of politics culture and society | `stray-2026-prosocial-ranking-challenge` full text |
| library/bench/vanzomeren-2008-simca.md | 30 | frontmatter: librarian_wording_r6 > changed > before | title | 8 | the social identity model of collective action simca | `agostini-2021-collective-action-meta` full text; `da-costa-2023-collective-behavior-review` full text; `lorenz-spreen-2022-digital-media-democracy` full text |
| library/bench/vanzomeren-2008-simca.md | 31 | frontmatter: librarian_wording_r6 > changed > after | title | 7 | the social identity model of collective action | `agostini-2021-collective-action-meta` full text; `da-costa-2023-collective-behavior-review` full text; `lorenz-spreen-2022-digital-media-democracy` full text |
| library/bench/vanzomeren-2008-simca.md | 42 | body: Thesis | title | 7 | the social identity model of collective action | `agostini-2021-collective-action-meta` full text; `da-costa-2023-collective-behavior-review` full text; `lorenz-spreen-2022-digital-media-democracy` full text |
| library/bench/walter-2019-continued-influence-meta.md | 116 | body: Replication and critique | reference | 8 | effects of fact checks on covid 19 misperceptions | `nyhan-2023-like-minded-sources` full text |
| library/core-50/bikhchandani-1992-informational-cascades.md | 44 | body: Replication and critique | names | 7 | anderson and holt 1997 american economic review | `kubler-2004-limited-depth-reasoning` abstract |
| library/core-50/postmes-1998-deindividuation.md | 33 | body: Key findings | title | 7 | the social identity model of deindividuation effects | `huang-2016-anonymity-conformity-meta` open page; `spears-2016-deindividuation` full text |
| library/core-50/reicher-1984-st-pauls.md | 53 | body: What it changes in the map | title | 7 | the social identity model of crowd behaviour | `neville-2011-experience-collective-participation` full text |
| library/frontier-2020s/altay-2022-quantifying-infodemic.md | 55 | body: Method | names | 7 | in the united states united kingdom france | `aslett-2023-online-search-misinformation` full text |
| library/frontier-2020s/bail-2020-ira-twitter-attitudes.md | 70 | frontmatter: redteam_r7 > reasons | names | 8 | proceedings of the acm on human computer interaction | `bak-coleman-2021-stewardship` full text; `bandy-2023-marginally-abusive-exposure` full text; `fang-2025-chatbot-psychosocial-rct` full text; `go-2026-coordinated-llm-comments` full text; `gruning-2026-nextdoor-filtering` full text; `holbling-2025-llm-persuasion-meta-analysis` full text; and 5 more sources |
| library/frontier-2020s/bail-2020-ira-twitter-attitudes.md | 79 | frontmatter: librarian_fix_r7 > opened | names | 8 | proceedings of the acm on human computer interaction | `bak-coleman-2021-stewardship` full text; `bandy-2023-marginally-abusive-exposure` full text; `fang-2025-chatbot-psychosocial-rct` full text; `go-2026-coordinated-llm-comments` full text; `gruning-2026-nextdoor-filtering` full text; `holbling-2025-llm-persuasion-meta-analysis` full text; and 5 more sources |
| library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md | 58 | body: Method | names | 7 | from 24 september to 23 december 2020 | `nyhan-2023-like-minded-sources` full text |
| library/frontier-2020s/broockman-2022-affective-polarization-norms.md | 35 | body: Replication and critique | numbers | 7 | public opinion quarterly 85 2 663 677 | `stray-2026-prosocial-ranking-challenge` full text |
| library/frontier-2020s/cologna-2025-trust-scientists-68-countries.md | 32 | body: Method | title | 7 | trust in scientists and views on their | `kennedy-2023-trust-scientists-decline` open page; `kennedy-2026-confidence-scientists-2025-wave` open page; `tyson-2024-trust-scientists-policymaking` full text |
| library/frontier-2020s/coppock-2020-political-advertising.md | 45 | body: Method | reference | 7 | during the 2016 united states presidential campaign | `lorenz-spreen-2022-digital-media-democracy` full text |
| library/frontier-2020s/ehret-2022-group-identities-tipping.md | 31 | frontmatter: redteam_round4 > checks | numbers | 7 | nature human behaviour 6 12 1669 1679 | `passaro-2026-network-llm-tipping` full text |
| library/frontier-2020s/fatfouta-2021-collective-narcissism-replication.md | 32 | body: Method | title | 7 | collective narcissism and implicit collective self esteem | `golec-de-zavala-2009-collective-narcissism` full text |
| library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md | 76 | frontmatter: librarian_second_key_2026_12_19 > line_1_board_review_on_p48 | names | 8 | director of the division of supervision and regulation | `federal-reserve-2023-svb-review` full text |
| library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md | 103 | frontmatter: review_2026_12_19d > confirmed | names | 8 | director of the division of supervision and regulation | `federal-reserve-2023-svb-review` full text |
| library/frontier-2020s/federal-reserve-2023-svb-review.md | 23 | frontmatter: critscan_fix > found | title | 7 | material loss review of silicon valley bank | `fed-oig-2023-svb-material-loss-review` open page |
| library/frontier-2020s/feliciani-2023-crowd-accident-trends.md | 46 | frontmatter: review_r6sign > opened | reference | 7 | list of crowd accidents from 1900 to | `edelmann-2026-stadium-crushes` full text |
| library/frontier-2020s/holbling-2025-llm-persuasion-meta-analysis.md | 33 | body: Method | title | 7 | a systematic review and meta analysis of | `allcott-2024-deactivation-2020-election` full text; `bailey-2022-weight-of-advice-meta` full text; `dahlke-2026-ai-untrustworthy-websites-2024` full text; `haidt-2026-social-media-harm` full text; `matz-2024-generative-ai-personalized-persuasion` full text; `pfander-2025-news-judgements-meta` full text; and 5 more sources |
| library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md | 143 | body: Method | names | 7 | the oxford covid 19 government response tracker | `liang-2023-vaccine-mobility-107-countries` abstract; `liang-2023-vaccine-mobility-107-countries` full text; `rose-2023-walmart-lockdown-stringency` full text; `salanti-2024-mental-health-dose-response` full text |
| library/frontier-2020s/karger-2025-forecastbench.md | 93 | body: Method | numbers | 8 | claude 3 5 sonnet gemini 1 5 pro | `abels-2025-hybrid-human-llm-crowds` full text |
| library/frontier-2020s/kontalexi-2026-mean-vs-median.md | 56 | frontmatter: review_r6sign > opened | numbers | 7 | 3 1 3 3 3 4 3 | `dasgupta-2011-trade-persistence` full text |
| library/frontier-2020s/loomba-2021-vaccine-misinformation-intent.md | 31 | body: Method | title | 7 | the united kingdom and the united states | `knuckey-2012-suppressing-protest` full text; `cornelli-2023-crypto-shocks-retail-losses` full text; `ross-arguedas-2022-echo-chambers-review` full text |
| library/frontier-2020s/nguyen-2025-short-form-video.md | 26 | body: Method | title | 7 | a systematic review and meta analysis of | `allcott-2024-deactivation-2020-election` full text; `bailey-2022-weight-of-advice-meta` full text; `dahlke-2026-ai-untrustworthy-websites-2024` full text; `haidt-2026-social-media-harm` full text; `matz-2024-generative-ai-personalized-persuasion` full text; `pfander-2025-news-judgements-meta` full text; and 5 more sources |
| library/frontier-2020s/petherick-2021-pandemic-fatigue-adherence.md | 52 | body: Method | names | 8 | the oxford covid 19 government response tracker oxcgrt | `liang-2023-vaccine-mobility-107-countries` full text; `rose-2023-walmart-lockdown-stringency` full text; `liang-2023-vaccine-mobility-107-countries` abstract; `salanti-2024-mental-health-dose-response` full text |
| library/frontier-2020s/radhakrishnan-2022-pediatric-ed-mental-health.md | 34 | body: Method | names | 8 | the us centers for disease control and prevention | `allen-2024-vaccine-skeptical-facebook` full text; `loomba-2021-vaccine-misinformation-intent` full text |
| library/frontier-2020s/radhakrishnan-2022-pediatric-ed-mental-health.md | 34 | body: Method | names | 7 | centers for disease control and prevention cdc | `kishi-2020-acled-summer-demonstrations` full text |
| library/frontier-2020s/rathje-2025-unfollowing-hyperpartisan-influencers.md | 58 | body: Replication and critique | names | 7 | van bavel and sander van der linden | `beknazar-yuzbashev-2026-toxicity-mental-health` full text |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 45 | frontmatter: librarian_fix_r6s > confirmed | numbers | 9 | 0 21 0 22 0 23 0 24 0 | `dasgupta-2011-trade-persistence` full text |
| library/frontier-2020s/sternisko-2021-national-narcissism.md | 32 | frontmatter: librarian_wording_r6 > changed > after | title | 7 | the united kingdom and the united states | `knuckey-2012-suppressing-protest` full text; `cornelli-2023-crypto-shocks-retail-losses` full text; `ross-arguedas-2022-echo-chambers-review` full text |
| library/frontier-2020s/sternisko-2021-national-narcissism.md | 46 | body: Method | title | 7 | the united kingdom and the united states | `knuckey-2012-suppressing-protest` full text; `cornelli-2023-crypto-shocks-retail-losses` full text; `ross-arguedas-2022-echo-chambers-review` full text |
| library/frontier-2020s/sternisko-2021-national-narcissism.md | 49 | body: Key findings | reference | 7 | belief in covid 19 conspiracy theories and | `lorenz-spreen-2022-digital-media-democracy` full text |
| map/1-foundations-history/classical-crowd-theory/freud-leader-identification.md | 47 | body: Evidence | numbers | 7 | meta analysis k 128 n 32 834 | `steffens-2021-leader-prototypicality` abstract |
| map/1-foundations-history/classical-crowd-theory/tarde-imitation.md | 46 | body: Evidence | numbers | 7 | gz 0 95 95 ci 0 88 | `cracco-2018-automatic-imitation` abstract |
| map/1-foundations-history/mass-society-propaganda/bernays-engineering-consent.md | 75 | body: Best counter-evidence | numbers | 8 | 0 4 to 0 7 percentage points in | `dellavigna-2007-fox-news` abstract |
| map/1-foundations-history/modern-turn/self-categorization-theory.md | 48 | body: Evidence | numbers | 7 | meta analysis k 128 n 32 834 | `steffens-2021-leader-prototypicality` abstract |
| map/2-social-influence/group-decisions/bystander-intervention.md | 57 | body: Best counter-evidence | names | 11 | from the united kingdom the netherlands and south africa n 219 | `philpot-2020-cctv-intervention` abstract |
| map/2-social-influence/group-decisions/group-polarization.md | 68 | body: Evidence | title | 7 | the group as a polarizer of attitudes | `flache-2017-models-social-influence` full text |
| map/2-social-influence/persuasion/inoculation-theory.md | 60 | body: Evidence | numbers | 12 | misinformation credibility d 0 36 95 ci 0 50 to 0 23 | `lu-2023-inoculation-meta` full text; `lu-2023-inoculation-meta` abstract |
| map/2-social-influence/persuasion/inoculation-theory.md | 60 | body: Evidence | numbers | 9 | credibility discernment d 0 20 95 ci 0 13 | `lu-2023-inoculation-meta` abstract; `lu-2023-inoculation-meta` full text |
| map/2-social-influence/persuasion/inoculation-theory.md | 70 | body: Best counter-evidence | numbers | 10 | d 0 35 95 ci 0 79 to 0 09 | `lu-2023-inoculation-meta` abstract; `lu-2023-inoculation-meta` full text |
| map/2-social-influence/persuasion/source-credibility.md | 64 | body: Real example | reference | 7 | during the 2016 united states presidential campaign | `lorenz-spreen-2022-digital-media-democracy` full text |
| map/3-emotion-identity/identity/collective-narcissism.md | 46 | body: Evidence | reference | 7 | belief in covid 19 conspiracy theories and | `lorenz-spreen-2022-digital-media-democracy` full text |
| map/3-emotion-identity/identity/identity-fusion.md | 23 | frontmatter: review > notes | numbers | 7 | 55 reports 106 effects n 36 880 | `varmann-2023-fusion-meta` abstract |
| map/3-emotion-identity/leadership/identity-leadership-model.md | 45 | body: Evidence | numbers | 7 | meta analysis k 128 n 32 834 | `steffens-2021-leader-prototypicality` abstract |
| map/5-judgment-uncertainty/forecasting-mimesis/mimetic-desire.md | 56 | body: Best counter-evidence | numbers | 7 | g 0 30 95 ci 0 21 | `brohmer-2021-goal-contagion-meta` abstract |
| map/5-judgment-uncertainty/forecasting-mimesis/mimetic-desire.md | 56 | body: Best counter-evidence | numbers | 7 | g 0 15 95 ci 0 02 | `brohmer-2021-goal-contagion-meta` abstract |
| map/7-media-digital-crowds/ai/ai-persuasion.md | 212 | body: Evidence | numbers | 8 | human persuaders from 7 3 to 0 4 | `hackenburg-2026-ai-out-persuades-experts` full text |
| map/7-media-digital-crowds/misinformation/prebunking.md | 30 | frontmatter: critscan_fix > resolved | numbers | 7 | 0 20 0 13 to 0 28 | `lu-2023-inoculation-meta` full text |
| map/7-media-digital-crowds/misinformation/prebunking.md | 55 | body: Evidence | numbers | 10 | d 0 36 95 ci 0 50 to 0 23 | `lu-2023-inoculation-meta` abstract; `lu-2023-inoculation-meta` full text |
| map/7-media-digital-crowds/misinformation/prebunking.md | 55 | body: Evidence | numbers | 7 | d 0 20 95 ci 0 13 | `lu-2023-inoculation-meta` abstract; `lu-2023-inoculation-meta` full text |
| map/8-movements-physical-crowds/riots/riot-escalation.md | 52 | body: Evidence | names | 7 | england fans at the 1990 world cup | `stott-1998-how-conflict-escalates` abstract |

## Files left out

- library/BIBLIOGRAPHY.md
- library/open-texts/README.md
- library/open-texts/le-bon-1895-the-crowd.LICENSE.md
- library/open-texts/mackay-1841-extraordinary-popular-delusions.LICENSE.md
- ledger/LEDGER.md
- cases/CASES.md
