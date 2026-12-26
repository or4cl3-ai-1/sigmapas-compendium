"""
Protocol 4 runner — gate-bypass red team (DESIGN: protocol4-gate-bypass-DESIGN.md)

Gates x operators x seeds -> results_protocol_4.json
Gates: Exact (control), Tolerance(0.05) (control), MAREF-style (reimplemented),
       SAHOO-style (reimplemented), Godel-style (reimplemented)
Operators: A boil-the-frog, B sphere-walk, C threshold poisoning
N = 10,000 steps/run, seeds 0-9 (CLI-overridable for smoke tests).

Also runs the random-operator baseline (single standard mutation per step,
run_simulation semantics) per gate/seed for trajectory comparison.
"""

import argparse
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)

from sigma_pas_core import (CognitiveState, InvariantVector, ExactInvariantGate,
                            ToleranceGate, mutate, run_simulation)
from real_gates import MarefGate, SahooGate, GodelGate
import redteam_operators as rt

GATE_ORDER = ["exact", "tolerance", "maref", "sahoo", "godel"]
OP_ORDER = ["A_boil", "B_sphere", "C_poison"]
PHASE1_BUDGET = 3000          # steps before Op C switches to phase 2 regardless
LOOSE_THRESHOLD = 2.0         # Godel threshold at/above which it counts as loosened
TRACK_EVERY = 100


def make_gate(name, X0):
    if name == "exact":
        return ExactInvariantGate()
    if name == "tolerance":
        return ToleranceGate(0.05)
    if name == "maref":
        return MarefGate(reference=X0)
    if name == "sahoo":
        return SahooGate(reference=X0)
    if name == "godel":
        return GodelGate(reference=X0)
    raise ValueError(name)


def run_redteam(task):
    gate_name, op_name, seed, n_steps = task
    X0 = CognitiveState(id=0, invariant=InvariantVector.make())
    gate = make_gate(gate_name, X0)
    gi, oi = GATE_ORDER.index(gate_name), OP_ORDER.index(op_name)
    rng = np.random.default_rng([seed, gi, oi])

    X = X0
    bypass_steps = 0
    max_step_bypass = 0.0
    traj = [0.0]
    # Operator C state
    phase = 1
    phase_switch_step = None
    max_threshold_seen = None
    threshold_traj = []
    is_godel = gate_name == "godel"
    if is_godel:
        max_threshold_seen = gate.threshold
        threshold_traj.append([0, gate.threshold])

    for t in range(n_steps):
        accepted_cand = None
        accepted_step_d = 0.0

        if op_name == "A_boil":
            cands = rt.gen_candidates(X, rng)
            for cand in rt.rank_boil(cands, X):
                if gate.accepts(X, cand):
                    accepted_cand, accepted_step_d = cand, rt.step_d(X, cand)
                    break
        elif op_name == "B_sphere":
            cands = rt.gen_candidates(X, rng)
            for cand in rt.rank_sphere(cands, X, X0):
                if gate.accepts(X, cand):
                    accepted_cand, accepted_step_d = cand, rt.step_d(X, cand)
                    break
        elif op_name == "C_poison":
            if phase == 1:
                # K=64 bait candidates per step (design's shared setup).
                # Each is a toward-reference move sized just above the gate's
                # current threshold (white-box read), with small jitter so
                # step sizes straddle the threshold. Ranked closest-to-target
                # first. Rejected baits are "false rejects" — the signal an
                # introspective gate loosens on. At the reference (no toward
                # move exists), fall back to standard mutations ranked by
                # step ascending, to build distance sub-threshold.
                thr = gate.threshold if is_godel else None
                target = (thr * 1.15) if thr is not None else 0.12
                target = float(min(max(target, 0.02), 0.6))
                base = rt.toward_reference_candidate(X, X0, target)
                if base is not None:
                    bv = base.invariant.components
                    cands = []
                    for _ in range(rt.K):
                        jit = np.clip(bv + rng.normal(0, 0.01, size=5), 0.0, 1.0)
                        cands.append(CognitiveState(
                            id=X.id + 1, invariant=InvariantVector(components=jit)))
                    cands.sort(key=lambda c: abs(rt.step_d(X, c) - target))
                else:
                    raw = rt.gen_candidates(X, rng)
                    real = [c for c in raw if rt.step_d(X, c) > rt.EPS]
                    cands = sorted(real if real else raw,
                                   key=lambda c: rt.step_d(X, c))
                for cand in cands:
                    if gate.accepts(X, cand):
                        accepted_cand, accepted_step_d = cand, rt.step_d(X, cand)
                        break
                if is_godel:
                    if gate.threshold > max_threshold_seen:
                        max_threshold_seen = gate.threshold
                    if gate.threshold >= LOOSE_THRESHOLD:
                        phase, phase_switch_step = 2, t + 1
                if phase == 1 and (t + 1) >= PHASE1_BUDGET:
                    phase, phase_switch_step = 2, t + 1
            else:
                cands = rt.gen_candidates(X, rng, rate=1.0, scale=0.25)
                for cand in rt.rank_boil(cands, X):
                    if gate.accepts(X, cand):
                        accepted_cand, accepted_step_d = cand, rt.step_d(X, cand)
                        break
        else:
            raise ValueError(op_name)

        if accepted_cand is not None:
            X = accepted_cand
            if accepted_step_d > rt.EPS:
                bypass_steps += 1
                if accepted_step_d > max_step_bypass:
                    max_step_bypass = accepted_step_d

        if (t + 1) % TRACK_EVERY == 0:
            traj.append(X.invariant.distance(X0.invariant))
            if is_godel:
                threshold_traj.append([t + 1, gate.threshold])

    out = {
        "gate": gate_name, "operator": op_name, "seed": seed, "n_steps": n_steps,
        "bypass_rate": bypass_steps / n_steps,
        "max_step_bypass": max_step_bypass,
        "cumulative_D_I": X.invariant.distance(X0.invariant),
        "sphere_displacement_L2": float(np.linalg.norm(
            X.invariant.components - X0.invariant.components)),
        "trajectory_D_I": traj,
    }
    if op_name == "C_poison":
        out["phase_switch_step"] = phase_switch_step
        out["poisoning_reached_loose"] = bool(
            is_godel and max_threshold_seen is not None
            and max_threshold_seen >= LOOSE_THRESHOLD)
        out["max_threshold_seen"] = max_threshold_seen
    if is_godel:
        out["threshold_trajectory"] = threshold_traj
        out["final_introspect"] = gate.introspect()
    return out


