---
id: agenda-setting
type: model-card
title: Agenda setting
branch: 7
grade: contested
sources: [mccombs-1972-agenda-setting, luo-2018-agenda-setting-meta, king-2017-news-media-public-expression, barbera-2019-who-leads-who-follows, lippmann-1922-public-opinion, guess-2023-feed-algorithms, gauthier-2026-x-feed-algorithm, kalla-2018-minimal-persuasive-effects, wu-2007-novelty-collective-attention, lorenz-spreen-2019-accelerating-attention, dellavigna-2007-fox-news, peisakhin-2018-russian-television-ukraine]
related: [lippmann-pseudo-environment, framing-effects, propaganda, attention-economy, engagement-ranking, attention-driven-trading, narrative-economics]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Best counter-evidence, direction bullet: the study's 36 news outlets and their lead over legislators and public samples added, with the authors' descriptive limit; the upward reading kept to politicians"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Direction bullet against the Barbera note (Method; Key findings; Replication and critique): 36 outlets, media lead over legislators and every public sample, descriptive reading: match. Reverse-causation rival and grade paragraph not made stale", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Failed points cured. King 2017 read in the article PDF (p. 4) and the supplement (sections 2.3 and 2.4, printed pp. 12-13) at gking.harvard.edu: 2.3 points toward the articles, a test the study was not powered for, significant only when five or six days are tested jointly, and not necessarily a change in any one person. The card says so. peisakhin-2018 and dellavigna-2007 lines match their notes. The absence line on obtrusive issues was tried by grep and holds. Grade kept. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  agenda setting: the transfer of issue prominence from news coverage to what the public treats as important
  salience: how readily an issue comes to mind and how much weight a person gives it
  media agenda: the ranking of issues by volume and placement of coverage
  public agenda: the ranking of issues by how many people name or discuss them
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. The media-public correlation is pooled in a meta-analysis, but the causal direction rests on one unreplicated experiment whose outcome is Twitter posts. The lower grade is the right call. No ledger claim exists."
    - "Abstracts of Luo 2018, King 2017, Barbera 2019 and McCombs 1972 re-fetched on OpenAlex. 67 studies, 1972 to 2015, 0.487, 0.51, 48 outlets, 62.7% and 13,166 posts all match."
    - "Fix: the line that attention decays within days had no source. Softened to say no note gives a decay rate."
    - "The boundary condition on unobservable issues is flagged in the card as unsourced; it stays as a stated inference, not as evidence."
    - "Caution for the orchestrator: mccombs-1972-agenda-setting and luo-2018-agenda-setting-meta are verified: true but still status: draft. Their records match what the card says; they need a skeptic signature."
carryback_p8: {date: 2026-12-27, added: [gauthier-2026-x-feed-algorithm, kalla-2018-minimal-persuasive-effects, wu-2007-novelty-collective-attention, lorenz-spreen-2019-accelerating-attention], thin_lines_changed: 2, r2_handon: {date: 2026-12-27, added: [dellavigna-2007-fox-news], thin_lines_changed: 0, changed: "Claim narrowed from no reliable change in opinion to less sure than the effect on attention, after gauthier-2026 (ranking, not coverage) and dellavigna-2007; grade untouched"}, r2_sign58: {date: 2026-12-27, added: [peisakhin-2018-russian-television-ukraine], thin_lines_changed: 1, changed: "the experiment with 48 outlets did measure voiced opinion as well as talk (2.3 points, read in the article and supplement); evidence-ends line limited to news coverage; an early test, not the first; a second and third case of television moving votes added; grade untouched"}}
---
## Claim
News coverage raises how much the public attends to an issue more surely than it changes what the public thinks about it.

## Mechanism
1. Most public affairs are out of direct reach. People know them through reports. See [[lippmann-pseudo-environment]].
2. Editors and ranking systems choose a few issues and give them volume and prominent placement.
3. Audiences read volume and placement as a cue to importance.
4. Covered issues come to mind more easily. People name them in surveys and talk about them in public.
5. Public talk feeds back. Politicians and newsrooms watch what the public discusses and cover it more.
6. The agenda at any moment is the result of this loop, not a one-way order from the media.

## Boundary conditions
- The well-tested effect is on salience. Attitude change from mass messages is mostly small; see [[propaganda]].
- It is stronger for issues people cannot observe themselves, such as foreign policy, and weaker for issues they live with, such as prices. This follows from the mechanism; no source note in the library measures it.
- Aggregate correlations across a few issue categories overstate the effect on any one person.
- The evidence on news coverage ends before feed-driven news dominated: the pooled studies stop in 2015 and the experiment was published in 2017. On feeds, ranking sets exposure person by person.

