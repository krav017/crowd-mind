---
type: simulation
title: threshold
status: verified
author_agent: modeler
reviewer_agent: skeptic
reviewed_on: 2026-12-13
review_record: "PROGRESS.md gate 6 row (passed 2026-12-13: three simulations each with a reviewed surprising result) and the skeptic re-run of 2026-12-13 recorded in the robustness part of this README. No skeptic sign-off of the code and tests at `verified` was on record before 2026-12-26; that sign-off is in skeptic_signoff_p8."
last_checked: 2026-12-26
skeptic_signoff_p8: {date: 2026-12-26, checked: "Read threshold.py and test_threshold.py line by line. Ran python3 -m pytest simulations/threshold -q twice: 17 passed both times; every random draw in the tests has a fixed seed. Update rule (join when the count or share already acting is at least the own threshold; neighbours only in the network view) compared with the notes granovetter-1978-threshold and watts-2002-global-cascades and the card threshold-models: it matches, and no number is attributed to either paper. Re-ran every command in this README (three How-to-run commands, --demo classic, --demo sweep, the three third-run commands) and recomputed the robustness lines (seeds 2 to 8 at n=10000, critical_sd at means 0.15, 0.20, 0.30, 0.40, tipping counts for seeds 1 to 20 at n=10000, 1000 and 100, network runs for seeds 2 to 8): every number reproduces. Limits section present; no grade label beside a link; no empirical claim made. Fix in place: the Parameters table gave command-line defaults under a function-argument column; header renamed and the three differing function defaults listed.", verdict: minor}
---
# threshold: Granovetter's threshold model

## Purpose

A small, seeded simulation of the threshold model of collective behaviour. It shows how the spread of thresholds across a crowd, and not the average attitude, decides whether an act spreads. Owned by the modeler.

Cards: [[threshold-models]], [[critical-mass]], [[schelling-tipping]], [[simple-versus-complex-contagion]], [[agent-based-models]].
Sources: [[granovetter-1978-threshold]], [[schelling-1978-micromotives]], [[watts-2002-global-cascades]].

## The model

- There are N agents. The choice is binary: act or do not act.
- Each agent has one number, its threshold.
- Rule: **an agent joins when the count (or share) of people already acting is at least its threshold.**
- An agent with a threshold of zero or less is an instigator. It acts in round 0 with nobody else acting.
- All agents update at the same time, round after round. Agents who joined stay in.
- The run stops when a round adds nobody. That state is the equilibrium.

Two views:

- **Global.** Every agent sees the whole crowd. Share means acting agents divided by N.
- **Network.** An agent sees only its neighbours. Share means acting neighbours divided by the agent's own number of neighbours. The network is a ring where each agent is tied to its `k` nearest agents. Each tie is then moved to a random partner with probability `rewire`. The graph is built with numpy and plain Python.

## Parameters

| flag | function argument | meaning | command-line default |
|---|---|---|---|
| `--seed` | `seed` | random seed for thresholds and rewiring | 1 |
| `--n` | `n` | crowd size | 1000 |
| `--dist` | `dist` | `uniform`, `normal`, `quantile` (normal with no sampling noise) or `custom` | `normal` |
| `--mode` | `mode` | `share` (0 to 1) or `count` (number of people) | `share` |
| `--mean`, `--sd` | `mean`, `sd` | centre and spread of normal thresholds | 0.25, 0.10 |
| `--low`, `--high` | `low`, `high` | range of uniform thresholds | 0, 1 |
| `--thresholds` | `values` | comma-separated list for `custom` | none |
| `--network` | `edges` | agents see neighbours only | off |
| `--k` | `k` | neighbours per agent on the ring, even | 10 |
| `--rewire` | `rewire` | probability that a tie is rewired | 0 |
| `--demo` | | `classic` or `sweep`: print a documented result | none |

The defaults in the table are those of the command line. Three function defaults differ: `make_thresholds` has `dist="uniform"` and `seed=0`, and `ring_lattice` has `k=4` and `seed=0`. Pass these arguments explicitly when calling the functions.

