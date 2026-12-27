---
id: conspiracy-belief
type: model-card
title: Conspiracy belief
branch: 7
grade: contested
sources: [douglas-2017-psychology-conspiracy-theories, bowes-2023-conspiratorial-mind-meta, uscinski-2022-conspiracy-beliefs-over-time, costello-2024-ai-conspiracy-dialogues, costello-2025-just-the-facts, costello-2026-llm-bunking-conspiracies, meyer-2024-street-epistemologist-chatbot, ballot-2026-chatbots-conspiracy-ai-label, costello-2026-unfolding-conspiracies, boissin-2025-ai-perceived-human, prri-2022-persistence-of-qanon, enders-2021-who-supports-qanon]
related: [misinformation-spread, debunking, prebunking, epistemic-vigilance, uncertainty-identity, collective-narcissism, ingroup-and-outgroup, significance-quest, ai-persuasion, dual-process-thinking, collective-fear]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "diff against 81371a7 read. All twelve cited notes opened; the added sentences on prri-2022 (14% in March, 17% in October 2021), enders-2021 (low and flat 2018 to 2020, shared authors with uscinski-2022), boissin-2025 and costello-2026-unfolding compared with the notes. Carryback list from score 3, replication sections, the ledger claim ai-dialogue-reduces-conspiracy-belief and the absence lines tried by grep over ledger and library. Grade contested unchanged. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: three sentences added to the Change bullet in Evidence, one source added. Compared with the ballot-2026-chatbots-conspiracy-ai-label note (verified; Method, Key findings, Replication and critique): 554 in the final sample, COVID-19 claims, AI-labelled debate 7.88 points more than control (d = 0.63), human-labelled 13.76 points more (d = 0.87), outcome right after the chat, 87 people who doubted the human label excluded, team independent of the Costello, Pennycook and Rand group. Every figure and both limits match. Grade contested unchanged: the added study is one related test, not a replication of the two-month result. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  conspiracy theory: an account of an important event as a secret plot by a powerful, hostile group
  epistemic motive: the wish to understand what is happening and why
  existential motive: the wish to feel safe and in control
  conspiracy thinking: a general lean toward plot explanations, measured apart from any single theory
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all seven source notes; each is verified: true, and the three new ones passed this batch. Re-fetched the abstracts of Douglas 2017, Bowes 2023, Uscinski 2022 and the arXiv abstract of Costello 2026: three motives, 170 studies and 158,473 participants, 46 theories and 2012 to 2021, four experiments with N = 3,996 all match."
    - "Grade contested stands. One correlational meta-analysis plus a narrative review; the belief-change evidence is one lab with a corrected paper; the ledger claim ai-dialogue-reduces-conspiracy-belief is contested."
    - "No retraction flags on OpenAlex; the expression of concern and erratum on Costello 2024 are reported. Three rival explanations, ten sections, usable diagnostic questions. No guidance on targeting individuals: the card says profiling fails."
  fixes:
    - "Claim: 'minority' removed. No opened source gives the share of the population that holds such beliefs."
    - "Best counter-evidence: 'That is persuasion, not a truth bias' was one-sided against the abstract, which also reports more large changes from debunking and a strong effect of an accuracy-only prompt, on participants who were unsure; sentence replaced."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0079 (downstream)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1038/s41598-026-66242-5 (200): Ballot abstract (554 participants; 7.88 points, d = 0.63; 13.76 points, d = 0.87).'
  - Note ballot-2026-chatbots-conspiracy-ai-label read (87 excluded, outcome right after the chat).
  changes:
  - 'Evidence, Change bullet: added the independent related test on COVID-19 claims with its two label arms and its limits. Grade unchanged.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - ballot-2026-chatbots-conspiracy-ai-label
carryback_p8: {date: 2026-12-27, added: [costello-2026-unfolding-conspiracies, boissin-2025-ai-perceived-human, prri-2022-persistence-of-qanon, enders-2021-who-supports-qanon], thin_lines_changed: 1}
---
## Claim
Conspiracy belief is a stable lean tied to felt threat, intuitive thinking and antagonism, and it shifts more with strong tailored evidence than the needs-based account predicts.

## Mechanism
1. A large, frightening or unexplained event creates demand for a cause.
2. Three kinds of motive pull toward a plot story: to understand, to feel safe and in control, and to keep a good image of oneself and one's group.
3. People who feel under threat, trust intuition, or hold antagonistic and superior attitudes are more likely to take up the story. See [[dual-process-thinking]] and [[collective-fear]].
4. The story names a hostile outgroup. That fits existing group lines. See [[ingroup-and-outgroup]] and [[collective-narcissism]].
5. Generic counter-arguments miss the believer's specific reasons, so the belief looks immune to facts.
6. Counter-evidence aimed at those specific reasons lowers stated belief. Whether the drop lasts is not settled.

## Boundary conditions
- The correlates are cross-sectional self-reports. They do not show cause.
- Links vary with the kind of theory measured.
- Trend data cover the United States and six European countries. New theories have no baseline.
- The belief-change experiments use online samples, mostly from the United States (one also recruited in the United Kingdom), and self-reported belief, not behaviour.

