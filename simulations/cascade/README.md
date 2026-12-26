---
type: simulation
title: cascade
status: verified
author_agent: modeler
reviewer_agent: skeptic
reviewed_on: 2026-12-13
review_record: "PROGRESS.md gate 6 row (passed 2026-12-13: three simulations each with a reviewed surprising result) and the skeptic re-run of 2026-12-13 recorded in the robustness part of this README. No skeptic sign-off of the code and tests at `verified` was on record before 2026-12-26; that sign-off is in skeptic_signoff_p8."
last_checked: 2026-12-26
skeptic_signoff_p8: {date: 2026-12-26, checked: "Read cascade.py and test_cascade.py line by line. Ran python3 -m pytest simulations/cascade -q twice: 12 passed both times; every generator in the tests has a fixed seed. Model compared with the note bikhchandani-1992-informational-cascades and the card informational-cascades: sequential choice, private binary signal, actions seen and signals not, Bayes update, cascade when the action no longer depends on the signal; it matches. The coin-flip tie rule is attributed to the 1992 paper and the note does not hold it, so the open copy named in the note (http://www.dklevine.com/archive/refs41193.pdf) was fetched and read: section II.A, p. 996, states that an indifferent individual adopts or rejects with equal probability, and footnote 11 gives p(1-p) for no cascade after two, which the flip closed form in theory_wrong_cascade reproduces. Ran python3 simulations/cascade/cascade.py --seed 1 twice: outputs identical to each other and, by diff, to the output block in this README. Re-ran seeds 2, 3, 4 and 99, --seed 5 --p 0.6, and the seed 6 flip command: every number in the robustness notes reproduces. Limits section cites the lab record on both sides and matches the notes anderson-1997, weizsacker-2010, goeree-2007 and ziegelmeyer-2010; no grade label beside a link. Fix in place: the tie-rule attribution now carries its location.", verdict: minor}
---
# cascade: the informational cascade model

## Purpose

A small seeded model of the informational cascade of Bikhchandani, Hirshleifer and Welch ([[bikhchandani-1992-informational-cascades]]). It shows how a line of fully rational people can lock onto the wrong action on the evidence of two or three early choices, and how little it takes to break that lock.

It is the runnable companion to the card [[informational-cascades]]. Related cards: [[reputational-herding]] (a rival reason to copy) and [[wisdom-of-crowds]] (what a crowd can do when judgments stay independent).

## The model

- There are two actions, 0 and 1. One of them is correct. Each is equally likely at the start.
- `n` agents decide one after another, in a fixed order.
- Each agent gets one private signal. The signal points to the correct action with probability `p`.
- Each agent sees every earlier action. It never sees an earlier signal.

## The rule each agent follows

1. Work out the public belief: the odds that action 1 is correct, given only the earlier actions. The agent knows the rule the others used, so it knows which earlier actions revealed a signal and which did not.
2. Combine the public belief with the own signal by Bayes' rule.
3. Take the action that is more likely to be correct.
4. Tie-breaking. `--tie signal` (default): an indifferent agent follows its own signal. `--tie flip`: an indifferent agent tosses a fair coin, as in the specific model of the 1992 paper ([[bikhchandani-1992-informational-cascades]], section II.A, p. 996 of the open copy named in that note).

A cascade starts at the first agent who would take the same action whatever its signal says. From then on actions carry no news and the public belief stops moving.

With the default tie rule a cascade starts as soon as one action leads the other by two revealed signals. So the public belief inside a cascade is never worth more than two private signals, however long the line of copiers grows. At p = 0.55 that is a 0.3025 / 0.505 = 60% chance that the herd is right.

## Variants

- **Public signal.** One extra signal of chosen precision is shown to everyone just before agent `--at` moves.
- **Experts.** A few agents at positions `--at`, `--at`+1, ... get sharper signals. Everyone knows who they are and how sharp their signals are.
- **Under-follow.** Each agent multiplies the log-odds of its own signal by `own_weight` before combining. A weight of 1 is Bayesian. A weight above 1 means the agent trusts its own signal too much. Everyone knows that everyone does this. With weight 2 a cascade needs a lead of three signals, not two.

## Parameters

