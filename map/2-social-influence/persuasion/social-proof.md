---
id: social-proof
type: model-card
title: Social proof
branch: 2
grade: contested
sources: [milgram-1969-drawing-power-crowds, bergquist-2019-social-norms-field-meta, rhodes-2020-changing-norms, goldstein-2008-room-viewpoint, bohner-2014-towel-reuse-revisited, schultz-2007-power-social-norms, salganik-2006-music-lab, muchnik-2013-social-influence-bias]
related: [cialdini-principles, descriptive-and-injunctive-norms, informational-conformity, dynamic-norms, informational-cascades, cumulative-advantage, conformist-transmission, synthetic-consensus, threshold-models, retail-herding]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
glossary:
  social proof: Using what other people visibly do as evidence of what is correct or worth doing.
  popularity signal: A displayed count of prior choices, such as downloads, votes or buyers.
  provincial norm: A norm about people in the same immediate setting, such as guests of the same hotel room.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "All eight cited notes are verified: true and status: verified after this batch."
    - "Abstracts re-fetched: Milgram 1969 (OpenAlex) and Gallup 2012 (OpenAlex). 14,341, 32%, 25%, more than 100,000, 91 experiments, 227,730, 110 articles, 724 and 204 all trace to verified notes. The one quote is 12 words."
    - "Grade contested equals the ledger claim social-proof-messaging-effects. Two independent meta-analyses support direction; the towel replication and the no-treatment comparison keep it below solid."
    - "Ten sections, three rivals, six diagnostic questions. Fabricated proof is named as fraud and sent to detection only."
  fixes:
    - "Best counter-evidence: the sentence that no replication of the street study was located was wrong. Replaced with the Gallup 2012 result now recorded in the Milgram note."
---
## Claim
People treat the visible choices of others as evidence about what to do, so showing that many others act raises the share who follow, by an amount that is usually small and often no larger than a plain request.

## Mechanism
1. A person is unsure which option is good or appropriate.
2. The person sees a signal of what others did: a crowd looking up, a download count, a sign that says most guests reuse towels.
3. The person reads the signal as information. Many people chose it, so it is probably fine. See [[informational-conformity]].
4. The person follows, more readily when the act is cheap and the others seem similar.
5. The new follower adds to the visible count. The signal grows and recruits the next person. See [[cumulative-advantage]] and [[informational-cascades]].

## Boundary conditions
- Strongest for cheap, visible acts under uncertainty. The street study measured looking up, which costs nothing. [[milgram-1969-drawing-power-crowds]]
- Weak when people already have their own information or strong preferences.
- Weak when baseline behaviour is already high.
- Whether a closer reference group works better is inconsistent across studies.
- Quality sets limits. In the Music Lab, per the abstract, "The best songs rarely did poorly, and the worst rarely did well". [[salganik-2006-music-lab]]

## Evidence
- Street field experiment: a group stood and looked up at a building. A greater proportion of passersby copied as the group grew. The abstract gives no percentages. [[milgram-1969-drawing-power-crowds]]
- Web experiment with 14,341 participants: showing prior download counts made song success more unequal and less predictable. [[salganik-2006-music-lab]]
- Randomised field experiment on a social news site, more than 100,000 items: one arbitrary up-vote raised the chance of a positive next rating by 32% and final ratings by 25% on average. [[muchnik-2013-social-influence-bias]]
- Hotel field experiments: signs stating that most guests reuse towels beat the standard environmental sign. A same-room norm did best. [[goldstein-2008-room-viewpoint]]
- Meta-analysis of 91 field experiments with 227,730 participants: norm messages beat no-treatment controls. No pooled effect size was verified. [[bergquist-2019-social-norms-field-meta]]
- Independent meta-analysis of 110 articles: norm manipulations worked across outcomes. Effects tended to be small and varied significantly. [[rhodes-2020-changing-norms]]

Grade: contested, the same as the ledger claim [[social-proof-messaging-effects]]. The direction is supported by two meta-analyses from different teams. The word "reliably" is what fails. See [[descriptive-and-injunctive-norms]] for the narrower claim.

## Best counter-evidence
- The towel study did not replicate cleanly. In two German hotels (724 and 204 observations) norm signs raised reuse above no sign but did no better than the standard sign. The same-room effect was inconsistent. [[bohner-2014-towel-reuse-revisited]]
- The meta-analytic support compares norm messages with doing nothing. [[bergquist-2019-social-norms-field-meta]]
- Social proof can push the wrong way. Households told the neighbourhood average raised their energy use if they were below it. [[schultz-2007-power-social-norms]]
- Crowds correct some false signals. An arbitrary down-vote had only small long-term effects. [[muchnik-2013-social-influence-bias]]
- The street study is one site and one near-costless act. A 2012 field repetition found that copying levelled off for larger groups and was too weak to produce a tipping point. [[milgram-1969-drawing-power-crowds]]

## Rival explanations
- Independent people responding to the same signal. A crowd looks up because something is there. A product is popular because it is good. Each person would have chosen it alone. Randomised designs rule this out. Most real cases are not randomised.
- Selection, not influence. People who see a popularity signal differ from those who do not. Popular items get more exposure, so more people rate them for reasons unrelated to copying.
- Any reminder works. The towel replication suggests that a sign of any kind does most of the work.

## Real example
Researchers worked with a social news site where readers vote on comments. New comments were randomly given one up-vote, one down-vote or nothing. The single fake up-vote raised the chance that the next real reader voted up by 32%, and final ratings ended 25% higher on average. The single down-vote was mostly corrected by later readers.

## How to use it
- Marketing and sales: show true counts of what comparable customers do. State the reference group. Test the message against a plain request, not against silence. Fabricated reviews, bought followers and invented counts are fraud and out of scope. See [[synthetic-consensus]] for how to detect them.
- Trading: popularity lists, trending tickers and visible order flow are popularity signals. They raise attention and carry less information about value than they appear to. See [[retail-herding]] and [[attention-driven-trading]].
- Forecasting: early visible leads are partly luck. Expect extreme quality to show through.

## How it fails or backfires
- A true but low number advertises that the behaviour is rare.
- An average pulls people who were doing better toward the average.
- "Many people do the bad thing, please do not" tells people the bad thing is normal.
- Detected fake proof destroys trust in real proof.

## Diagnostic questions
1. What exactly did people see of others' behaviour, and when?
2. Would these people have made the same choice with the signal hidden?
3. Is the act cheap and the chooser unsure? If not, expect little effect.
4. Was the comparison a plain request or no message at all?
5. Is the signal true and can its source be checked?
6. Does each follower make the signal larger for the next person?
