#!/usr/bin/env python3
"""Informational cascade model (Bikhchandani, Hirshleifer and Welch 1992).

Agents choose one of two actions in a fixed order. One action is correct.
Each agent gets a private binary signal that points to the correct action with
probability p, sees every earlier action (never the earlier signals), and
picks the action that is more likely to be correct.

All beliefs are kept as log-odds that action 1 is correct. The public belief
`L` holds everything an outside observer can infer from the actions so far.

No network calls. All randomness comes from one seeded numpy generator.

Run:  python3 simulations/cascade/cascade.py --seed 1
"""
from __future__ import annotations

import argparse
import math
from dataclasses import dataclass
from functools import lru_cache

import numpy as np

EPS = 1e-9  # two log-odds closer than this count as a tie
TIE_RULES = ("signal", "flip")


def llr(q: float) -> float:
    """Log-likelihood ratio carried by one binary signal of precision q."""
    if not 0.5 <= q < 1.0:
        raise ValueError("precision must be in [0.5, 1)")
    return math.log(q / (1.0 - q))


@lru_cache(maxsize=None)
def response(L: float, q: float, weight: float, tie: str) -> tuple[float, float]:
    """Chance that an agent picks action 1, given each possible signal.

    L       public log-odds for action 1 before the agent moves
    q       precision of the agent's private signal
    weight  how much the agent multiplies its own signal (1 = Bayesian)
    tie     'signal': an indifferent agent follows its own signal
            'flip'  : an indifferent agent tosses a fair coin

    Returns (P(action 1 | signal says 1), P(action 1 | signal says 0)).
    """
    out = []
    for s in (1, -1):
        x = L + weight * s * llr(q)
        if x > EPS:
            out.append(1.0)
        elif x < -EPS:
            out.append(0.0)
        elif tie == "signal":
            out.append(1.0 if s == 1 else 0.0)
        else:
            out.append(0.5)
    return out[0], out[1]


def cascade_direction(L: float, q: float, weight: float = 1.0, tie: str = "signal") -> int:
    """+1 or -1 if an agent would take that action whatever its signal, else 0."""
    hi, lo = response(L, q, weight, tie)
    if hi == 1.0 and lo == 1.0:
        return 1
    if hi == 0.0 and lo == 0.0:
        return -1
    return 0


@lru_cache(maxsize=None)
def belief_update(L: float, q: float, weight: float, tie: str, action: int) -> float:
    """Public log-odds after observers see `action`. They know q, weight, tie."""
    hi, lo = response(L, q, weight, tie)
    p1_if_1 = q * hi + (1.0 - q) * lo          # P(action 1 | action 1 correct)
    p1_if_0 = (1.0 - q) * hi + q * lo          # P(action 1 | action 0 correct)
    if action == 1:
        return L + math.log(p1_if_1 / p1_if_0)
    return L + math.log((1.0 - p1_if_1) / (1.0 - p1_if_0))


@dataclass
class Run:
    state: int                 # the correct action, 0 or 1
    actions: list              # action of each agent
    beliefs: list              # public log-odds before each agent, plus the final one
    statuses: list             # cascade direction before each agent, plus the final one,
                               # judged for an ordinary agent: +1, -1 or 0
    cascade_start: int | None  # index of the first agent who ignored its signal
    cascade_correct: bool | None   # was that first cascade on the correct action
    status_before_public: int | None  # status at the release, before the public signal

    @property
    def sign(self) -> int:
        return 1 if self.state == 1 else -1

    @property
    def final(self) -> str:
        """'correct', 'wrong' or 'none': the cascade state after the last agent."""
        s = self.statuses[-1]
        if s == 0:
            return "none"
        return "correct" if s == self.sign else "wrong"