| flag | default | meaning |
|---|---|---|
| `--seed` | 1 | seed of the random generator |
| `--runs` | 10000 | number of independent sequences |
| `--agents` | 40 | agents per sequence |
| `--p` | 0.55 | precision of a private signal, from 0.5 up to but not including 1 |
| `--tie` | signal | tie-breaking rule: `signal` or `flip` |
| `--own-weight` | 1.0 | weight on the own signal in the main run |
| `--under-weight` | 2.0 | weight on the own signal in the under-follow variant |
| `--at` | 20 | agent position where the shock arrives |
| `--public-precision` | 0.70 | precision of the stronger public signal |
| `--expert-precision` | 0.70 | precision of an expert's signal |
| `--experts` | 3 | number of experts in the multi-expert row |

Function API in `cascade.py`: `simulate(rng, ...)` for one sequence, `summarize(seed, ...)` for cascade rates and timing, `fragility(seed, ...)` for the shock experiments, `theory_wrong_cascade(p, tie)` for the closed-form wrong-cascade rate.

## How to run

```
python3 simulations/cascade/cascade.py --seed 1
```

## How to test

```
python3 -m pytest simulations/cascade -q
```

12 tests, about 3 seconds. They cover determinism, the two-alike lock-in rule, cascade permanence without a shock, the p = 0.5 and p = 0.95 edge cases, agreement with the closed-form rate under both tie rules, the documented numbers below, both shock experiments, the under-follow variant, bad arguments and the command line.

## One surprising result

Command:

```
python3 simulations/cascade/cascade.py --seed 1
```

Output, copied from a real run:

```
cascade model: seed=1 runs=10000 agents=40 p=0.55 tie=signal own_weight=1.0
cascade formed:                 100.0%
  on the correct action:         59.2%
  on the wrong action:           40.8%
  wrong, theory (endless line):  40.1%
wrong cascade after 2 actions:   20.8%
wrong cascade after 4 actions:   30.9%
wrong cascade after 6 actions:   36.2%
median actions before lock-in:  2.0
mean actions before lock-in:    3.93
last agent correct:              59.2%

fragility: shock at agent 20, share of cascades broken (share that end in the opposite cascade)
shock                                 wrong cascades    correct cascades
none (control)                      0.0% (  0.0%)     0.0% (  0.0%)
public signal, precision 0.55      54.1% ( 18.1%)    44.9% (  7.7%)
public signal, precision 0.70      69.3% ( 69.3%)    30.8% ( 30.8%)
1 expert, precision 0.70           69.2% ( 69.2%)    30.8% ( 30.8%)
3 experts, precision 0.70          69.2% ( 63.5%)    30.8% ( 15.5%)

under-follow variant: own signal weighted x2.0
cascade formed:                  99.6%
  on the wrong action:           34.8%
wrong cascade after 4 actions:    8.8%
mean actions before lock-in:    8.68
last agent correct:              65.0%
```

What the numbers say:

- Every agent is rational and each signal is right 55% of the time. Still, 40.8% of the 10,000 runs end with all later agents on the wrong action.
- The lock is early. In 20.8% of runs the wrong cascade is in place after only two actions. In 30.9% it is in place after four. About half of all cascades, right or wrong, start after two actions. The printed median of 2.0 sits on a knife edge: see the robustness notes below.
- Forty agents do no better than two. The last agent is right 59.2% of the time. A majority vote over 40 independent signals of this quality would do much better, which is the contrast with [[wisdom-of-crowds]].
- Without a shock no cascade ever breaks (control row: 0.0%).
- One public signal that is no better than a private one (precision 0.55) reopens 54.1% of wrong cascades. Only 18.1% end on the correct action, because the reopened group often herds wrong again.
- One public signal of precision 0.70, or one known expert of that precision, flips 69% of wrong cascades straight to the correct action. The straight flip depends on p = 0.55: see the robustness notes below.
- The fragility cuts both ways. The same 0.70 signal breaks 30.8% of the correct cascades. A cascade is not a store of evidence. It gives way to whatever arrives next.
- Three experts in a row damage far fewer correct cascades (15.5% against 30.8%), because their signals add up. At these settings they also flip slightly fewer wrong cascades for good (63.5% against 69.2%). That second ordering reverses at other settings: see the robustness notes below.
- Agents who overweight their own signal lock in later (mean 8.68 actions against 3.93), herd wrong less often (34.8% against 40.8%) and leave the last agent better informed (65.0% against 59.2%). Each under-follower gives up some expected payoff, and the group learns more from it.