Function API in `threshold.py`:

- `make_thresholds(n, dist, seed, ...)` returns the thresholds.
- `ring_lattice(n, k, rewire, seed)` returns the ties as an array of pairs.
- `run(thresholds, mode, edges)` returns a `Result` with `final_count`, `final_share`, `history`, `steps`, `converged`.
- `normal_equilibrium(mean, sd)` gives the exact equilibrium share for an infinite crowd.
- `critical_sd(mean)` finds the spread at which the equilibrium jumps.
- `classic_example()` and `sd_sweep()` reproduce the results below.

## How to run

```
python3 simulations/threshold/threshold.py --seed 1 --n 1000 --dist normal --mean 0.25 --sd 0.10
python3 simulations/threshold/threshold.py --dist custom --mode count --thresholds 0,1,1,3
python3 simulations/threshold/threshold.py --seed 1 --n 1000 --sd 0.10 --network --k 10 --rewire 0.1
```

The first command prints:

```
n=1000 dist=normal mode=share view=global seed=1
instigators=7 final_count=10 final_share=0.0100 rounds=2
```

## How to test

```
python3 -m pytest simulations/threshold -q
```

17 tests, all deterministic, under 1 second.

## One surprising result

Two crowds that look the same end in opposite outcomes.

### Part 1: one person changes everything

```
python3 simulations/threshold/threshold.py --demo classic
```

```
Classic 100-person example (count thresholds)
crowd A thresholds 0,1,2,...,99 : 100 of 100 riot after 99 rounds
crowd B thresholds 0,2,2,...,99 : 1 of 100 riot after 0 rounds
mean threshold A = 49.50, B = 49.51
```

Crowd A has one person at each threshold from 0 to 99. The instigator acts, which triggers the person with threshold 1, then threshold 2, and so on until all 100 act. Crowd B is the same except that the person with threshold 1 has threshold 2. The instigator acts and nobody follows. The mean threshold differs by 0.01 person. The outcome differs by 99 people.

### Part 2: the outcome jumps as the spread crosses a critical value

```
python3 simulations/threshold/threshold.py --demo sweep
```

```
Normal thresholds, mean = 0.25, start from nobody acting
    sd  exact share    sampled share (n=10000, seed=1)
  0.05       0.0000                             0.0000
  0.08       0.0009                             0.0010
  0.10       0.0077                             0.0106
  0.11       0.0171                             0.0176
  0.12       0.0402                             0.0389
  0.13       1.0000                             1.0000
  0.14       1.0000                             1.0000
  0.20       0.9999                             0.9998
  0.30       0.9934                             0.9931
critical sd = 0.1222
exact share just below = 0.0470, just above = 1.0000
```

Thresholds are normal with a mean of 0.25: the average person joins when a quarter of the crowd is acting. Only the standard deviation changes. At 0.12 about 4% of the crowd acts. At 0.13 everyone acts. The jump sits at a standard deviation of 0.1222 in this model. A change of 0.002 around that value moves the outcome from 4.7% to 100%. Past the jump, more spread lowers the share a little, because a wide spread also creates people who never join.

The reason is geometric. The equilibrium is the first point where the cumulative curve of thresholds crosses the diagonal line "share acting = share willing". A narrow curve crosses early, near zero. As the curve widens, that early crossing moves up a little (from 0.0009 at 0.08 to 0.0402 at 0.12) and then vanishes. The next crossing is near the top.

How robust this is (skeptic re-run, 2026-12-13):

