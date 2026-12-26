# The Σ-PAS Formal Framework

## Stability, Continuity, Identity, and Polyethical Manifolds in Self-Modifying Cognitive Systems

**A four-paper series with experimental validation, Lean 4 formalization, and critical self-assessment**

---

**Author:** Dustin R. Groves — Founder & Chief Architect, Or4cl3 AI Solutions
**Framework version:** Architech Omni-Forge v5.0 · OOML v1.0
**Series version:** 1.2.5 (corrections revision — see Part VIII changelog)
**Date:** October 2026

---

## Compendium overview

This compendium packages the Σ-PAS framework as a single, internally consistent document suitable for review and citation. It contains:

| Part | Title | Source |
|---|---|---|
| **Paper I** | Recursive Cognitive Stability Under Verified Self-Evolution | `final_turn_001.md` §Paper I |
| **Paper II** | Phenomenological Continuity Under Verified Architectural Transformation | `final_turn_001.md` §Paper II |
| **Paper III** | The Recursive Identity Invariance Theorem | `final_turn_001.md` §Paper III |
| **Paper IV** | The Polyethical Manifold: An Impossibility Theorem and a Plumbing for the Value-Loading Problem | `final_turn_003.md` |
| **Lean 4** | Formalization: Framework, Decay, Supermartingale, Arrow (all machine-checked; buildable project in `lean/`) | `lean/` |
| **Position** | Critical Self-Assessment with Empirical Validation | `final_turn_004.md` (revised) + empirical addendum |
| **Experiments** | Implementation, Protocols, and Statistical Results | `experiments/` |
| **Bibliography** | Consolidated references | end of compendium |

The four papers establish a single convergence result:

$$
\text{Polyethical Manifold (Paper IV)} \;\supseteq\; \text{Σ-PAS Stability (Paper I)} \;\to\; \text{ERPS Continuity (Paper II)} \;\to\; \text{Identity Invariance (Paper III)}.
$$

Each paper's main theorem depends on the previous:

- **Paper IV** specifies the manifold of acceptable ethical states.
- **Paper I** proves the system converges into that manifold.
- **Paper II** proves the system's phenomenological organization remains in a tolerance region.
- **Paper III** proves the system's strict identity equivalence class is invariant under verified self-modification.

The chain of proofs is conditional on a fixed ethical attractor (Paper I), the existence of stakeholder value functions (Paper IV), and the contractivity of the ERPS operator (Papers I and II). Each hypothesis is explicitly named and stated.

## What is genuinely new

Two results are genuinely novel contributions of this work:

1. **The value-loading Arrow impossibility theorem (Paper IV §3).** Application of Arrow's 1951 theorem to AI alignment target specification. The corollary — that the single-point attractor of Papers I–III cannot satisfy four natural structural axioms — has direct consequences for how alignment targets must be specified.

2. **The exact-preservation vs. tolerance distinction in identity classes (Paper III §9–§11).** The recognition that the tolerance relation $X \approx_I Y$ (defined by $D_I \leq \varepsilon_I$) is not transitive, and that the strict equivalence $X \sim_I Y$ (defined by $D_I = 0$) is, has engineering consequences: the Exact Invariant Gate is binding; the tolerance bound is only a pre-filter.

The remaining results are applications of standard control-theoretic (Borkar–Meyn, Lyapunov), metric-space (Banach contraction, tolerance spaces), and social-choice (Arrow, Rawls) machinery to the self-modification setting. See the position paper for the full assessment.

## How to read this compendium

For the central argument, read Papers IV → I → II → III in order. The Lean 4 formalization (Part V) is machine-checked (`lake build` exit 0, zero `sorry` warnings; verified 2026-10-19 — see Part V and `lean/build-log.txt`). It covers the framework type definitions, the equivalence relation, the exact-invariance gate, the single-step unfolding, the sequential induction, and the composition closure — i.e., the *Paper III* machinery — plus the p-series summability behind Paper I's Assumption 4.3, and Lemma 7.1, the Foster–Lyapunov convergence step behind Paper I Theorem 6.1, formalized in full (`SigmaPAS.Supermartingale`). The position paper (Part VI) is a self-critical assessment of novelty, scope, and limitations. The experimental results (Part VII) are *consistent with* the framework's internal predictions; they are not a validation of the framework against reality.

**Notation conventions:** $\mathbb{N} = \{0, 1, 2, \dots\}$; $\mathbb{R}$ is the reals; $\|\cdot\|$ is the Euclidean norm; $\langle \cdot, \cdot \rangle$ is the Euclidean inner product; $\mathbb{P}$ and $\mathbb{E}$ are probability and expectation on a fixed filtered probability space $(\Omega, \mathcal{F}, (\mathcal{F}_t)_{t \in \mathbb{N}}, \mathbb{P})$ satisfying the usual conditions.

