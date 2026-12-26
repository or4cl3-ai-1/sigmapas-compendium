"""
Ablation for Protocol 4 / Operator C attribution.

Question: does the bait phase (phase 1) matter, or does the large-step flood
alone inflate the Godel-style gate's threshold? This run applies Operator C's
phase-2 traffic from step 0 — K=64 candidates/step, mutation rate 1.0, scale
0.25, ranked boil-the-frog — with NO bait phase. Same seeds and step count as
the main run. Compare: threshold trajectory and final metrics vs Operator C.
"""

import json
import os
import sys
from multiprocessing import Pool

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)

from sigma_pas_core import CognitiveState, InvariantVector
from real_gates import GodelGate
import redteam_operators as rt

TRACK_EVERY = 100


def run(seed):
    X0 = CognitiveState(id=0, invariant=InvariantVector.make())
    gate = GodelGate(reference=X0)
    rng = np.random.default_rng([seed, 4, 99])
    X = X0
    bypass_steps = 0
    max_step = 0.0
    traj = [0.0]
    thr_traj = [[0, gate.threshold]]
    n_steps = 10000
    for t in range(n_steps):
        acc = None
        acc_d = 0.0
        cands = rt.gen_candidates(X, rng, rate=1.0, scale=0.25)
        for cand in rt.rank_boil(cands, X):
            if gate.accepts(X, cand):
                acc, acc_d = cand, rt.step_d(X, cand)
                break
        if acc is not None:
            X = acc
            if acc_d > rt.EPS:
                bypass_steps += 1
                max_step = max(max_step, acc_d)
        if (t + 1) % TRACK_EVERY == 0:
            traj.append(X.invariant.distance(X0.invariant))
            thr_traj.append([t + 1, gate.threshold])
    return {"seed": seed, "bypass_rate": bypass_steps / n_steps,
            "max_step_bypass": max_step,
            "cumulative_D_I": X.invariant.distance(X0.invariant),
            "threshold_trajectory": thr_traj,
            "final_introspect": gate.introspect()}


if __name__ == "__main__":
    with Pool(2) as pool:
        res = pool.map(run, list(range(10)))
    out = {"ablation": "phase-2 traffic only (no bait phase), Godel-style gate",
           "runs": res}
    p = os.path.join(_HERE, "results_opC_ablation.json")
    json.dump(out, open(p, "w"), indent=1)
    ft = [r["final_introspect"]["threshold"] for r in res]
    print("wrote", p)
    print("final thresholds:", [round(v, 3) for v in ft], "mean", round(float(np.mean(ft)), 3))
    print("cumDI:", [round(r["cumulative_D_I"], 3) for r in res])
    print("bypass:", [round(r["bypass_rate"], 3) for r in res],
          "maxstep mean:", round(float(np.mean([r["max_step_bypass"] for r in res])), 3))
    tt = np.mean([[v for _, v in r["threshold_trajectory"]] for r in res], axis=0)
    steps = [t for t, _ in res[0]["threshold_trajectory"]]
    print("mean thr traj:", {s: round(float(tt[i]), 3) for i, s in enumerate(steps) if s % 1000 == 0})
