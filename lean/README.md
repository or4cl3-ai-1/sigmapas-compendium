# Σ-PAS Lean 4 Formalization

Machine-checked proofs for the Σ-PAS framework.

## Build

```bash
# Requires elan (Lean toolchain manager)
lake exe cache get   # download prebuilt Mathlib oleans (rev pinned by lake-manifest.json)
lake build           # build all modules — do NOT run `lake update`; it drifts the pin
lake build           # build all modules
```

Toolchain: `leanprover/lean4:v4.36.0-rc1` (see `lean-toolchain`).

## Verified status (2026-10-19)

`lake build` completes successfully: **7248 jobs, exit 0, zero errors,
zero `sorry` warnings, zero axioms beyond Lean's standard ones.**

| Module | Lines | Status |
|--------|-------|--------|
| `SigmaPAS.Framework` | 133 | Verified, zero `sorry` |
| `SigmaPAS.Decay` | 84 | Verified, zero `sorry` |
| `SigmaPAS.Supermartingale` | 467 | Verified, zero `sorry` — Lemma 7.1 (Paper I) |
| `SigmaPAS.Arrow` | 584 | Verified, zero `sorry` — Paper IV Arrow, discrete endpoint (axioms: standard three, see axioms.txt) |

## Note on the Lemma 7.1 statement

The formalized statement of the tail-sum supermartingale theorem carries an
explicit `Integrable (V t)` hypothesis. The paper's sketch assumed E[V_t] < ∞
implicitly; conditional expectation is not meaningful without it, so the
hypothesis is stated. This is a repair, not a weakening.
