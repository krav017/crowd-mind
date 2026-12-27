---
id: attention-economy
type: model-card
title: Attention economy
branch: 7
grade: contested
sources: [simon-1971-information-rich-world, goldhaber-1997-attention-economy-net, weng-2012-competition-memes-attention, lorenz-spreen-2019-accelerating-attention, wu-2007-novelty-collective-attention, candia-2019-decay-collective-memory, andrzejewski-2024-flynn-effect-attention, barber-2008-all-that-glitters, salganik-2006-music-lab]
related: [engagement-ranking, cumulative-advantage, virality-drivers, agenda-setting, attention-driven-trading, feedback-loops]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "diff against 81371a7 read. The nine cited notes opened; the added salganik-2006 sentence and the andrzejewski-2024 lines compared with the notes. Carryback list from score 3, replication sections, the ledger claim shorter-attention-wave-half-life and the absence lines tried; none is broken. Grade contested unchanged. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Evidence, acceleration bullet, the hashtag sentence). Compared with the Key findings of the lorenz-spreen-2019-accelerating-attention note (verified): the average hashtag spent 17.5 hours in the hourly top 50 in 2013 and 11.9 hours in 2016. Both figures, both years, the unit and the mean unchanged; the card's sentence equals the twin in the ledger claim shorter-attention-wave-half-life as listed in work/fix-theorist-4-handoffs.md. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  attention scarcity: more items arrive than a person or a public can process, so items compete for a fixed budget
  collective attention: the total notice a population gives one item, measured by posts, searches, votes or sales over time
  novelty decay: the regular fall in new attention to an item as it stops being new
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): attention-economy, 1 row (reword; twin of the ledger claim shorter-attention-wave-half-life)'
  opened:
  - 'Note lorenz-spreen-2019-accelerating-attention read (Method; Key findings): 17.5 hours in 2013, 11.9 hours in 2016.'
  changes:
  - 'Evidence, acceleration bullet: the hashtag sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-27, added: [salganik-2006-music-lab], thin_lines_changed: 0}
---
## Claim
When information is abundant, the attention of the audience is the scarce resource, so items compete for a fixed budget, a few win most of it, and each win fades on a regular curve.

## Mechanism
1. Supply grows. Publishing costs fall, so the number of items per person per day rises.
2. Demand is capped. A person has a fixed number of waking hours and can process only part of what arrives.
3. Items compete. Each item a person attends to displaces another.
4. Filters appear. Editors, trending lists and ranking systems choose which items reach the person. See [[engagement-ranking]].
5. Winners concentrate. Early notice brings more notice ([[cumulative-advantage]]), so a few items take most of the budget and most get almost none.
6. Novelty decays. Attention to each winner fades as it stops being new, and the next item takes its place.

## Boundary conditions
- It holds where supply is far larger than any one person can read: social feeds, news, app stores, stock lists.
- It is a claim about allocation across a population. It is not a claim that individual minds focus worse.
- Decay speed depends on the object. Spikes on social platforms last hours to days. Cultural memory of songs and biographies lasts years to decades.
- The strong version, that attention replaces money as the basis of the economy, does not hold. Attention is sold for money.

## Evidence
- History of the idea. Simon stated the scarcity premise in a 1971 lecture; the source note takes his argument from a secondary description, not from the chapter text ([[simon-1971-information-rich-world]]). Goldhaber supplied the term and the star and fan asymmetry in an essay with no data ([[goldhaber-1997-attention-economy-net]]). Both are theory, not evidence.
- Sufficiency test. An agent-based model gave every meme equal appeal and gave each agent limited attention. A few memes still became very popular and most died. The output matched Twitter data on popularity, lifetime and diversity ([[weng-2012-competition-memes-attention]]).
- Decay law. On digg.com, with about 1 million users, attention to a story faded as a stretched exponential ([[wu-2007-novelty-collective-attention]]). Across papers, patents, songs, films and biographies, decay followed a two-stage curve ([[candia-2019-decay-collective-memory]]).
- Acceleration. A multi-dataset observational study found steeper rises and falls over time. The mean time a Twitter hashtag spent in the hourly top 50 fell from 17.5 hours in 2013 to 11.9 hours in 2016 ([[lorenz-spreen-2019-accelerating-attention]]).
- Markets. Individual investors were net buyers of stocks in the news, with unusual volume or with extreme one-day moves ([[barber-2008-all-that-glitters]]).
- All supporting studies are primary and observational or model-based. None is a replication, a meta-analysis or a preregistered test. That fixes the grade at contested.

## Best counter-evidence
- Individual attention has not collapsed. A cross-temporal meta-analysis of 287 samples and 21,291 people in 32 countries found moderate gains in adult concentration test scores from 1990 to 2021 ([[andrzejewski-2024-flynn-effect-attention]]). Children did not gain, and the study rests on one test of instructed focus over minutes. The claim [[the-8-second-attention-span]] is graded dead.
- The acceleration result is one team and one paper. Its data end by 2018, and the trend is much weaker for paper citations and Wikipedia. The ledger grades [[shorter-attention-wave-half-life]] as hypothesis, and [[short-form-video-shortens-attention]] as hypothesis.
- A model that fits shows that limited attention is enough to produce the pattern. It does not show that quality plays no part. In a music-download experiment both counted. Social influence widened the gaps between songs and made hits hard to call in advance, yet top-rated songs seldom flopped and bottom-rated ones seldom took off ([[salganik-2006-music-lab]]).

## Rival explanations
- Independent people responding to the same signal. A real event, such as an earnings surprise or a disaster, draws many people at once without any competition between items.
- Selection, not influence. Trending lists and top-50 charts are built by platforms. Faster turnover can reflect a change in how the list is computed or in who joined the platform.

## Real example
A claim that human attention span had fallen to 8 seconds, below that of a goldfish, spread through the press after 2015. Tracing found no research behind the number ([[the-8-second-attention-span]], graded dead). A short, vivid figure won wide notice without any evidence behind it.

## How to use it
- Marketing: treat notice as the first constraint. Count the items your message competes with in the same slot. Plan for a decay curve, and measure it per channel before setting repeat frequency.
- Trading: attention is a measurable input. News, abnormal volume and extreme moves predict where individual buying concentrates. The link to later returns is contested ([[retail-attention-herds-predict-poor-returns]]). See [[attention-driven-trading]]. This describes a mechanism, not a signal to act on.

## How it fails or backfires
- Reading popularity as merit. Equal-quality items can end far apart.
- Reading collective speed as individual decline. That inference is not supported.
- Assuming one decay rate. Hours for a hashtag, years for a song.

## Diagnostic questions
1. How many items compete for the same audience in the same time slot, and has that count grown?
2. Who or what filters before the audience sees anything: an editor, a trending list, a ranking model?
3. Is the spike explained by an outside event that everyone saw independently?
4. What is the decay time for this type of object on this channel, measured, not assumed?
5. Would the same item have won in a rerun, or was early notice decisive?
