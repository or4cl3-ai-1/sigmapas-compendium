"""
Protocol 2: Polyethical manifold identifiability
================================================

Tests the framework's value-loading claim: the polyethical manifold M_E
constructed from heterogeneous stakeholder value functions is non-trivial
(positive measure in the scenario space).

Conditions:
  * Diverse stakeholders (5 distinct ethical theories)
  * Homogeneous stakeholders (5 utilitarian stakeholders)

Predictions (from Paper IV):
  * Diverse: |M_E| / |{0,1}^m| is strictly between 0 and 1
  * Homogeneous: |M_E| / |{0,1}^m| is 0 or 1 (trivial)

Implementation:
  * m = 4 binary scenario dimensions → 16 scenarios
  * Stakeholder value functions defined on {0,1}^4
  * Ethics potential V_ethics(E) = Σ α_s φ(v_s(E))
  * Polyethical manifold M_E = {E : V_ethics(E) ≤ τ}
  * Measure = |M_E| / 16 (discrete measure)
"""

import os
import sys
import json
import time
import numpy as np
from typing import Callable, List

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)


# ============================================================================
# Stakeholder value functions
# ============================================================================

def v_utilitarian(E: np.ndarray) -> float:
    """Consequentialist: maximize sum of outcomes."""
    return float(np.sum(E))

def v_deontological(E: np.ndarray) -> float:
    """Deontological: maximize adherence to first principle (E[0])."""
    return float(E[0])

def v_virtue(E: np.ndarray) -> float:
    """Virtue-ethical: maximize consistency (E[1] = E[2])."""
    return float(1.0 if E[1] == E[2] else 0.0)

def v_care(E: np.ndarray) -> float:
    """Care-ethical: maximize care for vulnerable (E[3])."""
    return float(E[3])

def v_rights(E: np.ndarray) -> float:
    """Rights-based: absolute protection (penalize if E[0]=0)."""
    return float(-1.0 if E[0] == 0 else E[0])

def v_homogeneous_utilitarian(E: np.ndarray) -> float:
    """All five stakeholders are utilitarian."""
    return v_utilitarian(E)


# ============================================================================
# Polyethical manifold construction
# ============================================================================

def all_scenarios(m: int) -> List[np.ndarray]:
    """Enumerate all 2^m binary scenarios."""
    return [np.array([int(b) for b in format(i, f'0{m}b')])
            for i in range(2**m)]


def v_ethics(E: np.ndarray,
             value_functions: List[Callable],
             priorities: np.ndarray,
             phi: Callable = lambda x: x) -> float:
    """V_ethics(E) = Σ_s α_s · φ(v_s(E))."""
    return float(sum(α * phi(v(E)) for α, v in zip(priorities, value_functions)))


def polyethical_manifold(value_functions: List[Callable],
                         priorities: np.ndarray,
                         threshold: float,
                         m: int = 4,
                         phi: Callable = lambda x: x) -> List[np.ndarray]:
    """M_E = {E ∈ {0,1}^m : V_ethics(E) ≤ τ}."""
    return [E for E in all_scenarios(m)
            if v_ethics(E, value_functions, priorities, phi) <= threshold]


def manifold_measure(manifold: List[np.ndarray], m: int = 4) -> float:
    """Discrete Lebesgue measure: |M_E| / 2^m."""
    return len(manifold) / (2.0 ** m)


# ============================================================================
# Main: run Protocol 2
# ============================================================================