How robust this is (skeptic re-run, 2026-12-13):

- **Other seeds.** Same command with seeds 2, 3, 4 and 99: wrong cascades in 39.4% to 40.1% of runs, wrong cascade in place after two actions in 19.3% to 20.4%, after four in 29.1% to 30.3%. Seed 1 is the highest of the five, and all sit near the closed-form 40.1%. The weak public signal breaks 53.6% to 56.1% of wrong cascades, the 0.70 public signal 69.1% to 70.6%, and the control row is 0.0% every time. The under-follow variant gives 34.2% to 35.1% wrong cascades and a mean lock-in of 8.60 to 8.71 actions. The headline is not a seed artefact.
- **The median is fragile.** The exact chance that a cascade starts after two actions is 0.55^2 + 0.45^2 = 50.5%. The median therefore flips between 2.0 (seeds 1, 4, 99) and 4.0 (seeds 2, 3). Use the mean (3.93 to 4.00) or the share locked after two actions. Do not quote the median.
- **Other parameters.** With `--seed 5 --p 0.6`: 30.6% wrong cascades against 30.8% in theory. With `--seed 6 --p 0.65 --tie flip --agents 60 --at 30 --public-precision 0.8 --expert-precision 0.8`: 31.0% against 30.6%. Early lock-in, the 0.0% control and two-way fragility hold in both.
- **The straight flip is specific to p = 0.55.** A shock flips a cascade outright only when it outweighs the herd's two signals by more than one private signal. At p = 0.6 a 0.70 signal does not: it still breaks 69.8% of wrong cascades, but only 55.3% end correct, and the rest herd wrong again.
- **The expert ordering is specific to p = 0.55.** In both other settings three experts flip more wrong cascades for good than one expert does (59.7% against 55.1%, and 74.5% against 67.5%). Only the protection of correct cascades holds in all three settings.

Why it matters for reading real crowds:

- The length of a line says little. When people copy actions and cannot see reasons, ask how many independent signals stand behind the first few movers. The honest answer is often two or three.
- Unanimity that formed fast on weak private evidence is a warning sign, not proof.
- If a herd is informational, a modest credible public fact should move it. If a herd shrugs off such facts, look for another mechanism: [[reputational-herding]], conformity pressure or payoff links.
- A correction is not guaranteed to stick. A weak public fact reopens the question, and the group may settle on the same wrong action again.

## Limits

A simulation is an argument, not evidence. It shows what follows from the rules. It does not show that people follow the rules.

- The evidence on real behavior comes from the lab. Cascades do form there ([[anderson-1997-cascades-laboratory]]). But a pooled analysis finds that subjects follow others less often than would pay ([[weizsacker-2010-follow-others]]). See the claim [[lab-cascades-form-but-subjects-under-follow]].
- The under-follow weight of 2.0 is an illustration. It is not fitted to any data set. The variant also assumes that everyone knows about the overweighting, which is a strong assumption.
- The model says cascades are brittle. The lab record is mixed: [[goeree-2007-self-correcting-cascades]] sees cascades break and reform, while [[ziegelmeyer-2010-fragility-cascades]] finds long cascades sturdier than the theory predicts. The break rates above are model output, not measured rates.
- Actions are binary and signals are binary with one known precision. With richer actions or unbounded signal strength, less information gets stuck.
- There is no price. In markets a price that moves with each trade can stop this kind of herding. The model does not describe trading and gives no guidance on buying or selling.
- Order is fixed and everyone sees everyone before them. Real crowds have networks, partial views, and people who choose when to act.
- Everyone has the same payoff and no reason to please others. Reputation, conformity and payoff from matching others are left out.
- Experts are publicly known. An unknown expert would be read as an ordinary deviator and would move the group far less.
- "Broken" means that at some point after the shock an ordinary agent would again use its own signal or herd the other way. It does not mean the group ends up correct. Both rates are printed.

## File template

`README.md`, `cascade.py`, `test_cascade.py`.

Current count: 2
