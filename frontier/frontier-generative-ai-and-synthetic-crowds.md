---
id: frontier-generative-ai-and-synthetic-crowds
type: note
title: "Frontier review: generative AI and synthetic crowds after 2020"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
Scope: language-model persuasion, bots, troll farms, faked majorities, AI agents in groups. Manipulation is covered for detection and defence only. Cards used: [[ai-persuasion]] (contested), [[synthetic-consensus]] (hypothesis), [[companion-bots]] (contested), [[propaganda]] (contested), [[social-proof]] (contested), [[spiral-of-silence-model]] (contested), [[pluralistic-ignorance]] (contested), [[committed-minorities]] (contested), [[critical-mass]] (contested), [[simple-versus-complex-contagion]] (contested), [[epistemic-vigilance]] (contested), [[source-credibility]] (contested), [[conspiracy-belief]] (contested).

## Shown

**In text, models move stated attitudes about as much as ordinary people.** [[holbling-2025-llm-persuasion-meta-analysis]] pooled 7 head-to-head studies with 17,422 participants: g = 0.02, not significant, with high heterogeneity (I-squared 75.97%). [[bai-2025-llm-messages-policy]], three preregistered experiments, N = 4,829, found model messages equal to lay-written ones. [[huang-2023-ai-persuasion-meta-analysis]], 121 experiments, found parity for mostly older AI sources. Limits: lay benchmarks, survey answers taken minutes later. The ledger holds the unqualified claim at contested: [[llms-persuade-as-well-as-humans]].

**Tailoring to the person adds little.** [[hackenburg-2024-llm-microtargeting]], preregistered, n = 8,587: targeted GPT-4 messages moved attitudes 4.83 points, generic ones 6.20 points, difference not significant. An independent team's 2026 correction to [[salvi-2025-conversational-persuasiveness-gpt4]] withdrew its personalization gain. The Hackenburg note records one contrary study that has no note in the library.

**The tool has no lean toward truth.** Three teams agree. [[costello-2026-llm-bunking-conspiracies]], four experiments, N = 3,996, preprint: a model told to argue for a conspiracy raised belief. [[liu-2025-llm-incentivized-humans]], preprint: deceptive persuasion lowered quiz accuracy. [[hackenburg-2025-levers-political-persuasion]], N = 76,977: accuracy fell as persuasiveness rose. [[goldstein-2024-ai-generated-propaganda]], preregistered: GPT-3 articles raised agreement with propaganda theses.

**A real human-run operation was large, and direct tests on Twitter found no attitude shift.** Scale: [[mueller-2019-russian-interference-report]] records 470 Facebook accounts, 80,000 posts and a platform estimate of up to 126 million people reached; [[ssci-2019-russian-social-media]] counts 10.4 million tweets; [[linvill-2020-troll-factories]] describes five account types. Effect: [[eady-2023-ira-exposure-2016]] found 1% of users took 70% of exposures and no link to attitude or vote change. [[bail-2020-ira-twitter-attitudes]], a separate team, 1,239 users, found no substantial change on 6 measures. Both are observational and cover one platform. Ledger: [[troll-farms-shift-opinion]] (contested, near the bottom).

## Suspected