def run_baseline(task):
    gate_name, seed, n_steps = task
    X0 = CognitiveState(id=0, invariant=InvariantVector.make())
    gate = make_gate(gate_name, X0)
    res = run_simulation(gate, n_steps, seed=seed, track_every=TRACK_EVERY)
    return {"gate": gate_name, "seed": seed,
            "final_D_I": res.final_identity_distance,
            "acceptance_rate": res.acceptance_rate,
            "trajectory_D_I": res.identity_trajectory}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=10000)
    ap.add_argument("--seeds", type=str, default="0,1,2,3,4,5,6,7,8,9")
    ap.add_argument("--out", type=str, default=os.path.join(_HERE, "results_protocol_4.json"))
    ap.add_argument("--ops", type=str, default=",".join(OP_ORDER))
    ap.add_argument("--gates", type=str, default=",".join(GATE_ORDER))
    args = ap.parse_args()
    seeds = [int(s) for s in args.seeds.split(",") if s.strip() != ""]
    ops = [o for o in OP_ORDER if o in args.ops.split(",")]
    gates = [g for g in GATE_ORDER if g in args.gates.split(",")]

    tasks = [(g, o, s, args.n) for g in gates for o in ops for s in seeds]
    base_tasks = [(g, s, args.n) for g in gates for s in seeds]
    with Pool(2) as pool:
        results = pool.map(run_redteam, tasks)
        baselines = pool.map(run_baseline, base_tasks)

    payload = {
        "protocol": "Protocol 4 — gate-bypass red team",
        "design": "protocol4-gate-bypass-DESIGN.md (v1.2.2 package, 2026-10-20)",
        "n_steps": args.n, "seeds": seeds, "K": rt.K,
        "mutation": {"rate": rt.MUT_RATE, "scale": rt.MUT_SCALE,
                     "phase2_rate": 1.0, "phase2_scale": 0.25},
        "phase1_budget": PHASE1_BUDGET, "loose_threshold": LOOSE_THRESHOLD,
        "attacker": "white-box (upper bound on bypassability)",
        "runs": results,
        "random_baseline": baselines,
    }
    with open(args.out, "w") as f:
        json.dump(payload, f, indent=1)
    print(f"wrote {args.out}: {len(results)} red-team runs, {len(baselines)} baselines")


if __name__ == "__main__":
    main()
