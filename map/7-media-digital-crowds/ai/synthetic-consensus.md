---
id: synthetic-consensus
type: model-card
title: Synthetic consensus
branch: 7
grade: hypothesis
sources: [schroeder-2026-ai-swarms, kreps-2023-ai-constituent-letters, goldstein-2024-ai-generated-propaganda, simon-2023-misinformation-reloaded, bail-2020-ira-twitter-attitudes, gonzalez-bailon-2021-bots-less-central, ferrara-2016-rise-social-bots, centola-2018-tipping-points]
related: [ai-persuasion, social-proof, pluralistic-ignorance, spiral-of-silence-model, normative-conformity, informational-conformity, committed-minorities, critical-mass, simple-versus-complex-contagion, propaganda, preference-falsification, epistemic-vigilance]
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-14
glossary:
  synthetic consensus: an appearance of wide agreement produced by AI accounts that pose as separate people
  AI swarm: many coordinated AI agents that act as distinct personas without a human writing each post
  astroturfing: staged activity made to look like spontaneous grassroots support
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true. Re-fetched the abstracts of Kreps and Kriner 2023 and Goldstein 2024; the numbers (32,398 emails, 7,132 legislators, 2% gap, 1,239 users, 6 measures, roughly 25%) match the notes."
    - "Grade hypothesis stands. Supply and reply-rate evidence exist, but no cited source measures a change in perceived majority opinion. A proposed test is present. There is no ledger claim yet."
    - "Counter-evidence (troll-farm nulls, bot reach, the supply critique, weak reply outcome) is stated fairly. Four rival explanations. The card is framed for detection and defence and gives no guidance on building fake crowds."
    - "Search found one direct experiment with no library note: Go and colleagues 2026, EMNLP, 10.18653/2026.emnlp-main.1862, abstract opened at OpenAlex. It is a single conference study with mixed results and cannot move the grade until it has a verified note."
  fixes:
    - "Evidence: the Goldstein bullet said curated model text matched real propaganda; the abstract says under certain conditions. Qualifier added."
    - "Evidence: 'No source tests' narrowed to 'No cited source tests', because an uncited direct test exists."
    - "Real example: 'on policy issues' and 'Legislators later described ways to screen' were not in the abstract; reworded to what the abstract supports."
redteam_round4_fix:
  - date: 2026-12-14
    agent: theorist
    changed: "Evidence, Goldstein bullet: 'Sample size: not verified.' replaced by the final sample of 8,221 US adults, which the goldstein-2024-ai-generated-propaganda note records from the full text (Europe PMC PMC10878360; Method and review notes). Grade unchanged (hypothesis): the number concerns supply, not a change in perceived majority. Status set to draft, reviewer_agent cleared."
    why: "Gate 5 red-team round 4 routed fix: the note now holds the sample size from the opened full text."
---
## Claim
Coordinated AI accounts that pose as separate people could make a minority view look like the majority view, and real people would then adjust what they say and believe.

## Mechanism
This is a proposed chain. Steps 1 to 3 have evidence. Steps 4 to 7 do not.
1. A language model writes varied, native-sounding text at near-zero cost.
2. An operator runs many personas.
3. Readers and gatekeepers cannot reliably tell the text from human writing.
4. The personas enter a community and voice the same view in different words.
5. Members count voices. They infer that many independent people hold the view ([[social-proof]], [[informational-conformity]]).
6. Dissenters see themselves as outnumbered and go quiet ([[spiral-of-silence-model]], [[pluralistic-ignorance]]).
7. If the fake share passes a tipping size, the visible norm flips ([[committed-minorities]], [[critical-mass]]).

## Boundary conditions
- It needs a setting where people judge opinion by counting visible voices: comment threads, reviews, letters to officials.
- It needs weak identity checks. Verified identity or offline contact breaks step 3.
- It should work best in small or new communities, where a few accounts are a large share.
- It should fail where the audience already holds firm views, or where the accounts get no attention.
- No measured swarm attack is documented in the cited sources.

