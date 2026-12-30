---
id: detect-synthetic-consensus
type: playbook
title: "Detect synthetic consensus"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "When to use: the coordination game is named as the experiment that varied the number of bots by design; the Twitter experiment is described with its fixed set of bots, exposure that came from who followed back, retweets as the outcome, and the limit that follows"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "git show 1230f89 read. The Twitter paragraph against the PLOS ONE full text opened today (10.1371/journal.pone.0184148): 39 bots, the other bots sought the same follower once one was followed, exposure counted from bots the user followed, retweeting as outcome, the distinct-source model fits better. Not assigned, and not called causal: right. The coordination-game sentences are unchanged. Agrees with hypothesis-synthetic-majority-perception and with the corrected synthetic-consensus card (hypothesis).", verdict: pass}
r6_p8: {date: 2026-12-27, changed: "When to use: the two one-sitting experiments are scoped to the belief steps and cited, with the missing no-comment group and the result that coordination added nothing on average; two held bot experiments that varied the number of bots or sources are added with their outcomes (a paid coordination game; sharing on Twitter), and the hypothesis file is linked for the full list. Step 8: two studies in which readers told AI text from human text at or near chance. Step 11: the solid claim is given its own scope (exposure, and on Twitter sharing, United States, 2016 and 2020), its contested parent is named, and the not-graded line carries its search. Common errors: the held test of bot-score cut-offs is added to the one-detector line. No grade label changed."}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7, every changed sentence. When to use against the notes lewandowsky-2019 (ten comments, ten invented names, no cell without comments), go-2026 (coordination no gain on average, no perceived-majority result, p. 42366), ye-2021 (12 seats; 2, 3 or 4 bots; 16 of 20; no rise; three switches did not last) and monsted-2017 (abstract re-fetched at OpenAlex), and against the card synthetic-consensus, frontier/review.md section 6 and synthesis section 8: no contradiction. Step 8 against jakesch-2023 (50 to 52%) and go-2026 (near chance without labels). Step 11 against the two concentration claims as they stand; the not-graded line tried by grep of ledger/claims for ten terms, holds. Common errors against rauchfleisch-2020 (0.76 cut-off, 15%, about 41%, about 80%, tool version and interface of 2019). M1 finding W48 with W49 cured and not over-corrected: the two-experiment line is scoped to the belief steps and both bot experiments follow. Leads: none names the file. All 9 grade labels equal today's grades. No-swarm line equals the card. Replication and critique of the six cited notes read; nothing held contradicts a sentence. validate.py 0 errors; wording_check --offline --cross 0 prose hits. Advisory, no change asked: the hypothesis file's list of near tests does not include monsted-2017, which this file and the card carry.", verdict: pass}
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: three sentences added in When to use. Compared with the card synthetic-consensus, Evidence (the coordinated AI comment experiment: private agreement moved, perceived majority not measured, share of fake accounts not varied, one sitting; the human-written planted comments: perceived share moved in one online session, ten commenters in every thread) and with frontier/review.md section 6, Unknown, first bullet. Both notes are verified true (go-2026-coordinated-llm-comments awaits its sign-off record). No number added; grade stays hypothesis; the no-field-attack line stays; nothing promoted. Two notes for the reader, no change asked: the rise in the perceived share is measured against opposing threads, with no cell without comments; review section 6, Suspected, also holds bot-minority convention games that did vary the number of bots, and the sentence on not varying the number is scoped to the two experiments named. Rule 6: detection and defence only, no guidance on producing fake support, no account holder named. validate.py: no grade-label warning. wording_check --offline --cross --paths mind/playbooks: 0 prose hits.", verdict: pass}
r6t_p8: {date: 2026-12-27, changed: "Common errors, Trusting one detector: the cut-off is given as the figure the paper tests (0.76 on a 0 to 1 score) and as one earlier study's choice, with the paper's point that other studies drew the line elsewhere; no figure for flagged people or missed bots changed"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read: one bullet in Common errors. PLOS full text opened 2026-12-28 UTC: the universal score runs between 0 and 1; Introduction gives 0.43 for one study, 0.76 for Keller and Klinger and .25 on the complete automation probability for a third; Results tests 0.76 with an assumed 15% bot share: precision 0.59 (41% people among the flagged), recall 0.2 (about 80% of bots missed); many studies use a high threshold, and 0.76 is nowhere called common. Each clause of the changed sentences matches, the 2019 limit stands, and the note says the same. Lead cured; no twin of the old wording left in this file (grep). Neighbours: no other line in the file leans on the cut-off; 9 grade labels unchanged, validator no label warning. Note for the reader, no change asked: the third study drew its line on a second score of the tool, which the note states. wording_check offline cross: 0 prose hits; own 7-word run test against the PLOS text: 0.", verdict: pass}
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

The card [[synthetic-consensus]] is a `hypothesis`. No measured AI swarm attack is documented in its sources. For the belief steps of its chain, the nearest tests are two experiments, each run in one sitting. In one, people wrote planted threads of ten comments under ten invented names. Readers put the share of others who agreed higher after a thread that backed the post than after one that opposed it. No group saw a post without comments ([[lewandowsky-2019-science-by-social-media]]). In the other, planted AI comments moved private agreement, and a coordinated campaign moved the average reader no more than uncoordinated AI comments did. It reports no result on the perceived majority ([[go-2026-coordinated-llm-comments]]). Neither was an attack in the field, and neither varied the number of fake accounts.

Two other held experiments bear on how many bots reach people, with outcomes other than belief. The first varied the number by design. In a paid coordination game with 12 seats, 2, 3 or 4 steadfast bots brought all regular players to the bots' choice at some round in 16 of 20 groups. The rate did not rise as bots were added, and some switches did not last ([[ye-2021-inertia-trend-seeking]]). The second let the number vary. In a field experiment on Twitter, 39 coordinated bots pushed the same hashtags. How many of them reached a given user was not assigned: it followed from which users had followed the bots back. A model in which retweeting depends on the number of distinct bots fitted the data better than a simple-contagion model ([[monsted-2017-twitter-bots]]; the bot count and the follow-back method are from the open PLOS ONE full text, Methods, opened 2026-12-30). That is a model fit on exposure the users partly chose, not a randomized dose. Neither measured what people believed or what they thought the majority believed. The near tests held so far, and the test still missing, are set out in [[hypothesis-synthetic-majority-perception]].

Older human-run operations lower the prior: the ledger claim [[troll-farms-shift-opinion]] is `contested` and sits near the bottom of that grade.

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
8. **Examine text.** Look for identical or near-identical phrasing, the same unusual errors, the same links, and template structure with swapped words. Fluent, varied text does not clear a set of accounts: [[ai-persuasion]] (`contested`) describes models that produce many relevant arguments fast. Reading alone is a weak test. In two studies by separate teams, people told AI-written text from human text at or near chance: short personal profiles in one, news comments without labels in the other ([[jakesch-2023-ai-language-heuristics]], [[go-2026-coordinated-llm-comments]]). In the first, readers judged one text at a time, with no account history, timing or network data to go on.
9. **Examine the network.** Do the accounts mostly amplify each other? Do they sit in a dense isolated cluster?
10. **Compare with the baseline.** Run the same four checks on an organic event in the same venue. Real groups also coordinate and repeat slogans. See [[fandoms]] and [[pile-ons]], both `contested`.
11. **Allow for concentration.** A few very active real accounts can produce most of the volume. The ledger claim [[untrustworthy-source-volume-is-concentrated]] is `solid` for one case only: in United States data from 2016 and 2020, a minority of users accounted for most exposure to listed untrustworthy sources, and on Twitter for most sharing of them. Its wider parent, [[fake-news-exposure-is-concentrated]], is `contested`. Volume in other venues, such as review pages, may be skewed too, but no ledger claim grades that (searched: ledger claims for concentrat, skew, small share and most active, 2026-12-27). Heavy skew alone is not proof of fakes.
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
- **Trusting one detector.** Use several signal families. A bot score is not a count. In one team's test of a widely used Twitter bot detector, with the line drawn at 0.76 on the tool's 0 to 1 score and bots at 15% of accounts, about 41% of the accounts flagged would be people and about 80% of the real bots would be missed ([[rauchfleisch-2020-bot-detection-false-positives]]). That line was one earlier study's choice. The paper names two other studies that drew it elsewhere, so a bot count also depends on a cut-off each team picks for itself. That version of the tool and the platform interface it used no longer exist, so the figures describe 2019.
- **Assuming it worked.** Presence and effect are separate questions.

## Worked example

Illustrative case, not data.

A small kitchen-appliance brand shows a sudden run of top-rated reviews on a retail site. Is the praise real?

Step 2: a review page is a venue where people count voices. Step 4: was there a trigger? A search finds no press coverage, no sale and no creator video in the days before. The common-signal rival has no support so far.

Step 6: the reviews arrive in a tight block, after a long sparse period. Step 7: many reviewing accounts have no earlier reviews, or earlier reviews only of unrelated products from one seller. Step 8: several reviews share an odd phrase and the same sentence order.

Step 10: a comparable product that did get a creator video shows a similar burst, but its reviewers have varied histories and varied wording. Step 12: the product's rating on a second, unrelated site is middling.

Conclusion: three signal families agree, the baseline does not trip them, and outside evidence does not match. The analyst writes "likely coordinated and inauthentic", with high but not full confidence. The stated alternative: a real promotion to an existing customer list. Step 15: the write-up claims presence only. Whether the reviews moved sales is not known. It names no reviewer.
