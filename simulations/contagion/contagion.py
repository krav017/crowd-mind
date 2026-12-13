"""Simple versus complex contagion on a rewired ring, after Centola and Macy.

Agents sit on a ring. Each is tied to its k nearest agents. A fraction of the
ties is then moved to random partners (Watts-Strogatz style). A small connected
neighbourhood starts active. Active agents stay active.

Rule for an inactive agent in each round:
- it has at least m active neighbours: it adopts with probability beta;
- it has at least one but fewer than m: it adopts with probability below;
- it has none: it does not adopt.

m = 1 is simple contagion (a virus, a piece of news).
m = 2 or more is complex contagion (a costly or risky behaviour).

No network calls. Only numpy and the standard library.

Examples:
    python3 simulations/contagion/contagion.py --seed 1 --m 1 --rewire 0.1
    python3 simulations/contagion/contagion.py --seed 1 --m 2 --rewire 0.1
    python3 simulations/contagion/contagion.py --seed 1 --demo sweep
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass

import numpy as np

SWEEP_REWIRE = (0.0, 0.001, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0)


@dataclass
class Result:
    """Outcome of one run."""

    n: int                 # number of agents
    seed_count: int        # agents active at round 0
    final_count: int       # agents active at the end
    history: list[int]     # agents active after each round, starting at round 0
    converged: bool        # False only if max_steps was hit first

    @property
    def final_share(self) -> float:
        return self.final_count / self.n if self.n else 0.0

    @property
    def steps(self) -> int:
        """Rounds up to the last round in which somebody adopted."""
        return len(self.history) - 1


# --------------------------------------------------------------------------
# Network
# --------------------------------------------------------------------------

def ring_lattice(n, k, rewire=0.0, seed=0):
    """Return the ties of a rewired ring as an array of pairs, shape (ties, 2).

    Each agent starts tied to its k nearest agents, k / 2 on each side. Each
    tie (i, i + j) is then, with probability `rewire`, replaced by a tie from
    i to a random agent. Self-ties and duplicate ties are never made, so the
    number of ties stays n * k / 2.
    """
    if n < 0:
        raise ValueError("n must not be negative")
    if k < 0 or k % 2:
        raise ValueError("k must be even and not negative")
    if n and k >= n:
        raise ValueError("k must be smaller than n")
    if not 0.0 <= rewire <= 1.0:
        raise ValueError("rewire must be between 0 and 1")
    rng = np.random.default_rng(seed)
    ties = {(min(i, (i + j) % n), max(i, (i + j) % n))
            for i in range(n) for j in range(1, k // 2 + 1)}
    if rewire > 0:
        for j in range(1, k // 2 + 1):
            for i in range(n):
                if rng.random() >= rewire:
                    continue
                old = (min(i, (i + j) % n), max(i, (i + j) % n))
                for _ in range(100):  # look for a free partner
                    new_partner = int(rng.integers(n))
                    new = (min(i, new_partner), max(i, new_partner))
                    if new_partner != i and new not in ties:
                        ties.discard(old)
                        ties.add(new)
                        break
    return np.array(sorted(ties), dtype=int).reshape(-1, 2)


def neighbours(n, edges):
    """Return a list: neighbours[i] is the sorted list of agents tied to i."""
    out = [[] for _ in range(n)]
    for a, b in edges:
        out[int(a)].append(int(b))
        out[int(b)].append(int(a))
    return [sorted(x) for x in out]


def clustering(n, edges):
    """Mean share of an agent's neighbour pairs that are tied to each other."""
    nb = [set(x) for x in neighbours(n, edges)]
    total = 0.0
    for i in range(n):
        d = len(nb[i])
        if d < 2:
            continue
        links = sum(len(nb[a] & nb[i]) for a in nb[i]) / 2
        total += links / (d * (d - 1) / 2)
    return total / n if n else 0.0


def seed_neighbourhood(n, edges, focal=0):
    """Return the focal agent plus all its neighbours: a small connected seed."""
    if n == 0:
        return []
    return sorted([focal] + neighbours(n, edges)[focal])


# --------------------------------------------------------------------------
# Contagion
# --------------------------------------------------------------------------

