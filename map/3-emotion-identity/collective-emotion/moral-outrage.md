---
id: moral-outrage
type: model-card
title: Moral outrage
branch: 3
grade: contested
sources: [crockett-2017-moral-outrage-digital-age, brady-2025-moral-contagion-replication, brady-2021-social-learning-outrage, batson-2007-anger-at-unfairness, jordan-2016-third-party-punishment-signal, sawaoka-2018-paradox-viral-outrage, burton-2021-reconsidering-moral-contagion, brady-2023-overperception-outrage, candia-2026-moral-saturation, lindstrom-2021-reward-learning-social-media, rebasso-2026-moral-content-selection, brady-2026-redesigning-algorithms-norms]
related: [pile-ons, digital-emotion-contagion, virality-drivers, engagement-ranking, affective-polarization, ingroup-and-outgroup, status-seeking, pluralistic-ignorance, descriptive-and-injunctive-norms, collective-action-framing]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-28
r6t_p8: {date: 2026-12-28, changed: "Evidence and the grade paragraph: the Candia 2026 team is described as sharing no author with the 2017 and 2025 spread papers and one author, Kteily, with the Brady 2026 feed study, so the reader sees how far the team is outside that lab (OpenAlex author lists of the four papers opened)"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read: one Evidence sentence and the grade paragraph. OpenAlex author lists opened for 10.1038/s41562-026-02560-y (Candia, Atari, Kteily, Uzzi), 10.1038/s41586-026-10536-1 (11 authors, Kteily among them), 10.1093/pnasnexus/pgaf327 and 10.1073/pnas.1618923114 (no name in common with the Candia paper). The card matches the lists and the candia-2026 note (Replication and critique); 1,621,147 observations, three platforms and the 0.30 peak match the note. The lead is cured in both places and not over-corrected: another team with one shared author on other data. No other line calls the Candia team independent. Grade contested unchanged. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the four added notes: candia-2026 (1,621,147 observations, peak at density 0.30), lindstrom-2021 (posting rate, not content; 176 in the experiment), rebasso-2026 (three preregistered studies, selection not sharing), brady-2026 (2,000 Bluesky users, registered report, ranking built by the authors). All match, and both earlier red-team corrections are in place. Single-lab lines re-tried by library grep for outrage (26 notes): the outrage-specific reinforcement, signalling and backlash results each still rest on one group; johnen-2018 and rost-2016 are about joining firestorms and are carried by pile-ons, and beknazar-yuzbashev-2025 and gruning-2026 hide toxic or offensive content, not outrage, so they stay with engagement-ranking. The 2026 replication report on brady-2023 is unread in its note, so nothing to carry. Labels match; wording check clean.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [candia-2026-moral-saturation, lindstrom-2021-reward-learning-social-media, rebasso-2026-moral-content-selection, brady-2026-redesigning-algorithms-norms], thin_lines_changed: 1}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands; both ledger claims are contested and each leg is single-lab or disputed."
    - "Abstracts of Brady 2025, Brady 2021, Batson 2007, Jordan 2016 (Europe PMC) and Sawaoka 2018 re-fetched; numbers match."
    - "Fix: the Brady 2021 abstract says positive social feedback, not likes and shares; two sentences corrected."
    - "Fix: Jordan 2016 does not test a no-audience condition; boundary sentence softened."
    - "Fix: added the replication status of Batson 2007 to the counter-evidence bullet."
glossary:
  moral outrage: Anger at a broken moral standard, expressed as blame or a call to punish.
  empathic anger: Anger felt because someone the person cares about was harmed.
  third-party punishment: Punishing a wrongdoer who did not harm the punisher.
  overperception: Reading more outrage into a post than its author reports feeling.
---
## Claim
Public expression of moral anger grows where an audience rewards it and a group norm supports it, but how much of it is principled, how far it spreads and whom it persuades are all disputed.

## Mechanism
1. A person sees an act that breaks a rule their group holds.
2. They feel anger. It is strongest when they or someone they care about is the victim. [[batson-2007-anger-at-unfairness]]
3. They condemn the act in front of others. Condemnation signals that the speaker can be trusted. [[jordan-2016-third-party-punishment-signal]]
4. The audience responds. Approval makes the next outraged post more likely. [[brady-2021-social-learning-outrage]]
5. The person also copies how much outrage is normal in their network. [[brady-2021-social-learning-outrage]]
6. Readers judge posts as angrier than their authors felt, so the norm looks harsher than it is. [[brady-2023-overperception-outrage]]
7. Volume builds. Past some point, onlookers start to pity the target. [[sawaoka-2018-paradox-viral-outrage]]

The idea that digital media change how outrage is expressed entered the literature as a commentary without data. Treat it as the dated origin of the hypothesis. [[crockett-2017-moral-outrage-digital-age]]

## Boundary conditions
- The signalling account needs an audience; the source does not test punishment with no observer. When a clearer signal of character was on offer, the chance to help, people punished less. [[jordan-2016-third-party-punishment-signal]]
- Feedback matters most where norms are unclear. In ideologically extreme networks, where outrage was already common, users responded less to social feedback and followed the norm. [[brady-2021-social-learning-outrage]]
- The victim must matter to the observer. Without empathic concern, unfairness to a stranger produced little anger. [[batson-2007-anger-at-unfairness]]