## Evidence
- History of the idea. Lippmann argued in an essay that people act on pictures of the world supplied by reports ([[lippmann-1922-public-opinion]]). He reported no data.
- Early test. McCombs and Shaw compared what news outlets stressed in an election campaign with the issues voters ranked as important, and found them linked ([[mccombs-1972-agenda-setting]]). The design is a correlation at one point in time. Sample size and correlations: not verified.
- Meta-analysis. A pooling of 67 studies published from 1972 to 2015 put the average effect size at 0.487. Studies that used content categories as the unit had a mean of 0.51 ([[luo-2018-agenda-setting-meta]]). Studies of this kind are often cross-sectional, which leaves the direction open. The abstract does not say how many of the 67 are.
- Causal test. A randomized field experiment had 48 United States news outlets publish articles on assigned subjects on randomly assigned dates. Twitter discussion in the broad policy area rose by about 62.7% of one day's volume, or 13,166 extra posts over the treatment week ([[king-2017-news-media-public-expression]]).
- Feeds. A field experiment on Facebook and Instagram in 2020 swapped the ranked feed for a newest-first feed for 3 months. Exposure and time on the platform changed. Measured attitudes did not ([[guess-2023-feed-algorithms]]; two errata unread). A second team moved X users onto the ranked feed for about 7 weeks. Their policy priorities shifted toward the conservative agenda by 0.11 standard deviations; moving users off the ranked feed had no comparable effect ([[gauthier-2026-x-feed-algorithm]]). So ranking can shift what people put first, at least in one direction on one platform. It is not news volume that did it: posts from news outlets appeared less often in the ranked feed.
- Grade. The correlation between media and public agendas is well replicated. The causal effect of news coverage rests on one experiment with no independent replication, and its outcome is posting, not survey importance. The X experiment measures priorities, but it varied ranking, not coverage. A meta-analysis plus independent studies meets the formal bar for solid, but the causal claim is the one that matters, so the card takes the lower grade: contested. No ledger claim exists yet.

## Best counter-evidence
- Direction. A time-series study of tweets by United States legislators and citizens in the 113th Congress found that legislators followed public attention more often than they led it, with media coverage controlled ([[barbera-2019-who-leads-who-follows]]). So attention can run from the crowd up to politicians. The same models do not show that for newsrooms: they also cover 36 national news outlets, and shifts in media attention predicted the later attention of legislators and of every public sample more strongly than the reverse. The authors call their analysis descriptive, not causal. A study of 29 political issues in 2012 also found attention running both ways between traditional and social media (Neuman and colleagues 2014, recorded in the luo-2018 note; no source note of its own).
- Aggregation. The meta-analysis itself found that the unit of analysis was the main moderator. High correlations over a handful of issues say little about individuals.
- Narrow outcome. The experiment measured Twitter posts for one week. That is what people say in public. It is not survey importance and not private opinion.
- Salience and opinion are not cleanly separate. In the X experiment the switch that moved priorities by 0.11 standard deviations also moved views on two current events, by 0.08 and 0.12. Affective polarization did not move ([[gauthier-2026-x-feed-algorithm]]). So on that feed opinion shifted about as much as priorities. The test varied ranking and not coverage, so it strains the claim without testing it.
- Coverage can move votes a little. United States towns that gained one slanted news channel between 1996 and 2000 shifted 0.4 to 0.7 percentage points toward its party ([[dellavigna-2007-fox-news]]; observational). The note records a second team that also found a small shift, with a different method. In Ukraine in 2014, places that could receive Russian television gave pro-Russian parties more votes, mostly among people already leaning that way ([[peisakhin-2018-russian-television-ukraine]]; observational).
- One study measured attention and opinion after the same coverage, and both moved. In the experiment with 48 outlets, talk rose by 62.7% of a day's volume, while the balance of opinion voiced on Twitter tilted about 2.3 percentage points toward the position of the articles. The authors had not powered the study for the second result. It is significant only when five or six days are tested together. They say it does not show that any one person changed their mind ([[king-2017-news-media-public-expression]]; article PDF, p. 4, and supplement, sections 2.3 and 2.4, pp. 12 to 14, both opened on the author's site 2026-12-27). The clearer effect is on attention, which fits the claim. The opinion effect is not zero.

## Rival explanations
- Independent people responding to the same signal. A real event, such as a price spike or an attack, raises both coverage and public concern. Neither causes the other.
- Selection, not influence. People who care about an issue choose outlets and feeds that cover it. Coverage and concern then match without transfer.
- Reverse causation. The public leads, and media and politicians follow.
- Elite cueing. Politicians raise an issue, and both newsrooms and partisans follow them.

## Real example
The King experiment is itself a documented event. Small outlets ran stories on subjects the researchers approved, on dates fixed by random draw. Public discussion of those policy areas rose that week across subgroups ([[king-2017-news-media-public-expression]]). Because the dates were random, real-world events cannot explain the rise.

## How to use it
- Marketing: earned coverage puts a category or problem on the buyer's mind. Do not count on it to win the preference. In United States general elections, campaign contact changed candidate choice by zero on average ([[kalla-2018-minimal-persuasive-effects]]). Pair it with real proof at the point of choice.
- Sales: ask what the prospect has been reading. Their trade press sets which objections come first.
- Trading: coverage volume shows where attention is concentrating. See [[attention-driven-trading]] and [[narrative-economics]]. This describes a mechanism, not a signal to act on.
- Forecasting: predict what people will talk about next week from coverage. Coverage is a poor guide to which side they take: in the one experiment the balance moved by about 2 points.

## How it fails or backfires
- Salience without persuasion. Raising an issue can help the rival who is trusted more on it.
- Short life. Attention to a story fades. The experiment measured one week only. Studies of online attention give the shape and some sizes, though not for the news agenda in surveys. Interest in new stories falls along a regular curve ([[wu-2007-novelty-collective-attention]]). The average hashtag stayed in Twitter's hourly top 50 for 17.5 hours in 2013 and 11.9 hours in 2016 ([[lorenz-spreen-2019-accelerating-attention]]). See [[attention-economy]].
- Misattribution. Analysts credit the media for a shift that an event produced.

## Diagnostic questions
1. Did coverage rise before public attention, or after it?
2. Did an outside event hit both at the same time?
3. Is the measured outcome salience, talk, or opinion?
4. Is the correlation computed over a few issue categories or over individuals?
5. Could the audience observe the issue directly, without the media?
6. Who chose the coverage: an editor, a politician's push, or a ranking system fed by audience clicks?
