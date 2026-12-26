"""
Protocol 3: Identity preservation under architectural change
============================================================

Tests the framework's central new claim: the Exact Invariant Gate preserves
identity class across architectural changes, while the tolerance-only gate
does not.

Conditions:
  * Exact Gate (Σ-PAS treatment)
  * Tolerance Gate, ε ∈ {0.001, 0.01, 0.05, 0.10, 0.20}

Predictions (from Paper III §10):
  * Exact Gate: D_I(X_0, X_n) = 0 for all n
  * Tolerance ε: D_I(X_0, X_n) accumulates, ≤ n·ε

Multi-seed runs to compute error bars.
"""

import os
import sys
import json
import time
import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from sigma_pas_core import (
    ExactInvariantGate, ToleranceGate, InvariantVector, CognitiveState,
    run_simulation,
)


def run_multi_seed(gate_factory, n_seeds: int, n_steps: int,
                   mutation_rate: float, mutation_scale: float) -> dict:
    """Run with multiple seeds and aggregate."""
    final_distances = []
    max_distances = []
    acceptance_rates = []

    for seed in range(n_seeds):
        gate = gate_factory(seed)
        result = run_simulation(gate, n_steps, mutation_rate,
                                mutation_scale, seed=seed)
        final_distances.append(result.final_identity_distance)
        max_distances.append(result.max_identity_distance)
        acceptance_rates.append(result.acceptance_rate)

    return {
        'final_distance_mean': float(np.mean(final_distances)),
        'final_distance_std':  float(np.std(final_distances)),
        'max_distance_mean':   float(np.mean(max_distances)),
        'max_distance_std':    float(np.std(max_distances)),
        'acceptance_mean':     float(np.mean(acceptance_rates)),
        'acceptance_std':      float(np.std(acceptance_rates)),
        'final_distances':     final_distances,
    }


def main():
    n_steps = 5000
    n_seeds = 10
    mutation_rate = 0.3
    mutation_scale = 0.05

    print(f"Protocol 3: Exact Gate vs. Tolerance Gate")
    print(f"  N = {n_steps} steps, {n_seeds} seeds, "
          f"mutation_rate = {mutation_rate}, mutation_scale = {mutation_scale}")
    print()

    # Exact Gate (no parameter)
    print("Running Exact Gate...")
    exact_result = run_multi_seed(
        lambda seed: ExactInvariantGate(),
        n_seeds, n_steps, mutation_rate, mutation_scale
    )
    print(f"  Exact Gate:        D_I_final = {exact_result['final_distance_mean']:.6f} "
          f"± {exact_result['final_distance_std']:.6f}")
    print()

    # Tolerance Gates with various ε
    epsilons = [0.001, 0.01, 0.05, 0.10, 0.20]
    tolerance_results = {}
    print("Running Tolerance Gates...")
    for eps in epsilons:
        result = run_multi_seed(
            lambda seed, e=eps: ToleranceGate(e),
            n_seeds, n_steps, mutation_rate, mutation_scale
        )
        tolerance_results[eps] = result
        print(f"  Tolerance ε={eps:<6}: D_I_final = {result['final_distance_mean']:.6f} "
              f"± {result['final_distance_std']:.6f},  "
              f"accept = {result['acceptance_mean']:.1%}")
    print()

    print("=" * 70)
    print("FRAMEWORK PREDICTIONS vs. OBSERVATIONS")
    print("=" * 70)

    # Test 1: Exact Gate D_I = 0
    print(f"\nPrediction 1: Exact Gate maintains D_I = 0 for all t")
    print(f"  Observed: D_I_final = {exact_result['final_distance_mean']:.6f} "
          f"± {exact_result['final_distance_std']:.6f}")
    p1_pass = (exact_result['final_distance_mean'] < 1e-6
               and exact_result['final_distance_std'] < 1e-6)
    print(f"  Result: {'PASS ✓' if p1_pass else 'FAIL ✗'}")

    # Test 2: D_I accumulates for tolerance gates
    print(f"\nPrediction 2: Tolerance gate D_I accumulates, bounded by n·ε")
    for eps, result in tolerance_results.items():
        upper_bound = n_steps * eps
        ratio = result['final_distance_mean'] / upper_bound if upper_bound > 0 else 0
        print(f"  ε={eps:<6}: D_I = {result['final_distance_mean']:.4f}, "
              f"upper bound n·ε = {upper_bound:.1f}, ratio = {ratio:.4f}")
    print()

    # Test 3: D_I for tolerance ≤ n·ε (linear bound)
    print(f"\nPrediction 3: D_I(X_0, X_n) ≤ n·ε for tolerance gates")
    for eps, result in tolerance_results.items():
        upper_bound = n_steps * eps
        passed = result['final_distance_mean'] <= upper_bound + 0.01
        print(f"  ε={eps:<6}: D_I = {result['final_distance_mean']:.4f} "
              f"≤ n·ε = {upper_bound:.1f}  "
              f"{'PASS ✓' if passed else 'FAIL ✗'}")
    print()

    # Summary
    summary = {
        'n_steps': n_steps,
        'n_seeds': n_seeds,
        'mutation_rate': mutation_rate,
        'mutation_scale': mutation_scale,
        'exact_gate': exact_result,
        'tolerance_gates': {
            str(eps): result for eps, result in tolerance_results.items()
        },
        'predictions_passed': {
            'P1_exact_gate_zero_drift': p1_pass,
            'P3_tolerance_drift_bounded': all(
                result['final_distance_mean'] <= n_steps * eps + 0.01
                for eps, result in tolerance_results.items()
            ),
        },
    }

    with open(os.path.join(_HERE, 'results_protocol_3.json'), 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"Results saved to {os.path.join(_HERE, 'results_protocol_3.json')}")

    # Plot
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(10, 6))

        epsilons_full = [0.001, 0.01, 0.05, 0.10, 0.20]
        means = [tolerance_results[e]['final_distance_mean'] for e in epsilons_full]
        stds  = [tolerance_results[e]['final_distance_std'] for e in epsilons_full]
        ax.errorbar(epsilons_full, means, yerr=stds, fmt='o-', label='Tolerance Gate')

        # Exact gate as horizontal line at 0
        ax.axhline(y=exact_result['final_distance_mean'], color='red',
                   linestyle='--', label='Σ-PAS Exact Gate (D_I = 0)')

        # Linear bound n·ε
        bound_x = np.linspace(0, 0.20, 100)
        bound_y = n_steps * bound_x
        ax.plot(bound_x, bound_y, 'k:', alpha=0.5,
                label=f'Upper bound n·ε (n={n_steps})')

        ax.set_xlabel('Tolerance ε')
        ax.set_ylabel(f'Final identity distance D_I(X_0, X_{{{n_steps}}})')
        ax.set_title(f'Protocol 3: Identity drift vs. tolerance ε\n'
                     f'(N={n_steps} steps, {n_seeds} seeds)')
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.set_xlim(-0.01, 0.22)

        plt.tight_layout()
        plt.savefig(os.path.join(_HERE, 'protocol_3_results.png'), dpi=100,
                    bbox_inches='tight')
        print(f"Plot saved to {os.path.join(_HERE, 'protocol_3_results.png')}")
    except ImportError as e:
        print(f"(matplotlib not available: {e})")

    return summary


if __name__ == "__main__":
    main()
