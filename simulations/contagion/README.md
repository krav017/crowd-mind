---
type: simulation
title: contagion
status: verified
author_agent: modeler
reviewer_agent: skeptic
reviewed_on: 2026-12-13
review_record: "PROGRESS.md gate 6 row (passed 2026-12-13: three simulations each with a reviewed surprising result) and the skeptic re-run of 2026-12-13 recorded in the robustness part of this README. No skeptic sign-off of the code and tests at `verified` was on record before 2026-12-26; that sign-off is in skeptic_signoff_p8."
last_checked: 2026-12-26
skeptic_signoff_p8: {date: 2026-12-26, checked: "Read contagion.py and test_contagion.py line by line. Ran python3 -m pytest simulations/contagion -q twice: 19 passed both times; every network and run in the tests has a fixed seed. Update rule (adopt with at least m active neighbours on a ring rewired tie by tie; optional small chance below m) compared with the notes centola-2007-complex-contagions, watts-1998-small-world-networks and eckles-2024-long-ties, the card simple-versus-complex-contagion and the claim complex-contagion: it matches, and no number is attributed to a paper. Re-ran the four How-to-run commands and the three sweeps (Parts 1 to 3, seed 1): each output is identical to the block in this README. Re-ran the eight rows of the robustness table, --seed 101 --k 4 and --seed 202 --below 0.05: every number reproduces. Recomputed the 20 final counts at 50 percent rewiring (16 at 1000, four at 8 to 37) and the seed sizes. Grade label contested beside complex-contagion equals the claim grade. Limits section present. Four fixes in place: (1) the seed-size range 3 to 12 holds for Parts 1 to 3 only, the robustness runs reach 17, sentence scoped; (2) the 4.0 rounds figure holds at 1000 agents, the 3000-agent run took 4.5, sentence scoped; (3) the sentence on why the claim is contested named one of the two reasons the claim gives, second reason added; (4) a phrase credited the card committed-minorities with a dense, visible core that the card does not describe, replaced with what the card says. Also the Parameters table header now says command-line default and the differing function default is listed.", verdict: minor}
---
# contagion: simple versus complex contagion on a rewired ring

## Purpose

A small, seeded simulation of two kinds of spread on the same network, after Centola and Macy. A simple contagion needs one active contact. A complex contagion needs several. The model shows that random long ties help the first kind and can stop the second. Owned by the modeler.

Cards: [[simple-versus-complex-contagion]], [[small-world-networks]], [[clustering-and-weak-ties]], [[committed-minorities]], [[threshold-models]], [[agent-based-models]].
Sources: [[centola-2007-complex-contagions]], [[centola-2018-how-behavior-spreads]], [[centola-2010-online-network-experiment]], [[watts-1998-small-world-networks]], [[granovetter-1973-weak-ties]], [[eckles-2024-long-ties]].
Claim: [[complex-contagion]]. Its grade is **contested**. Read the section "The rival model" before using the result.

## The model

- There are `n` agents on a ring. Each is tied to its `k` nearest agents, `k / 2` on each side.
- Each tie is then moved to a random partner with probability `rewire`. This is the Watts-Strogatz recipe. The number of ties stays the same. At `rewire = 0` the network is fully clustered. At `rewire = 1` it is random.
- Agent 0 and all its neighbours start active. This is a small connected seed. On the unrewired ring with `k = 8` it holds 9 agents.
- Rule for an inactive agent in each round:
  - **it has at least `m` active neighbours: it adopts with probability `beta`;**
  - it has at least one but fewer than `m`: it adopts with probability `below` (0 by default);
  - it has none: it does not adopt.
- `m = 1` is simple contagion: a virus, a rumour, a piece of news. `m = 2` or more is complex contagion: an act that is costly or risky enough that one example is not enough.
- All agents update at the same time. Active agents stay active.
- The run stops when no inactive agent has any chance left to adopt.

The graph is built with numpy and plain Python. No networkx. No network calls.

## Parameters

| flag | function argument | meaning | command-line default |
|---|---|---|---|
| `--seed` | `seed` | random seed for rewiring and adoption | 1 |
| `--n` | `n` | number of agents | 1000 |
| `--k` | `k` | neighbours per agent on the ring, even | 8 |
| `--rewire` | `rewire` | probability that a tie is rewired | 0 |
| `--m` | `m` | active neighbours needed to adopt | 2 |
| `--beta` | `beta` | chance per round of adopting once `m` is met | 1.0 |
| `--below` | `below` | chance per round of adopting with 1 to `m - 1` active neighbours | 0.0 |
| `--runs` | `runs` | networks per row in the sweep | 20 |
| `--demo` | | `sweep`: print the documented result | none |

