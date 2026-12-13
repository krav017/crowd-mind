---
id: frontier-generative-ai-and-synthetic-crowds
type: note
title: "Frontier review: generative AI and synthetic crowds after 2020"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
review:
  verdict: fail
  date: 2026-12-13
  reasons:
    - "Shown item 'Tailoring to the person adds little' was in the wrong bin. Its counter-evidence was understated: two independent teams found gains from personality-matched AI messages (Simchon 2024, 10.1093/pnasnexus/pgae035; Matz 2024, 10.1038/s41598-024-53755-0, N = 1,788, abstract opened at OpenAlex), and the Salvi correction leaves +48.7% at P = 0.07, not a withdrawn gain. The file also called it an independent team's correction; it is the authors' own. Moved to Suspected in place; the counter-evidence still rests on two works with no note."
    - "The most direct test of field versus survey effects is missing: Velez, Nikolovski and Kalla 2026 (arXiv 2611.36730), a preregistered eight-week field experiment, N = 3,160, 0.034 SD covert against 0.36 SD overt. It bears on Shown item 1 (limits), the Unknown list and What changed. A flag is added under Unknown; the theorist must integrate it once a note exists."
    - "The linked hypothesis-ai-persuasion-attention-cap failed review and must be re-scoped around Velez 2026; the Open hypotheses line will change with it."
  notes:
    - "Opened all 50 cited notes, cards and claims; every link resolves and every grade beside a link matches its file. Abstracts re-fetched at OpenAlex for holbling-2025, bai-2025, hackenburg-2024, hackenburg-2025-levers, costello-2026-llm-bunking and the Salvi correction (10.1038/s41562-026-02588-0); at arXiv for hackenburg-2026 (2606.16475) and liu-2025 (2505.09662). Numbers match (g = 0.02, I-squared 75.97%, N = 4,829, 4.83 vs 6.20 points, N = 3,996, N = 76,977, 51%, 6,923 people). None retracted."
    - "Fixed in place: item 'no lean toward truth' narrowed to what the papers show, the wrong team count (three teams, four papers with overlapping authors) corrected, and the Costello limits on the symmetry added; Shown item 1 now says the meta-analysis probably pools Bai and Salvi and names Salvi as a model win; 'experts tied' corrected to coached experts against a speed-limited AI; the 51% marked as a relative gain; the 2024 Costello expression of concern and erratum added; the human-label counter-result (recorded in the boissin note) added twice; 'one donation result' corrected to two preprints; Velez 2026 flagged under Unknown."
    - "Searched 2026-12-13 (OpenAlex and web) for critiques, failed replications and retractions of the Hackenburg, Bai, Holbling and Costello work, and for 2025-2026 AI persuasion field tests. Found Velez 2026, Talk2AI (arXiv 2604.04354, AI only, four weekly sessions), Rauchfleisch and Jungherr 2026 (arXiv 2608.11794, AI-identity disclosure left a 12.6-point shift at 13.1; intent disclosure halved it to 6.3), and a press summary of a 2026 EMNLP study of coordinated AI comments that I could not verify at source."
    - "Troll-farm item: Mueller, SSCI, Linvill, Eady and Bail numbers trace to their notes. Absence claims under Unknown are library-scoped and hold on a grep of library/ for deepfake, voice cloning, watermark and bot detection. No close wording; synthetic consensus is framed for detection only."
---
Scope: language-model persuasion, bots, troll farms, faked majorities, AI agents in groups. Manipulation is covered for detection and defence only. Cards used: [[ai-persuasion]] (contested), [[synthetic-consensus]] (hypothesis), [[companion-bots]] (contested), [[propaganda]] (contested), [[social-proof]] (contested), [[spiral-of-silence-model]] (contested), [[pluralistic-ignorance]] (contested), [[committed-minorities]] (contested), [[critical-mass]] (contested), [[simple-versus-complex-contagion]] (contested), [[epistemic-vigilance]] (contested), [[source-credibility]] (contested), [[conspiracy-belief]] (contested).

## Shown

