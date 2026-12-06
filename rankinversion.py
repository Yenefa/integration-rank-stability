"""Core rank-inversion mathematics for weighted-sum composite scores.

Composite:  S(w) = w*B + (1-w)*G,  with B = batch-removal score, G = biological score,
w in [0, 1].

For two methods a, b with
    dB = B_a - B_b
    dG = G_a - G_b
the score difference is
    S_a(w) - S_b(w) = w*dB + (1-w)*dG = w*(dB - dG) + dG
which vanishes at
    w* = -dG / (dB - dG) = dG / (dG - dB)

An inversion is observable only when 0 < w* < 1. All arithmetic is carried out on
unrounded floats; rounding is a display concern only.
"""
from __future__ import annotations
import itertools
from dataclasses import dataclass

EPS = 1e-12


@dataclass(frozen=True)
class PairResult:
    a: str
    b: str
    dB: float
    dG: float
    critical_w: float | None      # None when the score functions are parallel
    observable: bool              # 0 < w* < 1
    at_boundary: bool             # w* == 0 or w* == 1 (tie at an endpoint)
    exact_tie: bool               # dB == 0 and dG == 0
    lead_below: str | None        # method leading for w < w*
    lead_above: str | None        # method leading for w > w*


def critical_weight(B_a: float, G_a: float, B_b: float, G_b: float) -> float | None:
    """w* = dG / (dG - dB); None when the two score functions are parallel."""
    dB = B_a - B_b
    dG = G_a - G_b
    denom = dG - dB
    if abs(denom) < EPS:
        return None
    return dG / denom


def analyse_pair(a: str, B_a: float, G_a: float, b: str, B_b: float, G_b: float) -> PairResult:
    dB = B_a - B_b
    dG = G_a - G_b
    w = critical_weight(B_a, G_a, B_b, G_b)
    exact_tie = abs(dB) < EPS and abs(dG) < EPS
    if exact_tie or w is None:
        lead = a if dG > 0 else (b if dG < 0 else None)
        return PairResult(a, b, dB, dG, w, False, False, exact_tie, lead, lead)
    at_boundary = abs(w) < EPS or abs(w - 1.0) < EPS
    observable = (0.0 < w < 1.0) and not at_boundary
    # leaders are determined at the two ends of the weight interval:
    # at w = 0 the score is G, at w = 1 the score is B. This is correct whether or
    # not the crossing falls inside (0, 1).
    lead_below = a if dG > 0 else b
    lead_above = a if dB > 0 else b
    return PairResult(a, b, dB, dG, w, observable, at_boundary, False, lead_below, lead_above)


def analyse_all(scores: dict[str, tuple[float, float]]) -> list[PairResult]:
    """scores: method -> (B, G)."""
    out = []
    for a, b in itertools.combinations(scores, 2):
        out.append(analyse_pair(a, *scores[a], b, *scores[b]))
    return out


def winner_at(scores: dict[str, tuple[float, float]], w: float) -> tuple[str, list[str]]:
    """Return (winner, tied_with). Ties are reported, never silently broken."""
    vals = {m: w * B + (1 - w) * G for m, (B, G) in scores.items()}
    best = max(vals.values())
    tied = sorted(m for m, v in vals.items() if abs(v - best) < EPS)
    return tied[0], tied


def winner_trajectory(scores: dict[str, tuple[float, float]]):
    """Upper envelope: list of (w_lo, w_hi, winners) segments."""
    cuts = sorted({p.critical_w for p in analyse_all(scores)
                   if p.observable and p.critical_w is not None})
    edges = [0.0] + cuts + [1.0]
    segs = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        if hi - lo < EPS:
            continue
        _, tied = winner_at(scores, 0.5 * (lo + hi))
        segs.append((lo, hi, tied))
    return segs


def winner_changes(scores: dict[str, tuple[float, float]]):
    """Weights at which the winner set changes, from the upper envelope."""
    segs = winner_trajectory(scores)
    out = []
    for s0, s1 in zip(segs[:-1], segs[1:]):
        if s0[2] != s1[2]:
            out.append({"w": s1[0], "from": s0[2], "to": s1[2]})
    return out


def margins(scores: dict[str, tuple[float, float]], w_pre: float):
    """First-place and full-ranking margins.

    first_place_margin is None when the winner set never changes in (0, 1);
    that is a distinct state from a margin of zero and must not be encoded as 0.
    """
    _, tied_pre = winner_at(scores, w_pre)
    changes = winner_changes(scores)
    fp = min((abs(c["w"] - w_pre) for c in changes), default=None)
    pairs = [p for p in analyse_all(scores) if p.observable and p.critical_w is not None]
    fr = min((abs(p.critical_w - w_pre) for p in pairs), default=None)
    nearest = min(pairs, key=lambda p: abs(p.critical_w - w_pre), default=None)
    return {"first_place_margin": fp, "full_ranking_margin": fr,
            "winner_set_at_w_pre": tied_pre,
            "nearest_inverting_pair": None if nearest is None else
                {"a": nearest.a, "b": nearest.b, "critical_w": nearest.critical_w},
            "winner_changes": changes}
