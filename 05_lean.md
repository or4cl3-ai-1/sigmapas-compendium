# Part V — Lean 4 Formalization

This part documents the Lean 4 formalization of the Σ-PAS framework. The full,
buildable source is in the `lean/` directory of this package (project root
`lean/`, modules under `lean/SigmaPAS/`). Build it with:

```bash
cd lean && lake exe cache get && lake build   # do NOT run `lake update` — it drifts the pinned Mathlib rev
```

Toolchain: `leanprover/lean4:v4.36.0-rc1` (pinned in `lean/lean-toolchain`,
Mathlib pinned in `lean/lake-manifest.json`).

## Verified status (2026-10-19)

**`lake build` completes successfully: 7248 jobs, exit 0, zero errors, zero
`sorry` warnings.** Every module below is machine-checked. This supersedes the
v1.0 status table, which reported Modules 1–2 as "build pending" and Module 3
as a "sketch with `sorry`" — those statements are no longer true.

| Module | Lines | Status | What is proved |
|---|---|---|---|
| `SigmaPAS.Framework` | 133 | **Verified, zero `sorry`** | Identity invariant vectors (Fin 5 → ℝ), strict equivalence is an equivalence relation, architecture transforms and their composition, the Exact Invariant Gate as a proposition |
| `SigmaPAS.Decay` | 84 | **Verified, zero `sorry`** | Summability of the degradation sequence δ_U (p-series), summability of √δ_U, the decay assumption in the form Paper I requires |
| `SigmaPAS.Supermartingale` | 467 | **Verified, zero `sorry`** | **Lemma 7.1 in full**: the tail-sum supermartingale Z_t = V_t + Σ_{k≥t} δ_k, one-step drift inequality via conditional expectation, tower-property induction to all i ≤ j, Doob convergence applied to −Z, E[V_t] → 0 from the drift recursion, Fatou's lemma to pin the a.s. limit at 0 |
| `SigmaPAS.Arrow` | 584 | **Verified, zero `sorry`** (axioms: see note 4 and `lean/axioms.txt`) | The **discrete endpoint** of Paper IV's Arrow argument: `arrow_impossibility` for finitely many voters, exactly 3 alternatives, a social choice function $F : \text{Profile}\ n \to \text{Fin}\ 3$ under unanimity, IIA, and non-dictatorship, via decisive coalitions; plus `tietze_realize` (Tietze extension — continuous value functions on a closed domain extend to the whole space). This does **not** close Remark 3.0 by itself: the reduction from Paper IV's continuous welfare setting to this discrete choice setting remains pen-and-paper (see note 5) |

## The main theorem

```lean
/-- Lemma 7.1 (Alignment Lyapunov Drift) — FULL PROOF. -/
theorem lemma_7_1_supermartingale_convergence
    (V : ℕ → Ω → ℝ)
    (hV_nonneg : ∀ t ω, 0 ≤ V t ω)
    (hV_adapt : Adapted F V)
    (hV_int : ∀ t, Integrable (V t) P)
    (α : ℝ) (hα : 0 < α ∧ α ≤ 1)
    (δ : ℕ → ℝ)
    (hδ_nonneg : ∀ t, 0 ≤ δ t)
    (hδ_summable : Summable δ)
    (h_drift : ∀ t, ∀ᵐ ω ∂P,
        P[V (t + 1) | F t] ω ≤ (1 - α) * V t ω + δ t) :
    ∀ᵐ ω ∂P, Tendsto (fun n => V n ω) atTop (𝓝 0)
```

## Honesty notes

1. **The integrability hypothesis is explicit.** The formalized statement
   carries `hV_int : ∀ t, Integrable (V t) P`. Paper I's sketch assumed
   E[V_t] < ∞ implicitly. Conditional expectation is not meaningful without
   integrability, so the hypothesis is stated rather than hidden. This is a
   repair of the statement, not a weakening of the result: the drift inequality
   in the sketch only makes sense when the expectations exist.

2. **The drift is the summable-δ_t form.** The theorem proved is the fix-program
   version of Lemma 7.1 (summable perturbation δ_t, tail-sum compensator). The
   constant-β form that appeared in the v1.0 draft is false (the constant
   process V_t ≡ β/α is a counterexample to a.s. convergence to 0), and the
   earlier rescaled-process W_t construction was also incorrect. Neither is
   used anywhere in the verified development.

3. **What is NOT formalized in this package.** The two-constant ERPS
   module (`SigmaPAS_ERPS_4`) is not shipped in this bundle. In the main
   project it was closed on 2026-10-21 — fully proved, zero `sorry`s,
   compiling — and wired into that project's build on 2026-10-22; that
   status is recorded here for completeness and rests on the main project's
   record, not on anything in this package. Papers II–III
   are formalized only to the extent shown in `Framework`/`Decay`; their full
   theorem statements remain pen-and-paper.

4. **Axioms.** The `#print axioms` output for the three key theorems is
   shipped in `lean/axioms.txt`, and the full build log in
   `lean/build-log.txt`, so the machine-checked status can be inspected
   without rebuilding. (Earlier drafts of this section said "zero axioms"
   for `Arrow`; the correct statement is whatever `axioms.txt` shows — no
   `sorryAx` appears, which is the load-bearing point: no proof is admitted.)

5. **The Arrow gap, stated exactly.** Paper IV's Remark 3.0 lists the gaps
   between the paper's setting and the classical theorem: (i) value functions
   are continuous, while Arrow's universal domain is all profiles of
   orderings; (ii) the paper works with a welfare functional, the classical
   theorem with a choice function. `SigmaPAS.Arrow` formalizes the discrete
   endpoint — finite voters, exactly 3 alternatives, $F : \text{Profile}\ n
   \to \text{Fin}\ 3$, unanimity + IIA + non-dictatorship → impossibility.
   `tietze_realize` narrows gap (i): continuous value functions on a closed
   subset extend continuously to the whole space, so continuity alone does
   not evade the discrete result once the welfare functional is discretized.
   But the discretization step itself, and the welfare-to-choice reduction
   in gap (ii), are **not formalized**. The accurate claim is: the discrete
   endpoint of Remark 3.0's earn-program is machine-checked; the bridge back
   to Paper IV's continuous setting remains pen-and-paper.
