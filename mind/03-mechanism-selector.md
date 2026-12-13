---
id: 03-mechanism-selector
type: note
title: "Mechanism selector"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Mechanism selector

Version 1. This file turns eight observable features into candidate mechanisms. It serves step 3 of [[01-reasoning-protocol]]. Mechanisms are named in plain text until the model cards exist. Empirical claims carry their seed ledger grade in backticks.

The selector proposes candidates. It does not confirm them. Every candidate must pass the step 4 check and face the rivals in [[04-rival-explanations]].

## How to use it

1. Score each of the eight features as high, low or unknown, using [[02-diagnostic-questions]]. The features are ambiguity, visibility of others' choices, identity salience, cost of the behaviour, network clustering, speed, forced actors and algorithmic mediation.
2. Walk the tree below. Collect every candidate you reach.
3. Use the lookup table to see what else must be true for each one.
4. Keep three to five candidates. Always carry common signal as a standing rival.

## Decision tree

**1. Ambiguity**

- If ambiguity is high:
  - and others' choices are visible in sequence, then consider an **information cascade** (`solid` in theory and the lab, and fragile).
  - and others' choices are visible but not ordered, then consider **informational social influence**: people use others as evidence (`solid`).
  - and no one acts while each waits for a cue, then consider **pluralistic ignorance** and **diffusion of responsibility**. "Bystanders do nothing" is `contested` in the field.
  - and others' choices are not visible, then favour **common signal**.
- If ambiguity is low and people still follow a unanimous group, then consider **normative conformity** (`solid`; most responses stay independent).

**2. Visibility of others' choices**

- If popularity counts are shown, then consider **cumulative advantage**: early leads grow (`solid`).
- If public acts are visible but private views are hidden, then consider **preference falsification**.
- If a small, consistent group is visibly committed to a new convention, then consider **tipping by a committed minority** (`solid` in experiments, open in the field).

**3. Identity salience**

- If a shared identity is active:
  - then consider **social identity and norm-following** (`solid`).
  - and an outgroup treats the whole crowd as hostile, then consider **escalation through perceived illegitimacy**.
  - and the event is an emergency, then consider **collective resilience** (`solid`), not mass panic.
  - and members are anonymous, then expect **stronger conformity to the local norm**, good or bad (`solid`). "Anonymity makes crowds antisocial" is `dead`.

**4. Cost of the behaviour**

- If cost is low, then consider **simple contagion**: one exposure can be enough.
- If cost is high:
  - then consider **complex contagion**: several contacts must reinforce (`solid`).
  - and people join at different levels of prior participation, then consider a **threshold model** of joining.
  - and adoption came without reinforcement, then suspect incentives or selection.

**5. Network clustering**

- If clustering is high and the behaviour is costly, then complex contagion is plausible.
- If clustering is high and views grow more uniform, then consider **echo-chamber reinforcement**. Its link to polarization is `contested`.
- If clustering is low and spread is wide, then consider simple contagion or **broadcast** from one large source.
- If similar people are linked, then raise the **homophily** rival before any contagion claim. Network contagion of traits such as obesity is `contested`.

**6. Speed**

- If the change took minutes to hours:
  - and it happened in a market, then consider **forced flows and liquidity cascades**.
  - and it happened online, then consider **broadcast** or **algorithmic amplification**.
  - and everyone moved at once, then favour **common signal**. Imitation needs time to pass from person to person.
- If the change took days to weeks, then consider contagion, cascades or thresholds.
- If the change took months to years, then consider **norm change** or, in markets, the build-up of a **mania**.

**7. Presence of forced actors**

- If some actors were compelled, by margin calls, redemptions or mandates, then consider **forced selling or buying**, **squeezes** and **liquidity spirals** before any sentiment story.
- If one actor's exit pushes others to exit, then consider a **run**.
- If actors are judged against peers, then consider **reputational herding**.
- If no one was forced, then sentiment and attention explanations stay open: **attention-driven buying** (`solid` for retail herds), **narrative spread** and **reflexivity**.

**8. Algorithmic mediation**

- If a ranking system chose exposure:
  - then consider **algorithmic amplification** of engaging content. Moral and outgroup-hostile content travels further (`solid`).
  - and the agreeing accounts may not be independent people, then consider **synthetic consensus** (`hypothesis` at scale).
- Shaped exposure is not changed belief. That step is `contested`.

## Lookup table

| Feature observed | Candidate mechanisms | What else must be true |
| --- | --- | --- |
| High ambiguity | Informational influence; information cascade; pluralistic ignorance | People with good private information follow less. Behaviour reverses when clear public information arrives. |
| Low ambiguity, unanimous group | Normative conformity | Conformity drops in private or when one ally dissents. |
| Others' choices visible, with counts | Cumulative advantage; cascade | Early random leads predict final rank. Hiding the counts flattens outcomes. |
| Public acts visible, private views hidden | Preference falsification; pluralistic ignorance | Anonymous surveys differ from public behaviour. Revealing true views shifts behaviour fast. |
| Identity salient | Social identity norms; collective resilience; escalation through perceived illegitimacy | Behaviour is selective and matches group norms. Targets are not random. Members describe events as "we". |
| High cost | Complex contagion; threshold joining | Adoption follows several adopting contacts, not one. Spread is clustered. |
| Low cost | Simple contagion; broadcast | One exposure is enough. Long ties carry the spread. |
| High clustering | Complex contagion; echo-chamber reinforcement; homophily (rival) | Adoption timing follows ties, after controlling for prior similarity. |
| Very high speed | Forced flows; broadcast; common signal | A dated trigger precedes the move. There is no person-to-person chain. |
| Forced actors present | Forced selling or buying; squeeze; run; liquidity spiral | Actors hit a known limit. The move ignores news. Part of it reverses when the forcing ends. |
| Algorithmic mediation | Algorithmic amplification; cumulative advantage; synthetic consensus | Reach changes when ranking changes. Chronological feeds show a different pattern. Account checks pass or fail. |

## Limits of this version

- Features interact. Collect candidates from every branch you reach.
- Several mechanisms can run at once. Rank them; do not hunt for one winner.
- The tree rests on seed grades and is rebuilt against verified cards at the next gate.
- Known selection errors are listed in [[07-failure-modes]].
