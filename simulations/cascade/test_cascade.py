"""Deterministic tests for the informational cascade model."""
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cascade as c  # noqa: E402


def run(seed, **kw):
    return c.simulate(np.random.default_rng(seed), **kw)


def test_same_seed_same_result():
    a = c.summarize(seed=7, runs=500)
    b = c.summarize(seed=7, runs=500)
    assert a == b
    assert run(3).actions == run(3).actions


def test_first_agent_follows_own_signal_and_two_alike_start_a_cascade():
    lam = c.llr(0.55)
    for seed in range(200):
        r = run(seed, n=12)
        assert r.statuses[0] == 0 and r.statuses[1] == 0
        assert r.beliefs[1] == pytest.approx(lam if r.actions[0] == 1 else -lam)
        if r.actions[0] == r.actions[1]:
            # Two matching actions lock everyone else in.
            assert r.cascade_start == 2
            assert all(x == r.actions[0] for x in r.actions[2:])
        else:
            # Two opposite actions cancel: the public belief is back to even.
            assert r.beliefs[2] == pytest.approx(0.0)


def test_a_cascade_never_ends_without_a_shock():
    for seed in range(200):
        r = run(seed, n=30)
        if r.cascade_start is not None:
            k = r.cascade_start
            assert len(set(r.actions[k:])) == 1
            assert len(set(r.statuses[k:])) == 1
            # Herd actions carry no news, so the public belief stops moving.
            assert r.beliefs[k] == pytest.approx(r.beliefs[-1])
            # A cascade never holds more than two signals' worth of evidence.
            assert abs(r.beliefs[-1]) <= 2 * c.llr(0.55) + 1e-9
    f = c.fragility(seed=1, runs=1000)
    assert f["wrong_broken"] == 0.0 and f["correct_broken"] == 0.0


def test_uninformative_signals_edge_case():
    # p = 0.5: signals say nothing. With the follow-your-signal tie rule every
    # agent acts on its own coin and no cascade can form.
    s = c.summarize(seed=1, runs=300, n=20, p=0.5)
    assert s["cascade_rate"] == 0.0
    assert s["median_start"] is None


def test_precise_signals_rarely_go_wrong():
    s = c.summarize(seed=1, runs=2000, n=20, p=0.95)
    assert s["wrong_rate"] < 0.01
    assert s["last_agent_accuracy"] > 0.99


def test_wrong_cascade_rate_matches_theory_for_both_tie_rules():
    for tie in c.TIE_RULES:
        s = c.summarize(seed=1, runs=6000, n=40, p=0.55, tie=tie)
        assert s["cascade_rate"] > 0.999
        assert s["wrong_rate"] == pytest.approx(c.theory_wrong_cascade(0.55, tie), abs=0.02)
    assert c.theory_wrong_cascade(0.55, "signal") == pytest.approx(0.2025 / 0.505)
    # Tossing a coin when indifferent locks in sooner and errs more often.
    assert c.theory_wrong_cascade(0.55, "flip") > c.theory_wrong_cascade(0.55, "signal")


def test_documented_result_exact_numbers():
    # The README headline: python3 simulations/cascade/cascade.py --seed 1
    s = c.summarize(seed=1, runs=10000, n=40, p=0.55)
    assert s["wrong_rate"] == pytest.approx(0.408, abs=0.0005)
    assert s["wrong_by_2"] == pytest.approx(0.208, abs=0.0005)
    assert s["wrong_by_4"] == pytest.approx(0.309, abs=0.0005)
    assert s["median_start"] == 2.0
    # Exact chance of two wrong signals in a row.
    assert s["wrong_by_2"] == pytest.approx((1 - 0.55) ** 2, abs=0.015)


def test_public_signal_breaks_most_wrong_cascades():
    weak = c.fragility(seed=1, runs=6000, public_precision=0.55)
    strong = c.fragility(seed=1, runs=6000, public_precision=0.70)
    # One public signal no better than a private one reopens about p of them.
    assert weak["wrong_broken"] == pytest.approx(0.55, abs=0.03)
    assert weak["wrong_ends_correct"] < weak["wrong_broken"]
    # A 0.70 signal outweighs the whole herd and flips the cascade outright.
    assert strong["wrong_broken"] == pytest.approx(0.70, abs=0.03)
    assert strong["wrong_ends_correct"] == pytest.approx(strong["wrong_broken"])
    # The same shock also breaks correct cascades when the signal is wrong.
    assert strong["correct_broken"] == pytest.approx(0.30, abs=0.03)


def test_experts_break_wrong_cascades_and_more_experts_protect_correct_ones():
    one = c.fragility(seed=1, runs=6000, expert_precision=0.70, n_experts=1)
    three = c.fragility(seed=1, runs=6000, expert_precision=0.70, n_experts=3)
    assert one["wrong_broken"] == pytest.approx(0.70, abs=0.03)
    assert three["wrong_ends_correct"] > 0.55
    assert three["correct_ends_wrong"] < one["correct_ends_wrong"] - 0.05
    # An expert no sharper than two ordinary signals cannot break a cascade.
    q = 1 / (1 + math.exp(-1.9 * c.llr(0.55)))
    dull = c.fragility(seed=1, runs=1000, expert_precision=q)
    assert dull["wrong_broken"] == 0.0


def test_under_follow_variant_locks_in_later_and_errs_less():
    bayes = c.summarize(seed=1, runs=6000)
    under = c.summarize(seed=1, runs=6000, own_weight=2.0)
    assert under["mean_start"] > bayes["mean_start"] + 2
    assert under["wrong_rate"] < bayes["wrong_rate"] - 0.03
    assert under["wrong_by_4"] < bayes["wrong_by_4"] / 2
    assert under["last_agent_accuracy"] > bayes["last_agent_accuracy"]
    # With weight 2 a cascade needs a lead of three signals, not two.
    exact = 0.45 ** 3 / (0.45 ** 3 + 0.55 ** 3)
    assert under["wrong_rate"] == pytest.approx(exact, abs=0.02)


def test_bad_arguments_are_rejected():
    rng = np.random.default_rng(0)
    with pytest.raises(ValueError):
        c.simulate(rng, p=0.4)
    with pytest.raises(ValueError):
        c.simulate(rng, p=1.0)
    with pytest.raises(ValueError):
        c.simulate(rng, tie="random")
    with pytest.raises(ValueError):
        c.simulate(rng, own_weight=0)
    with pytest.raises(ValueError):
        c.fragility(public_precision=0.7, expert_precision=0.7)
    with pytest.raises(ValueError):
        c.fragility(at=40, n=40)


def test_command_line_prints_headline(capsys):
    c.main(["--seed", "1", "--runs", "300", "--agents", "20", "--at", "10"])
    out = capsys.readouterr().out
    assert "on the wrong action" in out
    assert "under-follow variant" in out
    assert "none (control)" in out