## Evidence
- Framework. A narrative review sorted the literature under epistemic, existential and social motives and noted that belief did not appear to satisfy those needs ([[douglas-2017-psychology-conspiracy-theories]]). Treat it as theory.
- Correlates. A meta-analysis of 170 studies and 158,473 participants found the strongest correlates to be perceived danger and threat, reliance on intuition with odd beliefs, and antagonism with superiority. Heterogeneity was considerable ([[bowes-2023-conspiratorial-mind-meta]]). Pooled coefficients: not verified. A 2025 meta-analysis of 279 studies from the group behind the motive framework found small links for all three kinds of motive (r = .14 to .16), weaker in experiments than in correlational work. It has no source note; the douglas-2017 note records it from the abstract, so it is not counted here.
- Trend. Four survey studies tracked 46 theories in the United States, six theories in six European countries, and a general measure from 2012 to 2021. None showed a systematic rise ([[uscinski-2022-conspiracy-beliefs-over-time]]).
- Change. About 2,000 believers held a tailored, evidence-based dialogue with a language model. Belief fell by roughly 20% and was still lower 2 months later ([[costello-2024-ai-conspiracy-dialogues]]). The paper received an expression of concern, later rescinded, and an erratum in 2026. It is not retracted. The same lab has since repeated the immediate drop three times. A preprint with N = 2,193 found the effect shrank sharply when facts and arguments were removed ([[costello-2025-just-the-facts]]). A preregistered experiment with N = 955, of whom 506 named a conspiracy belief, found the fall held whether the partner was presented as an AI or as an expert ([[boissin-2025-ai-perceived-human]]). Two experiments on fresh events (N = 472 and N = 1,042) beat both an unrelated chat and a static fact sheet ([[costello-2026-unfolding-conspiracies]]). That last paper never asked again about the treated belief, so it does not test whether the drop lasts. An independent team ran a related test on COVID-19 conspiracy claims with 554 people. A debate with a model labelled as an AI lowered confidence 7.88 percentage points more than a control chat (d = 0.63); the same model labelled as a human lowered it 13.76 points more (d = 0.87). Confidence was measured right after the chat, and 87 people who doubted the human label were excluded ([[ballot-2026-chatbots-conspiracy-ai-label]], Key findings; Replication and critique).
- Grade. The correlate profile rests on one noted meta-analysis of correlational data, a second known here only through other notes, and a narrative review. One author of that meta-analysis also runs the dialogue experiments. The ledger grades [[ai-dialogue-reduces-conspiracy-belief]] as contested. No ledger claim covers correlates or prevalence. The card is contested.

## Best counter-evidence
- Against the trait-and-motive account: if belief served deep needs, tailored facts should not move it. They did.
- Against the evidence account: a different team found that plain reflection, with no AI and no counter-evidence, also weakened conviction ([[meyer-2024-street-epistemologist-chatbot]]). Restating a belief may lower stated confidence by itself.
- Against reading the dialogue result as truth winning: a model told to argue for a conspiracy raised belief about as readily, in four experiments with N = 3,996 ([[costello-2026-llm-bunking-conspiracies]]). Those participants were unsure about the theory, not committed believers. Debunking still produced more large changes, and an accuracy-only prompt sharply cut the misleading effect. See [[ai-persuasion]].
- Against "no rise": repeated polls depend on question wording and on which theories were asked about decades ago. One poll series did move. The share of Americans agreeing with core QAnon claims went from 14% in March 2021 to 17% in October 2021 ([[prri-2022-persistence-of-qanon]]). The rise is small and the report gives no test of it. Support for the QAnon label had been low and flat from 2018 to 2020 ([[enders-2021-who-supports-qanon]], which shares authors with the trend study above).

## Rival explanations
- Selection, not influence. People with the prior lean seek out conspiracy content and communities. Exposure marks the lean and does not create it.
- Independent people responding to the same signal. A crisis, a real scandal or an official reversal pushes many people toward distrust at once, without contact between them.
- Expressive responding. Some survey answers signal group loyalty or dislike of an opponent, not sincere belief.

## Real example
A common view holds that social media produced an epidemic of conspiracy belief. Survey series reaching back about half a century in the United States, plus European and general-measure series, showed no systematic increase under any measure used ([[uscinski-2022-conspiracy-beliefs-over-time]]). Measured belief did not rise, whatever happened to its visibility.

## How to use it
- Analysis: forecast a stable base level, not a rising trend, unless data show otherwise. Expect uptake where threat is felt and an outgroup is ready to blame.
- Marketing and sales: when a plot rumor targets a firm or product, ask believers for their specific reasons and answer those with real, checkable evidence. Generic denials miss. See [[debunking]].
- Trading: plot stories about manipulation recur in every market crowd. Their presence shows felt threat and distrust among some holders. It says little about how many hold the view. This describes a mechanism, not a signal to act on.

## How it fails or backfires
- Profiling fails. The correlates are modest and varied, so they do not identify individuals.
- Mocking believers confirms the story that elites are hostile.
- Real conspiracies exist. Treating every suspicion as pathology destroys trust in the corrector.

## Diagnostic questions
1. What event created the demand for an explanation, and what threat do believers feel?
2. Which group does the story blame, and did the believers distrust it already?
3. Is belief rising in survey data, or only more visible?
4. What specific reasons does a believer give, and has anyone answered those reasons?
5. Is the survey answer sincere belief or a show of loyalty?
6. Did belief change, or only stated confidence right after a conversation?