- **AI beats expert persuaders.** One preprint, four preregistered experiments, 6,923 people ([[hackenburg-2026-ai-out-persuades-experts]]). Experts tied the AI when it was held to human speed and length.
- **The edge fades with repeated contact.** One preprint ([[liu-2025-llm-incentivized-humans]]).
- **Training matters more than size.** One lab group: post-training raised persuasiveness by up to 51%, and bigger models gained little ([[hackenburg-2025-levers-political-persuasion]], [[hackenburg-2025-scaling-diminishing-returns]]).
- **Machine letters pass a gatekeeper.** One field experiment: 32,398 emails to 7,132 state legislators, reply gap 2% ([[kreps-2023-ai-constituent-letters]]). A reply is a weak outcome.
- **Bots lack reach.** One study of two events: verified accounts were more central than bots, yet bots outdrew ordinary users ([[gonzalez-bailon-2021-bots-less-central]]). Bot labels carry classifier error.
- **Several coordinated sources beat one repeated source.** A bot field experiment ([[monsted-2017-twitter-bots]]) and a coupon experiment on about 4 million people ([[lee-2025-complex-contagion-field-experiment]]) both favour reinforcement for cheap sharing. Neither measures opinion.
- **Planted bots can flip a convention.** Bot minorities of 17 to 33% flipped 16 of 20 small paid groups ([[ye-2021-inertia-trend-seeking]]). Model-only populations also tip ([[ashery-2025-llm-conventions]]), with no humans involved. A partisan label stopped tipping in [[ehret-2022-group-identities-tipping]].
- **Troll engagement leads polls.** One aggregate time series ([[ruck-2019-ira-twitter-polls]]); campaign events may drive both.
- **AI dialogue lowers conspiracy belief.** One lab's line, mixed durability ([[costello-2024-ai-conspiracy-dialogues]], [[costello-2026-unfolding-conspiracies]]). An AI or human label made no difference in [[boissin-2025-ai-perceived-human]]. Plain reflection also worked in [[meyer-2024-street-epistemologist-chatbot]]. Ledger: [[ai-dialogue-reduces-conspiracy-belief]] (contested).
- **Supply is not the limit.** A commentary with no new data ([[simon-2023-misinformation-reloaded]]).
- **Companion chats relieve loneliness briefly.** One paper; a four-week preprint trial, n = 981, found heavier use went with worse outcomes ([[de-freitas-2025-ai-companions-loneliness]], [[fang-2025-chatbot-psychosocial-rct]]).

## Unknown

- Whether fake accounts change what people think the majority believes. No note in the library tests it. [[schroeder-2026-ai-swarms]] is a forecast, and its note records the authors' later statement that no autonomous swarm at scale is yet evidenced.
- Deepfakes, cloned voice and synthetic video. The library holds no source note on them.
- Detection: accuracy of bot classifiers, of human judges, and of watermarks. No note measures any of them.
- Behaviour. One donation result exists, in a preprint. Votes and purchases are unmeasured.
- Effects after weeks, effects of repeated contact, and effects when the audience may simply ignore the message.
- Troll or bot exposure on Facebook, Instagram, video and closed messaging apps, and outside the United States.
- Whether a bonded companion bot persuades better than a stranger bot.

## What changed since 2020

- Production cost fell to near zero. The classic picture in [[propaganda]] needed a factory; [[linvill-2020-troll-factories]] describes one. A model now writes the same output. Reach and attention did not get cheaper.
- The old fear, in [[bernays-engineering-consent]] (dead), was a skilled elite persuader. The measured picture in [[ai-persuasion]] is an average persuader with unlimited stamina. The ledger grades [[mass-persuasion-is-easy]] as dead, and a cheap persuader inherits small human-sized effects.
- Microtargeting lost its main test. The mechanism is information density, weighed as in [[epistemic-vigilance]].
- The machine label costs little, which strains [[source-credibility]].
- The count of voices is now a cheap signal. [[social-proof]], [[spiral-of-silence-model]] and [[pluralistic-ignorance]] all assume that visible voices are people. [[synthetic-consensus]] names the risk and has no direct test.
- [[committed-minorities]] and [[critical-mass]] gained a new kind of evidence: bots and models as the committed block.
- Troll farms moved from alarm to measurement. The best direct tests are nulls.
- The same tool corrects and misleads ([[conspiracy-belief]]). Parasocial ties now include a talking product ([[companion-bots]]).

## Open hypotheses

- [[hypothesis-synthetic-majority-perception]]: planted AI voices shift the perceived majority more than private opinion.
- [[hypothesis-ai-persuasion-edge-fades]]: the AI edge over trained humans disappears over repeated contact.
- [[hypothesis-ai-persuasion-attention-cap]]: when reading is voluntary, low uptake cuts the effect of AI messages by more than half.
