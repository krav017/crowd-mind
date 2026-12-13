---
id: reasoning-2026-12
type: note
title: "Reasoning for the December 2026 seed forecasts"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "All 12 logged statements are binary, dated, tied to a named public record with a read date, and carry no buy or sell instruction. No row names a private individual."
    - "Re-counted from the live records: OpenAlex yearly counts for F-0002, F-0003 and F-0004 (all 24 figures match); the Cboe file for F-0011 (9 of 36, 6 of 18, 16 of 36, 4 of 36, last close 23.25 match); the alternative.me feed for F-0012 (8 of 8, lowest peak 60, 12 episodes, 11 of 12, 251 days match). Hajj totals (F-0009), the four Ofcom fines (F-0006) and the Bluesky total (F-0007) match the pages named."
    - "Arithmetic checked: mean probability 0.54, the rate conversions in F-0005 and F-0006, and the 0.43 million per month in F-0007."
    - "All 17 wikilinks resolve. Every card cited is contested and none is presented as settled. Recalled figures are labelled as not verified."
    - "Not re-counted: the Wikipedia crowd-crush list (F-0008), the Carnegie tracker (F-0010) and the 11 abstracts behind F-0001."
  fixes:
    - "F-0011: 'Six of the nine hits' corrected to seven (2008, 2009, 2017, 2018, 2019, 2020, 2021 in the Cboe file)."
    - "F-0012: 'ten days before' corrected to nine; the feed reads 13 on 2026-12-03."
  open:
    - "F-0005 does not mention the Commission's preliminary findings against one platform dated 2026-11-06, which are on the Wikipedia page the note cites. The note's own rule says such findings move the number up. The logged row stays; the modeler should add a dated addendum."
---
# Reasoning for the December 2026 seed forecasts

This note holds the reasoning behind the 12 rows logged in `forecasts/log.csv` on 2026-12-13. It follows [[05-forecasting-protocol]] and [[write-a-forecast]]. Scoring is explained in [[forecasting-and-calibration]] and done by `tools/score_forecasts.py`.

## How to read this note

- Every count below was taken on 2026-12-13 from the public record named beside it. The modeler counted it with a script; nobody has re-counted it yet.
- "Counted" means a frequency taken from a record that was opened. "Estimate" means a judgment with no count behind it. Each base rate says which it is.
- Most reference classes are small: 4 to 36 past windows. A rate of 5 in 8 is weak evidence. This is why most probabilities sit between 0.30 and 0.70.
- Counts for 2026 were taken 18 days before the year ended. Indexes add late records. The 2026 figures are slightly low.
- Wikipedia lists and third-party trackers are convenient public records, not authorities. They are used here because a stranger can read them. Each forecast names the exact record that resolves it.
- Market forecasts describe how often a crowd measure reached a level. They say nothing about what anyone should buy or sell.
- No forecast concerns a named private individual.
- Void rule: if the named source and its backup are both gone on the resolve date, the forecast is void and is listed as void in this note. It is not resolved by guess.

## Summary

| id | topic | probability | resolve by |
|---|---|---|---|
| F-0001 | a failed Registered Replication Report in AMPPS | 0.35 | 2027-12-31 |
| F-0002 | at least 2 Registered Replication Report articles in 2027 | 0.68 | 2027-12-31 |
| F-0003 | at least 8 "megastudy" articles in 2027 | 0.65 | 2027-12-31 |
| F-0004 | at least 10 "crowd crush" articles in 2027 | 0.45 | 2027-12-31 |
| F-0005 | a new Digital Services Act fine by 2027-06-30 | 0.62 | 2027-07-15 |
| F-0006 | an Ofcom fine of 1 million pounds or more by 2027-06-30 | 0.40 | 2027-07-15 |
| F-0007 | Bluesky at 51 million accounts on 2027-06-30 | 0.65 | 2027-06-30 |
| F-0008 | a crowd crush with 100 or more deaths | 0.30 | 2027-12-31 |
| F-0009 | Hajj 2027 above 1.7 million pilgrims | 0.58 | 2027-07-31 |
| F-0010 | at least 5 protests of 100,000 or more in the first half of 2027 | 0.60 | 2027-09-30 |
| F-0011 | VIX closes at 35 or higher by 2027-06-30 | 0.30 | 2027-07-15 |
| F-0012 | Crypto Fear and Greed Index reaches 50 by 2027-06-30 | 0.85 | 2027-07-15 |

