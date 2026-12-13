"""Deterministic tests for the contagion model. Run: python3 -m pytest simulations/contagion -q"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import contagion as cg  # noqa: E402


# ---- network ---------------------------------------------------------------

def test_ring_has_k_neighbours_each_and_known_clustering():
    edges = cg.ring_lattice(100, 8)
    assert len(edges) == 100 * 8 // 2
    assert all(len(x) == 8 for x in cg.neighbours(100, edges))
    assert cg.neighbours(100, edges)[0] == [1, 2, 3, 4, 96, 97, 98, 99]
    # exact value for a ring: 3 (k - 2) / (4 (k - 1))
    assert cg.clustering(100, edges) == pytest.approx(3 * 6 / (4 * 7))


@pytest.mark.parametrize("p", [0.1, 0.5, 1.0])
def test_rewiring_keeps_tie_count_and_makes_no_self_or_double_ties(p):
    edges = cg.ring_lattice(200, 6, p, seed=3)
    assert len(edges) == 200 * 6 // 2
    assert np.all(edges[:, 0] < edges[:, 1])           # no self-ties
    assert len({tuple(e) for e in edges}) == len(edges)  # no duplicates


def test_rewiring_lowers_clustering():
    c = [cg.clustering(500, cg.ring_lattice(500, 8, p, seed=1)) for p in (0.0, 0.1, 1.0)]
    assert c[0] > c[1] > c[2]
    assert c[2] < 0.05


def test_same_seed_same_network_and_same_run():
    assert np.array_equal(cg.ring_lattice(300, 8, 0.2, seed=7), cg.ring_lattice(300, 8, 0.2, seed=7))
    a = cg.run_once(300, 8, 0.2, m=2, beta=0.5, seed=7)
    b = cg.run_once(300, 8, 0.2, m=2, beta=0.5, seed=7)
    assert a.history == b.history


def test_bad_arguments_raise():
    with pytest.raises(ValueError):
        cg.ring_lattice(10, 3)
    with pytest.raises(ValueError):
        cg.ring_lattice(10, 10)
    with pytest.raises(ValueError):
        cg.ring_lattice(10, 4, rewire=1.5)
    with pytest.raises(ValueError):
        cg.run(10, cg.ring_lattice(10, 4), [0], m=0)
    with pytest.raises(ValueError):
        cg.run(10, cg.ring_lattice(10, 4), [0], beta=2.0)


# ---- contagion: edge cases -------------------------------------------------

def test_exact_speed_on_the_unrewired_ring():
    # k = 8: a simple contagion moves 4 agents per side per round, m = 2 moves 3.
    simple = cg.run_once(1000, 8, 0.0, m=1)
    assert simple.seed_count == 9
    assert simple.history[:3] == [9, 17, 25]
    assert (simple.final_count, simple.steps) == (1000, 124)
    complex_ = cg.run_once(1000, 8, 0.0, m=2)
    assert complex_.history[:3] == [9, 15, 21]
    assert (complex_.final_count, complex_.steps) == (1000, 165)


def test_no_seeds_no_spread():
    r = cg.run(50, cg.ring_lattice(50, 4), [], m=1)
    assert (r.final_count, r.steps, r.converged) == (0, 0, True)


def test_single_seed_cannot_start_a_complex_contagion():
    edges = cg.ring_lattice(50, 4)
    assert cg.run(50, edges, [0], m=2).final_count == 1
    assert cg.run(50, edges, [0], m=1).final_count == 50


def test_threshold_above_degree_never_spreads():
    edges = cg.ring_lattice(60, 4)
    r = cg.run(60, edges, cg.seed_neighbourhood(60, edges), m=5)
    assert r.final_count == 5 and r.steps == 0


def test_beta_zero_stops_and_beta_below_one_only_delays():
    edges = cg.ring_lattice(200, 8)
    seeds = cg.seed_neighbourhood(200, edges)
    assert cg.run(200, edges, seeds, m=2, beta=0.0).final_count == 9
    fast = cg.run(200, edges, seeds, m=2, beta=1.0, seed=5)
    slow = cg.run(200, edges, seeds, m=2, beta=0.3, seed=5)
    assert fast.final_count == slow.final_count == 200
    assert slow.steps > fast.steps
    assert slow.history == sorted(slow.history)  # nobody leaves


def test_max_steps_is_reported():
    r = cg.run_once(1000, 8, 0.0, m=2, max_steps=10)
    assert not r.converged
    assert r.final_count == 9 + 6 * 10


def test_no_ties_and_empty_crowd():
    r = cg.run(5, np.empty((0, 2), dtype=int), [2], m=1)
    assert r.final_count == 1
    assert cg.run(0, cg.ring_lattice(0, 0), [], m=1).final_share == 0.0


# ---- the documented result -------------------------------------------------

def test_long_ties_speed_simple_contagion():
    rows = cg.sweep(1, rewire_values=(0.0, 0.1, 1.0), runs=10, seed=1)
    assert [r["full_runs"] for r in rows] == [10, 10, 10]
    assert rows[0]["mean_rounds"] == 124.0
    assert rows[1]["mean_rounds"] < 10
    assert rows[2]["mean_rounds"] < 5


def test_long_ties_stop_complex_contagion():
    rows = cg.sweep(2, rewire_values=(0.0, 1.0), runs=10, seed=1)
    assert rows[0]["full_runs"] == 10 and rows[0]["mean_rounds"] == 165.0
    assert rows[1]["full_runs"] == 0 and rows[1]["mean_rounds"] is None
    assert rows[1]["mean_share"] < 0.02


def test_narrow_ring_one_percent_rewiring_stops_complex_but_speeds_simple():
    simple = cg.sweep(1, rewire_values=(0.0, 0.01), runs=10, k=4, seed=1)
    complex_ = cg.sweep(2, rewire_values=(0.0, 0.01), runs=10, k=4, seed=1)
    assert simple[1]["mean_rounds"] < simple[0]["mean_rounds"] / 3
    assert complex_[0]["mean_share"] == 1.0
    assert complex_[1]["full_runs"] == 0
    assert complex_[1]["mean_share"] < 0.25


def test_small_below_threshold_chance_restores_spread_on_random_ties():
    # the rival model: with a 5% chance of adopting after one contact,
    # the fully random network spreads the behaviour everywhere, and fast
    rows = cg.sweep(2, rewire_values=(0.0, 1.0), runs=10, below=0.05, seed=1)
    assert rows[1]["full_runs"] == 10
    assert rows[1]["mean_rounds"] < rows[0]["mean_rounds"] / 5


def test_command_line_prints_headline_numbers(capsys):
    cg.main(["--seed", "1", "--m", "2", "--rewire", "1"])
    out = capsys.readouterr().out
    assert "m=2 (complex)" in out
    assert "final_share=0.0" in out
