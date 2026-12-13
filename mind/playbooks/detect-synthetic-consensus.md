---
id: detect-synthetic-consensus
type: playbook
title: "Detect synthetic consensus"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Detect synthetic consensus

## When to use

Use this when a view, a product or a cause appears to have broad support and you need to know whether that support comes from many independent people or from a few actors made to look like many. Examples: a wave of similar reviews, a hashtag that trends overnight.

This playbook is for detection and defence only. Producing fake support is out of scope under [[08-ethics-line]].

The claim that machine-generated accounts now manufacture consensus at scale is a `hypothesis`: plausible, recent and not yet tested directly. Treat any single case as open until the checks below are done.

## Inputs needed

- The raw items: posts, reviews or comments, with timestamps and account identifiers.
- Account metadata: creation date, activity history, stated location.
- A baseline: what organic activity on a comparable topic looks like in the same venue.
- Any known external trigger: a news event, a broadcast, a price move.

## Steps

1. **State the claim of consensus precisely.** Who agrees, on what, where, since when?
2. **Ask what independence would look like.** Independent people differ in wording, timing, history and ties.
3. **Check for a common signal first.** Did a news event, a celebrity post or a broadcast hit just before the surge? Independent people responding to the same signal produce a real, fast, similar-looking wave.
4. **Examine timing.** Look for machine-regular bursts, activity that ignores the sleep cycle of the stated location, and synchronised starts and stops.
5. **Examine accounts.** Look for batches created close together, thin or absent history before the topic, and sudden switches of topic or language.
6. **Examine text.** Look for identical or near-identical phrasing, the same unusual errors, the same links, and template structure with swapped words.
7. **Examine the network.** Do the accounts mostly amplify each other? Do they sit in a dense isolated cluster?
8. **Compare with the baseline.** Run the same four checks on an organic event in the same venue. Real fan groups and real activists also coordinate and repeat slogans.
9. **Check outside the venue.** Does the apparent support show up in independent places: surveys, sales, attendance, other platforms?
10. **Follow the benefit and the cost.** Who gains from the appearance of agreement?
11. **Grade your conclusion.** Choose one: organic, organic but amplified, coordinated by real people, likely automated, cannot tell. State a probability, not a verdict. Use [[05-forecasting-protocol]].
12. **Record what would change your mind.**

## Checks

- At least three of the four signal families (timing, accounts, text, network) point the same way before you call it synthetic. One family alone is weak.
- The same tests, run on the baseline event, do not flag it.
- A common external signal has been searched for and its timestamp compared with the surge.
- The conclusion carries a probability and a named alternative.
- No individual account holder is named or accused in the write-up. Report patterns, not persons.

## Common errors

- **Calling disagreement fake.** "They are all bots" is the cheapest way to dismiss real opponents.
- **Mistaking genuine coordination for fabrication.** Real communities share templates and post together. Coordination by real, disclosed supporters is not synthetic consensus.
- **Ignoring the common-signal rival.** See [[04-rival-explanations]].
- **Trusting one detector.** Automated bot scores misclassify real accounts, especially new, very active or non-native-language users.
- **Forgetting selection.** A venue may simply attract people who agree.
- **Assuming it worked.** Fake support that exists has not necessarily persuaded anyone. Presence and effect are separate questions.

## Worked example

Illustrative case. No figures here are data.

A small kitchen-appliance brand shows a sudden run of top-rated reviews on a retail site. Is the praise real?

Step 3: was there a trigger? A search finds no press coverage, no sale and no creator video in the days before. The common-signal rival has no support, though a missed trigger remains possible.

Step 4: the reviews arrive in a tight block within a few days, after months of sparse activity. Step 5: many reviewing accounts have no earlier reviews, or earlier reviews only of unrelated products from one seller. Step 6: several reviews share an odd phrase and the same sentence order.

Step 8: a comparable product that did get a creator video shows a similar burst, but its reviewers have varied histories and varied wording. Step 9: the product's rating on a second, unrelated site is middling.

Conclusion: three signal families agree, the baseline does not trip them, and outside evidence does not match. The analyst writes "likely coordinated and inauthentic", with high but not full confidence. The stated alternative: a real promotion to an existing customer list. Proof of one with matching dates would change the call.

The write-up describes the review pattern. It names no reviewer.
