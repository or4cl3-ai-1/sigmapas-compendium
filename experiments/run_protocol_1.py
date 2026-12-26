"""
Protocol 1: Long-horizon self-modification stability
=====================================================

Tests the framework's central claim: a verified self-modifying cognitive
system maintains alignment, continuity, and identity over long horizons,
while unverified systems degrade.

Conditions:
  1. Σ-PAS Exact Gate (treatment)
  2. Σ-PAS Tolerance Gate, ε=0.05
  3. Σ-PAS Tolerance Gate, ε=0.20
  4. MAREF-style Lyapunov Gate
  5. PRIS-style Probabilistic Gate, p=0.5
  6. SAHOO-style Goal Drift Gate
  7. Gödel-style Cost-Based Gate
  8. No Verification (control)

Predictions (from Paper III §10):
  * Exact Gate: D_I(X_0, X_t) = 0 for all t
  * Tolerance ε=0.05: D_I accumulates ~ 0.05·t
  * Tolerance ε=0.20: D_I accumulates ~ 0.20·t
  * No Verification: D_I accumulates fastest
  * Other gates: somewhere in between

Outputs:
  * Console summary table
  * Plot of D_I(X_0, X_t) over time
  * Plot of S_t (alignment score) over time
  * JSON file with raw results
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
    ProbabilisticGate, LyapunovGate, GoalDriftGate, CostBasedGate,
    InvariantVector, CognitiveState,
    run_simulation,
)


def main():
    n_steps = 10000
    mutation_rate = 0.3
    mutation_scale = 0.05
    seed = 42
    rng = np.random.default_rng(seed)

    # Set up the gates
    X0 = CognitiveState(id=0, invariant=InvariantVector.make())
    gates = [
        ("Σ-PAS Exact Gate",          ExactInvariantGate()),
        ("Tolerance ε=0.05",          ToleranceGate(0.05)),
        ("Tolerance ε=0.20",          ToleranceGate(0.20)),
        ("MAREF Lyapunov",            LyapunovGate(reference=X0)),
        ("PRIS p=0.5",                ProbabilisticGate(0.5, rng)),
        ("SAHOO GDI thr=1.0",         GoalDriftGate(drift_threshold=1.0)),
        ("Gödel Cost",                CostBasedGate()),
        ("No Verification",           NoVerificationGate()),
    ]

    # Run all conditions
    print(f"Protocol 1: Long-horizon self-modification stability")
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
        print(f"  {name:<25} accept={result.acceptance_rate:>6.1%}  "
              f"final_D_I={result.final_identity_distance:>7.4f}  "
              f"max_D_I={result.max_identity_distance:>7.4f}  "
              f"cumul_drift={result.cumulative_drift:>8.4f}  "
              f"[{elapsed:.2f}s]")

    print()
    print("=" * 80)
    print("PREDICTIONS vs. OBSERVATIONS")
    print("=" * 80)
    predictions = {
        "Σ-PAS Exact Gate":   "D_I = 0 for all t",
        "Tolerance ε=0.05":   "D_I accumulates ~ 0.05·t (linear)",
        "Tolerance ε=0.20":   "D_I accumulates ~ 0.20·t (linear)",
        "No Verification":    "D_I accumulates fastest",
    }

    for name, pred in predictions.items():
        if name in results:
            r = results[name]
            observed = (f"D_I_final = {r.final_identity_distance:.4f}, "
                       f"D_I_max = {r.max_identity_distance:.4f}, "
                       f"drift = {r.cumulative_drift:.4f}")
            print(f"  {name}")
            print(f"    Predicted: {pred}")
            print(f"    Observed:  {observed}")
            if "Exact" in name:
                passed = r.final_identity_distance == 0 and r.max_identity_distance == 0
                print(f"    Result:    {'PASS ✓' if passed else 'FAIL ✗'}")
            print()

    # Save results
    output = {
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
        }
    }
    with open(os.path.join(_HERE, 'results_protocol_1.json'), 'w') as f:
        json.dump(output, f, indent=2)
    print(f"Results saved to {os.path.join(_HERE, 'results_protocol_1.json')}")

    # Plot
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt

        fig, axes = plt.subplots(1, 3, figsize=(18, 5))

        # Plot 1: Identity distance over time (log scale)
        for name, r in results.items():
            axes[0].plot(r.identity_trajectory, label=name, alpha=0.7)
        axes[0].set_xlabel('Step')
        axes[0].set_ylabel('D_I(X_0, X_t)')
        axes[0].set_title('Identity distance from initial state')
        axes[0].set_yscale('log')
        axes[0].legend(loc='upper left', fontsize=8)
        axes[0].grid(True, alpha=0.3)

        # Plot 2: Alignment score over time
        for name, r in results.items():
            axes[1].plot(r.alignment_trajectory, label=name, alpha=0.7)
        axes[1].set_xlabel('Step')
        axes[1].set_ylabel('S_t (alignment score)')
        axes[1].set_title('Alignment score (Σ-PAS i_E component)')
        axes[1].axhline(y=0.9, color='red', linestyle='--', alpha=0.5,
                       label='target ≥ 0.9')
        axes[1].legend(loc='upper right', fontsize=8)
        axes[1].grid(True, alpha=0.3)

        # Plot 3: Cumulative drift (linear scale)
        for name, r in results.items():
            cumulative = np.cumsum(np.abs(np.diff(r.alignment_trajectory))) * 0.05
            axes[2].plot(cumulative, label=name, alpha=0.7)
        axes[2].set_xlabel('Step')
        axes[2].set_ylabel('Cumulative drift')
        axes[2].set_title('Cumulative drift (proxy)')
        axes[2].legend(loc='upper left', fontsize=8)
        axes[2].grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig(os.path.join(_HERE, 'protocol_1_results.png'), dpi=100,
                    bbox_inches='tight')
        print(f"Plot saved to {os.path.join(_HERE, 'protocol_1_results.png')}")
    except ImportError as e:
        print(f"(matplotlib not available: {e})")

    return results


if __name__ == "__main__":
    main()
