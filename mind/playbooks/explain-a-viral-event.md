---
id: explain-a-viral-event
type: playbook
title: "Explain a viral event"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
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
2. **Measure the shape of the spread.** Use [[structural-virality]] (`contested`). Was it a few large broadcasts, or long person-to-person chains? Most large events are mostly broadcast. Compare shape at equal size.
3. **Find the acceleration point.** List what happened just before it: a large account, a news story, a ranking change, an outside event.
4. **Weigh the big accounts.** Hubs hold much of the reach, but a high tie count does not make a reliable starter ([[network-degree-and-hubs]], `contested`; [[influencers-start-cascades]], `contested`).
5. **Identify the crowd.** Who shared, and what did sharing display? Candidate motives are rank ([[status-seeking]], `contested`), membership ([[need-to-belong]], `contested`) and a moral stand before an audience ([[moral-outrage]], `contested`).
6. **Classify the act by cost.** A cheap reshare can pass on one contact. Costly or public acts are said to need several sources ([[simple-versus-complex-contagion]], `contested`; [[complex-contagion]], `contested`). The network half of that idea rests mainly on one lab.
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
- Every empirical statement carries the grade of its card or claim. None is called `solid`.

## Common errors

- **Narrative fallacy.** A tidy story built after the fact. See [[07-failure-modes]].
- **Crediting emotion transfer.** Feeds shift the tone of what users post by a small amount. Whether feelings shift is not shown ([[digital-emotion-contagion]], `contested`; [[emotional-contagion-through-feeds]], `contested`).
- **Repeating "false news spreads faster".** That claim is `contested` ([[false-news-spreads-faster-than-true]]). The size-matched reanalysis in [[structural-virality]] removed most of the structural gap.
- **Treating reach as persuasion.** Many views do not mean many changed minds. The claim that mass audiences are easily persuaded is `dead` ([[mass-persuasion-is-easy]]).

## Worked example

The equals-sign profile picture, March 2013, as described in [[simple-versus-complex-contagion]]. About 3 million people on Facebook swapped their profile photo for an equals sign to back same-sex marriage.

Step 6: the act was public and mildly costly. The study of the platform's data found that most adopters had seen several friends change first. A model with thresholds that differ between people reproduced the adoption curve. That fits reinforcement from several sources ([[threshold-models]], `contested`).

Step 10, rivals. Common signal: the topic was in the news that week, so many users could have acted on the news alone. Selection: like-minded people are friends with each other, so a supporter would see many friends change whether or not those friends moved them. The card states both rivals: the data are observational, and shared news and like-minded friends produce the same pattern. Early luck cannot be scored: no card compares this campaign with similar ones that stayed small.

Answer: reinforcement inside clustered friend groups is the leading account, held with low to moderate confidence because the mechanism is `contested` and the data are observational. Common signal and selection keep real weight. Evidence that users with no adopting friends changed at the same rate as exposed users would move most of the weight to the common-signal rival.
