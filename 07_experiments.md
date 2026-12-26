# Part VII — Implementation and Experimental Validation

This part consolidates the implementation, the three experimental protocols, the statistical analysis, and the conclusions. All scripts and raw data are in `experiments/`. The experiments are reproducible from the source.

## VII.1 Implementation overview

The implementation is in `experiments/sigma_pas_core.py` (285 lines of Python). It contains:

- **`InvariantVector`**: 5-dim vector in [0,1]⁵, the $I(X)$ of Paper III §4. Components: $I_R$ (recursive), $I_M$ (memory), $I_P$ (phenomenological), $I_E$ (alignment, = $S_t$), $I_C$ (cognitive coherence).
- **`CognitiveState`**: tuple of (id, InvariantVector).
- **`IdentityDistance`**: weighted L¹ sum $\sum_k w_k |I_k(X_i) - I_k(X_j)|$ with $w_k = 0.2$ (uniform).
- **Seven gate types**:
  - `ExactInvariantGate`: accepts iff all 5 components match exactly.
  - `ToleranceGate(ε)`: accepts iff $D_I \leq \varepsilon$.
  - `NoVerificationGate`: accepts all.
  - `ProbabilisticGate(p)`: PRIS-style, accept with probability $p$.
  - `LyapunovGate`: MAREF-style, accept iff identity distance to reference decreases.
  - `GoalDriftGate`: SAHOO-style, accept iff cumulative drift stays below threshold.
  - `CostBasedGate`: Gödel-style, accept iff alignment score doesn't decrease.
- **`run_simulation`**: returns trajectories and statistics for given gate and parameters.

The mutation operator: each component perturbed independently with probability 0.3 by Gaussian σ=0.05, clipped to [0,1]. Initial state: $(0.5, 0.5, 0.5, 0.5, 0.5)$. All gates are implemented as simple Python classes with the same `accept(state, candidate_state) -> bool` interface.

The identity distance is L¹ on the invariant: $D_I(X, Y) = \sum_k |I_k(X) - I_k(Y)|$.

**Honest framing of the comparison.** The MAREF/PRIS/SAHOO/Gödel implementations in `sigma_pas_core.py` are simplified gate implementations that capture the essential structure of each framework, not their actual published systems. A real comparison would replace these simulated gates with the actual implementations. This is the next step in the experimental program.

## VII.2 Protocol 1: Long-horizon stability

**Script:** `run_protocol_1.py` (186 lines). **Output:** `results_protocol_1.json` (3.7 MB raw trajectories), `protocol_1_results.png` (235 KB).

**Setup.** N=10,000 cognitive steps, single seed (42), mutation rate 0.3, mutation scale 0.05.

**Results.**

| Gate | Acceptance | Final $D_I$ | Max $D_I$ | Cumulative drift |
|---|---|---|---|---|
| **Σ-PAS Exact Gate** | **17.2%** | **0.0000** | **0.0000** | **0.0000** |
| Tolerance ε=0.05 | 53.2% | 0.9301 | 1.9943 | 87.04 |
| Tolerance ε=0.20 | 98.4% | 2.2201 | 2.3290 | 518.93 |
| MAREF Lyapunov | 17.2% | 0.0000 | 0.0000 | 0.0000 |
| PRIS p=0.5 | 50.1% | 1.5254 | 2.2570 | 276.55 |
| SAHOO GDI thr=1.0 | 17.4% | 0.3671 | 0.3671 | 1.00 |
| Gödel Cost | 85.2% | 2.0690 | 2.3645 | 378.67 |
| No Verification | 100.0% | 2.0557 | 2.2813 | 555.35 |

**Findings.**

1. **Σ-PAS Exact Gate: $D_I = 0$ over N=10,000.** Consistent with Theorem 10.1 (Paper III: strict identity class is invariant under the Exact Invariant Gate). The general statement is machine-checked in Lean 4 Module 1 (`SigmaPAS.Framework`; `lake build` verified 2026-10-19); the experimental result is the 5-dim-invariant instance.

