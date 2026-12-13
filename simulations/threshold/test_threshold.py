"""Deterministic tests for the threshold model. Run: python3 -m pytest simulations/threshold -q"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import threshold as th  # noqa: E402


# ---- the documented result -------------------------------------------------

def test_classic_example_one_threshold_flips_the_outcome():
    riot, no_riot = th.classic_example()
    assert riot.final_count == 100
    assert riot.steps == 99
    assert riot.history == list(range(1, 101))  # one new person per round
    assert no_riot.final_count == 1
    assert no_riot.steps == 0


def test_classic_crowds_have_nearly_equal_means():
    a = np.arange(100)
    b = np.array([0, 2] + list(range(2, 100)))
    assert int(np.sum(a != b)) == 1
    assert b.mean() - a.mean() == pytest.approx(0.01)


def test_normal_equilibrium_jumps_at_critical_sd():
    c = th.critical_sd(mean=0.25)
    assert c == pytest.approx(0.1222, abs=0.0005)
    below = th.normal_equilibrium(0.25, c - 0.001)
    above = th.normal_equilibrium(0.25, c + 0.001)
    assert below < 0.06
    assert above > 0.99
    assert above - below > 0.9  # a change of 0.002 in sd moves the outcome by over 90 points


def test_sweep_matches_readme_numbers():
    rows = {sd: (exact, sampled) for sd, exact, sampled in th.sd_sweep(mean=0.25, n=10_000, seed=1)}
    assert rows[0.12][0] == pytest.approx(0.0402, abs=0.0001)
    assert rows[0.13][0] == pytest.approx(1.0000, abs=0.0001)
    assert rows[0.12][1] == pytest.approx(0.0389, abs=1e-9)
    assert rows[0.13][1] == pytest.approx(1.0000, abs=1e-9)
    assert rows[0.30][0] < rows[0.14][0]  # past the jump, more spread lowers the share again


def test_sampled_crowd_tracks_exact_curve_away_from_the_jump():
    for sd in (0.05, 0.08, 0.20, 0.30):
        sample = th.run(th.make_thresholds(10_000, "normal", seed=1, mean=0.25, sd=sd))
        assert sample.final_share == pytest.approx(th.normal_equilibrium(0.25, sd), abs=0.01)


# ---- edge cases ------------------------------------------------------------

def test_no_instigator_means_nothing_happens():
    res = th.run([1, 1, 1, 1], mode="count")
    assert res.final_count == 0
    assert res.history == [0]
    assert res.converged


def test_all_instigators_and_empty_crowd():
    res = th.run([0, 0, -3], mode="count")
    assert res.final_count == 3 and res.steps == 0
    empty = th.run([], mode="share")
    assert empty.final_count == 0 and empty.final_share == 0.0


def test_share_rule_is_exact_at_the_boundary():
    # 3 of 10 acting is a share of 0.3, which must meet a threshold of 0.3.
    thr = [0, 0, 0, 0.3, 0.41, 0.41, 0.41, 0.41, 0.41, 0.41]
    res = th.run(thr, mode="share")
    assert res.history == [3, 4]
    # A gap one step wide stops the chain: nobody has a threshold of 0.4 or less left.
    assert res.final_share == pytest.approx(0.4)


def test_max_steps_reports_no_convergence():
    res = th.run(list(range(100)), mode="count", max_steps=5)
    assert not res.converged
    assert res.final_count == 6


def test_history_never_falls():
    res = th.run(th.make_thresholds(500, "uniform", seed=3, low=-0.05, high=1.0))
    assert all(b > a for a, b in zip(res.history, res.history[1:]))


# ---- threshold makers ------------------------------------------------------

def test_make_thresholds_is_seeded_and_validated():
    a = th.make_thresholds(50, "normal", seed=7)
    b = th.make_thresholds(50, "normal", seed=7)
    c = th.make_thresholds(50, "normal", seed=8)
    assert np.array_equal(a, b) and not np.array_equal(a, c)
    u = th.make_thresholds(1000, "uniform", seed=1, low=0.2, high=0.6)
    assert u.min() >= 0.2 and u.max() <= 0.6
    assert list(th.make_thresholds(None, "custom", values=[0, 1, 2])) == [0.0, 1.0, 2.0]
    with pytest.raises(ValueError):
        th.make_thresholds(4, "custom", values=[0, 1])
    with pytest.raises(ValueError):
        th.make_thresholds(4, "custom")
    with pytest.raises(ValueError):
        th.make_thresholds(4, "lognormal")
    with pytest.raises(ValueError):
        th.run([0, 1], mode="percent")


def test_quantile_thresholds_have_no_sampling_noise():
    q = th.make_thresholds(2001, "quantile", mean=0.25, sd=0.1)
    assert q[1000] == pytest.approx(0.25, abs=1e-9)  # the median agent sits on the mean
    assert np.all(np.diff(q) > 0)
    below = th.run(th.make_thresholds(5000, "quantile", mean=0.25, sd=0.12))
    above = th.run(th.make_thresholds(5000, "quantile", mean=0.25, sd=0.13))
    assert below.final_share < 0.06
    assert above.final_share > 0.99


# ---- network version -------------------------------------------------------

def test_ring_lattice_structure():
    edges = th.ring_lattice(20, k=4, rewire=0.0)
    assert len(edges) == 40
    assert np.all(np.bincount(edges.ravel(), minlength=20) == 4)
    rewired = th.ring_lattice(200, k=6, rewire=0.3, seed=2)
    assert len(rewired) == 600                              # rewiring keeps the tie count
    assert np.all(rewired[:, 0] != rewired[:, 1])           # no self-ties
    assert len({tuple(e) for e in rewired}) == 600          # no duplicate ties
    assert not np.array_equal(rewired, th.ring_lattice(200, k=6, rewire=0.0))
    assert np.array_equal(rewired, th.ring_lattice(200, k=6, rewire=0.3, seed=2))
    with pytest.raises(ValueError):
        th.ring_lattice(10, k=3)
    with pytest.raises(ValueError):
        th.ring_lattice(4, k=4)


def test_network_count_rule_spreads_along_a_line():
    # Ring of 6, two neighbours each. One instigator, everyone else needs one acting neighbour.
    edges = th.ring_lattice(6, k=2)
    res = th.run([0, 1, 1, 1, 1, 1], mode="count", edges=edges)
    assert res.history == [1, 3, 5, 6]
    # If everyone else needs two acting neighbours, the lone instigator stays alone.
    assert th.run([0, 2, 2, 2, 2, 2], mode="count", edges=edges).final_count == 1


def test_isolated_agent_never_joins_on_share_rule():
    edges = np.array([[0, 1]])
    res = th.run([0, 0.5, 0.5], mode="share", edges=edges)
    assert res.final_count == 2  # agent 2 has no neighbours and sees a share of zero


def test_local_view_reverses_the_global_outcome():
    # Same 1000 thresholds (seed 1, mean 0.25, sd 0.10). Globally the 7 instigators are 0.7%
    # of the crowd and almost nobody follows. On a ring, an instigator is 10% of a neighbour's view.
    thr = th.make_thresholds(1000, "normal", seed=1, mean=0.25, sd=0.10)
    assert th.run(thr).final_count == 10
    ring = th.run(thr, edges=th.ring_lattice(1000, k=10, rewire=0.0, seed=1))
    assert ring.final_count == 1000
    random_ties = th.run(thr, edges=th.ring_lattice(1000, k=10, rewire=1.0, seed=1))
    assert random_ties.final_count == 11


# ---- command line ----------------------------------------------------------

def test_cli_prints_headline_numbers(capsys):
    assert th.main(["--demo", "classic"]) == 0
    out = capsys.readouterr().out
    assert "100 of 100 riot" in out and "1 of 100 riot" in out
    assert th.main(["--seed", "1", "--n", "1000", "--dist", "normal", "--mean", "0.25", "--sd", "0.14"]) == 0
    assert "final_count=1000" in capsys.readouterr().out
    assert th.main(["--demo", "sweep"]) == 0
    assert "critical sd = 0.1222" in capsys.readouterr().out