**In text, models move stated attitudes about as much as ordinary people.** [[holbling-2025-llm-persuasion-meta-analysis]] pooled 7 head-to-head studies with 17,422 participants: g = 0.02, not significant, with high heterogeneity (I-squared 75.97%). [[bai-2025-llm-messages-policy]], three preregistered experiments, N = 4,829, found model messages equal to lay-written ones. [[huang-2023-ai-persuasion-meta-analysis]], 121 experiments, found parity for mostly older AI sources. Limits: lay benchmarks, survey answers taken minutes later, and the meta-analysis probably pools the Bai and Salvi papers, so it is not fully separate from them. The high heterogeneity hides studies where the model won, such as [[salvi-2025-conversational-persuasiveness-gpt4]] against untrained debaters. The ledger holds the unqualified claim at contested: [[llms-persuade-as-well-as-humans]].

**Models can push people toward false or propaganda claims, not only toward true ones.** Four papers agree; their teams overlap (Rand co-authors the Costello and Levers papers; Tappin and Hewitt the Liu and Levers papers), and [[goldstein-2024-ai-generated-propaganda]] is the fully independent one. [[costello-2026-llm-bunking-conspiracies]], four experiments, N = 3,996, preprint: a model told to argue for a conspiracy raised belief, with no consistent truth advantage. [[liu-2025-llm-incentivized-humans]], preprint: deceptive persuasion lowered quiz accuracy. [[hackenburg-2025-levers-political-persuasion]], N = 76,977: the methods that raised persuasiveness also lowered accuracy. [[goldstein-2024-ai-generated-propaganda]], preregistered: GPT-3 articles raised agreement with propaganda theses. Limits on the symmetry, from the Costello preprint: debunking produced more large belief changes, a later correction reversed the pro-conspiracy effect, and an accuracy-only instruction sharply cut the model's power to mislead.

**A real human-run operation was large, and direct tests on Twitter found no attitude shift.** Scale: [[mueller-2019-russian-interference-report]] records 470 Facebook accounts, 80,000 posts and a platform estimate of up to 126 million people reached; [[ssci-2019-russian-social-media]] counts 10.4 million tweets; [[linvill-2020-troll-factories]] describes five account types. Effect: [[eady-2023-ira-exposure-2016]] found 1% of users took 70% of exposures and no link to attitude or vote change. [[bail-2020-ira-twitter-attitudes]], a separate team, 1,239 users, found no substantial change on 6 measures. Both are observational and cover one platform. Ledger: [[troll-farms-shift-opinion]] (contested, near the bottom).

## Suspected

- **Tailoring to the person adds little.** [[hackenburg-2024-llm-microtargeting]], preregistered, n = 8,587: GPT-4 messages tailored to demographic and political profile moved attitudes 4.83 points, generic ones 6.20 points, difference not significant. The Salvi authors' 2026 correction to [[salvi-2025-conversational-persuasiveness-gpt4]] left personalized over plain GPT-4 at +48.7% with P = 0.07: not significant, not shown to be zero. Two other teams found gains from messages matched to personality or psychological profile: Simchon and colleagues 2024 (recorded in the Hackenburg note) and Matz and colleagues 2024 (Scientific Reports, 10.1038/s41598-024-53755-0, four studies, N = 1,788). Neither has a source note.
- **AI beats expert persuaders.** One preprint, four preregistered experiments, 6,923 people ([[hackenburg-2026-ai-out-persuades-experts]]). After coaching, experts tied an AI held to human speed and message length.
- **The edge fades with repeated contact.** One preprint ([[liu-2025-llm-incentivized-humans]]).
- **Training matters more than size.** One lab group: post-training raised persuasiveness by up to 51%, a gain relative to a baseline model, and bigger models gained little ([[hackenburg-2025-levers-political-persuasion]], [[hackenburg-2025-scaling-diminishing-returns]]).
- **Machine letters pass a gatekeeper.** One field experiment: 32,398 emails to 7,132 state legislators, reply gap 2% ([[kreps-2023-ai-constituent-letters]]). A reply is a weak outcome.
- **Bots lack reach.** One study of two events: verified accounts were more central than bots, yet bots outdrew ordinary users ([[gonzalez-bailon-2021-bots-less-central]]). Bot labels carry classifier error.
- **Several coordinated sources beat one repeated source.** A bot field experiment ([[monsted-2017-twitter-bots]]) and a coupon experiment on about 4 million people ([[lee-2025-complex-contagion-field-experiment]]) both favour reinforcement for cheap sharing. Neither measures opinion.
- **Planted bots can flip a convention.** Bot minorities of 17 to 33% flipped 16 of 20 small paid groups ([[ye-2021-inertia-trend-seeking]]). Model-only populations also tip ([[ashery-2025-llm-conventions]]), with no humans involved. A partisan label stopped tipping in [[ehret-2022-group-identities-tipping]].
- **Troll engagement leads polls.** One aggregate time series ([[ruck-2019-ira-twitter-polls]]); campaign events may drive both.
- **AI dialogue lowers conspiracy belief.** One lab's line, mixed durability ([[costello-2024-ai-conspiracy-dialogues]], [[costello-2026-unfolding-conspiracies]]). The 2024 paper carries a 2026 expression of concern, later marked rescinded, and an erratum. An AI or human label made no difference in [[boissin-2025-ai-perceived-human]]; an independent team recorded in that note found a larger drop under a human label. Plain reflection also worked in [[meyer-2024-street-epistemologist-chatbot]]. Ledger: [[ai-dialogue-reduces-conspiracy-belief]] (contested).
- **Supply is not the limit.** A commentary with no new data ([[simon-2023-misinformation-reloaded]]).
- **Companion chats relieve loneliness briefly.** One paper; a four-week preprint trial, n = 981, found heavier use went with worse outcomes ([[de-freitas-2025-ai-companions-loneliness]], [[fang-2025-chatbot-psychosocial-rct]]).