- **Other seeds.** With n=10000 and seeds 2 to 8, every run gives a sampled share between 0.0331 and 0.0424 at 0.12 and 1.0000 at 0.13. The jump is not a seed artefact in a large crowd.
- **Other means.** `critical_sd` gives 0.0638 for a mean of 0.15, 0.0914 for 0.20, 0.1567 for 0.30 and 0.2413 for 0.40. The exact share jumps from 0.0175, 0.0303, 0.0686 and 0.1361 to 1.0000, 1.0000, 1.0000 and 0.9928 across those values. The jump exists at every mean tried; its position moves.
- **Small crowds are fragile.** The sharp edge needs a large crowd. With seeds 1 to 20, the share of runs that end above 50% is: n=10000: 0, 0, 20, 20 of 20 at 0.11, 0.12, 0.13, 0.14; n=1000: 0, 3, 20, 20 of 20; n=100: 2, 5, 9, 16 of 20. In a crowd of 100 the outcome near the critical value depends mostly on the draw of thresholds, so the jump becomes a gradual rise in the chance of tipping.

### A third run: what agents can see matters as much as what they want

```
python3 simulations/threshold/threshold.py --seed 1 --n 1000 --dist normal --mean 0.25 --sd 0.10
python3 simulations/threshold/threshold.py --seed 1 --n 1000 --dist normal --mean 0.25 --sd 0.10 --network --k 10 --rewire 0
python3 simulations/threshold/threshold.py --seed 1 --n 1000 --dist normal --mean 0.25 --sd 0.10 --network --k 10 --rewire 1
```

```
n=1000 dist=normal mode=share view=global seed=1
instigators=7 final_count=10 final_share=0.0100 rounds=2
n=1000 dist=normal mode=share view=network k=10 rewire=0.0 seed=1
instigators=7 final_count=1000 final_share=1.0000 rounds=68
n=1000 dist=normal mode=share view=network k=10 rewire=1.0 seed=1
instigators=7 final_count=11 final_share=0.0110 rounds=2
```

The same 1000 thresholds give 10 actors when everyone sees the whole crowd, 1000 on a clustered ring, and 11 when the ties are random. On the ring, one instigator is 10% of each neighbour's view, and neighbours share neighbours, so local clusters can tip and then carry the act around the ring. The pattern holds for the other seeds tried: with seeds 2 to 8 and the same settings, the global view ends with 4 to 15 actors, the ring with 1000 every time (after 78 to 135 rounds), and random ties with 7 to 38. It was checked only at n=1000, k=10, mean 0.25 and sd 0.10. Treat it as an illustration of the mechanism in [[simple-versus-complex-contagion]], not as a general law.

### Why it matters for reading real crowds

- **Do not read attitudes from outcomes.** A riot does not prove an angrier crowd, and a quiet street does not prove a content one. Crowds A and B hold the same people but for one.
- **Averages are the wrong summary.** Surveys that report a mean level of support miss the part that decides the outcome: the low end of the distribution and any gap in it.
- **Expect poor point forecasts near the critical value.** Small measurement error in the spread flips the forecast from 4% to 100%. In a small crowd the draw of people alone can flip it. Give wide probability ranges for such events.
- **Look for the gap.** The useful question is "who moves after the first movers, and is anyone missing at that step?"
- **Ask what each person can see.** The same thresholds behave differently under a global view and a local view.

## Limits

A simulation is an argument, not evidence. It shows that a set of rules is enough to produce a pattern. It does not show that real crowds follow those rules. The evidence grade for the mechanism is on the card [[threshold-models]].

The model leaves out:

- **Where thresholds come from.** They are fixed inputs. Real thresholds shift with risk, police response, identity and what happened in the last hour.
- **Measurement.** Nobody can read a crowd's thresholds before the event. The model explains more easily than it predicts.
- **Leaving.** Agents never quit. Real participants tire, get arrested or go home.
- **Who is acting.** Every actor counts the same. A friend, a leader or an out-group member all add one.
- **Timing and space.** Updates happen in equal rounds. There is no geography beyond the ring.
- **Strategy.** Agents do not forecast what others will do. They react only to what has happened.
- **Noise.** There are no errors and no random joiners. The sweep starts from nobody acting, so it reports the lowest equilibrium only.
- **Real network shape.** A rewired ring has no hubs and no communities of unequal size.

The numbers above are properties of this code with these settings. They are not estimates for any real crowd.

## File template

`README.md`, `threshold.py`, `test_threshold.py`.

Current count: 2
