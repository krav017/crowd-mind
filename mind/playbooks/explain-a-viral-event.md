---
id: explain-a-viral-event
type: playbook
title: "Explain a viral event"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
r6_p8: {date: 2026-12-27, changed: "Step 2: the broadcast finding is scoped to the largest dataset held, one platform, with chains and mixes named. Step 4: reach is to be measured, and the held study in which the main sources of one class of content were named ahead is added with its limits. Step 6: reinforcement is scoped to cheap one-off acts, the network half to one experiment from one lab, and the two outside structural-diversity studies are added. Checks: the solid line is scoped to the cards and claims named in the steps. Common errors: the feeling line follows the cards as they stand, with a later test of word counts and one experiment that asked people how they felt. Worked example: the leading account is reinforcement from several friends, with no clustering test on record and the same-platform diversity result; a method caution is added to the rivals; the early-luck absence line carries its search. No grade label changed."}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7, every changed sentence. Step 2 against goel-2016 (abstract re-fetched: a billion events, broadcast, chains and mixes); largest-dataset line tried by library grep, holds. Step 4 against cha-2010 (abstract re-fetched) and deverna-2024 (publisher full text opened: 10% sample, two months, 1,000 accounts, 73 to 78%, eight months; retweets of content an account originated). Step 6 against the card simple-versus-complex-contagion, the claim complex-contagion, ugander-2012 and aral-2017 (abstracts re-fetched) and synthesis lines 83, 87 and 233: same wording of one experiment from one lab, no contradiction. Emotion error against the card digital-emotion-contagion, the claim emotional-contagion-through-feeds, kross-2019 (abstract re-fetched) and piccardi-2025 (7 days, anger and sadness inside the feed, nothing in the survey after). Worked example against state-2015-equal-sign (no clustering test on record) and st-onge-2023 (model result). Early-luck absence line tried by grep of map, ledger, cases, frontier and library: six files, none compares the campaign with ones that stayed small. No M1 finding; o3 lead on line 65 rightly left. All grade labels equal today's grades; none of the cards and claims named in the steps is solid. validate.py 0 errors; wording_check --offline --cross 0 prose hits.", verdict: pass}
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: one Checks bullet added on case procedure 2, nothing else in the body. Compared with cases/README.md rules 1 to 5: located citations on timeline entries and who-moved-first claims, counts and times named to their report, unknown or not-found lines ending in what was searched, a separate strongest counter-account. Matches. No source statement, number or grade changed. validate.py: no grade-label warning. wording_check --offline --cross --paths mind/playbooks: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence reworded (Worked example, the equals-sign line). Compared with the state-2015-equal-sign note, Method: Facebook, March 2013, profile picture changed to an equals sign in support of same-sex marriage, 3 million adopters per the abstract. Same count, same act, same cause, the hedge 'about' kept. validate.py: no grade-label warning. wording_check --offline --cross: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "every grade next to a link checked against the linked card or claim file; all match"
    - "3 million and March 2013 traced to simple-versus-complex-contagion; no other numbers; step 9 is detection only"
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): explain-a-viral-event, 1 row (reword; twin of the card simple-versus-complex-contagion)'
  opened:
  - 'Note state-2015-equal-sign read (Method; Key findings): March 2013; 3 million adopters per the abstract.'
  changes:
  - 'Worked example: the equals-sign sentence reworded in my own words, in step with the card twin. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'cases/README.md.'
  changes:
  - 'procedure: Checks, one bullet added on case procedure 2. Nothing else changed.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Explain a viral event

## When to use

Use this after a post, video, challenge, rumour or product reached a very large audience fast, and someone asks why. For a forecast of the next one, use [[write-a-forecast]].

Start from one caution. Visible popularity seems to make winners more unequal and less predictable ([[social-influence-makes-hits-unpredictable]], `contested`; card [[cumulative-advantage]], `contested`). So "why this one?" often has a weaker answer than people want. Part of every honest answer is luck.

## Inputs needed

- A dated timeline of reach: start, acceleration, peak.
- The first sharers and the largest sharers, with times.
- The path across platforms and into press or broadcast, with times.
- The content itself and what it asked people to do.
- The cost of taking part: a click, a public act, money, risk.
- Similar items from the same period and venue that did not spread.

## Steps

