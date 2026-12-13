"""Granovetter's threshold model of collective behaviour.

Each agent has a personal threshold. The agent joins once the number (or the
share) of people already acting meets that threshold. Agents who joined stay in.

Two views are supported:

- global: every agent sees the whole crowd;
- network: an agent sees only its neighbours on a ring lattice with rewiring.

No network calls. Only numpy and the standard library.

Examples:
    python3 simulations/threshold/threshold.py --demo classic
    python3 simulations/threshold/threshold.py --demo sweep
    python3 simulations/threshold/threshold.py --seed 1 --n 1000 --dist normal --mean 0.25 --sd 0.10
"""
from __future__ import annotations

import argparse
import math
from dataclasses import dataclass

import numpy as np


@dataclass
class Result:
    """Outcome of one run."""

    n: int                 # crowd size
    final_count: int       # agents acting at equilibrium
    history: list[int]     # agents acting after each round, starting at round 0
    converged: bool        # False only if max_steps was hit first

    @property
    def final_share(self) -> float:
        return self.final_count / self.n if self.n else 0.0

    @property
    def steps(self) -> int:
        """Rounds in which somebody new joined."""
        return len(self.history) - 1


# --------------------------------------------------------------------------
# Thresholds
# --------------------------------------------------------------------------

def make_thresholds(n, dist="uniform", seed=0, low=0.0, high=1.0, mean=0.25, sd=0.1, values=None):
    """Return n thresholds as a float array.

    dist:
      "uniform"  sampled evenly between low and high
      "normal"   sampled from a normal curve with the given mean and sd
      "quantile" the normal curve again, but with no sampling noise: agent i
                 gets the (i + 0.5) / n quantile, found by bisection
      "custom"   the list passed as `values`, used as given
    A threshold at or below zero marks an instigator, who acts with nobody else acting.
    """
    if dist == "custom":
        if values is None:
            raise ValueError("dist='custom' needs values")
        out = np.asarray(values, dtype=float)
        if n is not None and len(out) != n:
            raise ValueError(f"expected {n} thresholds, got {len(out)}")
        return out
    if n < 0:
        raise ValueError("n must not be negative")
    rng = np.random.default_rng(seed)
    if dist == "uniform":
        if high < low:
            raise ValueError("high must be at least low")
        return rng.uniform(low, high, size=n)
    if dist == "normal":
        if sd < 0:
            raise ValueError("sd must not be negative")
        return rng.normal(mean, sd, size=n)
    if dist == "quantile":
        if sd < 0:
            raise ValueError("sd must not be negative")
        return np.array([mean + sd * _normal_quantile((i + 0.5) / n) for i in range(n)])
    raise ValueError(f"unknown dist: {dist}")


def normal_cdf(x, mean, sd):
    """Share of a normal population with a threshold at or below x."""
    if sd == 0:
        return 1.0 if x >= mean else 0.0
    return 0.5 * (1.0 + math.erf((x - mean) / (sd * math.sqrt(2.0))))


def _normal_quantile(p):
    lo, hi = -10.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if normal_cdf(mid, 0.0, 1.0) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


# --------------------------------------------------------------------------
# Network: ring lattice with rewiring, no networkx
# --------------------------------------------------------------------------

