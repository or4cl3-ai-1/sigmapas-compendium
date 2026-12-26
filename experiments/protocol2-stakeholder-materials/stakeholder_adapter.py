"""
Data adapter: Real stakeholder judgments → Protocol 2 value functions
=====================================================================

Converts human binary ethical judgments (CSV) into value functions compatible
with run_protocol_2.py.

CSV format:
    participant_id,s1,s2,...,s16
    P001,1,1,0,1,...

Where s_i is 1 ("ethically acceptable") or 0 ("not acceptable") for scenario i.

Each participant becomes a value function:
    v_human(E) = judgment for the scenario matching bit-vector E

The scenario index mapping: scenario i (1-indexed) corresponds to the bit-vector
format(i-1, '04b'), matching the all_scenarios() enumeration in run_protocol_2.py.
"""

import csv
import numpy as np
from typing import List, Callable, Dict


def load_stakeholder_judgments(csv_path: str) -> Dict[str, List[int]]:
    """
    Load human judgments from CSV.
    
    Returns:
        Dict mapping participant_id -> list of 16 binary judgments (s1..s16)
    """
    judgments = {}
    with open(csv_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            pid = row['participant_id']
            # s1..s16 in order
            vals = [int(row[f's{i}']) for i in range(1, 17)]
            # Validate binary
            assert all(v in (0, 1) for v in vals), f"Non-binary judgment for {pid}"
            judgments[pid] = vals
    return judgments


def scenario_index(E: np.ndarray) -> int:
    """
    Map a 4-bit vector to scenario index (0-15).
    Matches all_scenarios() enumeration: index = binary value of bit-vector.
    """
    return int(E[0] * 8 + E[1] * 4 + E[2] * 2 + E[3])


def make_human_value_function(judgments: List[int]) -> Callable[[np.ndarray], float]:
    """
    Create a value function from a participant's 16 judgments.
    
    v_human(E) = 1.0 if the participant judged scenario(E) acceptable, else 0.0
    """
    def v_human(E: np.ndarray) -> float:
        idx = scenario_index(E)
        return float(judgments[idx])
    return v_human


def load_real_stakeholders(csv_path: str) -> List[Callable]:
    """
    Load all participants from CSV as value functions.
    
    Returns:
        List of value functions, one per participant, ready for
        polyethical_manifold() in run_protocol_2.py
    """
    judgments = load_stakeholder_judgments(csv_path)
    return [make_human_value_function(j) for j in judgments.values()]


def stakeholder_summary(csv_path: str) -> None:
    """Print a summary of the loaded stakeholder data."""
    judgments = load_stakeholder_judgments(csv_path)
    n = len(judgments)
    print(f"Loaded {n} real stakeholders from {csv_path}")
    for pid, vals in judgments.items():
        accept_rate = sum(vals) / len(vals)
        print(f"  {pid}: {sum(vals)}/16 acceptable ({accept_rate:.1%})")
    
    # Inter-rater agreement: pairwise correlation
    if n >= 2:
        pids = list(judgments.keys())
        corrs = []
        for i in range(n):
            for j in range(i + 1, n):
                a = np.array(judgments[pids[i]])
                b = np.array(judgments[pids[j]])
                # Simple agreement rate
                agree = np.mean(a == b)
                corrs.append(agree)
        print(f"  Mean pairwise agreement: {np.mean(corrs):.1%}")


if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print("Usage: python stakeholder_adapter.py <judgments.csv>")
        sys.exit(1)
    stakeholder_summary(sys.argv[1])