The defaults in the table are those of the command line. One function default differs: `ring_lattice`, `run` and `run_once` have `seed=0`. Pass the seed explicitly when calling the functions.

Function API in `contagion.py`:

- `ring_lattice(n, k, rewire, seed)` returns the ties as an array of pairs.
- `neighbours(n, edges)` and `clustering(n, edges)` describe the network.
- `seed_neighbourhood(n, edges, focal)` returns the focal agent and its neighbours.
- `run(n, edges, seeds, m, beta, below, seed)` returns a `Result` with `final_count`, `final_share`, `history`, `steps`, `converged`.
- `run_once(n, k, rewire, m, beta, below, seed)` builds one network, seeds it and runs it.
- `sweep(m, rewire_values, runs, ...)` returns mean share, count of full runs and mean rounds per rewiring value.

## How to run

```
python3 simulations/contagion/contagion.py --seed 1 --m 1 --rewire 0
python3 simulations/contagion/contagion.py --seed 1 --m 2 --rewire 0
python3 simulations/contagion/contagion.py --seed 1 --m 1 --rewire 1
python3 simulations/contagion/contagion.py --seed 1 --m 2 --rewire 1
```

These print:

```
n=1000 k=8 rewire=0.0 m=1 (simple) beta=1.0 below=0.0 seed=1
clustering=0.643 seeds=9 final_count=1000 final_share=1.0000 rounds=124
n=1000 k=8 rewire=0.0 m=2 (complex) beta=1.0 below=0.0 seed=1
clustering=0.643 seeds=9 final_count=1000 final_share=1.0000 rounds=165
n=1000 k=8 rewire=1.0 m=1 (simple) beta=1.0 below=0.0 seed=1
clustering=0.009 seeds=6 final_count=1000 final_share=1.0000 rounds=4
n=1000 k=8 rewire=1.0 m=2 (complex) beta=1.0 below=0.0 seed=1
clustering=0.009 seeds=6 final_count=6 final_share=0.0060 rounds=0
```

The seed is 6 agents at `rewire = 1` because rewiring changed how many neighbours agent 0 has.

## How to test

```
python3 -m pytest simulations/contagion -q
```

19 tests, all deterministic, about 1 second.

## One surprising result

The network that spreads a virus fastest spreads a costly behaviour worst.

### Part 1: the full sweep

```
python3 simulations/contagion/contagion.py --seed 1 --demo sweep
```

```
n=1000 k=8 beta=1.0 below=0.0 runs=20 per row, seeds 1..20
         simple (m=1)               complex (m=2)
 rewire  share  full  rounds        share  full  rounds
  0.000  1.000 20/20   124.0        1.000 20/20   165.0
  0.001  1.000 20/20    79.8        1.000 20/20   165.2
  0.010  1.000 20/20    20.2        1.000 20/20   157.4
  0.050  1.000 20/20     8.4        1.000 20/20    68.0
  0.100  1.000 20/20     6.5        1.000 20/20    34.7
  0.200  1.000 20/20     5.2        1.000 20/20    21.4
  0.500  1.000 20/20     4.0        0.804 16/20    15.9
  1.000  1.000 20/20     4.0        0.011  0/20       -
share = mean final adoption share; full = runs that reached 90% or more;
rounds = mean rounds to the final state in the full runs
```

Read the simple column first. Every added long tie helps. Rewiring 1% of ties cuts the time to reach everyone from 124 rounds to 20.2. The random network needs 4.0 rounds. This is the small-world effect of [[small-world-networks]].

Now the complex column. Three things happen.

- **Few long ties do nothing.** At 0.1% rewiring the simple contagion is already 36% faster (79.8 against 124 rounds). The complex contagion is no faster (165.2 against 165.0). A single long tie carries one exposure, and one is not enough.
- **A moderate share of long ties helps here too.** At 10% rewiring the complex contagion takes 34.7 rounds, not 165. With 8 neighbours and a need for only 2, enough random ties happen to land in pairs. The clustered ring still carries the behaviour everywhere.
- **Fully random ties stop it.** At 100% rewiring the simple contagion reaches all 1000 agents in 4.0 rounds. The complex contagion reaches a mean of 1.1% of agents, and 0 of 20 runs spread. At 50% rewiring, 4 of 20 runs fail.