def ring_lattice(n, k=4, rewire=0.0, seed=0):
    """Build an undirected ring where each agent is tied to its k nearest agents.

    Each tie is then moved to a random new partner with probability `rewire`.
    The number of ties stays n * k / 2. Returns an array of shape (ties, 2).
    """
    if k % 2 or k < 0:
        raise ValueError("k must be even and not negative")
    if k >= n and n > 0:
        raise ValueError("k must be smaller than n")
    if not 0.0 <= rewire <= 1.0:
        raise ValueError("rewire must lie between 0 and 1")
    rng = np.random.default_rng(seed)
    ties = set()
    for i in range(n):
        for step in range(1, k // 2 + 1):
            j = (i + step) % n
            ties.add((min(i, j), max(i, j)))
    for i in range(n):
        for step in range(1, k // 2 + 1):
            if rng.random() >= rewire:
                continue
            j = (i + step) % n
            old = (min(i, j), max(i, j))
            if old not in ties:
                continue
            for _ in range(50):  # look for a free partner; give up quietly if none
                new_j = int(rng.integers(n))
                new = (min(i, new_j), max(i, new_j))
                if new_j != i and new not in ties:
                    ties.remove(old)
                    ties.add(new)
                    break
    return np.array(sorted(ties), dtype=int).reshape(-1, 2)


# --------------------------------------------------------------------------
# Dynamics
# --------------------------------------------------------------------------

def run(thresholds, mode="share", edges=None, max_steps=100_000):
    """Run the model to equilibrium and return a Result.

    mode "count": an agent joins when the number acting is at least its threshold.
    mode "share": an agent joins when the share acting is at least its threshold.
    With `edges`, "acting" means acting neighbours only (count, or share of the
    agent's own neighbours). An agent with no neighbours sees a share of zero.
    Round 0 holds the instigators: agents with a threshold at or below zero.
    Updates are simultaneous. Agents never leave.
    """
    if mode not in ("count", "share"):
        raise ValueError("mode must be 'count' or 'share'")
    thr = np.asarray(thresholds, dtype=float)
    n = len(thr)
    if n == 0:
        return Result(0, 0, [0], True)

    active = thr <= 0
    history = [int(active.sum())]
    if edges is not None:
        edges = np.asarray(edges, dtype=int).reshape(-1, 2)
        degree = np.bincount(edges.ravel(), minlength=n)

    for _ in range(max_steps):
        if edges is None:
            seen = np.full(n, float(active.sum()))
            if mode == "share":
                seen = seen / n
        else:
            a, b = edges[:, 0], edges[:, 1]
            seen = (np.bincount(a, weights=active[b], minlength=n)
                    + np.bincount(b, weights=active[a], minlength=n))
            if mode == "share":
                seen = np.divide(seen, degree, out=np.zeros(n), where=degree > 0)
        # The small tolerance keeps 3/10 >= 0.3 true despite float rounding.
        new_active = active | (seen + 1e-12 >= thr)
        if new_active.sum() == active.sum():
            return Result(n, history[-1], history, True)
        active = new_active
        history.append(int(active.sum()))
    return Result(n, history[-1], history, False)


def normal_equilibrium(mean, sd, tol=1e-12, max_steps=1_000_000):
    """Equilibrium share for an infinite crowd with normal thresholds.

    Starts from nobody acting and repeats r = F(r), where F is the normal CDF.
    This is the first point where the CDF crosses the 45-degree line.
    """
    r = 0.0
    for _ in range(max_steps):
        nxt = normal_cdf(r, mean, sd)
        if abs(nxt - r) < tol:
            return nxt
        r = nxt
    return r


def critical_sd(mean=0.25, lo=0.01, hi=0.5, cut=0.5, tol=1e-6):
    """Find by bisection the sd at which the equilibrium share jumps above `cut`."""
    if normal_equilibrium(mean, lo) > cut or normal_equilibrium(mean, hi) <= cut:
        raise ValueError("no jump between lo and hi")
    while hi - lo > tol:
        mid = (lo + hi) / 2.0
        if normal_equilibrium(mean, mid) > cut:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2.0


# --------------------------------------------------------------------------
# The two documented demonstrations
# --------------------------------------------------------------------------

def classic_example():
    """Two 100-person crowds that differ in one threshold. Returns (riot, no_riot)."""
    crowd_a = list(range(100))            # thresholds 0, 1, 2, ..., 99
    crowd_b = [0, 2] + list(range(2, 100))  # the person with threshold 1 now has 2
    return run(crowd_a, mode="count"), run(crowd_b, mode="count")


def sd_sweep(mean=0.25, sds=(0.05, 0.08, 0.10, 0.11, 0.12, 0.13, 0.14, 0.20, 0.30), n=10_000, seed=1):
    """Equilibrium share for each sd: exact (infinite crowd) and one sampled crowd of n."""
    rows = []
    for sd in sds:
        sample = run(make_thresholds(n, "normal", seed=seed, mean=mean, sd=sd), mode="share")
        rows.append((sd, normal_equilibrium(mean, sd), sample.final_share))
    return rows


def _print_classic():
    a, b = classic_example()
    print("Classic 100-person example (count thresholds)")
    print(f"crowd A thresholds 0,1,2,...,99 : {a.final_count} of 100 riot after {a.steps} rounds")
    print(f"crowd B thresholds 0,2,2,...,99 : {b.final_count} of 100 riot after {b.steps} rounds")
    print(f"mean threshold A = {np.mean(range(100)):.2f}, B = {np.mean([0, 2] + list(range(2, 100))):.2f}")


def _print_sweep(mean, n, seed):
    print(f"Normal thresholds, mean = {mean:.2f}, start from nobody acting")
    print(f"{'sd':>6} {'exact share':>12} {'sampled share (n=' + str(n) + ', seed=' + str(seed) + ')':>34}")
    for sd, exact, sampled in sd_sweep(mean=mean, n=n, seed=seed):
        print(f"{sd:6.2f} {exact:12.4f} {sampled:34.4f}")
    c = critical_sd(mean)
    print(f"critical sd = {c:.4f}")
    print(f"exact share just below = {normal_equilibrium(mean, c - 0.001):.4f}, "
          f"just above = {normal_equilibrium(mean, c + 0.001):.4f}")


def main(argv=None):
    p = argparse.ArgumentParser(description="Granovetter threshold model")
    p.add_argument("--demo", choices=["classic", "sweep"], help="print a documented result and exit")
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--n", type=int, default=1000, help="crowd size")
    p.add_argument("--dist", choices=["uniform", "normal", "quantile", "custom"], default="normal")
    p.add_argument("--mode", choices=["share", "count"], default="share")
    p.add_argument("--mean", type=float, default=0.25)
    p.add_argument("--sd", type=float, default=0.10)
    p.add_argument("--low", type=float, default=0.0)
    p.add_argument("--high", type=float, default=1.0)
    p.add_argument("--thresholds", type=str, help="comma-separated list for --dist custom")
    p.add_argument("--network", action="store_true", help="agents see only ring-lattice neighbours")
    p.add_argument("--k", type=int, default=10, help="neighbours per agent on the ring (even)")
    p.add_argument("--rewire", type=float, default=0.0, help="probability that a tie is rewired")
    args = p.parse_args(argv)

    if args.demo == "classic":
        _print_classic()
        return 0
    if args.demo == "sweep":
        _print_sweep(args.mean, 10_000, args.seed)
        return 0

    values = [float(x) for x in args.thresholds.split(",")] if args.thresholds else None
    n = len(values) if values is not None else args.n
    thr = make_thresholds(n, args.dist, seed=args.seed, low=args.low, high=args.high,
                          mean=args.mean, sd=args.sd, values=values)
    edges = ring_lattice(n, args.k, args.rewire, seed=args.seed) if args.network else None
    res = run(thr, mode=args.mode, edges=edges)
    view = f"network k={args.k} rewire={args.rewire}" if args.network else "global"
    print(f"n={res.n} dist={args.dist} mode={args.mode} view={view} seed={args.seed}")
    print(f"instigators={res.history[0]} final_count={res.final_count} "
          f"final_share={res.final_share:.4f} rounds={res.steps}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