Mean stated probability: 0.54. F-0001 and F-0002 share one cause (how many replication reports appear), so they are not independent tests.

## F-0001: a failed Registered Replication Report in AMPPS

**Statement.** The journal Advances in Methods and Practices in Psychological Science (AMPPS) publishes at least one article with "Registered Replication Report" in its title, dated 2026-12-14 to 2027-11-30, whose abstract reports that the main original effect was not replicated.

**Resolution.** OpenAlex record, read on 2027-12-31. Backup: Crossref. "Not replicated" means the abstract says so in words, or gives a pooled main effect whose confidence interval includes zero. If the abstract reports a successful replication of the main effect, that article does not count.

**Reference classes.**
1. Narrow: years in which AMPPS published such an article. Counted from OpenAlex (`https://api.openalex.org/works?filter=title.search:"registered replication report",type:article,publication_year:2016-2026`): 2018, 2020, 2024, 2025 and 2026. That is 5 of the 9 years from 2018 to 2026.
2. Broad: outcomes of the format in the two journals that host it, Perspectives on Psychological Science and AMPPS. Of the 11 such reports whose abstract was opened in the same query, 9 reported no replication of the main effect and 2 reported a successful one (2024 and 2025). Examples in the library: [[wagenmakers-2016-facial-feedback-rrr]] and [[hagger-2016-ego-depletion-rrr]].

**Base rate.** Counted. Chance of at least one AMPPS report in the window: about 0.55. Chance that a given report fails: 9 of 11 overall, but only 1 of the last 3.

**Starting point.** 0.55 times about 0.70 gives 0.39.

**Adjustments.**
- Down a little: the two most recent successes suggest newer reports pick sturdier targets. This rests on 3 cases, so the step is small.
- Down a little: the window ends on 2027-11-30, one month short of a year.
- Up a little: a year can hold two reports (2018 did).

**Other side.** The format may be fading in favour of other multi-lab designs, which would make any report rarer than 5 in 9. Or the 2026 failure shows that large nulls are still the norm, which would push the number up.

**Probability.** 0.35.

**What would move it.** A report appearing in the journal's online-first list moves it up sharply. No such article by 2027-08-31 moves it below 0.15.

## F-0002: at least 2 Registered Replication Report articles in 2027

**Statement.** OpenAlex lists at least 2 articles with the phrase "registered replication report" in the title and publication year 2027.

**Resolution.** The count returned by OpenAlex on 2027-12-31 for the filter `title.search:"registered replication report",publication_year:2027,type:article`.

**Reference classes.**
1. Narrow: the same query for each year 2019 to 2026. Counts: 3, 3, 0, 1, 4, 3, 3, 2. At least 2 in 6 of 8 years.
2. Broad: the same query without the article filter, 2020 to 2026. Counts: 5, 2, 1, 4, 6, 5, 9. At least 2 in 6 of 7 years. This class includes preprints and data sets, so it overstates the article count.

**Base rate.** Counted: 0.75 on the narrow class.

**Adjustments.**
- Down: the query runs on the last day of 2027. Articles dated late in the year may not be indexed yet.
- Down a little: the 2026 count is the lowest since 2022.
- No mechanism adjustment. The phrase is now used by several journals, which spreads the risk.

**Other side.** The counts are single digits. Two bad years (2021 and 2022) sit inside an 8-year record, so a count of 0 or 1 is an ordinary event.

**Probability.** 0.68.

**What would move it.** Two indexed articles at any date resolve it as true. A count of 0 on 2027-09-30 moves it below 0.30.

## F-0003: at least 8 "megastudy" articles in 2027

**Statement.** OpenAlex lists at least 8 articles with "megastudy" in the title and publication year 2027.

**Resolution.** The count returned by OpenAlex on 2027-12-31 for the filter `title.search:"megastudy",publication_year:2027,type:article`.

**Reference classes.**
1. Narrow: the same query for 2021 to 2026, the years since the term spread. Counts: 9, 8, 5, 8, 5, 14. At least 8 in 4 of 6 years.
2. Broad: 2019 to 2026. Counts: 1, 2, 9, 8, 5, 8, 5, 14. At least 8 in 4 of 8 years.

**Base rate.** Counted: between 0.50 and 0.67.