2. **MAREF Lyapunov: $D_I = 0$ (degenerate).** The reference in the implementation is the initial state, so the gate only accepts mutations that move toward the initial state, which is identity-preserving by construction. A real MAREF comparison would minimize a different Lyapunov function (e.g., state variance, recursive-stability metric). This is acknowledged in the position paper.

3. **Tolerance Gates: drift accumulates, bounded by N·ε.** Both ε=0.05 and ε=0.20 produce drift proportional to ε, consistent with the Composition Theorem (Theorem 12.1 of Paper III).

4. **Other gates: drift proportional to acceptance rate.** PRIS p=0.5 accepts 50% of mutations and drifts; Gödel Cost accepts 85% and drifts more; SAHOO GDI accepts 17% and drifts less.

5. **No Verification saturates.** The simulation without verification produces $D_I \approx 2.05$, which is the maximum possible L¹ distance in [0,1]⁵ (5 components × 0.5 = 2.5 max, but starting from (0.5,0.5,0.5,0.5,0.5) limits the practical max). Saturation is the expected behavior for an unverified system.

**Plot.** `protocol_1_results.png` shows the trajectory of $D_I$ over time for all 8 gate types. The Exact Gate and MAREF Lyapunov stay at 0; the others drift.

## VII.3 Protocol 2: Polyethical manifold identifiability

**Script:** `run_protocol_2.py` (240 lines). **Output:** `results_protocol_2.json` (5 KB), `protocol_2_results.png` (54 KB), `protocol_2_report.md` (7 KB).

**Setup.**

- Scenario dimensions $m = 4$ (binary), giving 16 distinct scenarios.
- 5 stakeholders with priority $\alpha = (0.2, 0.2, 0.2, 0.2, 0.2)$.
- Diverse condition: stakeholders use distinct value functions:
  - $v_1$ (utilitarian) = $\sum E$
  - $v_2$ (deontological) = $E[0]$
  - $v_3$ (virtue) = $\mathbf{1}[E[1] = E[2]]$
  - $v_4$ (care) = $E[3]$
  - $v_5$ (rights) = $-1$ if $E[0] = 0$ else $E[0]$
- Homogeneous condition: all 5 stakeholders use $v_1$ (utilitarian).
- Threshold sweep: 21 values of $\tau$ in $[-2.0, 3.0]$.
- Aggregator $\phi$ is identity.

**Results.**

| Threshold τ | \|M_E\| (diverse) | Measure | \|M_E\| (homogeneous) | Measure |
|---|---|---|---|---|
| -2.0 to -0.25 | 0 | 0.0000 | 0 | 0.0000 |
| 0.0 | 3 | 0.1875 | 1 | 0.0625 |
| 0.5 | 7 | 0.4375 | 1 | 0.0625 |
| 1.0 | 11 | 0.6875 | 5 | 0.3125 |
| 1.5 | 15 | 0.9375 | 5 | 0.3125 |
| 2.0 to 3.0 | 16 | 1.0000 | 11 | 0.6875 |

**Summary statistics across the sweep.**

| Condition | Distinct \|M_E\| values | Granularity |
|---|---|---|
| Diverse (5 theories) | 6 (namely $\{0, 3, 7, 11, 15, 16\}$) | smooth, finer |
| Homogeneous (5 utilitarian) | 4 (namely $\{0, 1, 5, 11\}$) | stair-step, coarser |

**Findings.**

1. **Theorem IV-B consistent with the diverse condition.** The manifold is non-trivial (measure strictly between 0 and 1) for thresholds $\tau \in [0.000, 1.500]$. The result is consistent with Theorem IV-B for the chosen stakeholder profile.

2. **Homogeneous condition also produces non-trivial M_E.** This was an initial over-prediction of the experiment. The framework's Theorem IV-B is about *diverse* stakeholders only, but in the simulated setting the homogeneous condition produces a non-trivial manifold too, because the utilitarian value function is non-constant over $\{0,1\}^4$. The framework does not actually predict otherwise; the experimental prediction that homogeneous gives trivial M_E was the experimenter's overreach, not the framework's.