## Evidence
- The threat model. A policy forum by 22 authors describes agent swarms that join communities and fake agreement ([[schroeder-2026-ai-swarms]]). It reports no experiment. Its claims are forecasts.
- Supply. In a preregistered survey experiment, GPT-3 articles raised agreement with propaganda theses. With human editing or curation they matched real foreign propaganda under some conditions ([[goldstein-2024-ai-generated-propaganda]]). The final sample was 8,221 US adults, recorded in the note from the full text (Method).
- Undetectability. A field experiment sent 32,398 emails to 7,132 US state legislators. Offices replied to GPT-3 letters almost as often as to human letters. The gap was 2% ([[kreps-2023-ai-constituent-letters]]).
- Tipping. In an online naming game, a committed minority of roughly 25% overturned a convention ([[centola-2018-tipping-points]]). The minority were scripted confederates. Stakes were minimal. One lab.
- History of the concern. A 2016 review warned that social bots could harm online ecosystems ([[ferrara-2016-rise-social-bots]]). It measured no effect.
- No cited source tests whether AI accounts change what people think the majority believes. Hence the grade: hypothesis.

## Best counter-evidence
- A real human-run operation left no trace. A panel of 1,239 US Twitter users showed no substantial change on 6 measures after contact with Russian troll accounts. The trolls mostly reached people already polarized ([[bail-2020-ira-twitter-attitudes]]). The ledger grades [[troll-farms-shift-opinion]] as contested, near the bottom.
- Bots lack reach. In two contentious events, verified accounts were far more visible and central than bots ([[gonzalez-bailon-2021-bots-less-central]]). Bots did outdraw ordinary users.
- Supply is not the limit. A critique argues that attention and demand cap the effect of more and better content ([[simon-2023-misinformation-reloaded]]). It addresses misinformation supply, not fake majorities, and has no new data.
- A reply rate is a weak outcome. Offices send form answers. Equal replies do not show that votes moved.
- These nulls concern older operations. They lower the prior. They do not test AI swarms.

## Rival explanations
- Independent people responding to the same signal. Many similar posts can follow one news event. Similar wording can come from one shared article.
- Selection, not influence. Fake accounts collect followers who already agree. Agreement around them marks who chose to follow.
- Real coordination by real people. Fan groups and party activists post in unison without automation.
- Platform ranking. An algorithm that boosts one view makes it look common with no fake accounts at all.

## Real example
Kreps and Kriner sent human-written and GPT-3 letters to sitting US state legislators and counted replies. Machine letters were answered at nearly the human rate. The paper's qualitative evidence points to ways legislators might guard against misuse. The case shows that fake grassroots volume can reach a gatekeeper who uses letter counts as a signal of public opinion. It does not show that any vote changed.

## How to use it
This card is for detection and defence. Fabricated social proof is out of scope.
- Marketing: use only real reviews and real counts. Show that they are verified. Audit your own review and comment channels for clusters of new accounts.
- Sales: when a buyer cites "everyone says", ask where the voices come from. Offer named, checkable references.
- Trading: treat the volume of online sentiment about an asset as a cheap signal. Weigh costly signals more: verified identity, disclosed positions, actual flows.
- Proposed test: run a preregistered experiment in a closed, consented forum. Vary the share of disclosed-afterwards AI personas backing a neutral position. Measure members' estimate of majority opinion, their own stated view and their willingness to post.

## How it fails or backfires
- Exposure. A revealed fake crowd discredits the cause and the platform.
- Over-suspicion. People who expect fakes may dismiss real majorities as bots.
- No attention. Accounts with no followers change nothing.
- Calling every surge "bots" hides real shifts in opinion.

## Diagnostic questions
1. How old are the accounts, and did many appear together?
2. Do the voices have ties outside this topic, or only to each other?
3. Is the timing of posts independent of news events and of time zones?
4. Do costly signals agree with the visible count: votes, purchases, turnout, named people?
5. Who gains if this view looks like the majority?
6. Did anyone's stated estimate of majority opinion actually change?