## Evidence
- Spread: a preregistered replication with N = 849,266 gave an incidence rate ratio of 1.17 per moral-emotional word. A meta-analysis of 27 studies from 5 labs, N = 4,821,006, gave 1.13, with a 95% interval of 1.06 to 1.20. All pooled studies are observational, and the replication is by the original lab. [[brady-2025-moral-contagion-replication]] The per-word ratio is not a straight line. Another team, with 1,621,147 observations on Twitter, Reddit and 8chan, found that engagement rose with a post's overall moral relevance but fell as moral content was packed more densely across its words, peaking at a density of 0.30. One new observational study. Its four authors share no name with the 2017 and 2025 spread papers. One of them, Kteily, is among the 11 authors of [[brady-2026-redesigning-algorithms-norms]], so the team is not fully outside Brady's network. [[candia-2026-moral-saturation]]
- Reinforcement: two preregistered observational studies of 7,331 Twitter users and 12.7 million tweets, plus two experiments with 240 people in total. Positive feedback on outrage predicted later outrage. No effect size verified. [[brady-2021-social-learning-outrage]] A separate lab fitted reward-learning models to more than one million posts by more than 4,000 people and ran an experiment with 176: social reward shaped how often people post. It did not test what they say, so the outrage-specific step still rests on one group. [[lindstrom-2021-reward-learning-social-media]]
- Signalling: in economic games, third parties who punished were trusted more and behaved in a more trustworthy way. Sample sizes not verified. [[jordan-2016-third-party-punishment-signal]]

Grade: contested. The two ledger claims are both contested: [[moral-outgroup-content-spreads-further]] and [[outrage-is-socially-reinforced-online]]. The spread result has a same-lab replication, an unresolved independent critique, and one observational study by another team, which shares one author with a later Brady paper, that supports a link with moral relevance and opposes a per-word reading. The outrage-specific reinforcement result and the signalling and backlash results are each single-lab findings.

## Best counter-evidence
- An independent re-analysis tested the moral contagion model with out-of-sample prediction and specification curves. It predicted sharing no better than a nonsense model. The original lab reports the opposite. No third party has settled it. [[burton-2021-reconsidering-moral-contagion]]
- When personal anger, empathic anger and anger at a broken rule were separated in experiments, the authors found the first two and little of the third. Much of what is counted as moral outrage may be anger on behalf of one's own side. A same-lab follow-up agrees. The source note lists an independent 2018 test whose result was not read, so this point is open. [[batson-2007-anger-at-unfairness]]
- Demand side. In three preregistered studies in the United States, an independent team found that people choosing what to see did not pick moral-emotional content over neutral or emotional content. It tests selection, not sharing, and the sample sizes were not read. [[rebasso-2026-moral-content-selection]]
- Steps 5 and 6 predict that heavier exposure to outrage makes the norm look harsher. A registered report that randomized 2,000 Bluesky users to feeds found that an engagement-ranked feed served more moral outrage, yet its users rated posting toxic political content as less acceptable than users of a time-ordered feed did, and were no more likely to engage with moral or toxic content. Same first author as the overperception paper, with new data; the ranking was built by the authors. [[brady-2026-redesigning-algorithms-norms]]
- Viral outrage backfires with observers. Across six experiments with 3,377 participants, a commenter was judged more harshly when many others had posted similar outrage, and sympathy for the offender rose. [[sawaoka-2018-paradox-viral-outrage]]

## Rival explanations
- Independent people responding to the same signal. A scandal reaches thousands of people at once through news. Each reacts alone. The wave looks like spread between users but needs none.
- Selection, not influence. Angry users follow angry accounts. Networks then look outraged because of who joined them, not because of what feedback taught them.
- Ranking, not psychology. An engagement-ranked feed shows heated posts to more people. See [[engagement-ranking]].
- Measurement artefact. Word lists count moral-emotional terms, not felt anger, and readers overperceive anger in text. [[brady-2023-overperception-outrage]]

## Real example
The Twitter record studied by Brady and colleagues: 7,331 real users and 12.7 million of their tweets. Within users, an outraged post that drew more positive feedback was followed by more outrage. In the most ideologically extreme networks the link to feedback was weaker and users tracked the local norm. This is an observed pattern in real behaviour, not a randomized test. [[brady-2021-social-learning-outrage]]

## How to use it
- Marketing: a brand under fire should estimate how many distinct people are angry, not how loud the feed is. Observers overread anger in posts.
- Campaigns with a real grievance: state the harm, name a concrete remedy, and keep the volume proportionate. Onlookers turn against pile-ons.
- Trading: outrage volume about a firm is a noisy signal. The pooled sharing effect is modest and correlational, and says nothing about customer behaviour.
- Never target individuals. See [[pile-ons]] for detection and defence.

## How it fails or backfires
- Scale flips sympathy toward the target. [[sawaoka-2018-paradox-viral-outrage]]
- Outrage travels mainly inside one camp, so it hardens the other side. See [[affective-polarization]].
- A false norm forms: people believe their side is angrier than it is and match it. See [[pluralistic-ignorance]].

## Diagnostic questions
1. Who is the victim, and is that person one of the outraged group's own?
2. Is there an audience whose approval is visible as likes, shares or replies?
3. Did the wave start from one broadcast event that everyone saw at once?
4. How many distinct accounts are involved, and were they already hostile before?
5. Is the anger measured by word counts, by reader ratings or by the authors' own reports?