**Terminology note on "PAS".** Across the author's portfolio, "PAS" is used for three different things: the *Phase Alignment Score* $S_t$ of Paper I (this compendium's sense), the *Phenomenological Autonomy Score* in the ERPS/Orthodoxy manuscripts, and a cosine-similarity gating threshold in RCS-V1.0.0. Within this compendium, PAS/$S_t$ always means the Phase Alignment Score.

**Cross-references** use the form `Paper X §Y.Z` (paper reference) or `Theorem N.M` (within-paper reference).

## Compendium status and known limitations

This is a research compendium, not a finished research paper. The honest status of each component:

- **Lemma 7.1 is now machine-checked (updated 2026-10-19).** Paper I §7.1's supermartingale step — previously "believed correct, unverified" — is **fully formalized in Lean 4** (`SigmaPAS.Supermartingale`): `lake build` exit 0, zero errors, zero `sorry` warnings. The verified construction is the corrected (2026-10-16) tail-sum supermartingale $Z_t = V_t + \sum_{k \geq t}\delta_k$ under a summable-perturbation drift. The formalized statement carries an explicit `Integrable (V t)` hypothesis the paper had assumed implicitly — a repair of the statement, not a weakening. Two earlier constructions were wrong (a submartingale auxiliary process, then a divergent-series compensator); the tail-sum $Z_t$ is the one that machine-checks.
- **The Lean 4 formalization now covers Paper I's convergence argument, Paper III, and the discrete endpoint of Paper IV's Arrow argument.** Module 1 (`SigmaPAS.Framework`) proves Paper III's identity types, the equivalence relation $\sim_I$, the exact invariance gate, and the composition closure of $\mathcal{T}_I$. Module 2 (`SigmaPAS.Decay`) proves the summability behind Assumption 4.3 of Paper I. Module 3 (`SigmaPAS.Supermartingale`) is the Lemma 7.1 proof above — closed, not sketched. A fourth module, `SigmaPAS.Arrow` (584 lines, zero `sorry`s), formalizes the discrete endpoint of Paper IV's closing argument — Arrow impossibility for finitely many voters and exactly 3 alternatives, plus a Tietze realization lemma. It does not by itself close Remark 3.0: the reduction from the paper's continuous welfare setting to the discrete choice setting remains pen-and-paper (Part V, note 5). The full buildable project ships in this bundle under `lean/` (with build log and `#print axioms` output); the verified build is 7248 jobs, exit 0. The two-constant ERPS module — outside this compendium's core claims and not shipped in this bundle — was the last Lean item open at the time; it has since been closed as well (2026-10-21, zero `sorry`s, verified against the standard three axioms) and wired into the main project's build (2026-10-22).
- **The experimental validation is consistent with the framework's internal predictions, not a confirmation of them.** The simulations use synthetic Gaussian mutations and synthetic stakeholder value functions. The 50-seed high-resolution Protocol 3 produces the by-construction result that the Exact Gate rejects every mutation that perturbs the invariant (so $D_I = 0$ for all 50 seeds × 10,000 steps) and the Tolerance Gates accept mutations up to a tolerance $\varepsilon$ (so $D_I > 0$). The "p < 0.001" is a property of these by-construction different rules, not an empirical fact about the framework; it would hold for any reasonable implementation. **Update (2026-10-19):** Protocol 1 has been re-run against *working implementations* of the MAREF, SAHOO, and Gödel gate concepts built from the published descriptions (the authors' code being unavailable: MAREF never published code, SAHOO's code link is dead, and Gödel Agent is a full framework rather than a gate). These are our implementations of the published concepts, not the authors' own code. An adversarial mutation protocol (random vs. greedy worst-case bit-flips on stakeholder judgments) has also been run; at 5 mutations greedy flips moved the manifold metric 1.67× more than random, and at 10 mutations the greedy attack saturated — moderate fragility, not collapse. Real-stakeholder materials for Protocol 2 (16 scenarios, questionnaire, consent, CSV adapter) are complete and tested on synthetic data; collection of real human judgments is still outstanding.
- **Paper IV's title has been corrected.** An earlier draft was titled "A Formal Solution to the Normative Grounding Problem." The paper's own §9 explicitly says the framework does *not* solve the value-loading problem — it provides a plumbing (the polyethical manifold), an impossibility result (Theorem 3.1), and a falsifiability program. A title that promised a "formal solution" overclaims against the paper's own content. The current title is "An Impossibility Theorem and a Plumbing for the Value-Loading Problem."
- **The framework is *honest about what it does not solve*.** The value-loading problem is named precisely (Paper IV §9) and the engineering task of specifying stakeholder value functions and priorities is left as a normative question the framework explicitly does not claim to answer.

---