### Part 2: a narrower ring, where long ties slow and then stop the spread

```
python3 simulations/contagion/contagion.py --seed 1 --demo sweep --k 4
```

```
n=1000 k=4 beta=1.0 below=0.0 runs=20 per row, seeds 1..20
         simple (m=1)               complex (m=2)
 rewire  share  full  rounds        share  full  rounds
  0.000  1.000 20/20   249.0        1.000 20/20   497.0
  0.001  1.000 20/20   191.5        0.902 17/20   685.4
  0.010  1.000 20/20    56.0        0.105  0/20       -
  0.050  1.000 20/20    19.6        0.021  0/20       -
  0.100  1.000 20/20    13.6        0.014  0/20       -
  0.200  1.000 20/20     9.8        0.007  0/20       -
  0.500  1.000 20/20     7.2        0.005  0/20       -
  1.000  1.000 20/20     6.8        0.005  0/20       -
share = mean final adoption share; full = runs that reached 90% or more;
rounds = mean rounds to the final state in the full runs
```

With 4 neighbours, an agent needs half of them. Now the two columns move in opposite directions from the first step. Rewiring 0.1% of ties, about 2 ties out of 2000, speeds the simple contagion from 249 to 191.5 rounds. The same change slows the complex contagion from 497 to 685.4 rounds in the runs that finish, and 3 of 20 runs do not finish. At 1% rewiring the simple contagion takes 56.0 rounds. The complex contagion stops at a mean share of 10.5%, and 0 of 20 runs spread.

The reason: on the ring, the behaviour moves as a front. Each agent at the front has two active neighbours behind it. Moving a tie away removes one of those two, and the front halts at that spot. The tie's new far end gives one exposure to a stranger, which does nothing.

So the result depends on the ratio of `m` to `k`. The share of contacts an agent needs matters more than the count. Compare the two tables: same `m = 2`, different `k`, and with 1000 agents the breaking point moves from about 50% rewiring to under 1%. The 50% figure is rough: see "How robust the result is".

### Part 3: the rival model

```
python3 simulations/contagion/contagion.py --seed 1 --demo sweep --below 0.05
```

```
n=1000 k=8 beta=1.0 below=0.05 runs=20 per row, seeds 1..20
         simple (m=1)               complex (m=2)
 rewire  share  full  rounds        share  full  rounds
  0.000  1.000 20/20   124.0        1.000 20/20   162.8
  0.001  1.000 20/20    79.8        1.000 20/20   123.0
  0.010  1.000 20/20    20.2        1.000 20/20    51.4
  0.050  1.000 20/20     8.4        1.000 20/20    25.0
  0.100  1.000 20/20     6.5        1.000 20/20    18.4
  0.200  1.000 20/20     5.2        1.000 20/20    12.8
  0.500  1.000 20/20     4.0        1.000 20/20     9.8
  1.000  1.000 20/20     4.0        1.000 20/20    10.2
share = mean final adoption share; full = runs that reached 90% or more;
rounds = mean rounds to the final state in the full runs
```

Here an agent with only one active neighbour adopts with a 5% chance per round. Nothing else changes. The stop is gone. The random network now spreads the behaviour to everyone in 10.2 rounds, against 162.8 on the ring. Long ties help again. This is the argument of [[eckles-2024-long-ties]], shown in this code. It is one reason the claim [[complex-contagion]] is graded contested: the whole result turns on whether real people ever adopt a costly act after one exposure, and that rate has not been measured well. The other reason given there is that only one experiment has compared clustered with random networks on people, and it has no replication.

### How robust the result is

Checked by the skeptic on 2026-12-13 with other seeds, sizes and thresholds. Each line is one `--demo sweep` run of 20 networks. Add the flags shown to the Part 1 command.

| flags | complex full runs at rewire 0.5 | complex full runs at rewire 1.0 | complex mean share at rewire 1.0 |
|---|---|---|---|
| `--seed 1` (Part 1) | 16/20 | 0/20 | 0.011 |
| `--seed 101` | 13/20 | 0/20 | 0.012 |
| `--seed 202` | 11/20 | 1/20 | 0.060 |
| `--seed 303` | 12/20 | 0/20 | 0.011 |
| `--seed 1 --k 12 --m 3` | 3/20 | 0/20 | 0.013 |
| `--seed 1 --n 3000` | 1/20 | 0/20 | 0.003 |
| `--seed 1 --n 500` | 16/20 | 8/20 | 0.417 |
| `--seed 1 --n 300` | 20/20 | 17/20 | 0.855 |

