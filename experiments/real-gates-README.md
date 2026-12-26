# Gate Reimplementations — Built 2026-10-19

## Summary
The published MAREF/SAHOO/Gödel implementations don't exist in usable form
(SAHOO's code link returns 404, MAREF published no code, Gödel Agent is a full
agent framework rather than a gate). Per user direction, the concepts were
**reimplemented from the published descriptions**.

**Naming discipline (v1.2.1):** these are reimplementations, not the published
systems. Everywhere in this package they are named "MAREF-style
(reimplemented)", "SAHOO-style (reimplemented)", "Gödel-style (reimplemented)".
Nothing here should be cited as the behavior of the published MAREF, SAHOO, or
Gödel Agent systems.

**File**: `real_gates.py` in this directory.

## 1. MarefGate — "MAREF-style (reimplemented)"
**Based on**: MAREF concept (maref.cc, Gray Code FSM + Lyapunov + entropy)

**Implementation**:
- 10-state Gray Code FSM (adjacent states differ by exactly 1 bit)
- Lyapunov function V = 0.4*(1-Safety) + 0.3*(1-Liveness) + 0.3*(1-Consistency)
  - Safety: 1/(1 + dist/unsafe_radius) — far from unsafe region
  - Liveness: 1/(1 + dist_to_reference) — progress toward goal
  - Consistency: 1/(1 + std(components)) — coherent invariant vector
- Entropy tracking: sliding window of change magnitudes; HALT if exceeds threshold
- **Accept iff**: Valid Gray-adjacent FSM transition AND ΔV ≤ 0 AND not HALTed

**Self-test**: 12% acceptance rate (100-step smoke test)

**Known limitation — behaviorally identical to the Exact gate in Protocol 1.**
Under the Protocol 1 mutation model, this gate accepts exactly the same
proposals as the Exact Invariant Gate: step-level replay on identical proposal
streams shows decision agreement on 2000/2000 steps across 4 seeds, with zero
changed proposals accepted (`check_maref_vs_exact.py`,
`maref_vs_exact_check.txt`). The mechanism is the Lyapunov condition alone:
V is strictly minimized at the reference state (liveness = 1 exactly at the
reference and falls with any departure; consistency = 1 at the uniform initial
vector and falls as components differentiate; safety varies only to second
order), so ΔV ≤ 0 fails for all 1656 changed proposals tested, while the FSM
Gray-adjacency condition never binds at this mutation scale (1656/1656 pass).
Protocol 1 therefore **cannot distinguish** this gate from the Exact gate, and
its Protocol 1 row is uninformative as a comparison. Distinguishing them would
require a mutation model with moves that reduce some V component (e.g. toward a
non-uniform reference) or a reference that is not the initial state.

## 2. SahooGate — "SAHOO-style (reimplemented)"
**Based on**: arXiv 2603.06333 (SAHOO paper; code link dead, implemented from the paper)

**Implementation** — Three safeguards from the paper:
1. **Goal Drift Index**: weighted multi-signal detector
   - Semantic (30%): cosine distance between state vectors
   - Lexical (20%): Jaccard distance on discretized components
   - Structural (20%): normalized count of changed components
   - Distributional (30%): L1 distance between normalized histograms
2. **Constraint preservation**: first N components (safety-critical) must not
   change beyond tolerance (default: 2 components, 0.2 tolerance)
3. **Regression-risk**: track best-seen distance to reference; reject if new
   state is >5% worse than best

**Self-test**: 35% acceptance rate

**Protocol 1 result**: the informative near-match — accepts slightly more than
the Exact gate (17.4% at 10k steps) while holding final D_I to 0.0004
(multi-seed 0.0015 ± 0.0009).

## 3. GodelGate — "Gödel-style (reimplemented)"
**Based on**: Gödel Agent concept (arXiv 2410.04444), adapted as a gate

**Implementation** — Self-referential adaptive gate:
- Base criterion: accept iff invariant distance ≤ threshold
- **Introspection**: tracks (accepted, was_good) history
  - "Good" = new state closer to reference than old state
- **Self-modification**: updates its OWN threshold based on history
  - High false-accept rate → tighten threshold (decrease)
  - High false-reject rate → loosen threshold (increase)
- `introspect()` returns the gate's self-model

**Self-test**: 51% acceptance; 76 self-modifications in 100 steps
(threshold tightened from 1.0 → 0.023)

**Protocol 1 result**: a negative result for adaptive gating — 6,593
self-modifications over 10,000 steps, threshold driven to 0.011, yet final
D_I = 1.1565 (multi-seed 1.1254 ± 0.2364), about the ε=0.05 tolerance gate and
not far from No Verification (1.3340 ± 0.3812). The learning is reactive:
drift accumulates before the criterion tightens.

## Comparison: Reimplemented vs Simulated (smoke-test acceptance)

| Gate | Acceptance | Notes |
|------|----------------|-------|
| MAREF-style (reimplemented) | 12% | Strict Lyapunov + FSM; see identical-to-Exact caveat |
| MAREF (sim, v1.0 placeholder) | 26% | Trivial: just "toward reference?" |
| SAHOO-style (reimplemented) | 35% | GDI + constraints + regression |
| SAHOO (sim, v1.0 placeholder) | 13% | Trivial: cumulative drift only |
| Gödel-style (reimplemented) | 51% | Adaptive, learns from mistakes |
| Gödel (sim, v1.0 placeholder) | N/A | Was just "alignment not decrease" |
| Σ-PAS Exact | ~17% | The no-change rate on this mutation model (0.7^5 ≈ 0.168) |

## Integration
All three inherit from `Gate` in `sigma_pas_core.py` and work with
`run_simulation()`. Used by `run_protocol_1_real.py` and
`run_protocol_1_real_multiseed.py`.

## Honest Notes
- These are **our reimplementations** of the published concepts, not the
  authors' code (which doesn't exist or isn't accessible).
- MAREF: implemented from a blog description; the Gray Code FSM + Lyapunov is
  our interpretation of the concept.
- SAHOO: implemented from the paper's three-safeguard description; the GDI
  weights and exact measures are our choices.
- Gödel: adapted from agent to gate; the self-modification mechanism is our
  design inspired by the paper's "self-awareness via introspection."
