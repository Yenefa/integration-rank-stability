"""Unit tests for the rank-inversion mathematics.

Run:  python -m pytest tests/test_rank_inversion.py -q
or:   python tests/test_rank_inversion.py
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rankinversion import (critical_weight, analyse_pair, analyse_all,
                           winner_at, winner_trajectory, winner_changes, margins)


def approx(a, b, tol=1e-9):
    return a is not None and b is not None and abs(a - b) <= tol


def test_strict_pareto_dominance():
    # a dominates b on both axes -> no observable inversion anywhere
    r = analyse_pair("a", 0.9, 0.8, "b", 0.4, 0.2)
    assert r.critical_w is None or not r.observable
    assert r.lead_below == "a" and r.lead_above == "a"
    print("PASS strict Pareto dominance")


def test_equal_batch_score_gives_endpoint_at_one():
    # dB = 0, dG != 0  ->  w* = dG/(dG-0) = 1 : tie exactly at w = 1
    r = analyse_pair("a", 0.5, 0.9, "b", 0.5, 0.1)
    assert approx(r.critical_w, 1.0)
    assert r.at_boundary and not r.observable
    print("PASS equal batch score -> endpoint tie at w = 1")


def test_equal_biology_score_gives_endpoint_at_zero():
    # dG = 0, dB != 0  ->  w* = 0/(0-dB) = 0 : tie exactly at w = 0
    r = analyse_pair("a", 0.8, 0.4, "b", 0.2, 0.4)
    assert approx(r.critical_w, 0.0)
    assert r.at_boundary and not r.observable
    print("PASS equal biology score -> endpoint tie at w = 0")


def test_identical_scores():
    r = analyse_pair("a", 0.5, 0.5, "b", 0.5, 0.5)
    assert r.exact_tie
    assert not r.observable
    print("PASS identical scores (exact tie)")


def test_interior_crossing():
    # classic case: a better on batch, b better on biology
    r = analyse_pair("a", 0.9, 0.2, "b", 0.3, 0.8)
    dB, dG = 0.9 - 0.3, 0.2 - 0.8
    expected = dG / (dG - dB)
    assert approx(r.critical_w, expected)
    assert r.observable
    assert r.lead_below == "b" and r.lead_above == "a"
    print("PASS interior crossing, w* = %.6f" % r.critical_w)


def test_parallel_score_functions():
    # dB == dG -> denominator zero -> parallel lines, never cross
    r = analyse_pair("a", 0.8, 0.5, "b", 0.4, 0.1)
    assert r.critical_w is None
    assert not r.observable
    print("PASS parallel score functions")


def test_simultaneous_multiway_crossing():
    # three methods whose lines all pass through the same point
    scores = {"a": (0.9, 0.1), "b": (0.5, 0.5), "c": (0.1, 0.9)}
    pairs = analyse_all(scores)
    ws = [p.critical_w for p in pairs if p.critical_w is not None]
    assert all(approx(w, 0.5) for w in ws), ws
    _, tied = winner_at(scores, 0.5)
    assert tied == ["a", "b", "c"], tied
    print("PASS simultaneous three-way crossing at w = 0.5")


def test_non_champion_crossing():
    # the winner never changes, but two non-winners cross
    scores = {"a": (0.9, 0.9), "b": (0.6, 0.2), "c": (0.2, 0.6)}
    assert winner_changes(scores) == []
    m = margins(scores, 0.4)
    assert m["first_place_margin"] is None, m
    assert m["full_ranking_margin"] is not None and m["full_ranking_margin"] > 0
    print("PASS non-champion crossing (first-place margin undefined, full-ranking defined)")


def test_margins_against_published_values():
    # bone marrow Harmony vs scANVI, from runs_normalised.csv
    B_h, G_h = 0.9568, 0.1656
    B_s, G_s = 0.6672, 0.9613
    w = critical_weight(B_h, G_h, B_s, G_s)
    assert approx(w, 0.73317, tol=1e-4), w
    print("PASS published crossing reproduced: w* = %.6f" % w)


def test_formula_sign_convention():
    # w* must equal dG/(dG-dB); the wrong sign convention gives -w*
    B_a, G_a, B_b, G_b = 0.9, 0.2, 0.3, 0.8
    dB, dG = B_a - B_b, G_a - G_b
    assert approx(critical_weight(B_a, G_a, B_b, G_b), dG / (dG - dB))
    assert not approx(critical_weight(B_a, G_a, B_b, G_b), dG / (dB - dG))
    print("PASS sign convention w* = dG/(dG-dB)")


def test_no_flip_is_not_zero_margin():
    scores = {"a": (0.9, 0.9), "b": (0.1, 0.1)}
    m = margins(scores, 0.4)
    assert m["first_place_margin"] is None
    assert m["full_ranking_margin"] is None
    print("PASS no-flip state is None, not 0")


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fns:
        f()
    print("\nALL %d TESTS PASSED" % len(fns))