def simulate(rng, n: int = 40, p: float = 0.55, tie: str = "signal",
             own_weight: float = 1.0, experts: dict | None = None,
             public: tuple | None = None, state: int | None = None) -> Run:
    """One sequence of n agents.

    experts  {position: precision} for agents with sharper signals. Everyone
             knows who they are and how precise they are.
    public   (position, precision): one signal shown to everybody just before
             the agent at `position` moves.
    state    force the correct action (0 or 1); default is a fair draw.
    """
    if tie not in TIE_RULES:
        raise ValueError(f"tie must be one of {TIE_RULES}")
    if own_weight <= 0:
        raise ValueError("own_weight must be positive")
    llr(p)  # validates p
    experts = experts or {}
    draws = rng.random(n + 3)          # fixed number of draws per run
    if state is None:
        state = int(draws[n] < 0.5)
    sign = 1 if state == 1 else -1

    L = 0.0
    actions, beliefs, statuses = [], [], []
    start, start_correct, before_public = None, None, None
    for t in range(n):
        if public is not None and public[0] == t:
            before_public = cascade_direction(L, p, own_weight, tie)
            says = sign if draws[n + 1] < public[1] else -sign
            L += says * llr(public[1])
        q = experts.get(t, p)
        beliefs.append(L)
        statuses.append(cascade_direction(L, p, own_weight, tie))
        mine = cascade_direction(L, q, own_weight, tie)
        if mine != 0 and start is None:
            start, start_correct = t, mine == sign
        # Draw the signal and the tie coin from two halves of one uniform.
        u = draws[t]
        signal_right = (u % 0.5) * 2.0 < q
        coin = u < 0.5
        s = sign if signal_right else -sign
        hi, lo = response(L, q, own_weight, tie)
        chance = hi if s == 1 else lo
        action = 1 if (chance == 1.0 or (chance == 0.5 and coin)) else 0
        actions.append(action)
        L = belief_update(L, q, own_weight, tie, action)
    beliefs.append(L)
    statuses.append(cascade_direction(L, p, own_weight, tie))
    return Run(state, actions, beliefs, statuses, start, start_correct, before_public)


def theory_wrong_cascade(p: float, tie: str = "signal") -> float:
    """Chance that an endless sequence of Bayesian agents ends in a wrong cascade."""
    if tie == "signal":
        return (1 - p) ** 2 / (p ** 2 + (1 - p) ** 2)
    return (1 - p) * (2 - p) / (2 * (1 - p + p ** 2))


def summarize(seed: int = 1, runs: int = 10000, n: int = 40, p: float = 0.55,
              tie: str = "signal", own_weight: float = 1.0) -> dict:
    """Run many sequences and report how often and how early cascades form."""
    rng = np.random.default_rng(seed)
    wrong = correct = last_right = 0
    starts = []
    early = {2: 0, 4: 0, 6: 0}   # wrong cascade in place after this many actions
    for _ in range(runs):
        r = simulate(rng, n, p, tie, own_weight)
        last_right += r.actions[-1] == r.state
        if r.cascade_start is None:
            continue
        starts.append(r.cascade_start)
        if r.cascade_correct:
            correct += 1
        else:
            wrong += 1
            for k in early:
                early[k] += r.cascade_start <= k
    return {
        "runs": runs, "n": n, "p": p, "tie": tie, "own_weight": own_weight,
        "cascade_rate": (wrong + correct) / runs,
        "wrong_rate": wrong / runs,
        "correct_rate": correct / runs,
        "wrong_by_2": early[2] / runs,
        "wrong_by_4": early[4] / runs,
        "wrong_by_6": early[6] / runs,
        "median_start": float(np.median(starts)) if starts else None,
        "mean_start": float(np.mean(starts)) if starts else None,
        "last_agent_accuracy": last_right / runs,
    }


def fragility(seed: int = 1, runs: int = 10000, n: int = 40, p: float = 0.55,
              tie: str = "signal", own_weight: float = 1.0, at: int = 20,
              public_precision: float | None = None,
              expert_precision: float | None = None, n_experts: int = 1) -> dict:
    """Shock the sequence at agent `at` and count the cascades that break.

    Use public_precision for one public signal, or expert_precision for
    n_experts better-informed agents at positions at, at+1, ... Leave both
    empty for a control run with no shock.

    A cascade counts as broken if, at any point after the shock, an ordinary
    agent would again act on its own signal or would herd the other way.
    """
    if public_precision is not None and expert_precision is not None:
        raise ValueError("choose a public signal or experts, not both")
    if not 0 < at < n:
        raise ValueError("at must be inside the sequence")
    experts, public, first_after = None, None, at
    if public_precision is not None:
        public = (at, public_precision)
    elif expert_precision is not None:
        experts = {at + i: expert_precision for i in range(n_experts) if at + i < n}
        first_after = at + 1
    rng = np.random.default_rng(seed)
    count = {"wrong": 0, "correct": 0}
    broken = {"wrong": 0, "correct": 0}
    ends_correct = 0   # wrong cascades that end as correct cascades
    ends_wrong = 0     # correct cascades that end as wrong cascades
    for _ in range(runs):
        r = simulate(rng, n, p, tie, own_weight, experts, public)
        before = r.statuses[at] if public is None else r.status_before_public
        if before == 0:
            continue
        kind = "correct" if before == r.sign else "wrong"
        count[kind] += 1
        if any(s != before for s in r.statuses[first_after:]):
            broken[kind] += 1
        if kind == "wrong" and r.final == "correct":
            ends_correct += 1
        if kind == "correct" and r.final == "wrong":
            ends_wrong += 1

    def share(a, b):
        return a / b if b else None

    return {
        "runs": runs, "at": at,
        "wrong_cascades": count["wrong"],
        "correct_cascades": count["correct"],
        "wrong_broken": share(broken["wrong"], count["wrong"]),
        "wrong_ends_correct": share(ends_correct, count["wrong"]),
        "correct_broken": share(broken["correct"], count["correct"]),
        "correct_ends_wrong": share(ends_wrong, count["correct"]),
    }


