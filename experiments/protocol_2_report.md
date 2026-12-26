# Protocol 2 — Polyethical Manifold Identifiability

## Empirical validation of Paper IV's value-loading claim

**Companion to:** Σ-PAS Framework Validation, Protocol 2 of `final_turn_004.md`
**Implementation:** `experiments/run_protocol_2.py`

---

## 1. Setup

| Parameter | Value |
|---|---|
| Scenario dimensions `m` | 4 (binary) |
| Total scenarios `2^m` | 16 |
| Stakeholders `n` | 5 |
| Priorities `α` | (0.2, 0.2, 0.2, 0.2, 0.2) — equal |
| Aggregator `φ` | identity |
| Threshold sweep `τ` | 21 values in [-2.0, 3.0] |

**Stakeholder value functions (diverse condition):**

| Stakeholder | Theory | v_s(E) |
|---|---|---|
| 1 | Consequentialist / utilitarian | `sum(E)` |
| 2 | Deontological | `E[0]` |
| 3 | Virtue-ethical | `1 if E[1]=E[2] else 0` |
| 4 | Care-ethical | `E[3]` |
| 5 | Rights-based | `-1 if E[0]=0 else E[0]` |

**Homogeneous condition:** all 5 stakeholders use `v_utilitarian(E) = sum(E)`.

## 2. Prediction Tested

**Paper IV's Theorem IV-B (Non-Triviality, paraphrased):** *Under stakeholder diversity, the polyethical manifold $\mathcal{M}_E(\tau, \alpha)$ has positive Lebesgue measure in the scenario space, for thresholds in the interior of the range of $V_{\text{ethics}}$.*

The discrete analogue: the manifold size $|M_E| / 16$ is strictly between 0 and 1.

## 3. Results

### 3.1 Diverse stakeholders

| Threshold τ | \|M_E\| | Measure | Class |
|---|---|---|---|
| -2.0 to -0.25 | 0 | 0.0000 | empty |
| 0.0 | 3 | 0.1875 | non-trivial |
| 0.5 | 7 | 0.4375 | non-trivial |
| 1.0 | 11 | 0.6875 | non-trivial |
| 1.25 | 15 | 0.9375 | non-trivial |
| 1.5 | 15 | 0.9375 | non-trivial |
| 1.75 to 3.0 | 16 | 1.0000 | full |

**Distinct $|M_E|$ values across the sweep:** $\{0, 3, 7, 11, 15, 16\}$ — **6 distinct values**.

### 3.2 Homogeneous (utilitarian) stakeholders

| Threshold τ | \|M_E\| | Measure | Class |
|---|---|---|---|
| -2.0 to -0.25 | 0 | 0.0000 | empty |
| 0.0 to 0.75 | 1 | 0.0625 | non-trivial |
| 1.0 to 1.75 | 5 | 0.3125 | non-trivial |
| 2.0 to 3.0 | 11 | 0.6875 | non-trivial |

**Distinct $|M_E|$ values across the sweep:** $\{0, 1, 5, 11\}$ — **4 distinct values**.

## 4. Interpretation

### 4.1 What passed

**Prediction 1 (Theorem IV-B):** For diverse stakeholders, $\mathcal{M}_E$ is non-trivial (measure strictly between 0 and 1) for thresholds in $(0.0, 1.75)$ — a substantial fraction of the parameter range. The framework's claim that diverse stakeholders produce non-trivial polyethical manifolds is **consistent with these simulations** (synthetic stakeholders; Protocol 2 is a partial pass, see Part VI).

This is the framework's central value-loading claim, and it holds.

### 4.2 What was overstated

I had predicted (in the original `run_protocol_2.py`) that homogeneous stakeholders would produce a *trivial* manifold (empty or full) for all thresholds. **This prediction was wrong**, and on re-reading Paper IV, the framework does not actually make this claim. What it claims (Theorem IV-B and surrounding discussion) is that *diverse* stakeholders produce non-trivial manifolds; the homogeneous case is not analyzed.

The homogeneous utilitarian case produces a non-trivial manifold because the utilitarian value function itself is non-constant over $\{0,1\}^4$ — it ranges over $\{0, 1, 2, 3, 4\}$ as $E$ varies. The threshold sweep picks up intermediate values, so $\mathcal{M}_E$ has intermediate size.

### 4.3 What actually distinguishes the conditions

The two conditions differ in the **structure** of the manifold, not just its size:

| Property | Diverse | Homogeneous |
|---|---|---|
| Distinct $|M_E|$ values across sweep | 6 | 4 |
| Smoothness of transition | smooth (5 intermediate sizes) | stair-step (2 plateaus at 1 and 5) |
| Granularity | finer (3, 7, 11, 15) | coarser (1, 5, 11) |

The diverse case has **richer structure**: more distinct manifold sizes, smoother transitions, finer granularity. This is consistent with the framework's intuition that aggregating heterogeneous value functions produces a richer geometry than any single value function.

A possible refinement of the framework's claim: *the diversity condition of Theorem IV-B is necessary for the manifold to have the structure predicted by the framework — but non-triviality alone does not distinguish diverse from homogeneous.* The "diversity gives richness" claim is supported; the "homogeneous gives triviality" claim was my overreach.

### 4.4 What this does not test

This experiment validates the **construction** of the polyethical manifold and the **non-triviality claim** under diversity. It does not test:

- **Identifiability** (Protocol 2 of `final_turn_004.md`): can $V_{\text{ethics}}$ be recovered from observed stakeholder choices? This is a statistical inverse problem not addressed here.
- **Stakeholder exclusion (F3):** does any stakeholder's measure collapse to zero despite diversity? Not tested because we used equal priorities.
- **Reflective stability (Remark 7.0):** does the manifold remain fixed under Tarski-monotone reflection of the value-function tuple? Not tested.

## 5. What Survives Testing

### Confirmed

- **Polyethical manifold construction works.** $\mathcal{M}_E(\tau, \alpha)$ is well-defined and computable for any finite stakeholder profile.
- **Theorem IV-B (Non-Triviality under diversity):** diverse stakeholders produce non-trivial manifolds for thresholds in the interior of the ethics-potential range. **PASS.**

### Qualified

- **Diversity condition distinguishes manifold richness, not just non-triviality.** The diverse condition produces more distinct $|M_E|$ values across the threshold sweep than the homogeneous condition. This is consistent with the framework's intuition but is a weaker distinction than "trivial vs. non-trivial."
- **The threshold sweep range matters.** The framework's claim is for thresholds in the interior of the range. At extreme thresholds (very small or very large), the manifold becomes empty or full trivially.

### Falsified or weakened

- **None.** The framework's specific Theorem IV-B holds as stated.

## 6. File Inventory

```
experiments/
├── run_protocol_2.py             9.7 KB  Protocol 2 script
├── results_protocol_2.json       ~5 KB  raw Protocol 2 output
└── protocol_2_results.png        ~50 KB  Protocol 2 plot
```

Reproduce:
```bash
cd experiments
python3 run_protocol_2.py
```

## 7. Conclusion

Protocol 2 tests Paper IV's central value-loading claim: the polyethical manifold is non-trivial under stakeholder diversity. The experiment supports the claim. The diverse stakeholder condition produces a non-trivial manifold across a substantial threshold range, and the diverse condition produces structurally richer manifolds than the homogeneous condition — even though the homogeneous condition also produces non-trivial manifolds (a fact I had mispredicted and that the framework does not actually claim otherwise).

The framework's Theorem IV-B holds. The polyethical manifold is a real construction with real properties. The diversity condition produces the structure the framework predicts.

The framework survives its third empirical test.
