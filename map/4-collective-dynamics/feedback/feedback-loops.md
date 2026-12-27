---
id: feedback-loops
type: model-card
title: Feedback loops (positive and negative)
branch: 4
grade: contested
sources: [maruyama-1963-second-cybernetics, heemeijer-2009-expectations-feedback, muchnik-2013-social-influence-bias, glenski-2017-rating-effects-reddit, van-de-rijt-2014-success-breeds-success, van-de-rijt-2019-self-correcting, delong-1990-positive-feedback-trading, abeliuk-2017-taming-unpredictability, hommes-2013-reflexivity-expectations-feedback, brunnermeier-2004-hedge-funds-bubble, godinho-de-matos-2016-culling-the-herd, lederrey-2018-when-sheep-shop]
related: [reflexivity, cumulative-advantage, informational-cascades, threshold-models, critical-mass, social-proof, engagement-ranking, market-reflexivity, noise-traders, limits-to-arbitrage, minsky-kindleberger-anatomy, liquidity-cascades, agent-based-models, wisdom-of-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, including the r2_handon sentence: the added text on maruyama-1963, heemeijer-2009, hommes-2013 (bubbles in six of seven markets), brunnermeier-2004, godinho-de-matos-2016, lederrey-2018, and comments in Muchnik against posts in Glenski, each compared with its note. Fixed in place: the grade line on market evidence now repeats the convergent result and the indirect field support the card already lists; the founding essay gives no quantitative rule, as its note says, not no rule. Ledger grade label matches. Sources verified and cited; wording_check 0 prose hits.", verdict: minor}
carryback_p8: {date: 2026-12-26, added: [hommes-2013-reflexivity-expectations-feedback, brunnermeier-2004-hedge-funds-bubble, godinho-de-matos-2016-culling-the-herd, lederrey-2018-when-sheep-shop], thin_lines_changed: 1, twins_14: {date: 2026-12-27, added: [], thin_lines_changed: 2, changed: "Glenski 2017 is a primary study, not a replication, in line with its note"}, r2_handon: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Grade reasoning: the two vote experiments treated different items, comments in Muchnik and posts in Glenski, in line with both notes"}}
glossary: {positive feedback: "a loop in which a change causes more change in the same direction", negative feedback: "a loop in which a change causes a push back toward the starting level", initial kick: "the small early deviation that a positive loop enlarges", loop gain: "how much extra change one unit of change produces on the next round"}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Abstracts of muchnik-2013, glenski-2017, heemeijer-2009 and van-de-rijt-2019 re-opened; all numbers traced."
    - "Fix: 'zero for comments' softened to 'no positive effect detected'."
    - "Grade contested confirmed: market evidence is one laboratory group, replication disagrees on comments and negative votes."
---
## Claim
When a crowd's outcome feeds back into the next round of behaviour, the sign of that loop decides the result: a positive loop enlarges small early differences and a negative loop erases them.

## Mechanism
1. A crowd produces a visible outcome: a price, a vote count, a rank, a queue.
2. Later people see the outcome and react to it.
3. In a negative loop the reaction opposes the change. A high expected price brings more supply, and the price falls back.
4. In a positive loop the reaction adds to the change. A high score draws more votes. A rising price draws more buyers.
5. Under a positive loop a small accidental push grows. The direction of the final result follows the direction of the push ([[maruyama-1963-second-cybernetics]]).
6. Similar starts can therefore end far apart.
7. Amplification stops when a negative loop takes over: quality becomes visible, attention runs out, or buyers run out of money. The founding essay says as much in words: a real system holds both kinds of loop, and an amplifying loop can turn into a counteracting one, as when returns diminish ([[maruyama-1963-second-cybernetics]], pp. 14 to 15). It gives no quantitative rule for when.

## Boundary conditions
- The outcome must be visible to later actors. Hidden counts cannot feed back.
- Amplification is strongest when options are close in quality and when few choices have been made.
- It weakens when one option is clearly better and many choices accumulate ([[van-de-rijt-2019-self-correcting]]).
- Returns diminish. In field tests a larger initial gift did not yield a much larger later gain ([[van-de-rijt-2014-success-breeds-success]]).

## Evidence
- [[maruyama-1963-second-cybernetics]]: the founding essay. It separates deviation-counteracting from deviation-amplifying loops. Theory, no data.
- [[heemeijer-2009-expectations-feedback]]: a laboratory experiment. Participants forecast a price that was computed from their own average forecast. With negative feedback, prices moved quickly to equilibrium. With positive feedback, large swings were likely. No independent laboratory has repeated it. Two later experiments are recorded in the library without notes of their own. Another laboratory, using a price-setting task, found very fast adjustment when actions were substitutes and slow adjustment when they were complements: convergent evidence from a different task, not a replication. The original group later ran markets of 21 to 32 people, and large bubbles formed in six of seven ([[hommes-2013-reflexivity-expectations-feedback]], Replication and critique).
- [[muchnik-2013-social-influence-bias]]: a randomized field experiment on a news site. One positive first vote raised final ratings by 25% on average. Negative first votes were mostly corrected.
- [[glenski-2017-rating-effects-reddit]]: another team reused the random-vote idea on another platform. The source note types it as a primary study, not a replication; its authors list four differences in design. A positive random vote raised the final rating of posts by 11.02% on average. It found no positive herding on comments. Negative votes stuck: final ratings fell 5.15% for posts and 37.4% for comments.
- [[van-de-rijt-2014-success-breeds-success]]: randomized gifts of early success in four live systems. Each raised later success.
- [[delong-1990-positive-feedback-trading]]: a model, not data. Informed traders can profit by buying ahead of trend-followers, which strengthens the loop. Field support is indirect: during the technology bubble, hedge funds were heavily invested in technology stocks and cut their holdings shortly before those stocks fell ([[brunnermeier-2004-hedge-funds-bubble]]).

Grade reasoning. The narrow step, a random early upvote raising an item's later score, has two independent randomized field experiments, on comments in the first and on posts in the second. The second is not typed as a replication. The wider claim falls short of solid. The second experiment disagrees on comments and on negative pushes. The market evidence is one laboratory, with a convergent result from another on a different task and indirect field support. Long-run lock-in is disputed. No ledger claim covers feedback loops as such. The nearest, [[social-influence-makes-hits-unpredictable]], is graded contested. The card takes the lower grade.

## Best counter-evidence
- [[van-de-rijt-2019-self-correcting]] reanalysed experiments where early signals favoured the worse option and ran a new one to convergence. The better option gained ground each time and won every trial of the new experiment. Lasting lock-in of a poor option needs special conditions.
- Two field studies of how long a pushed rating lasts disagree. On a paid video-on-demand service, films moved up or down the rating lists by experiment returned to their true position fairly quickly ([[godinho-de-matos-2016-culling-the-herd]]). In a non-randomized comparison of the same beers on two rating sites, the pull of the first rating was still visible after 20 or more ratings ([[lederrey-2018-when-sheep-shop]]).
- Effect sizes are modest and unstable: 25% on one site, 11.02% on another, and no positive effect detected for comments on the second.
- [[abeliuk-2017-taming-unpredictability]] shows that amplification depends on platform design. Ranking by estimated quality, with social signals still shown, reduced the rich-get-richer effect.

## Rival explanations
- **Independent people responding to the same signal.** A good post or a strong earnings report draws everyone at once. Scores and prices rise together without anyone reacting to anyone. Random assignment rules this out in the experiments, not in observational cases.
- **Selection, not influence.** A high score moves an item up the page, so more people see it. The audience changes; nobody's opinion did.
- **Quality revealed over time.** Early success may mark real merit that later actors also detect for themselves.

## Real example
Reddit, as studied in [[glenski-2017-rating-effects-reddit]]. Researchers gave live posts and comments one random vote and compared them with untreated controls. Posts given an upvote were 24.6% more likely to reach a rating of 2,000 or more.

## How to use it
- Analysis: name what is visible, who reacts to it, with what sign, and what the brake is.
- Markets: positive loops, such as trend-following or forced selling, raise the probability of large swings. They do not give timing or direction. [[delong-1990-positive-feedback-trading]] warns that informed money can feed the loop. See [[limits-to-arbitrage]] and [[liquidity-cascades]].
- Marketing and sales: real early traction, shown truthfully, is worth more than the same traction later. The first visible signal matters most, and extra pushes add little. Never seed fake votes, reviews or counts.
- Platform design: the ranking rule sets the loop gain. See [[engagement-ranking]].

## How it fails or backfires
- Hindsight. Any large outcome can be retold as a loop. Without a control group the story is untested.
- Assuming the loop runs forever. Diminishing returns and self-correction are the normal case.
- Manufactured signals are fraud, and negative pushes can stick as hard as positive ones.

## Diagnostic questions
1. What outcome is visible to later actors, and how fast is it updated?
2. Does a rise make the next rise more likely or less likely?
3. Was there an early push that could have gone the other way?
4. What is the brake, and has it engaged yet?
5. Would the same pattern appear if everyone had reacted alone to one common signal?