def run(n, edges, seeds, m=2, beta=1.0, below=0.0, seed=0, max_steps=10_000):
    """Spread from `seeds` until nobody else can adopt. Return a Result.

    m      active neighbours needed (1 = simple, 2 or more = complex)
    beta   chance per round of adopting once m active neighbours are present
    below  chance per round of adopting with 1 to m - 1 active neighbours
    """
    if m < 1:
        raise ValueError("m must be at least 1")
    if not 0.0 <= beta <= 1.0 or not 0.0 <= below <= 1.0:
        raise ValueError("beta and below must be between 0 and 1")
    rng = np.random.default_rng(seed)
    edges = np.asarray(edges, dtype=int).reshape(-1, 2)
    src = np.concatenate([edges[:, 0], edges[:, 1]])
    dst = np.concatenate([edges[:, 1], edges[:, 0]])
    active = np.zeros(n, dtype=bool)
    active[list(seeds)] = True
    seed_count = int(active.sum())
    history = [seed_count]
    count = seed_count
    converged = False
    for _ in range(max_steps):
        # how many active neighbours each agent has
        exposure = np.bincount(src[active[dst]], minlength=n)
        chance = np.where(exposure >= m, beta, np.where(exposure >= 1, below, 0.0))
        chance[active] = 0.0
        if not chance.any():
            converged = True  # nobody left who could still adopt
            break
        active |= rng.random(n) < chance
        count = int(active.sum())
        history.append(count)
    # drop trailing rounds in which nobody adopted
    while len(history) > 1 and history[-1] == history[-2]:
        history.pop()
    return Result(n, seed_count, count, history, converged)


def run_once(n=1000, k=8, rewire=0.0, m=2, beta=1.0, below=0.0, seed=0, max_steps=10_000):
    """Build one network, seed agent 0 and its neighbours, and run."""
    edges = ring_lattice(n, k, rewire, seed)
    seeds = seed_neighbourhood(n, edges, focal=0)
    return run(n, edges, seeds, m, beta, below, seed + 1_000_003, max_steps)


def sweep(m, rewire_values=SWEEP_REWIRE, runs=20, n=1000, k=8, beta=1.0, below=0.0,
          seed=1, full=0.9):
    """Run `runs` networks per rewiring value. Return one dict per value.

    mean_share   mean final adoption share
    full_runs    runs that ended with at least `full` of the agents active
    mean_rounds  mean rounds to the final state, over the full runs only
                 (None when no run was full)
    """
    rows = []
    for p in rewire_values:
        results = [run_once(n, k, p, m, beta, below, seed + r) for r in range(runs)]
        done = [r.steps for r in results if r.final_share >= full]
        rows.append({
            "rewire": p,
            "mean_share": float(np.mean([r.final_share for r in results])),
            "full_runs": len(done),
            "runs": runs,
            "mean_rounds": float(np.mean(done)) if done else None,
        })
    return rows


# --------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------

def _fmt_rounds(x):
    return f"{x:7.1f}" if x is not None else "      -"


def print_sweep(args):
    simple = sweep(1, runs=args.runs, n=args.n, k=args.k, beta=args.beta, seed=args.seed)
    complex_ = sweep(args.m, runs=args.runs, n=args.n, k=args.k, beta=args.beta,
                     below=args.below, seed=args.seed)
    print(f"n={args.n} k={args.k} beta={args.beta} below={args.below} "
          f"runs={args.runs} per row, seeds {args.seed}..{args.seed + args.runs - 1}")
    print(f"         simple (m=1)               complex (m={args.m})")
    print(" rewire  share  full  rounds        share  full  rounds")
    for s, c in zip(simple, complex_):
        print(f"{s['rewire']:7.3f} {s['mean_share']:6.3f} {s['full_runs']:2d}/{s['runs']:<2d} "
              f"{_fmt_rounds(s['mean_rounds'])}       {c['mean_share']:6.3f} "
              f"{c['full_runs']:2d}/{c['runs']:<2d} {_fmt_rounds(c['mean_rounds'])}")
    print("share = mean final adoption share; full = runs that reached 90% or more;")
    print("rounds = mean rounds to the final state in the full runs")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Simple versus complex contagion on a rewired ring.")
    ap.add_argument("--seed", type=int, default=1, help="random seed for rewiring and adoption")
    ap.add_argument("--n", type=int, default=1000, help="number of agents")
    ap.add_argument("--k", type=int, default=8, help="neighbours per agent on the ring, even")
    ap.add_argument("--rewire", type=float, default=0.0, help="probability that a tie is rewired")
    ap.add_argument("--m", type=int, default=2, help="active neighbours needed to adopt")
    ap.add_argument("--beta", type=float, default=1.0, help="chance per round once m is met")
    ap.add_argument("--below", type=float, default=0.0,
                    help="chance per round with 1 to m-1 active neighbours")
    ap.add_argument("--runs", type=int, default=20, help="networks per row in the sweep")
    ap.add_argument("--demo", choices=["sweep"], help="print the documented result")
    args = ap.parse_args(argv)

    if args.demo == "sweep":
        print_sweep(args)
        return
    edges = ring_lattice(args.n, args.k, args.rewire, args.seed)
    r = run_once(args.n, args.k, args.rewire, args.m, args.beta, args.below, args.seed)
    kind = "simple" if args.m == 1 else "complex"
    print(f"n={args.n} k={args.k} rewire={args.rewire} m={args.m} ({kind}) "
          f"beta={args.beta} below={args.below} seed={args.seed}")
    print(f"clustering={clustering(args.n, edges):.3f} seeds={r.seed_count} "
          f"final_count={r.final_count} final_share={r.final_share:.4f} rounds={r.steps}")


if __name__ == "__main__":
    main()