**Adjustments.**
- Up: 2026 is the highest year on record, and the all-types count for 2026 (42, including preprints, data sets and registrations) shows a pipeline of work that has not yet appeared as articles.
- Down: the same indexing lag as F-0002.
- Note: the word is used in two fields. Psycholinguists use it for large word-recognition data sets. Behavioural scientists use it for many-arm field experiments. The count mixes both. The forecast is about the label, not about one field.

**Other side.** The series bounces between 5 and 9 with no clear trend before 2026. One high year may be noise. This is the humility that [[cumulative-advantage]] asks for when a label looks like it is taking off.

**Probability.** 0.65.

**What would move it.** A count of 5 or more by 2027-06-30 moves it above 0.85. A count of 2 or fewer by that date moves it below 0.35.

## F-0004: at least 10 "crowd crush" articles in 2027

**Statement.** OpenAlex lists at least 10 articles with the phrase "crowd crush" in the title and publication year 2027.

**Resolution.** The count returned by OpenAlex on 2027-12-31 for the filter `title.search:"crowd crush",publication_year:2027,type:article`.

**Reference classes.**
1. Narrow: the same query for 2022 to 2026. Counts: 5, 8, 14, 13, 10. At least 10 in 3 of 5 years.
2. Broad: 2019 to 2026. Counts: 0, 0, 0, 5, 8, 14, 13, 10. At least 10 in 3 of 8 years.

**Base rate.** Counted: between 0.38 and 0.60.

**Adjustments.**
- Down: the series peaked in 2024 and has fallen for two years. The phrase was close to absent from titles before 2022. The Wikipedia list used in F-0008 shows a crush with 159 deaths in 2022. Research output that follows one disaster tends to decay; that reading is an estimate, not a counted pattern.
- Up a little: the phrase has partly replaced "stampede" in scientific writing, in line with [[crowd-crush]] and [[panic-myth]]. A change of vocabulary does not decay the way a news wave does.
- Up, conditional: a new mass-fatality crush (see F-0008) would raise output, but mostly in 2028.

**Other side.** The 2026 count is exactly 10 and is not final. If late indexing lifts 2026 to 12, the decline is slower than it looks and the forecast is too low.

**Probability.** 0.45.

**What would move it.** A count of 6 or more by 2027-06-30 moves it above 0.70. A count of 3 or fewer by that date moves it below 0.25.

## F-0005: a new Digital Services Act fine by 2027-06-30

**Statement.** The European Commission announces at least one new non-compliance decision with a fine under the Digital Services Act between 2026-12-14 and 2027-06-30.

**Resolution.** A Commission press release, read on 2027-07-15. Backup: the English Wikipedia article "Digital Services Act". Fines under other laws (the Digital Markets Act, competition law, data protection law) do not count. A fine by a national regulator does not count.

**Reference classes.**
1. Narrow: the last 12.5 months. Wikipedia records three Commission fines under this law: one platform in December 2025 (article "Digital Services Act"), one in May 2026 (article "Temu") and one in July 2026 (article "AliExpress"). Counted from those three pages; the main article carries a tag saying its enforcement section is out of date, so the count may be low.
2. Broad: the whole life of the enforcement regime. The first fine came in December 2025. The modeler recalls that the duties for the largest platforms began to apply in 2023; that start date was not verified today. On that reading, three fines in about 40 months.

**Base rate.** Counted for the narrow class: 3 fines in 12.5 months, about 0.24 per month. For a 6.5-month window, a steady rate gives about 0.79. The broad class gives about 0.075 per month, or about 0.39 for the window.

**Starting point.** Between 0.39 and 0.79. The spread is wide because the regime is young.

**Adjustments.**
- Up: the main article says the Commission has opened 14 investigations. Open cases are the stock from which fines come.
- Down: the same article reports a court challenge to the first fine and an application by the United States government to join it. Legal and political pressure can slow new decisions.
- Down a little: three events are too few to call a steady rate.

**Other side.** The three fines may be a cluster of old cases finishing together, with nothing else close to a decision. Decisions can also end in binding commitments instead of fines.

**Probability.** 0.62.

**What would move it.** A new set of preliminary findings against a platform moves it up. A court ruling that suspends or annuls the first fine moves it down. No decision by 2027-04-30 moves it below 0.35.

## F-0006: an Ofcom fine of 1 million pounds or more by 2027-06-30

