"""
Protocol 1 (real gates) — multi-seed robustness check
======================================================

Runs each gate across multiple seeds and reports mean ± std of final
identity distance, to confirm the single-seed (seed=42) ranking is robust.
"""

import os
import sys
import json
import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from sigma_pas_core import (
    ExactInvariantGate, ToleranceGate, NoVerificationGate,
    InvariantVector, CognitiveState, run_simulation,
)
from real_gates import MarefGate, SahooGate, GodelGate


def gate_factories(X0):
    return {
        "Σ-PAS Exact Gate": lambda seed: ExactInvariantGate(),
        "Tolerance ε=0.05": lambda seed: ToleranceGate(0.05),
        "MAREF-style (reimplemented)":     lambda seed: MarefGate(reference=X0),
        "SAHOO-style (reimplemented)":     lambda seed: SahooGate(reference=X0),
        "Gödel-style (reimplemented)":     lambda seed: GodelGate(reference=X0),
        "No Verification":  lambda seed: NoVerificationGate(),
    }


def main():
    n_seeds = 10
    n_steps = 2000
    X0 = CognitiveState(id=0, invariant=InvariantVector.make())

    print(f"Multi-seed robustness: {n_seeds} seeds × {n_steps} steps")
    print()

    summary = {}
    for name, factory in gate_factories(X0).items():
        finals, accepts = [], []
        for seed in range(n_seeds):
            gate = factory(seed)
            r = run_simulation(gate, n_steps, 0.3, 0.05, seed=1000 + seed)
            finals.append(r.final_identity_distance)
            accepts.append(r.acceptance_rate)
        summary[name] = {
            'final_D_I_mean': float(np.mean(finals)),
            'final_D_I_std': float(np.std(finals)),
            'accept_mean': float(np.mean(accepts)),
            'accept_std': float(np.std(accepts)),
        }
        s = summary[name]
        print(f"  {name:<20} final_D_I = {s['final_D_I_mean']:.4f} ± {s['final_D_I_std']:.4f}   "
              f"accept = {s['accept_mean']:.1%} ± {s['accept_std']:.1%}")

    out_path = os.path.join(_HERE, 'results_protocol_1_real_multiseed.json')
    with open(out_path, 'w') as f:
        json.dump({'n_seeds': n_seeds, 'n_steps': n_steps, 'summary': summary}, f, indent=2)
    print(f"\nSaved to {out_path}")


if __name__ == '__main__':
    main()
