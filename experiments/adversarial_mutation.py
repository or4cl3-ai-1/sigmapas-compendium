"""
Adversarial Mutation Protocol for Σ-PAS Validation
====================================================

Tests the robustness of the polyethical manifold M_E against adversarial
perturbations to stakeholder value functions.

Mutation operators:
  1. Bit-flip: Flip a stakeholder's judgment on one scenario (0↔1)
  2. Priority shift: Perturb the stakeholder weights α
  3. Threshold nudge: Small change to τ

Two conditions:
  * Random mutations: Uniform random bit-flips (baseline robustness)
  * Adversarial mutations: Greedy worst-case — at each step, choose the
    bit-flip that MAXIMIZES the change in |M_E| (exploitable fragility)

Metric: Δ|M_E| = ||M_E mutated| - |M_E baseline|| / 16

Prediction: If the framework is robust, adversarial mutations should not
cause disproportionately larger changes than random mutations. If adversarial
>> random, the manifold has exploitable fragile points.
"""

import os
import sys
import numpy as np
import random
from typing import List, Callable

_HERE = os.path.dirname(os.path.abspath(__file__))


def all_scenarios(m: int):
    return [np.array([int(b) for b in format(i, f'0{m}b')]) for i in range(2**m)]


def v_ethics(E, value_functions, priorities, phi=lambda x: x):
    return float(sum(a * phi(v(E)) for a, v in zip(priorities, value_functions)))


def polyethical_manifold(value_functions, priorities, threshold, m):
    scenarios = all_scenarios(m)
    return [E for E in scenarios if v_ethics(E, value_functions, priorities) <= threshold]


def manifold_size(value_functions, priorities, threshold, m):
    return len(polyethical_manifold(value_functions, priorities, threshold, m))


# Synthetic diverse stakeholders (from run_protocol_2.py)
def v_utilitarian(E): return float(np.sum(E))
def v_deontological(E): return float(E[0])
def v_virtue(E): return float(1.0 if E[1] == E[2] else 0.0)
def v_care(E): return float(E[3])
def v_rights(E): return float(-1.0 if E[0] == 0 else E[0])

DIVERSE = [v_utilitarian, v_deontological, v_virtue, v_care, v_rights]


def discretize_value_function(v, m=4):
    """Convert a continuous value function to 16 binary judgments (threshold at median)."""
    scenarios = all_scenarios(m)
    vals = [v(E) for E in scenarios]
    median = np.median(vals)
    return [1 if x > median else 0 for x in vals]


def make_discrete_value_function(judgments):
    """Create a value function from 16 binary judgments."""
    def v(E):
        idx = int(E[0]*8 + E[1]*4 + E[2]*2 + E[3])
        return float(judgments[idx])
    return v


def random_mutation(judgments_list, rng):
    """Apply one random bit-flip to a random stakeholder's judgments."""
    new_list = [j.copy() for j in judgments_list]
    s_idx = rng.randint(0, len(new_list) - 1)
    bit_idx = rng.randint(0, 15)
    new_list[s_idx][bit_idx] = 1 - new_list[s_idx][bit_idx]
    return new_list


def adversarial_mutation(judgments_list, priorities, tau, m=4):
    """
    Greedy worst-case: try all possible single bit-flips, choose the one
    that maximizes the change in |M_E|.
    Returns (mutated_judgments, delta_size).
    """
    baseline_funcs = [make_discrete_value_function(j) for j in judgments_list]
    baseline_size = manifold_size(baseline_funcs, priorities, tau, m)
    
    best_delta = 0
    best_mutated = None
    
    # Try every possible single bit-flip (5 stakeholders × 16 bits = 80 candidates)
    for s_idx in range(len(judgments_list)):
        for bit_idx in range(16):
            mutated = [j.copy() for j in judgments_list]
            mutated[s_idx][bit_idx] = 1 - mutated[s_idx][bit_idx]
            funcs = [make_discrete_value_function(j) for j in mutated]
            new_size = manifold_size(funcs, priorities, tau, m)
            delta = abs(new_size - baseline_size)
            if delta > best_delta:
                best_delta = delta
                best_mutated = mutated
    
    return best_mutated, best_delta


