---
id: detect-synthetic-consensus
type: playbook
title: "Detect synthetic consensus"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: three sentences added in When to use. Compared with the card synthetic-consensus, Evidence (the coordinated AI comment experiment: private agreement moved, perceived majority not measured, share of fake accounts not varied, one sitting; the human-written planted comments: perceived share moved in one online session, ten commenters in every thread) and with frontier/review.md section 6, Unknown, first bullet. Both notes are verified true (go-2026-coordinated-llm-comments awaits its sign-off record). No number added; grade stays hypothesis; the no-field-attack line stays; nothing promoted. Two notes for the reader, no change asked: the rise in the perceived share is measured against opposing threads, with no cell without comments; review section 6, Suspected, also holds bot-minority convention games that did vary the number of bots, and the sentence on not varying the number is scoped to the two experiments named. Rule 6: detection and defence only, no guidance on producing fake support, no account holder named. validate.py: no grade-label warning. wording_check --offline --cross --paths mind/playbooks: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "All 9 grades beside links opened and matched (synthetic-consensus hypothesis, untrustworthy-source-volume-is-concentrated solid, mass-persuasion-is-easy dead, the rest contested). The card's statement that no measured swarm attack is documented is carried over."
    - "Fixed: the concentration claim was applied to post volume in general; it now carries the claim's own scope."
    - "Detection and defence only: no guidance on producing fake support, and the checks forbid naming account holders. The four-family rule is labelled a working rule, not a finding. No number beyond the count of signal families. Six sections present with content; steps are concrete and ordered. No buy or sell instruction."
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'Card synthetic-consensus (Evidence, Best counter-evidence); frontier/review.md section 6.'
  changes:
  - 'frontier: When to use, three sentences added on the two partial single-session experiments the card and the frontier review record, with their limits. No number added. The hypothesis grade and the no-field-attack line stay.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Detect synthetic consensus

## When to use

Use this when a view, a product or a cause appears to have broad support and you need to know whether that support comes from many independent people or from a few actors made to look like many.

This playbook is for detection and defence only. Producing fake support is out of scope under [[08-ethics-line]].

The card [[synthetic-consensus]] is a `hypothesis`. No measured AI swarm attack is documented in its sources. The nearest tests are two experiments, each run in one sitting. In one, planted comments written by people raised readers' estimate of how many others agreed. In the other, coordinated AI comments moved private agreement. Neither was an attack in the field, and neither varied the number of fake accounts. Older human-run operations lower the prior: the ledger claim [[troll-farms-shift-opinion]] is `contested` and sits near the bottom of that grade.

## Inputs needed

- The raw items: posts, reviews or comments, with timestamps and account identifiers.
- Account metadata: creation date, activity history, stated location.
- A baseline: what organic activity on a comparable topic looks like in the same venue.
- Any known external trigger: a news event, a broadcast, a price move.

## Steps

1. **State the claim of consensus precisely.** Who agrees, on what, where, since when?
2. **Ask whether the venue is vulnerable.** The hypothesis needs a place where people judge opinion by counting visible voices, with weak identity checks. Counting voices is [[social-proof]] (`contested`).
3. **Ask what independence would look like.** Independent people differ in wording, timing, history and ties.
4. **Check for a common signal first.** Did a news event, a celebrity post or a broadcast hit just before the surge? Independent people responding to the same signal produce a real, fast, similar-looking wave.
5. **Check for selection.** A venue may simply attract people who agree. See [[homophily]] (`contested`). Agreement inside a sorted venue is not evidence of fabrication.
6. **Examine timing.** Look for machine-regular bursts, activity that ignores the sleep cycle of the stated location, and synchronised starts and stops.
7. **Examine accounts.** Look for batches created close together, thin or absent history before the topic, and sudden switches of topic or language.
8. **Examine text.** Look for identical or near-identical phrasing, the same unusual errors, the same links, and template structure with swapped words. Fluent, varied text does not clear a set of accounts: [[ai-persuasion]] (`contested`) describes models that produce many relevant arguments fast.
9. **Examine the network.** Do the accounts mostly amplify each other? Do they sit in a dense isolated cluster?
10. **Compare with the baseline.** Run the same four checks on an organic event in the same venue. Real groups also coordinate and repeat slogans. See [[fandoms]] and [[pile-ons]], both `contested`.
11. **Allow for concentration.** A few very active real accounts can produce most of the volume. The ledger claim [[untrustworthy-source-volume-is-concentrated]] is `solid` for one case only: exposure to listed untrustworthy sources in United States platform data. Volume in other venues may be skewed too, but that is not graded. Heavy skew alone is not proof of fakes.
12. **Check outside the venue.** Does the apparent support show up in independent places: surveys, sales, attendance, other platforms?
13. **Follow the benefit.** Who gains from the appearance of agreement?
14. **Grade your conclusion.** Choose one: organic, organic but amplified, coordinated by real people, likely automated, cannot tell. State a probability, not a verdict. Use [[05-forecasting-protocol]].
15. **Judge presence and effect separately.** Fake support that exists has not necessarily moved anyone. The ledger grades [[mass-persuasion-is-easy]] as `dead`.
16. **Record what would change your mind.**

## Checks

- Working rule, not an evidence finding: most of the four signal families (timing, accounts, text, network) point the same way before you call it synthetic.
- The same tests, run on the baseline event, do not flag it.
- A common external signal has been searched for and its timestamp compared with the surge.
- The conclusion carries a probability and a named alternative.
- No individual account holder is named or accused. Report patterns, not persons.

## Common errors

- **Calling disagreement fake.** "They are all bots" is the cheapest way to dismiss real opponents.
- **Mistaking genuine coordination for fabrication.** Coordination by real, disclosed supporters is not synthetic consensus.
- **Ignoring the common-signal rival.** See [[04-rival-explanations]].
- **Trusting one detector.** Use several signal families.
- **Assuming it worked.** Presence and effect are separate questions.

## Worked example

Illustrative case, not data.

A small kitchen-appliance brand shows a sudden run of top-rated reviews on a retail site. Is the praise real?

Step 2: a review page is a venue where people count voices. Step 4: was there a trigger? A search finds no press coverage, no sale and no creator video in the days before. The common-signal rival has no support so far.

Step 6: the reviews arrive in a tight block, after a long sparse period. Step 7: many reviewing accounts have no earlier reviews, or earlier reviews only of unrelated products from one seller. Step 8: several reviews share an odd phrase and the same sentence order.

Step 10: a comparable product that did get a creator video shows a similar burst, but its reviewers have varied histories and varied wording. Step 12: the product's rating on a second, unrelated site is middling.

Conclusion: three signal families agree, the baseline does not trip them, and outside evidence does not match. The analyst writes "likely coordinated and inauthentic", with high but not full confidence. The stated alternative: a real promotion to an existing customer list. Step 15: the write-up claims presence only. Whether the reviews moved sales is not known. It names no reviewer.
