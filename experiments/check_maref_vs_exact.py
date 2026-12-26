"""
Step-level comparison: does the reimplemented MAREF gate accept exactly the
same mutations as the Exact gate under the Protocol 1 mutation model?

Method: replay identical mutation streams to both gates; at each step record
each gate's accept/reject decision on identical proposals. A proposal is
"no-change" if the mutated invariant equals the current invariant exactly.
"""
import os, sys
import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from sigma_pas_core import (
    ExactInvariantGate, InvariantVector, CognitiveState, mutate,
)
from real_gates import MarefGate


def run_pair(seed, n_steps=2000):
    """Drive both gates with the SAME proposal stream."""
    rng = np.random.default_rng(seed)
    X0 = CognitiveState(id=0, invariant=InvariantVector.make())
    exact = ExactInvariantGate()
    maref = MarefGate(reference=X0)

    # Each gate tracks its own current state (identical while decisions agree)
    cur_e = X0
    cur_m = X0
    agree = 0
    maref_accept_changed = 0   # MAREF accepted a proposal that changes the invariant
    exact_accept_changed = 0
    n_changed_proposals = 0
    both_accept_nochg = 0

    for t in range(n_steps):
        # Generate one proposal per gate-state (states identical so far)
        base = cur_e
        proposal = mutate(base, 0.3, 0.05, rng)
        changed = not np.array_equal(proposal.invariant.components,
                                     base.invariant.components)
        if changed:
            n_changed_proposals += 1
        ae = exact.accepts(base, proposal)
        am = maref.accepts(cur_m, proposal)
        if ae == am:
            agree += 1
        if am and changed:
            maref_accept_changed += 1
        if ae and changed:
            exact_accept_changed += 1
        if ae and am and not changed:
            both_accept_nochg += 1
        if ae:
            cur_e = proposal
        if am:
            cur_m = proposal
        if cur_e is not cur_m and not np.array_equal(cur_e.invariant.components,
                                                    cur_m.invariant.components):
            # states diverged; further comparison is apples-to-oranges
            return {'seed': seed, 'diverged_at': t, 'agree': agree}
    return {
        'seed': seed, 'diverged_at': None, 'agree': agree, 'n_steps': n_steps,
        'n_changed_proposals': n_changed_proposals,
        'maref_accept_changed': maref_accept_changed,
        'exact_accept_changed': exact_accept_changed,
        'both_accept_nochg': both_accept_nochg,
    }


def main():
    for seed in [42, 1000, 1001, 1002]:
        r = run_pair(seed)
        print(r)


if __name__ == '__main__':
    main()