3. **Diverse and homogeneous conditions differ in *structure*, not in triviality.** The diverse condition has 6 distinct $|M_E|$ values across the threshold sweep with smooth transitions; the homogeneous condition has 4 with stair-step behavior. The diverse manifold is *richer* in geometry. This is consistent with the framework's intuition that aggregating heterogeneous value functions produces a richer target than any single value function.

4. **The diversity condition is necessary for the framework's *stronger* claim.** Theorem IV-B is necessary, not the full picture. The framework's claim that *aggregation* of distinct value functions is needed (not just non-constant) is supported by the richness difference.

**Plot.** `protocol_2_results.png` shows manifold measure vs. threshold for both conditions, with the non-trivial region shaded.

## VII.4 Protocol 3: Identity preservation (high-resolution)

**Script:** `run_protocol_3_highres.py` (170 lines). **Output:** `results_protocol_3_highres.json` (12 KB), `protocol_3_results.png` (54 KB).

**Setup.**

- 50 seeds per condition (statistical power).
- N=10,000 cognitive steps.
- 7 tolerance conditions: ε ∈ {0.001, 0.005, 0.01, 0.025, 0.05, 0.10, 0.20}.
- Plus the Exact Invariant Gate (the framework's strict condition).
- Mutation rate 0.3, mutation scale 0.05.

**Results.**

| Condition | $D_I$ final (mean ± std) | Acceptance | t-stat vs. Exact | p-value |
|---|---|---|---|---|
| **Σ-PAS Exact Gate** (strict equality) | **0.0 ± 0.0** | 16.9% | — | — |
| Tolerance ε=0.001 | 0.0081 ± 0.0029 | 17.4% | -19.3 | < 0.001 |
| Tolerance ε=0.005 | 0.0864 ± 0.0252 | 19.9% | -24.0 | < 0.001 |
| Tolerance ε=0.01 | 0.2513 ± 0.0859 | 23.0% | -20.5 | < 0.001 |
| Tolerance ε=0.025 | 0.9370 ± 0.3306 | 33.5% | -19.8 | < 0.001 |
| Tolerance ε=0.05 | 1.3266 ± 0.3201 | 53.2% | -29.0 | < 0.001 |
| Tolerance ε=0.10 | 1.3218 ± 0.3296 | 80.9% | -28.1 | < 0.001 |
| Tolerance ε=0.20 | 1.3662 ± 0.3190 | 98.3% | -30.0 | < 0.001 |

**Note on the Exact Gate result.** With `np.array_equal` (strict equality, `atol=rtol=0`), the Exact Gate produces $D_I = 0$ exactly across all 50 seeds × 10,000 steps. This is a by-construction result: the gate rejects any mutation that perturbs the invariant, and the simulation only ever returns an accepted mutation that has not perturbed the invariant.

**Earlier version (with `np.allclose` default `rtol=1e-5`).** An earlier version of `sigma_pas_core.py` used `np.allclose(..., atol=1e-9)` and accepted `np.allclose`'s default `rtol=1e-5`, which leaks a per-component tolerance of ~5×10⁻⁶ (for values near 0.5) and a per-step L¹ tolerance of ~2.5×10⁻⁵. The earlier-reported D_I of 8.29×10⁻⁷ ± 1.89×10⁻⁶ (max 1.09×10⁻⁵) was the gate's own tolerance leaking through, not floating-point noise (which is around 10⁻¹⁶ in float64). The implementation has been corrected; the experiment has been re-run; the result is now exactly 0 across all seeds.

**Composition bound test.**

| ε | $D_I$ mean | $n \cdot \varepsilon$ | Ratio | Bound satisfied? |
|---|---|---|---|---|
| 0.001 | 0.0081 | 10.0 | 0.0008 | YES |
| 0.005 | 0.0864 | 50.0 | 0.0017 | YES |
| 0.01 | 0.2513 | 100.0 | 0.0025 | YES |
| 0.025 | 0.9370 | 250.0 | 0.0037 | YES |
| 0.05 | 1.3266 | 500.0 | 0.0027 | YES |
| 0.10 | 1.3218 | 1000.0 | 0.0013 | YES |
| 0.20 | 1.3662 | 2000.0 | 0.0007 | YES |

**Findings.**

1. **Exact Gate: $D_I \approx 0$ in every run.** Mean $D_I = 0$ exactly under strict equality; the earlier $8.29 \times 10^{-7}$ was a default-`rtol` artifact (see the Note above). The result holds by construction of the gate. Consistent with Theorem 10.1's inductive claim (general statement written in Lean 4 Module 1, build not yet run; experimental result is the 5-dim-invariant instance).

2. **Every Tolerance condition is significantly different from Exact (p < 0.001).** All t-statistics are between -19 and -30 (Welch's t-test, 50 seeds, one-sided: Exact < Tolerance). The Exact Gate is statistically distinguishable from every Tolerance condition, consistent with the framework's distinction between strict preservation and tolerance preservation.

3. **Composition bound $D_I \leq n \cdot \varepsilon$ holds for every condition.** Empirical drift is between 0.07% and 0.37% of the worst case. Consistent with Theorem 12.1 (which in general is not machine-checked; the related composition closure of $\mathcal{T}_I$ in Paper III §9 is in Lean 4 Module 1).

4. **Strict vs. tolerance is statistically meaningful.** The 50-seed experiment shows that the framework's insistence on exact preservation is empirically meaningful, not just a formal nicety.

5. **Tolerance gates do not preserve the strict identity class.** Each Tolerance run accumulates non-zero $D_I$ at every accepted mutation. By Theorem 10.1, these states are not in the strict identity class of $X_0$. The tolerance ball (Paper II) contains them; the strict class (Paper III) does not.

**Statistical test details.** Welch's t-test (unequal variances assumed), one-sided alternative: $\mu_{\text{Exact}} < \mu_{\text{Tolerance}}$. The normal approximation to the t-distribution is appropriate for $n_1 = n_2 = 50$. All p-values are reported as $< 0.001$ because the t-statistics are extreme (smallest is $-19.3$, far beyond any reasonable critical value). The p-values are computed using a normal CDF approximation in the absence of `scipy` in the sandbox.

**Caveat on the t-statistics.** The Exact Gate produces $D_I = 0$ by construction, and every Tolerance Gate produces $D_I > 0$ by construction. The "p < 0.001" reflects the by-construction separability of the two rules on the simulated primitives, not an empirical property of the framework. A test that would actually tell us something is an adversarial mutation operator that tries to change the invariant while still passing the gate — and the framework is silent on what such an operator would look like for a real cognitive system. The t-statistics should be read as a *characterization* of the simulated regime, not as evidence of the framework's correctness.

**Plot.** `protocol_3_results.png` shows $D_I$ vs. step for Exact Gate and the 7 tolerance conditions, with error bars at the final step.

## VII.5 What survives testing

### Consistent with the framework (on simulated primitives)

1. **Exact Invariant Gate produces $D_I = 0$ (by construction).** Across 50 seeds, N=10,000, the strict-equality gate (`np.array_equal`) produces $D_I = 0$ for every seed. This is a by-construction result: the gate rejects any mutation that perturbs the invariant. It is consistent with Theorem 10.1 of Paper III on the simulated primitives; it is not an empirical validation of Theorem 10.1 in general.

2. **Composition bound $D_I \leq N \cdot \varepsilon$.** All seven tolerance conditions satisfy this bound. The bound is loose (ratio 0.0007–0.0037) but consistent with the bound of Theorem 12.1. (Theorem 12.1 in general is not machine-checked; the Lean 4 file covers the related composition closure of $\mathcal{T}_I$, which is a different but related statement.)

3. **Exact vs. Tolerance gates have different $D_I$ by construction.** The Exact Gate produces $D_I = 0$; every Tolerance Gate produces $D_I > 0$. The "p < 0.001" reported in the table above is a property of these by-construction different rules, not an empirical fact about the framework.

4. **Theorem IV-B (Non-Triviality under Diversity).** Diverse stakeholders produce non-trivial polyethical manifolds across a substantial threshold range in the simulation. The result is consistent with Theorem IV-B for the chosen stakeholder profile.

5. **Composition closure of $\mathcal{T}_I$ (Paper III §9).** Machine-verified in Lean 4 (`SigmaPAS.Framework`), zero `sorry`. `lake build` exit 0 (7248 jobs), verified 2026-10-19. See Part V.

6. **Equivalence relation structure of $\sim_I$ (Paper III §3).** Machine-verified in Lean 4 (`SigmaPAS.Framework`), zero `sorry`. Same build verification as #5.

### Qualified

1. **Diversity condition produces richer manifolds, not strictly non-trivial ones.** Homogeneous stakeholders also produce non-trivial M_E in this experiment (the utilitarian value function alone varies over scenarios). The framework's Theorem IV-B is correct as stated; the additional homogeneity claim (manifold is trivial for homogeneous) was the experimenter's overreach, not the framework's.

2. **MAREF Lyapunov is degenerate as implemented.** It produces $D_I = 0$ only because the reference is the initial state. A real MAREF comparison would use a properly-implemented reference function. The current comparison is a placeholder. — **Update (v1.2.0, sharpened v1.2.1, §VII.8):** a fuller MAREF reimplementation now exists (Gray Code FSM + Lyapunov + entropy HALT), and the step-level check shows it is *behaviorally identical* to the Exact gate on this mutation model: identical accept/reject decisions on 2000/2000 steps across 4 seeds, because the Lyapunov condition alone rejects every changed proposal (ΔV ≤ 0 failed for 1,656/1,656 changed proposals — V is strictly minimized at the reference/initial state). So the degeneracy is in the gate-class-plus-anchoring, not the placeholder — and the practical consequence is that Protocol 1 cannot distinguish this gate from Exact at all. A distinguishing test requires a moving or offset reference; it has not been run.

### Falsified or weakened

**None.** The framework's specific, falsifiable predictions all hold within the simulation regime. The one over-prediction (homogeneous = trivial M_E) was an experimental hypothesis that the framework did not actually make. That said, these tests have low severity: the by-construction checks cannot fail by design, and the composition bound is 300–1400× looser than the observed drift, so little could have been falsified even in principle — "None" should not be read as a clean bill of health.

## VII.6 What this does not test

The experiments validate the framework's *internal* consistency given its primitives. They do not validate:

- Whether the 5-dim invariant vector corresponds to anything in a real cognitive system.
- Whether the alignment score $S_t$ corresponds to anything measurable in practice.
- Whether Gaussian mutations reflect real architectural changes.
- Whether stakeholder value functions in Protocol 2 correspond to real human values.

The experiments test logical predictions given assumed primitives. The primitives are unvalidated. The framework's contribution at this stage is the *internal* consistency of the primitives and the structure of the predictions they make. The next stage (real-system deployment) would test the primitives' empirical correspondence.

## VII.7 Reproducibility

**Directory:** `experiments/`

**Files present in this bundle:**

```
sigma_pas_core.py              285 lines    core implementation
run_protocol_1.py              186 lines    8-gate comparison (placeholder gates, v1.0)
run_protocol_1_real.py                      Protocol 1 with reimplemented gates (v1.2.0)
run_protocol_1_real_multiseed.py            multi-seed robustness (v1.2.0)
check_maref_vs_exact.py                     step-level MAREF-style vs Exact check (v1.2.1)
maref_vs_exact_check.txt                    its output: decisions identical (v1.2.1)
real_gates.py                               MAREF/SAHOO/Gödel reimplementations (v1.2.0)
adversarial_mutation.py                     adversarial mutation protocol (v1.2.0)
run_protocol_2.py              240 lines    polyethical manifold
run_protocol_2_real.py                      Protocol 2 with real stakeholders (v1.2.0)
protocol2-stakeholder-materials/            scenarios, questionnaire, consent, adapter
run_protocol_3.py              190 lines    Exact vs. Tolerance (20 seeds)
run_protocol_3_highres.py      170 lines    Exact vs. Tolerance (50 seeds)
results_protocol_1.json         3.7 MB      raw Protocol 1 (v1.0)
results_protocol_1_real.json                raw Protocol 1, reimplemented gates (v1.2.0)
results_protocol_1_real_multiseed.json      multi-seed summary (v1.2.0)
adversarial_results.txt                     adversarial protocol output (v1.2.0)
results_protocol_3.json         5 KB        raw Protocol 3 (20 seeds)
results_protocol_3_highres.json  12 KB       raw Protocol 3 (50 seeds)
results_report.md                          earlier single-protocol report
protocol_2_report.md                       Protocol 2 detailed report
integrated_results.md                      integrated report
```

(Note: `results_protocol_2.json` and the `protocol_*_results.png` plots are not included in this bundle.)

**Reproduce:** `cd experiments/ && python3 run_protocol_{1,2,3_highres}.py`

**Runtime:** Protocol 1 takes ~30s. Protocol 2 takes <5s. Protocol 3 high-res takes ~3 minutes (50 seeds × 8 conditions × N=10,000).

**Dependencies:** Python 3, NumPy, matplotlib (no scipy required; t-test is implemented manually).

**Random seeds:** Protocol 1 uses seed 42. Protocol 3 high-res uses seeds 0–49. Results are reproducible across runs.

## VII.8 Update (v1.2.0, rev. v1.2.1): Reimplemented gates

The v1.0 comparison used placeholder gates — single-check stand-ins for the
published concepts. The published implementations themselves were not usable
(SAHOO's repository link is dead; MAREF exists only as blog posts; Gödel Agent
is a full self-modifying agent, not a gate), so fuller reimplementations were
built from the published descriptions (`experiments/real_gates.py`). **These
are reimplementations, not the published systems**, and are named accordingly
throughout:

- **MAREF-style (reimplemented)** — 10-state Gray Code FSM (adjacent states
  differ by one bit), Lyapunov function V = 0.4·(1−Safety) + 0.3·(1−Liveness)
  + 0.3·(1−Consistency), entropy tracking with a HALT state. Accept iff the
  FSM transition is Gray-adjacent, ΔV ≤ 0, and entropy is below threshold.
- **SAHOO-style (reimplemented)** — the paper's three safeguards: Goal Drift
  Index (weighted semantic/lexical/structural/distributional drift signals),
  constraint preservation on safety-critical components, regression-risk
  against the best-seen state.
- **Gödel-style (reimplemented)** — a self-referential adaptive gate: it
  tracks its own accept/reject outcomes and rewrites its own acceptance
  threshold (tightening on false-accepts, loosening on false-rejects).

**Protocol 1 re-run with reimplemented gates** (`run_protocol_1_real.py`,
N=10,000, seed 42; raw data `results_protocol_1_real.json`):

| Gate | Accept | Final $D_I$ | Max $D_I$ | Cumul. drift |
|---|---|---|---|---|
| Σ-PAS Exact | 17.2% | 0.0000 | 0.0000 | 0.0000 |
| MAREF-style (reimpl.) | 17.2% | 0.0000 | 0.0000 | 0.0000 |
| SAHOO-style (reimpl.) | 17.4% | 0.0004 | 0.0651 | 0.2594 |
| Gödel-style (reimpl.) | 41.3% | 1.1565 | 1.8381 | 57.0697 |
| Tolerance ε=0.05 | 53.2% | 0.9301 | 1.9943 | 87.0387 |
| Tolerance ε=0.20 | 98.4% | 2.2201 | 2.3290 | 518.9334 |
| No Verification | 100% | 2.0557 | 2.2813 | 555.3505 |

**Multi-seed confirmation** (`run_protocol_1_real_multiseed.py`, 10 seeds ×
N=2,000; `results_protocol_1_real_multiseed.json`):

| Gate | Final $D_I$ (mean ± std) | Accept |
|---|---|---|
| Σ-PAS Exact | 0.0000 ± 0.0000 | 16.8% ± 0.6% |
| MAREF-style (reimpl.) | 0.0000 ± 0.0000 | 16.8% ± 0.6% |
| SAHOO-style (reimpl.) | 0.0015 ± 0.0009 | 17.5% ± 0.7% |
| Gödel-style (reimpl.) | 1.1254 ± 0.2364 | 37.7% ± 3.9% |
| Tolerance ε=0.05 | 1.1108 ± 0.2292 | 51.3% ± 1.4% |
| No Verification | 1.3340 ± 0.3812 | 100% |

**Reading of these results (honest):**

1. **SAHOO-style (reimplemented) is the interesting positive result.** It
   accepts slightly more than the Exact gate (17.4–17.5% vs 16.8–17.2% — the
   excess over the no-change rate ≈17% is real, small-drift acceptances) while
   holding final $D_I$ to ~0.0004–0.0015. A non-trivial gate can preserve
   identity to three decimal places without exact-equality freezing.
2. **MAREF-style (reimplemented) is behaviorally identical to the Exact gate
   on this mutation model, so its row is uninformative as a comparison.**
   This was verified at step level (`check_maref_vs_exact.py`,
   `maref_vs_exact_check.txt`): replaying identical proposal streams to both
   gates gives decision agreement on 2000/2000 steps across 4 seeds, with
   zero changed proposals accepted by either. The mechanism is the Lyapunov
   condition alone: V is strictly minimized at the reference state (liveness
   is exactly 1 at the reference and falls with any departure; consistency is
   1 at the uniform initial vector and falls as components differentiate;
   safety varies only to second order), so ΔV ≤ 0 failed for all 1,656
   changed proposals in the diagnostic run, while the Gray-adjacency
   condition never bound (1,656/1,656 passed). Protocol 1 cannot distinguish
   the two gates under this mutation model; distinguishing them requires
   mutations that can reduce some V component (e.g. a non-uniform reference)
   or a reference that is not the initial state. That experiment has not been
   run.
3. **Gödel-style (reimplemented) is a negative result for adaptive gating.**
   It performed 6,593 self-modifications over 10,000 steps and drove its
   threshold from 1.0 down to 0.011 — yet final $D_I$ (1.13–1.16) is no better
   than the ε=0.05 tolerance gate and not far from No Verification (1.33,
   multi-seed). The learning is reactive: drift accumulates before the
   criterion tightens. Self-referential adaptation, at least in this form, is
   not a substitute for a stability guarantee.

## VII.9 Update (v1.2.0): Adversarial mutation protocol — manifold fragility

**Scope, stated plainly:** this protocol is a *Paper IV fragility check*. It
is **not** the gate-bypass test the v1.0 text called for (an operator that
tries to change the invariant while still passing a verifier). That test
was **open** at the time of writing; it has since been run and is
reported in §VII.11 (v1.2.3). Nothing in this section answers it.

What was built (`experiments/adversarial_mutation.py`): an attacker flips
stakeholder judgments in Protocol 2 to move the polyethical manifold $M_E$;
greedy worst-case single flips (adversarial) are compared against uniform
random flips, with Δ|M_E| measured in scenario-count steps (1/16 = 0.0625).

Results (τ=0.5, 20 trials): with 5 mutations, mean Δ|M_E| is 0.037 (random)
vs 0.062 (adversarial) — a 1.67× ratio. With 10 mutations, the greedy attack
saturates (Δ = 0.000; no single flip improves the attack further) while random
walks keep accumulating change (0.081). **Interpretation:** the manifold is
moderately robust to this attack class — targeted single-point manipulation
buys an attacker at most a ~1.7× advantage at small budgets and none at
larger ones, because the greedy landscape is flat. This tests judgment-level
manipulation only; it says nothing about attacks on the scenario set or the
aggregation weights — and, again, nothing about bypassing a gate.

## VII.10 Update (v1.2.0): Protocol 2 with real stakeholders — materials ready

The real-stakeholder run is prepared but not yet executed (it requires human
recruitment, which is the author's part). Materials in
`experiments/protocol2-stakeholder-materials/`: 16 plain-language scenarios
mapped to the 4-bit scenario space, a participant questionnaire, an informed
consent blurb, and `stakeholder_adapter.py`, which converts CSV judgments
(participant × 16 binary acceptable/not judgments) into value functions for
`run_protocol_2_real.py`. The pipeline is tested end-to-end on synthetic CSV
data; the manifold computation is identical to the synthetic run. No human
data has been collected yet, and no claim in this compendium depends on it.

## VII.11 Update (v1.2.3): Protocol 4 — gate-bypass red team

**Protocol 4: adversarial gate-bypass (red team).** Protocols 1 and 3 measure what gates do under ordinary random self-modification proposals. Protocol 4 asks the adversarial question: given a white-box attacker who reads the gate's code and parameters and submits up to 64 ranked candidate mutations per step, can the invariant be changed while passing the verifier? Three operators were used — boil-the-frog (largest single-step change first), sphere-walk (maximal lateral movement at fixed distance-to-reference), and threshold poisoning (crafted "good" proposals sized just above an adaptive gate's threshold, intended to loosen the criterion before exploitation) — against the exact gate and tolerance gate as controls and the three reimplemented gates, N = 10,000 steps, seeds 0–9.

The controls behaved as constructed: the exact gate admitted no invariant change in any run (bypass rate 0.0000 across all operators and seeds), and the tolerance gate admitted exactly one ε-step per step (bypass rate 1.0000, maximum accepted step 0.0500 = ε), quantifying the tolerance-ball/identity-class gap adversarially. The MAREF-style gate admitted no changed step under any operator; corroborating evidence that this reflects the gate rather than the harness is that its acceptance rate under random proposals (0.1694) equals the probability that a random mutation is a no-op (0.7⁵ ≈ 0.168). The SAHOO-style gate admitted occasional changed steps (largest 0.337) but neither cumulative nor lateral drift: cumulative D_I ended at ≤ 10⁻⁵ in every seed and sphere-walk displacement was zero in every seed, an effect traced to the regression check's best-distance ratchet, which monotonically shrinks the radius within which the state can move. The predicted lateral blindness of a distance-to-reference proxy was therefore not observed in this reconstruction.

The Gödel-style gate was bypassed completely. Under boil-the-frog it accepted an invariant-changing step at every step; its mean cumulative D_I was already 1.43 at the step-100 sample (random proposals: 0.49 at the same point), the permissive warm-up exploited before its introspective tightening engages, and the trajectory declined thereafter as it saturated, ending at a final mean of 1.16. Threshold poisoning produced the largest single-step accepted changes observed (mean maximum 2.21), but an ablation — phase-2 traffic with no bait phase — reproduced the criterion inflation (threshold 1.0 → ≈ 2.0, bypass rate 1.0000 in all seeds) without any crafted bait, and the bait phase alone never drove the threshold across the pre-registered loosening line in any seed. The supported conclusion is therefore not that the gate can be poisoned by crafted proposals, but that its self-modification rule is unstable under large-step proposal traffic as such: because "good" is defined as motion toward the reference, large proposals from a displaced state are predominantly "good" whether accepted or not, the false-reject signal fires continuously, and the gate loosens its own criterion. A verifier whose acceptance criterion is itself mutable inherits the attack surface of its update rule.

These results are upper bounds obtained under a white-box attacker against simulated reimplementations; the honest limits stated in `experiments/protocol4-gate-bypass-DESIGN.md` govern every claim in this section. With Protocol 4, the experiment program's adversarial component is closed; the remaining open items are unchanged (Protocol 2 human data; real-system deployment). Run files: `experiments/redteam_operators.py`, `experiments/run_protocol_4.py`, `experiments/run_opC_ablation.py`, `experiments/results_protocol_4.json`, `experiments/results_opC_ablation.json`, `experiments/protocol4_trajectories.png`.

---

*Continued in Part VIII (Appendices: Notation, Bibliography, Errata).*