What holds:

- **Robust at 1000 agents or more.** With every seed tried at 1000 agents, the fully random network spread the simple contagion to everyone in 4.0 rounds and stopped the complex one in at least 19 of 20 runs. At 3000 agents (seed 1) the simple contagion took 4.5 rounds and the complex one stopped in 20 of 20 runs. The ring rows (124 and 165 rounds) are exact and do not depend on the seed.
- **Robust in Part 2.** `--seed 101 --k 4` gives 16/20 full runs and 696.4 rounds at 0.1% rewiring, and 0/20 at 1%. The slow-then-stop pattern is not a one-seed artefact.
- **Robust in Part 3.** `--seed 202 --below 0.05` gives 20/20 full runs at every rewiring value and 10.8 rounds on the random network.

What is fragile:

- **The stop depends on crowd size.** With 300 agents the random network spreads the complex contagion in 17 of 20 runs. With 500 agents it does so in 8 of 20. The seed neighbourhood is then a large enough share of a small crowd that random ties land in pairs by chance. The headline "random ties stop it" is a statement about large, sparse networks, not about small groups.
- **The 50% row is noise-bound.** The count of full runs at 50% rewiring ran from 11 to 16 of 20 across four seeds at 1000 agents, and fell to 1 of 20 at 3000 agents. Do not quote "16 of 20" or "about 50%" as a breaking point. It moves with the seed, with `n` and with `m / k`.
- **One run in 80 spread on the fully random network** at 1000 agents (seed 202). The stop is very likely, not certain.

### Why it matters for reading real crowds

- **Ask what one exposure does.** If one contact is enough, expect speed through weak, far ties as in [[clustering-and-weak-ties]]. If one is never enough, expect slow spread through dense groups. If one is enough sometimes, expect long ties to win. The answer is an empirical fact about the behaviour, not about the network.
- **Reach is not adoption.** A message can reach everyone in 4 rounds while the behaviour it asks for reaches 1%. Views, impressions and awareness measure the simple contagion.
- **Seed clusters, not scattered individuals.** A complex contagion needs its first adopters next to each other, so that their neighbours see two of them. The card [[committed-minorities]] covers a related case, a subgroup that never drops the new behaviour. It adds a limit: a cluster sealed off from the rest tips nobody.
- **Look at the share needed, not the count.** Needing 2 of 4 contacts is far more fragile than needing 2 of 8.
- **Expect all-or-nothing outcomes near the breaking point.** At 50% rewiring with `k = 8`, 16 runs reached everyone and 4 reached almost nobody. The mean of 80.4% describes no single run.

## Limits

A simulation is an argument, not evidence. It shows that these rules are enough to produce the pattern. It does not show that real crowds follow these rules. The evidence is graded in [[complex-contagion]] (contested) and on the card [[simple-versus-complex-contagion]]. Part 3 shows that one small change to the rule reverses the headline.

The model leaves out:

- **Different people.** Every agent has the same `m`. Real thresholds differ, as in [[threshold-models]].
- **Who the contact is.** Every active neighbour counts the same. A close friend and a stranger each add one.
- **Tie strength.** Real long ties tend to be weak and local ties strong. Here all ties are equal.
- **Leaving.** Agents never drop the behaviour and never recover.
- **Other channels.** There is no broadcast media and no exposure outside the network.
- **Real network shape.** A rewired ring has no hubs and no communities of unequal size. Rewiring also changes how many neighbours an agent has, so the seed size varies from 3 to 12 agents across the three documented sweeps (Parts 1 to 3) and from 3 to 17 once the robustness runs are counted.
- **Homophily.** Agents do not choose ties to people like them. In field data this can look like reinforcement.
- **Timing.** Updates happen in equal rounds. Rounds are not days.
- **Sample size and crowd size.** Each row is 20 networks of 1000 agents. Shares near the breaking point are noisy. With 300 agents the fully random network no longer stops the complex contagion (17 of 20 runs spread).

The numbers above are properties of this code with these settings. They are not estimates for any real crowd.

## File template

`README.md`, `contagion.py`, `test_contagion.py`.

Current count: 2