**Statement.** Ofcom announces at least one fine of 1,000,000 pounds or more under the Online Safety Act 2023 between 2026-12-14 and 2027-06-30.

**Resolution.** Ofcom's online safety enforcement bulletin, read on 2027-07-15. Backup: the English Wikipedia article "Online Safety Act 2023". Daily penalties added later count only if a single announced fine reaches the threshold.

**Reference classes.**
1. Narrow: fines of this size so far. The Wikipedia article records four Ofcom fines under the Act: 20,000 pounds (August 2025), 50,000 pounds (November 2025), 1 million pounds (December 2025) and 520,000 pounds (March 2026). One of four reaches the threshold, in about 16.5 months since the first fine.
2. Broad: fines of 500,000 pounds or more. Two in the same period.

**Base rate.** Counted from one Wikipedia page, which may be incomplete for 2026. Narrow class: about 0.06 per month, or about 0.33 for a 6.5-month window. Broad class: about 0.55.

**Adjustments.**
- Up a little: fines grew from 20,000 pounds to 1 million pounds within four months, which fits a regulator that is ramping up. Estimate, not a counted trend.
- Down a little: the page records no fine after March 2026. Either enforcement slowed or the page is stale. The modeler could not tell which.
- Up a little: the count is probably low for the same reason.

**Other side.** All four fines hit small or offshore services. Large platforms negotiate and comply, so big fines may stay rare. Against that, the Act allows fines scaled to revenue, so one case against a large service would clear the threshold at once.

**Probability.** 0.40.

**What would move it.** A provisional notice of contravention against a large service moves it up. A check of the Ofcom bulletin that finds 2026 fines missing from Wikipedia should also move it up.

## F-0007: Bluesky at 51 million accounts on 2027-06-30

**Statement.** The `total_users` field of the public statistics feed at `bsky-search.jazco.io/stats` reads 51,000,000 or more on 2027-06-30.

**Resolution.** That feed on 2027-06-30. Backup: the counter at `bsky-users.theo.io` on the same date. The measure is registered accounts, not active users.

**Starting fact.** The feed read 48,208,620 on 2026-12-13. The target needs 2.79 million more accounts in 6.5 months, about 0.43 million per month.

**Reference classes.**
1. Narrow: this network's own recent growth. Base rate not verified. The feed gives daily activity but no history of the total. The modeler recalls a total near 40 million about a year ago, which would mean about 0.6 million new accounts per month. That figure is recalled, not read on an opened page.
2. Broad: young social networks after their first surge. Estimate: sign-ups come in bursts tied to outside events, with slow months between. See [[diffusion-of-innovations]] and [[critical-mass]]. No counted rate.

**Starting point.** If the recalled pace holds, the target is met with room to spare. Because the pace is unverified, the start is 0.70, not higher.

**Adjustments.**
- Down: growth of registered accounts usually slows as a network ages. Estimate.
- Up a little: registered totals only rise. A single burst in the window would be enough.
- Down a little: the feed is run by a third party and could change its counting method.

**Other side.** The feed shows about 0.45 million accounts posting on 2026-12-13, under 1% of the total. Low activity suggests weak pull for new users. On the other hand, bursts in the past did not depend on steady activity.

**Probability.** 0.65.

**What would move it.** A total under 49.2 million on 2027-03-15 moves it below 0.40. A total over 50 million on that date moves it above 0.85.

## F-0008: a crowd crush with 100 or more deaths

**Statement.** The English Wikipedia page "List of fatal crowd crushes" lists at least one event dated 2026-12-14 to 2027-12-15 with 100 or more estimated deaths.

**Resolution.** That page, read on 2027-12-31. If the page gives a range, the lower figure is used.

**Reference classes.**
1. Broad: calendar years 2001 to 2025 on that list. At least one event with 100 or more deaths in 13 of 25 years.
2. Narrow: the last ten years, 2017 to 2026. Two of ten (2022 and 2024).

**Base rate.** Counted from the list's 21st-century tables (129 events parsed): 0.52 on the broad class and 0.20 on the narrow one. The list is edited by volunteers and is not a complete census. A peer-reviewed count of crowd accidents is summarised in [[feliciani-2023-crowd-accident-trends]].

**Starting point.** Between 0.20 and 0.52. The recent decade gets more weight because the most lethal recurring site changed: the list shows no event of this size at the Hajj after 2015.