def _pct(x) -> str:
    return "  n/a" if x is None else f"{100 * x:5.1f}%"


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description="Informational cascade model (BHW 1992).")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--runs", type=int, default=10000)
    ap.add_argument("--agents", type=int, default=40)
    ap.add_argument("--p", type=float, default=0.55, help="precision of a private signal")
    ap.add_argument("--tie", choices=TIE_RULES, default="signal")
    ap.add_argument("--own-weight", type=float, default=1.0,
                    help="weight on the own signal in the main run (1 = Bayesian)")
    ap.add_argument("--under-weight", type=float, default=2.0,
                    help="own-signal weight in the under-follow variant")
    ap.add_argument("--at", type=int, default=20, help="agent position of the shock")
    ap.add_argument("--public-precision", type=float, default=0.70)
    ap.add_argument("--expert-precision", type=float, default=0.70)
    ap.add_argument("--experts", type=int, default=3)
    a = ap.parse_args(argv)

    base = dict(seed=a.seed, runs=a.runs, n=a.agents, p=a.p, tie=a.tie)
    s = summarize(own_weight=a.own_weight, **base)
    print(f"cascade model: seed={a.seed} runs={a.runs} agents={a.agents} "
          f"p={a.p} tie={a.tie} own_weight={a.own_weight}")
    print(f"cascade formed:                 {_pct(s['cascade_rate'])}")
    print(f"  on the correct action:        {_pct(s['correct_rate'])}")
    print(f"  on the wrong action:          {_pct(s['wrong_rate'])}")
    if a.own_weight == 1.0:
        print(f"  wrong, theory (endless line): {_pct(theory_wrong_cascade(a.p, a.tie))}")
    print(f"wrong cascade after 2 actions:  {_pct(s['wrong_by_2'])}")
    print(f"wrong cascade after 4 actions:  {_pct(s['wrong_by_4'])}")
    print(f"wrong cascade after 6 actions:  {_pct(s['wrong_by_6'])}")
    print(f"median actions before lock-in:  {s['median_start']}")
    print(f"mean actions before lock-in:    {s['mean_start']:.2f}")
    print(f"last agent correct:             {_pct(s['last_agent_accuracy'])}")

    print(f"\nfragility: shock at agent {a.at}, share of cascades broken "
          f"(share that end in the opposite cascade)")
    print(f"{'shock':<34}{'wrong cascades':>18}{'correct cascades':>20}")
    shocks = [
        ("none (control)", {}),
        (f"public signal, precision {a.p:.2f}", {"public_precision": a.p}),
        (f"public signal, precision {a.public_precision:.2f}",
         {"public_precision": a.public_precision}),
        (f"1 expert, precision {a.expert_precision:.2f}",
         {"expert_precision": a.expert_precision, "n_experts": 1}),
        (f"{a.experts} experts, precision {a.expert_precision:.2f}",
         {"expert_precision": a.expert_precision, "n_experts": a.experts}),
    ]
    for label, kw in shocks:
        f = fragility(own_weight=a.own_weight, at=a.at, **base, **kw)
        print(f"{label:<34}{_pct(f['wrong_broken'])} ({_pct(f['wrong_ends_correct'])})"
              f"   {_pct(f['correct_broken'])} ({_pct(f['correct_ends_wrong'])})")

    u = summarize(own_weight=a.under_weight, **base)
    print(f"\nunder-follow variant: own signal weighted x{a.under_weight}")
    print(f"cascade formed:                 {_pct(u['cascade_rate'])}")
    print(f"  on the wrong action:          {_pct(u['wrong_rate'])}")
    print(f"wrong cascade after 4 actions:  {_pct(u['wrong_by_4'])}")
    print(f"mean actions before lock-in:    {u['mean_start']:.2f}")
    print(f"last agent correct:             {_pct(u['last_agent_accuracy'])}")


if __name__ == "__main__":
    main()