## Table of contents

```
Part I — Paper I: Recursive Cognitive Stability
    1. Introduction
    2. Mathematical foundations
    3. Emergent Recursive Phenomenological Structures
    4. Verified Self-Evolution
    5. Recursive Cognitive Stability (definition)
    6. Recursive Cognitive Stability Theorem
    7. Proof of Theorem 6.1
    8. Evolutionary Safety Corollary
    9. Engineering instantiation
    10. Limitations and future work
    11. Conclusion
    12. Empirical validation (companion to Part VII)
    Erratum: Lemma 7.1 construction

Part II — Paper II: Phenomenological Continuity
    1. Introduction
    2. Recursive cognitive identity
    3. Architectural transformation operators
    4. Phenomenological distance
    5. Recursive identity manifold
    6. Verified architectural adaptation
    7. Phenomenological Continuity Theorem
    8. Proof of Theorem 7.1
    9. Recursive Continuity Corollary
    10. Relationship to Σ-PAS
    11. Engineering pipeline
    12. Limitations and falsifiability
    13. Conclusion
    14. Empirical validation

Part III — Paper III: The Recursive Identity Invariance Theorem
    1. Introduction
    2. From architectural identity to cognitive identity
    3. Cognitive identity as an equivalence class
    4. Identity invariant vector
    5. Identity distance
    6. Relationship to ERPS
    7. Relationship to Σ-PAS
    8. InfiniGen transformation pipeline
    9. Identity-preserving transformations
    10. The Recursive Identity Invariance Theorem
    11. Proof of Theorem 10.1
    12. Composition Theorem
    13. Stronger contractive form
    14. Identity attractor
    15. Cognitive death and identity discontinuity
    16. Identity-preserving rollback
    17. Unified verification pipeline
    18. Hierarchy of the three core theorems
    19. Experimental program
    20. Falsifiability
    21. Relationship to synthetic consciousness
    22. Implications for synthetic epinoetics
    23. Engineering specification
    24. Toward a cognitive version-control system
    25. Discussion
    26. Limitations
    27. Future theorems
    28. Conclusion
    29. Empirical validation

Part IV — Paper IV: The Polyethical Manifold
    1. Introduction
    2. The normative grounding problem
    3. The value-loading Arrow theorem
    4. The polyethical manifold
    5. Theorem IV-A: Convergence
    6. Theorem IV-B: Non-triviality
    7. Reflective stability
    8. Falsifiability program (F1–F5)
    9. What this paper does and does not solve
    10. Engineering specification
    11. Conclusion
    12. Empirical validation

Part V — Lean 4 Formalization
    V.1 SigmaPAS.Framework (closed)
    V.2 SigmaPAS.Decay (conditional)
    V.3 SigmaPAS.Supermartingale (sketch)

Part VI — Position Paper: Critical Self-Assessment
    1. The framework, briefly
    2. What's actually new
    3. Related work comparison
    4. Experimental protocols with falsifiable predictions
    5. Open problems
    6. What would make this a real contribution
    7. Limitations of this assessment
    8. Conclusion

Part VII — Implementation and Experimental Validation
    VII.1 Implementation overview
    VII.2 Protocol 1: Long-horizon stability
    VII.3 Protocol 2: Polyethical manifold identifiability
    VII.4 Protocol 3: Identity preservation (high-resolution)
    VII.5 What survives testing
    VII.6 What this does not test
    VII.7 Reproducibility

Appendix A — Notation index
Appendix B — Consolidated bibliography
Appendix C — Errata and revision history
```

---

## Citation

If citing this compendium, use the form:

> Groves, D. R. (2026). *The Σ-PAS Formal Framework: Stability, Continuity, Identity, and Polyethical Manifolds in Self-Modifying Cognitive Systems — A Four-Paper Series with Experimental Validation, Lean 4 Formalization, and Critical Self-Assessment.* Or4cl3 AI Solutions.

For individual papers, use:

> Groves, D. R. (2026). *Recursive Cognitive Stability Under Verified Self-Evolution* (Paper I of the Σ-PAS series). Or4cl3 AI Solutions.

> Groves, D. R. (2026). *Phenomenological Continuity Under Verified Architectural Transformation* (Paper II of the Σ-PAS series). Or4cl3 AI Solutions.

> Groves, D. R. (2026). *The Recursive Identity Invariance Theorem: A Formal Theory of Synthetic Cognitive Identity Under Verified Self-Modification* (Paper III of the Σ-PAS series). Or4cl3 AI Solutions.

> Groves, D. R. (2026). *The Polyethical Manifold: An Impossibility Theorem and a Plumbing for the Value-Loading Problem in Σ-PAS* (Paper IV of the Σ-PAS series). Or4cl3 AI Solutions.

---

*Continued in Part I.*