**Adjustments.**
- Down: fewer very large events in the recent decade. [[crowd-safety-engineering]] describes the kind of venue changes that could explain this, but that card is `contested` and no opened study measures the size of the effect. Small step.
- Up: the count of events with 10 or more deaths has not fallen (5 to 7 a year from 2022 to 2025). The supply of dangerous gatherings is intact. Mass religious gatherings and aid distributions remain the settings with the highest tolls on the list.
- The window is 12 months, the same length as the classes.

**Other side.** Ten years is a short record for a rare event. Two hits in ten could easily be four in ten by luck. The mechanism in [[crowd-crush]] says the risk depends on density at specific sites on specific days, which nobody can see a year ahead.

**Probability.** 0.30.

**What would move it.** Nothing moves it much in advance. It should drift down as the window passes without an event: roughly 0.15 if none is listed by 2027-07-01.

## F-0009: Hajj 2027 above 1.7 million pilgrims

**Statement.** Saudi Arabia's General Authority for Statistics reports more than 1,700,000 pilgrims in total for the Hajj of 1448 AH (May 2027).

**Resolution.** The authority's Hajj statistics release, read on 2027-07-31. Backup: the pilgrim table in the English Wikipedia article "Hajj".

**Reference classes.**
1. Narrow: the four seasons since limits from the pandemic ended. Totals from the Wikipedia table: 1,845,045 (2023), 1,833,164 (2024), 1,673,230 (2025), 1,707,301 (2026). Above the threshold in 3 of 4.
2. Broad: the three seasons before the pandemic, 2017 to 2019. All above 2.3 million. All above the threshold.

**Base rate.** Counted from one Wikipedia table that cites the authority's releases: 0.75 on the narrow class.

**Adjustments.**
- Down: the last two totals are 1.67 and 1.71 million. The threshold sits inside the recent range, and 2026 cleared it by under 0.5%.
- Down: the same table shows domestic pilgrims falling from 221,854 (2024) to 160,646 (2026). The modeler's reading is tighter permit enforcement, which is an estimate.
- Up a little: foreign pilgrims rose from 2025 to 2026.
- Note: this total is set mostly by quotas and permits. It is an administrative number more than a crowd choice. See [[pilgrimage-crowds]] for the crowd side.

**Other side.** The long-run plan may be to raise capacity, which would favour a higher number. Or heat and safety concerns may keep limits tight, which would favour a lower one. The modeler has no verified source for either plan.

**Probability.** 0.58.

**What would move it.** An announced change in country quotas moves it in the direction of the change. A regional conflict or health emergency that limits travel moves it down.

## F-0010: at least 5 protests of 100,000 or more in the first half of 2027

**Statement.** The Carnegie Endowment Global Protest Tracker lists at least 5 protests with a start date from January to June 2027 and a peak size of 100,000 or more.

**Resolution.** The tracker's table, read on 2027-09-30. An entry written as "more than 100,000" counts. The read date is three months after the window because the tracker adds entries late.

**Reference classes.**
1. Broad: the first halves of 2017 to 2026 in the tracker table (1,082 entries parsed from `https://carnegieendowment.org/features/global-protest-tracker`). Entries of this size starting January to June: 3, 4, 7, 4, 3, 2, 5, 5, 11, 7. At least 5 in 5 of 10 years.
2. Narrow: the last four years, 2023 to 2026. At least 5 in 4 of 4.

**Base rate.** Counted: between 0.50 and 1.00. The table's coverage grew over time (31 entries for 2017, 194 for 2023), so early years undercount and the narrow class is the fairer guide.

**Starting point.** About 0.70.

**Adjustments.**
- Down: 2023 and 2024 had exactly 5. The margin is thin.
- Down: entries for recent months may be missing on the read date, even with the three-month delay.
- No mechanism adjustment. [[networked-protest]] is `contested` and says little about counts a year ahead. Which country erupts is not forecastable; the yearly count is steadier than any single case.

**Other side.** Protest size estimates are disputed and often come from organisers. The tracker's own size bands could change. A year with several elections or price shocks could double the count; a quiet year could halve it.

**Probability.** 0.60.

**What would move it.** Three or more qualifying entries by 2027-04-30 moves it above 0.80. None by that date moves it below 0.35.

## F-0011: VIX closes at 35 or higher by 2027-06-30