## Unknown

- Whether fake accounts change what people think the majority believes. No note in the library tests it. [[schroeder-2026-ai-swarms]] is a forecast, and its note records the authors' later statement that no autonomous swarm at scale is yet evidenced.
- Deepfakes, cloned voice and synthetic video. The library holds no source note on them.
- Detection: accuracy of bot classifiers, of human judges, and of watermarks. No note measures any of them.
- Behaviour. Donation results exist only in preprints: one with a note ([[hackenburg-2026-ai-out-persuades-experts]]) and one recorded in that note. Votes and purchases are unmeasured.
- Effects after weeks, effects of repeated contact, and effects when the audience may simply ignore the message. No note in the library measures them. A preregistered eight-week field preprint with 3,160 people (Velez, Nikolovski and Kalla 2026, arXiv 2611.36730, abstract opened at arXiv, no note yet) found covert chatbot persuasion moved attitudes 0.034 standard deviations, against 0.36 for one overt chat.
- Troll or bot exposure on Facebook, Instagram, video and closed messaging apps, and outside the United States.
- Whether a bonded companion bot persuades better than a stranger bot.

## What changed since 2020

- Production cost fell to near zero. The classic picture in [[propaganda]] needed a factory; [[linvill-2020-troll-factories]] describes one. A model now writes the same output. Reach and attention did not get cheaper.
- The old fear, in [[bernays-engineering-consent]] (dead), was a skilled elite persuader. The measured picture in [[ai-persuasion]] is an average persuader with unlimited stamina. The ledger grades [[mass-persuasion-is-easy]] as dead, and a cheap persuader inherits small human-sized effects.
- Microtargeting of political messages lost its main test; matching to personality is unsettled. The mechanism is information density, weighed as in [[epistemic-vigilance]].
- The machine label costs little, which strains [[source-credibility]]. One independent study recorded in [[boissin-2025-ai-perceived-human]] points the other way.
- The count of voices is now a cheap signal. [[social-proof]], [[spiral-of-silence-model]] and [[pluralistic-ignorance]] all assume that visible voices are people. [[synthetic-consensus]] names the risk and has no direct test.
- [[committed-minorities]] and [[critical-mass]] gained a new kind of evidence: bots and models as the committed block.
- Troll farms moved from alarm to measurement. The best direct tests are nulls.
- The same tool corrects and misleads ([[conspiracy-belief]]). Parasocial ties now include a talking product ([[companion-bots]]).

## Open hypotheses

- [[hypothesis-synthetic-majority-perception]]: planted AI voices shift the perceived majority more than private opinion.
- [[hypothesis-ai-persuasion-edge-fades]]: the AI edge over trained humans disappears over repeated contact.
- [[hypothesis-ai-persuasion-attention-cap]]: when reading is voluntary, low uptake cuts the effect of AI messages by more than half.