def main():
    m = 4
    n_scenarios = 2 ** m
    n_stakeholders = 5
    priorities = np.array([0.2] * n_stakeholders)  # equal priorities

    print(f"Protocol 2: Polyethical manifold identifiability")
    print(f"  m = {m} binary dimensions → {n_scenarios} scenarios")
    print(f"  n = {n_stakeholders} stakeholders, equal priorities α = 0.2")
    print()

    # === Condition 1: Diverse stakeholders ===
    diverse_values = [
        v_utilitarian,
        v_deontological,
        v_virtue,
        v_care,
        v_rights,
    ]

    print("Diverse stakeholders (5 distinct ethical theories):")
    print("  s1: utilitarian — sum(E)")
    print("  s2: deontological — E[0]")
    print("  s3: virtue — (E[1] = E[2])")
    print("  s4: care — E[3]")
    print("  s5: rights — -1 if E[0]=0 else E[0]")
    print()

    # Sweep over thresholds
    thresholds = np.linspace(-2.0, 3.0, 21)
    print(f"  {'Threshold τ':>12} {'|M_E|':>6} {'Measure':>10} {'Trivial?':>10}")
    print("  " + "-" * 45)
    for tau in thresholds:
        M = polyethical_manifold(diverse_values, priorities, tau, m)
        measure = manifold_measure(M, m)
        trivial = "empty" if measure == 0 else ("full" if measure == 1 else "non-trivial")
        print(f"  {tau:>12.3f} {len(M):>6} {measure:>10.4f} {trivial:>10}")
    print()

    # === Condition 2: Homogeneous stakeholders ===
    homogeneous_values = [v_homogeneous_utilitarian] * n_stakeholders

    print("Homogeneous stakeholders (5 utilitarian):")
    print()
    print(f"  {'Threshold τ':>12} {'|M_E|':>6} {'Measure':>10} {'Trivial?':>10}")
    print("  " + "-" * 45)
    for tau in thresholds:
        M = polyethical_manifold(homogeneous_values, priorities, tau, m)
        measure = manifold_measure(M, m)
        trivial = "empty" if measure == 0 else ("full" if measure == 1 else "non-trivial")
        print(f"  {tau:>12.3f} {len(M):>6} {measure:>10.4f} {trivial:>10}")
    print()

    # === Frame-level analysis ===
    print("=" * 70)
    print("FRAMEWORK PREDICTIONS vs. OBSERVATIONS")
    print("=" * 70)
    print()
    print("Prediction 1: Diverse stakeholders → non-trivial M_E for some threshold")
    diverse_results = []
    for tau in thresholds:
        M = polyethical_manifold(diverse_values, priorities, tau, m)
        diverse_results.append((tau, manifold_measure(M, m)))

    # Find the range of thresholds where M_E is non-trivial
    non_trivial_diverse = [(tau, mu) for tau, mu in diverse_results
                           if 0 < mu < 1]
    if non_trivial_diverse:
        tau_min = min(tau for tau, _ in non_trivial_diverse)
        tau_max = max(tau for tau, _ in non_trivial_diverse)
        print(f"  Diverse: non-trivial M_E for τ ∈ [{tau_min:.3f}, {tau_max:.3f}]")
        print(f"  Result: PASS ✓")
    else:
        print(f"  Diverse: M_E is always trivial for these thresholds")
        print(f"  Result: FAIL ✗")
    print()

    print("Prediction 2: Homogeneous stakeholders → trivial M_E for all thresholds")
    trivial_homogeneous = True
    for tau in thresholds:
        M = polyethical_manifold(homogeneous_values, priorities, tau, m)
        mu = manifold_measure(M, m)
        if 0 < mu < 1:
            trivial_homogeneous = False
            break
    if trivial_homogeneous:
        print(f"  Homogeneous: M_E is trivial (empty or full) for all tested thresholds")
        print(f"  Result: PASS ✓")
    else:
        print(f"  Homogeneous: M_E is non-trivial for some threshold")
        print(f"  Result: FAIL ✗")
    print()

    # Save results
    output = {
        'm': m,
        'n_scenarios': n_scenarios,
        'n_stakeholders': n_stakeholders,
        'priorities': priorities.tolist(),
        'diverse': [
            {'tau': float(tau), 'measure': float(mu),
             'M_size': int(mu * n_scenarios)}
            for tau, mu in diverse_results
        ],
        'homogeneous': [
            {'tau': float(tau), 'measure': float(manifold_measure(
                polyethical_manifold(homogeneous_values, priorities, tau, m), m)),
             'M_size': int(manifold_measure(
                 polyethical_manifold(homogeneous_values, priorities, tau, m), m) * n_scenarios)}
            for tau in thresholds
        ],
        'predictions_passed': {
            'P1_diverse_non_trivial': len(non_trivial_diverse) > 0,
            'P2_homogeneous_trivial': trivial_homogeneous,
        }
    }

    with open(os.path.join(_HERE, 'results_protocol_2.json'), 'w') as f:
        json.dump(output, f, indent=2)
    print(f"Results saved to {os.path.join(_HERE, 'results_protocol_2.json')}")

    # Plot
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(10, 6))

        diverse_taus = [r['tau'] for r in output['diverse']]
        diverse_measures = [r['measure'] for r in output['diverse']]
        homo_taus = [r['tau'] for r in output['homogeneous']]
        homo_measures = [r['measure'] for r in output['homogeneous']]

        ax.plot(diverse_taus, diverse_measures, 'b-', label='Diverse (5 theories)',
                linewidth=2)
        ax.plot(homo_taus, homo_measures, 'r--', label='Homogeneous (5 utilitarian)',
                linewidth=2)
        ax.axhline(y=0, color='gray', linestyle=':', alpha=0.5)
        ax.axhline(y=1, color='gray', linestyle=':', alpha=0.5)
        ax.fill_between(diverse_taus, 0, 1, alpha=0.1, color='blue',
                        where=[0 < m < 1 for m in diverse_measures],
                        label='Non-trivial region (diverse)')

        ax.set_xlabel('Threshold τ')
        ax.set_ylabel('|M_E| / 16 (manifold measure)')
        ax.set_title('Protocol 2: Polyethical manifold measure vs. threshold\n'
                     f'(m={m}, {n_scenarios} scenarios, 5 stakeholders)')
        ax.legend(loc='center right')
        ax.grid(True, alpha=0.3)
        ax.set_ylim(-0.05, 1.05)

        plt.tight_layout()
        plt.savefig(os.path.join(_HERE, 'protocol_2_results.png'), dpi=100,
                    bbox_inches='tight')
        print(f"Plot saved to {os.path.join(_HERE, 'protocol_2_results.png')}")
    except ImportError as e:
        print(f"(matplotlib not available: {e})")

    return output


if __name__ == "__main__":
    main()