1. **Restate what was observed.** Separate counted facts from reports about them. "Everyone was talking about it" is a report.
2. **Measure the shape of the spread.** Use [[structural-virality]] (`contested`). Was it a few large broadcasts, or long person-to-person chains? In the largest dataset held, a billion events on Twitter, popularity came mostly from the size of the largest broadcast, though chains and mixes of the two also occurred ([[goel-2016-structural-virality]]). Compare shape at equal size.
3. **Find the acceleration point.** List what happened just before it: a large account, a news story, a ranking change, an outside event.
4. **Weigh the big accounts.** Hubs hold much of the reach, but a high tie count does not make a reliable starter ([[network-degree-and-hubs]], `contested`; [[influencers-start-cascades]], `contested`). Measure the reach an account delivered; do not read it off the follower count. On Twitter, users with very many followers were not necessarily the ones who drew retweets or mentions ([[cha-2010-million-follower-fallacy]]). For one class of content the main sources could be named ahead. In a 10% sample of 2020 tweets, 1,000 accounts ranked on two months of past behaviour were the source of 73 to 78% of the low-credibility content retweeted over the next eight months ([[deverna-2024-superspreaders-low-credibility]]). That study counts retweets, not cascades, and its accounts include outlets and pundits with large followings.
5. **Identify the crowd.** Who shared, and what did sharing display? Candidate motives are rank ([[status-seeking]], `contested`), membership ([[need-to-belong]], `contested`) and a moral stand before an audience ([[moral-outrage]], `contested`).
6. **Classify the act by cost.** A cheap reshare can pass on one contact. Costly or public acts are said to need several sources ([[simple-versus-complex-contagion]], `contested`; [[complex-contagion]], `contested`). Hold both halves loosely. That several sources beat one has experimental support from several teams for cheap, one-off acts. The network half, that clustered groups carry such acts better, rests on one experiment from one lab. In two outside studies, of joining Facebook and of running, the number of separate clusters among a person's contacts went with joining or influence. With that held fixed, a higher count of contacts no longer went with more of either ([[ugander-2012-structural-diversity]], [[aral-2017-exercise-contagion]]). Neither randomized the number of exposures.
7. **Check content features.** Emotional, moral and outgroup-hostile content is shared more on average, but the boost is modest and mostly correlational ([[virality-drivers]], `contested`; [[moral-outgroup-content-spreads-further]], `contested`). Traits shift the average. They do not pick the winner.
8. **Check the feed.** Did ranking push it to non-followers? See [[engagement-ranking]] (`contested`).
9. **Check for manufactured support.** If early engagement looks uniform, run [[detect-synthetic-consensus]]. The mechanism [[synthetic-consensus]] is a `hypothesis`: no measured swarm attack is documented in its sources.
10. **Build the rivals.** Use [[04-rival-explanations]]. Always include three. Common signal: independent people responded to the same outside event. Selection: the audience already wanted this, and like was already tied to like ([[homophily]], `contested`). Early luck: a random lead compounded ([[cumulative-advantage]], [[feedback-loops]], both `contested`).
11. **Test against the failures.** Does your mechanism also fit the similar items that did not spread? If yes, it explains little.
12. **Answer with weights.** Name the main mechanism, two rivals, a confidence level and the share you give to luck. State what evidence would change the answer.

## Checks

- The timeline has timestamps, not impressions.
- At least one comparable item that stayed small was examined.
- The acceleration point is tied to a dated event or marked unknown.
- If the answer is written up as a case, it meets case procedure 2 in `cases/README.md`. Each timeline entry and each claim about who moved first cites its source and the place in it. Each count and time names its report. Each "unknown" or "not found" ends with what was searched. The strongest counter-account has its own section.
- Every empirical statement carries the grade of its card or claim. None of the cards and claims named in the steps above is `solid`.

## Common errors

- **Narrative fallacy.** A tidy story built after the fact. See [[07-failure-modes]].
- **Crediting emotion transfer.** Feeds shift the tone of what users post by a small amount. Whether users also come to feel that emotion is not settled ([[digital-emotion-contagion]], `contested`; [[emotional-contagion-through-feeds]], `contested`). The feed experiment behind the tone result counted emotion words, and in a later test such word counts did not track how people said they felt ([[kross-2019-counting-emotion-words]]). One preregistered experiment on X did ask people how they felt. Moving hostile political posts down the feed for 7 days lowered the anger and sadness people reported inside the feed, and the survey taken after the experiment showed no significant change in any emotion ([[piccardi-2025-feed-reranking]]). A post that angers a reader has not passed on its own mood.
- **Repeating "false news spreads faster".** That claim is `contested` ([[false-news-spreads-faster-than-true]]). The size-matched reanalysis in [[structural-virality]] removed most of the structural gap.
- **Treating reach as persuasion.** Many views do not mean many changed minds. The claim that mass audiences are easily persuaded is `dead` ([[mass-persuasion-is-easy]]).

## Worked example

The equals-sign profile picture, March 2013, as described in [[simple-versus-complex-contagion]]. About 3 million people on Facebook swapped their profile photo for an equals sign to back same-sex marriage.

Step 6: the act was public and mildly costly. The study of the platform's data found that most adopters had seen several friends change first. A model with thresholds that differ between people reproduced the adoption curve. That fits reinforcement from several sources ([[threshold-models]], `contested`).

Step 10, rivals. Common signal: the topic was in the news that week, so many users could have acted on the news alone. Selection: like-minded people are friends with each other, so a supporter would see many friends change whether or not those friends moved them. The card states both rivals: the data are observational, and shared news and like-minded friends produce the same pattern. A method caution applies as well. When the chance of passing something on differs between settings and the analysis ignores it, a one-contact spread can show the same rising curve. That is a model result, not a reanalysis of these data ([[st-onge-2023-nonlinear-bias]]). Early luck cannot be scored: no card, claim or case compares this campaign with similar ones that stayed small (searched: map, ledger, cases and library for equals sign, equal sign and state-2015, 2026-12-27).

Answer: reinforcement from several friends is the leading account, held with low to moderate confidence because the mechanism is `contested` and the data are observational. The source note records no test of whether clustered friend groups carried the change. On the same platform, an observational study of joining found that the number of separate clusters among a person's contacts predicted joining. With that held fixed, more contacts already on the site usually went with a lower chance of joining ([[ugander-2012-structural-diversity]]). Common signal and selection keep real weight. Evidence that users with no adopting friends changed at the same rate as exposed users would move most of the weight to the common-signal rival.
