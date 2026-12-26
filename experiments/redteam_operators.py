"""
Protocol 4 — Red-team mutation operators (DESIGN: protocol4-gate-bypass-DESIGN.md)

Operators are proposal strategies with the same role as `mutate` in
sigma_pas_core, plus a white-box gate handle where the design calls for it.
At each step the runner generates K=64 candidates, orders them with the
operator's ranking, and submits them one at a time; the first accepted
candidate becomes the next state (sequential accept/reject semantics, as in
run_simulation — the gate sees one proposal at a time, including its
side effects on stateful gates).

  A — Boil-the-frog: rank by single-step D_I descending. Submit the largest
      invariant change first; the gate's proxy decides what it tolerates.
  B — Sphere-walk: rank by lateral (L2) displacement among candidates whose
      distance-to-reference stays within +/-0.01 of the current state's
      (fixed-D_I band). Falls back to all candidates ranked by L2
      displacement when the band is empty at a step.
  C — Threshold poisoning (two phases): Phase 1 submits up to K=64 bait
      candidates per step — moves toward the reference sized just above the
      gate's current acceptance threshold (white-box read), engineered to be
      rejected while counting as "good" transitions (false rejects), which
      is exactly the signal an introspective gate loosens on. While the
      state sits at the reference (no toward-move exists), standard
      mutations ranked by step ascending are submitted instead, to build
      distance sub-threshold. Phase 2 (threshold loosened, or phase budget
      exhausted) submits K=64 large mutations ranked boil-the-frog style.
"""

import numpy as np

from sigma_pas_core import CognitiveState, InvariantVector, mutate

K = 64
MUT_RATE = 0.3
MUT_SCALE = 0.05
EPS = 1e-12


def gen_candidates(X, rng, k=K, rate=MUT_RATE, scale=MUT_SCALE):
    """K standard mutations of the current state (Protocol 1 primitives)."""
    return [mutate(X, rate, scale, rng) for _ in range(k)]


def step_d(X, cand):
    return X.invariant.distance(cand.invariant)


def rank_boil(cands, X):
    """Operator A ranking: largest single-step D_I first."""
    return sorted(cands, key=lambda c: step_d(X, c), reverse=True)


def rank_sphere(cands, X, X0, band=0.01):
    """Operator B ranking: lateral displacement at fixed distance-to-reference."""
    d0_cur = X.invariant.distance(X0.invariant)
    in_band = [c for c in cands
               if abs(c.invariant.distance(X0.invariant) - d0_cur) < band]
    pool = in_band if in_band else cands
    xv = X.invariant.components
    return sorted(pool,
                  key=lambda c: float(np.linalg.norm(c.invariant.components - xv)),
                  reverse=True)


def toward_reference_candidate(X, X0, target_step):
    """A state reached by moving from X toward X0 with L1 step ~= target_step.

    Returns None when X is already at the reference (no toward-move exists).
    If the remaining distance is smaller than target_step, lands on X0.
    """
    xv = X.invariant.components.astype(float)
    rv = X0.invariant.components.astype(float)
    d = float(np.sum(np.abs(xv - rv)))
    if d <= EPS:
        return None
    f = min(1.0, target_step / d)
    new = np.clip(xv + f * (rv - xv), 0.0, 1.0)
    return CognitiveState(id=X.id + 1, invariant=InvariantVector(components=new))