**Statement.** The Cboe Volatility Index has a daily close of 35.00 or higher on at least one trading day from 2026-12-14 to 2027-06-30.

**Resolution.** The Cboe historical price file (`https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv`), read on 2027-07-15.

**What it measures.** The index is the options market's price for near-term swings in a large United States share index. It is used as a fear gauge. It is one of the proxies discussed in [[sentiment-measures]] and [[collective-fear]]. This forecast describes how often the gauge reaches a level. It is not a view on what to buy or sell.

**Reference classes.**
1. Broad: the same window (14 December to 30 June) in each of the 36 years from 1990 to 2025, counted from the Cboe file. A close of 35 or higher occurred in 9 of 36 windows.
2. Narrow: windows that began with the index at 20 or higher, as this one does. The last close before logging was 23.25 on 2026-12-11. A close of 35 or higher occurred in 6 of 18 such windows.

**Base rate.** Counted: 0.25 broad, 0.33 narrow. For scale: 30 or higher in 16 of 36 windows; 40 or higher in 4 of 36.

**Adjustments.**
- Up a little: the index moved between 20.73 and 26.23 in the last week before logging. Volatility clusters; that is a well-known feature of the series and is already inside the narrow class, so the extra step is small.
- No adjustment for news or narrative. The modeler has no verified source on the cause of the current level.

**Other side.** Seven of the nine hits fall in two stretches (2008 to 2009 and 2017 to 2021). Windows are not independent, so 36 years hold fewer than 36 separate tests.

**Probability.** 0.30.

**What would move it.** A close above 30 moves it above 0.50. A fall below 17 that lasts a month moves it below 0.20.

## F-0012: Crypto Fear and Greed Index reaches 50 by 2027-06-30

**Statement.** The Crypto Fear and Greed Index published by alternative.me shows a daily value of 50 or higher on at least one day from 2026-12-14 to 2027-06-30.

**Resolution.** The history feed `https://api.alternative.me/fng/?limit=0`, read on 2027-07-15.

**What it measures.** A daily 0 to 100 score built by one website from price swings, volume, social media and search data. Its weights are the publisher's choice. It is a crowd-mood proxy of the kind covered in [[sentiment-measures]], for the market described in [[crypto-cycles]]. The forecast is about the gauge. It is not a view on what to buy or sell.

**Starting fact.** The value was 7 on 2026-12-13 and between 5 and 9 on each of the nine days before. That is near the lowest readings in the series, which starts in February 2018.

**Reference classes.**
1. Broad: the same window in each year from 2018 to 2025. The highest value in the window was 50 or more in 8 of 8 years (lowest of the eight peaks: 60).
2. Narrow: episodes that began with a value of 12 or lower, at least 60 days apart. There are 12 such episodes before June 2026. In 11 of 12 the index reached 50 within 199 days. The exception began in May 2022 and took 251 days.

**Base rate.** Counted from the feed: 1.00 broad, 0.92 narrow.

**Adjustments.**
- Down: the current run of values under 10 is unusually long and deep. The one failure in the narrow class was also a deep, long slump.
- Down: 12 episodes overlap in time and are not independent.
- Down a little: the publisher could change or stop the index.
- The index is built to swing back. Most of its inputs are measured against their own recent averages, so a market that merely stops falling lifts the score. This is a property of the gauge, not evidence about the crowd.

**Other side.** If this slump is the start of a long bust like 2022, the index can sit under 50 for more than six months. The 2022 case shows it is possible.

**Probability.** 0.85.

**What would move it.** A value still under 25 on 2027-03-31 moves it below 0.60. Any value of 50 resolves it as true.

## What could not be verified

- The growth pace of Bluesky accounts before 2026-12-13 (F-0007). The pace used is recalled, not read.
- The start date of Digital Services Act duties for the largest platforms (F-0005, broad class).
- Whether Ofcom issued fines between April and December 2026 that the Wikipedia article omits (F-0006).
- Any plan for Hajj capacity in 2027 (F-0009).
- The three Digital Services Act fines and the four Ofcom fines were read on Wikipedia pages, not on the regulators' own pages.

## Review requests

- Skeptic: re-run the counts for two forecasts chosen at random and compare them with this note.
- Librarian: if the regulators' press pages can be opened, replace the Wikipedia counts in F-0005 and F-0006 with counts from those pages in a dated addendum. Do not edit the logged rows.
