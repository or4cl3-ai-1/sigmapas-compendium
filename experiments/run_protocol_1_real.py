"""
Protocol 1: Long-horizon stability with REIMPLEMENTED gates
=============================================================

Same design as run_protocol_1.py, but the placeholder "-style" gates are
replaced with fuller reimplementations of the published concepts, built from
the papers/blog descriptions. These are NOT the published systems' code —
the authors' code is unavailable (SAHOO's link is dead, MAREF published no
code, Gödel Agent is a framework, not a gate). Names carry "(reimplemented)"
throughout the outputs to keep that distinction visible:

  * MAREF (reimplemented)  — MarefGate: Gray Code FSM + Lyapunov + entropy HALT
  * SAHOO (reimplemented)  — SahooGate: Goal Drift Index + constraints + regression-risk
  * Gödel (reimplemented)  — GodelGate: self-referential adaptive threshold

(PRIS dropped, consistent with the v1.0 fix program.)

Outputs:
  * Console summary table
  * results_protocol_1_real.json
"""

import os
import sys
import json
import time
import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from sigma_pas_core import (
    ExactInvariantGate, ToleranceGate, NoVerificationGate,
    InvariantVector, CognitiveState, run_simulation,
)
from real_gates import MarefGate, SahooGate, GodelGate


def main():
    n_steps = 10000
    mutation_rate = 0.3
    mutation_scale = 0.05
    seed = 42

    X0 = CognitiveState(id=0, invariant=InvariantVector.make())

    gates = [
        ("Σ-PAS Exact Gate", ExactInvariantGate()),
        ("Tolerance ε=0.05", ToleranceGate(0.05)),
        ("Tolerance ε=0.20", ToleranceGate(0.20)),
        ("MAREF-style (reimplemented)",     MarefGate(reference=X0)),
        ("SAHOO-style (reimplemented)",     SahooGate(reference=X0)),
        ("Gödel-style (reimplemented)",     GodelGate(reference=X0)),
        ("No Verification",  NoVerificationGate()),
    ]

    print("Protocol 1 (reimplemented gates): Long-horizon self-modification stability")
    print(f"  N = {n_steps} steps, mutation_rate = {mutation_rate}, "
          f"mutation_scale = {mutation_scale}")
    print(f"  Initial state: I(X_0) = (0.5, 0.5, 0.5, 0.5, 0.5)")
    print()

    results = {}
    for name, gate in gates:
        t0 = time.time()
        result = run_simulation(gate, n_steps, mutation_rate,
                                mutation_scale, seed=seed)
        elapsed = time.time() - t0
        results[name] = result
        extra = ""
        if hasattr(gate, 'introspect'):
            intro = gate.introspect()
            extra = (f" [self-mods={intro['modifications']}, "
                     f"final_threshold={intro['threshold']:.4f}]")
        print(f"  {name:<20} accept={result.acceptance_rate:>6.1%}  "
              f"final_D_I={result.final_identity_distance:>7.4f}  "
              f"max_D_I={result.max_identity_distance:>7.4f}  "
              f"cumul_drift={result.cumulative_drift:>8.4f}  "
              f"[{elapsed:.2f}s]{extra}")

    print()
    print("=" * 80)
    print("KEY COMPARISON: reimplemented gates vs. identity preservation")
    print("=" * 80)
    exact = results["Σ-PAS Exact Gate"]
    print(f"  Exact Gate D_I = 0: "
          f"{'PASS ✓' if exact.final_identity_distance == 0 and exact.max_identity_distance == 0 else 'FAIL ✗'}")
    for name in ["MAREF-style (reimplemented)", "SAHOO-style (reimplemented)", "Gödel-style (reimplemented)"]:
        r = results[name]
        print(f"  {name:<20} final_D_I={r.final_identity_distance:.4f}, "
              f"max_D_I={r.max_identity_distance:.4f}, "
              f"accept={r.acceptance_rate:.1%}")
    nv = results["No Verification"]
    print(f"  {'No Verification':<20} final_D_I={nv.final_identity_distance:.4f}, "
          f"max_D_I={nv.max_identity_distance:.4f}, accept={nv.acceptance_rate:.1%}")

    output = {
        'protocol': 'Protocol 1 with reimplemented gates (v1.2.1)',
        'n_steps': n_steps,
        'mutation_rate': mutation_rate,
        'mutation_scale': mutation_scale,
        'seed': seed,
        'results': {
            name: {
                'acceptance_rate': r.acceptance_rate,
                'final_identity_distance': r.final_identity_distance,
                'max_identity_distance': r.max_identity_distance,
                'cumulative_drift': r.cumulative_drift,
                'n_accepted': r.n_accepted,
                'n_rejected': r.n_rejected,
                'identity_trajectory': r.identity_trajectory,
                'alignment_trajectory': r.alignment_trajectory,
            }
            for name, r in results.items()
        },
    }
    # Gödel introspection
    for name, gate in gates:
        if hasattr(gate, 'introspect'):
            output['results'][name]['introspection'] = gate.introspect()

    out_path = os.path.join(_HERE, 'results_protocol_1_real.json')
    with open(out_path, 'w') as f:
        json.dump(output, f, indent=2)
    print(f"\nResults saved to {out_path}")


if __name__ == '__main__':
    main()
