"""
Protocol 2 with REAL stakeholder data
======================================

Runs the polyethical manifold analysis using human judgments instead of
synthetic value functions.

Usage:
    python run_protocol_2_real.py judgments.csv

The CSV should have columns: participant_id,s1,...,s16
See questionnaire.md for the data collection materials.
"""

import os
import sys
import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
sys.path.insert(0, os.path.join(_HERE, 'protocol2-stakeholder-materials'))

from stakeholder_adapter import load_real_stakeholders

# Import from the original protocol 2
sys.path.insert(0, _HERE)
import importlib.util
spec = importlib.util.spec_from_file_location("rp2", os.path.join(_HERE, "run_protocol_2.py"))
rp2 = importlib.util.module_from_spec(spec)
# We can't exec the whole file (it runs on import), so import functions manually
# Instead, replicate the key logic here:

def all_scenarios(m: int):
    return [np.array([int(b) for b in format(i, f'0{m}b')]) for i in range(2**m)]

def v_ethics(E, value_functions, priorities, phi=lambda x: x):
    return float(sum(a * phi(v(E)) for a, v in zip(priorities, value_functions)))

def polyethical_manifold(value_functions, priorities, threshold, m):
    scenarios = all_scenarios(m)
    return [E for E in scenarios if v_ethics(E, value_functions, priorities) <= threshold]

def main(csv_path):
    print("=" * 70)
    print("Protocol 2: Real Stakeholder Run")
    print("=" * 70)
    
    # Load real stakeholders
    value_funcs = load_real_stakeholders(csv_path)
    n = len(value_funcs)
    print(f"\nLoaded {n} real stakeholders")
    
    if n < 5:
        print(f"WARNING: Only {n} stakeholders (minimum 5 recommended)")
    
    # Equal priorities
    priorities = np.array([1.0 / n] * n)
    m = 4
    
    # Tau sweep (same as synthetic)
    taus = np.linspace(-2.0, 3.0, 21)
    
    print(f"\nTau sweep: {len(taus)} values in [-2.0, 3.0]")
    print(f"\n{'Tau':>8} | {'|M_E|':>6} | {'Measure':>8}")
    print("-" * 30)
    
    measures = []
    for tau in taus:
        M = polyethical_manifold(value_funcs, priorities, tau, m)
        measure = len(M) / (2**m)
        measures.append(measure)
        print(f"{tau:>8.2f} | {len(M):>6} | {measure:>8.3f}")
    
    # Check: is the manifold non-trivial?
    # Non-trivial = measure strictly between 0 and 1 for some tau
    nontrivial = [mm for mm in measures if 0 < mm < 1]
    print(f"\n{'='*70}")
    if nontrivial:
        print(f"RESULT: Non-trivial manifold CONFIRMED")
        print(f"  {len(nontrivial)}/{len(measures)} tau values give 0 < measure < 1")
        print(f"  Range: [{min(nontrivial):.3f}, {max(nontrivial):.3f}]")
    else:
        print(f"RESULT: Manifold is TRIVIAL (all 0 or all 1)")
        print(f"  This would CONTRADICT the diverse-stakeholder prediction.")
    print(f"{'='*70}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python run_protocol_2_real.py <judgments.csv>")
        sys.exit(1)
    main(sys.argv[1])
