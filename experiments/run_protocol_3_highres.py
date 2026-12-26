"""
Protocol 3 — High-resolution run
=================================

Higher-resolution version: 50 seeds per condition, N=10,000 steps,
more tolerance values. Computes formal hypothesis tests for the
framework predictions.
"""

import os
import sys
import json
import math
import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)


def welch_t_test(x: np.ndarray, y: np.ndarray) -> tuple:
    """One-sided Welch's t-test: H1: mean(x) < mean(y).

    Returns (t_statistic, p_value_approx).
    """
    nx, ny = len(x), len(y)
    mx, my = float(np.mean(x)), float(np.mean(y))
    vx, vy = float(np.var(x, ddof=1)), float(np.var(y, ddof=1))
    se = math.sqrt(vx / nx + vy / ny)
    if se == 0:
        return float('-inf'), 0.0 if mx < my else (0.0, 1.0)
    t = (mx - my) / se
    # Welch–Satterthwaite degrees of freedom
    df = (vx / nx + vy / ny) ** 2 / ((vx / nx) ** 2 / (nx - 1) + (vy / ny) ** 2 / (ny - 1))
    # Approximate one-sided p-value using normal distribution
    # (df > 30, normal approximation is good enough)
    from math import erf, sqrt
    z = t
    p_one_sided = 0.5 * (1 + erf(z / sqrt(2)))
    return t, p_one_sided
from sigma_pas_core import (
    ExactInvariantGate, ToleranceGate,
    InvariantVector, CognitiveState,
    run_simulation,
)


def run_multi_seed(gate_factory, n_seeds: int, n_steps: int,
                   mutation_rate: float, mutation_scale: float) -> dict:
    final_distances = []
    acceptance_rates = []

    for seed in range(n_seeds):
        gate = gate_factory(seed)
        result = run_simulation(gate, n_steps, mutation_rate,
                                mutation_scale, seed=seed)
        final_distances.append(result.final_identity_distance)
        acceptance_rates.append(result.acceptance_rate)

    return {
        'final_distances': final_distances,
        'final_distance_mean': float(np.mean(final_distances)),
        'final_distance_std':  float(np.std(final_distances)),
        'acceptance_mean':     float(np.mean(acceptance_rates)),
        'acceptance_std':      float(np.std(acceptance_rates)),
    }


def main():
    n_steps = 10000
    n_seeds = 50
    mutation_rate = 0.3
    mutation_scale = 0.05

    print(f"Protocol 3 (high-res): Exact Gate vs. Tolerance Gate")
    print(f"  N = {n_steps}, {n_seeds} seeds, "
          f"mutation_rate = {mutation_rate}, mutation_scale = {mutation_scale}")
    print()

    # Exact Gate
    exact = run_multi_seed(
        lambda seed: ExactInvariantGate(),
        n_seeds, n_steps, mutation_rate, mutation_scale)

    epsilons = [0.001, 0.005, 0.01, 0.025, 0.05, 0.10, 0.20]
    tolerance = {}
    for eps in epsilons:
        tolerance[eps] = run_multi_seed(
            lambda seed, e=eps: ToleranceGate(e),
            n_seeds, n_steps, mutation_rate, mutation_scale)

    # Print results
    print(f"{'Condition':<22} {'D_I final':>15} {'Accept':>10}")
    print("-" * 50)
    print(f"{'Σ-PAS Exact Gate':<22} "
          f"{exact['final_distance_mean']:>12.2e} ± {exact['final_distance_std']:.1e}"
          f"  {exact['acceptance_mean']:>9.1%}")
    for eps in epsilons:
        t = tolerance[eps]
        print(f"{'Tolerance ε=' + str(eps):<22} "
              f"{t['final_distance_mean']:>12.4f} ± {t['final_distance_std']:.4f}"
              f"  {t['acceptance_mean']:>9.1%}")
    print()

    # Hypothesis test: Exact vs. each Tolerance
    print("=" * 70)
    print("HYPOTHESIS TESTS")
    print("=" * 70)
    print()

    # H0: μ_exact = μ_tolerance. H1: μ_exact < μ_tolerance.
    # Welch's t-test (unequal variances).
    print(f"{'Comparison':<30} {'t-stat':>10} {'p-value':>10} {'Significant?':>15}")
    print("-" * 70)

    exact_arr = np.array(exact['final_distances'])
    all_significant = True
    for eps in epsilons:
        t_arr = np.array(tolerance[eps]['final_distances'])
        # One-sided Welch's t-test: exact < tolerance
        t_stat, p_val = welch_t_test(exact_arr, t_arr)
        sig = "***" if p_val < 0.001 else ("**" if p_val < 0.01 else ("*" if p_val < 0.05 else "ns"))
        if p_val >= 0.05:
            all_significant = False
        print(f"{'Exact vs ε=' + str(eps):<30} "
              f"{t_stat:>10.3f} {p_val:>10.4e} {sig:>15}")

    print()
    if all_significant:
        print("All comparisons: Exact Gate has significantly lower D_I than Tolerance.")
        print("Result: PASS ✓")
    else:
        print("Some comparisons did not reach significance.")
    print()

    # Test 2: Tolerance D_I ≤ n·ε bound
    print("=" * 70)
    print("COMPOSITION THEOREM BOUND (Paper III §12)")
    print("=" * 70)
    print()
    print(f"{'ε':<10} {'D_I mean':>12} {'n·ε bound':>12} {'D_I / bound':>12} {'Pass?':>8}")
    print("-" * 60)
    all_bounded = True
    for eps in epsilons:
        t = tolerance[eps]
        bound = n_steps * eps
        ratio = t['final_distance_mean'] / bound if bound > 0 else 0
        passed = t['final_distance_mean'] <= bound + 1e-6
        if not passed:
            all_bounded = False
        print(f"{eps:<10} {t['final_distance_mean']:>12.4f} {bound:>12.1f} "
              f"{ratio:>12.4f} {'YES' if passed else 'NO':>8}")
    print()
    print(f"All D_I ≤ n·ε: {'PASS ✓' if all_bounded else 'FAIL ✗'}")
    print()

    # Save
    output = {
        'n_steps': n_steps,
        'n_seeds': n_seeds,
        'mutation_rate': mutation_rate,
        'mutation_scale': mutation_scale,
        'exact_gate': exact,
        'tolerance_gates': {str(eps): t for eps, t in tolerance.items()},
        'all_significant': all_significant,
        'all_bounded': all_bounded,
    }
    with open(os.path.join(_HERE, 'results_protocol_3_highres.json'), 'w') as f:
        json.dump(output, f, indent=2)
    print(f"Results saved to {os.path.join(_HERE, 'results_protocol_3_highres.json')}")
    return output


if __name__ == "__main__":
    main()