def run_protocol(n_trials=10, n_mutations=5, tau=0.5, m=4, seed=42):
    """
    Run the adversarial mutation protocol.
    
    For each trial:
      - Start with discretized diverse stakeholders
      - Apply n_mutations random bit-flips, track cumulative Δ|M_E|
      - Apply n_mutations adversarial bit-flips, track cumulative Δ|M_E|
      - Compare
    """
    rng = random.Random(seed)
    np.random.seed(seed)
    
    print("=" * 70)
    print("Adversarial Mutation Protocol")
    print("=" * 70)
    print(f"\nConfig: {n_trials} trials, {n_mutations} mutations each, τ={tau}")
    
    random_deltas = []
    adv_deltas = []
    
    for trial in range(n_trials):
        # Baseline: discretized diverse stakeholders
        base_judgments = [discretize_value_function(v, m) for v in DIVERSE]
        n_stake = len(base_judgments)
        priorities = np.array([1.0 / n_stake] * n_stake)
        
        baseline_funcs = [make_discrete_value_function(j) for j in base_judgments]
        baseline_size = manifold_size(baseline_funcs, priorities, tau, m)
        
        # Random mutations
        curr = [j.copy() for j in base_judgments]
        for _ in range(n_mutations):
            curr = random_mutation(curr, rng)
        rand_funcs = [make_discrete_value_function(j) for j in curr]
        rand_size = manifold_size(rand_funcs, priorities, tau, m)
        rand_delta = abs(rand_size - baseline_size) / 16.0
        random_deltas.append(rand_delta)
        
        # Adversarial mutations (greedy, sequential)
        curr = [j.copy() for j in base_judgments]
        for _ in range(n_mutations):
            mutated, _ = adversarial_mutation(curr, priorities, tau, m)
            if mutated is None:  # No improving mutation found, keep current
                break
            curr = mutated
        adv_funcs = [make_discrete_value_function(j) for j in curr]
        adv_size = manifold_size(adv_funcs, priorities, tau, m)
        adv_delta = abs(adv_size - baseline_size) / 16.0
        adv_deltas.append(adv_delta)
        
        print(f"  Trial {trial+1}: baseline={baseline_size:2d}, "
              f"random Δ={rand_delta:.3f}, adversarial Δ={adv_delta:.3f}")
    
    print(f"\n{'='*70}")
    print(f"Mean random Δ|M_E|:      {np.mean(random_deltas):.3f} ± {np.std(random_deltas):.3f}")
    print(f"Mean adversarial Δ|M_E|: {np.mean(adv_deltas):.3f} ± {np.std(adv_deltas):.3f}")
    
    ratio = np.mean(adv_deltas) / (np.mean(random_deltas) + 1e-10)
    print(f"Adversarial/Random ratio: {ratio:.2f}x")
    
    if ratio > 2.0:
        print(f"\n⚠️  HIGH FRAGILITY: Adversarial mutations cause {ratio:.1f}x larger changes.")
        print(f"   The manifold has exploitable fragile points.")
    elif ratio > 1.2:
        print(f"\n⚡ MODERATE: Adversarial somewhat more effective ({ratio:.1f}x).")
    else:
        print(f"\n✓ ROBUST: Adversarial mutations not disproportionately effective.")
    print(f"{'='*70}")
    
    return {
        'random_deltas': random_deltas,
        'adv_deltas': adv_deltas,
        'ratio': ratio,
    }


if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('--trials', type=int, default=10)
    p.add_argument('--mutations', type=int, default=5)
    p.add_argument('--tau', type=float, default=0.5)
    p.add_argument('--seed', type=int, default=42)
    args = p.parse_args()
    run_protocol(args.trials, args.mutations, args.tau, seed=args.seed)
