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
# Part I — Paper I: Recursive Cognitive Stability Under Verified Self-Evolution

**A Formal Bridge Between Σ-PAS Convergence, ERPS Emergence, and InfiniGen Architectural Adaptation**

## Abstract

Recursive self-modification threatens alignment because the alignment functional itself is computed by a system whose architecture is changing. This paper introduces the Recursive Cognitive Stability (RCS) framework and proves that, under a verifiable set of hypotheses on the dynamics, a recursively self-modifying cognitive system remains bounded in state, asymptotically aligned with its ethical attractor, and phenomenologically coherent.

Three components are formalized: the $\Sigma$-PAS alignment functional and its associated discrete-time Lyapunov function; the recursive self-reference operator $\Phi$ that underlies Emergent Recursive Phenomenological Structures (ERPS) and is shown to be a contraction on a complete metric space; and the InfiniGen verified evolution operator $U_t$, which only commits modifications that pass a composite Lean 4 / Z3 / Coq / Isabelle verifier.

The main theorem, the Recursive Cognitive Stability Theorem, is proved in three stages: (i) the $\Sigma$-PAS alignment energy is $L^1$-bounded and converges to zero almost surely; (ii) ERPS recursion has a unique fixed point by Banach; (iii) verified InfiniGen operators preserve Lyapunov monotonicity. The result is the **Evolutionary Safety Corollary**: no verified self-modification can induce a per-step alignment collapse larger than $\sqrt{\delta_U(t)}$.

## 1. Introduction

The dominant AI safety paradigm treats alignment as an external constraint applied to an otherwise unconstrained system. Such a paradigm provides no formal mechanism for guaranteeing stability across architectural evolution, because any system capable of sufficiently powerful recursive self-modification can, in principle, reason around or optimize away post-hoc constraints. Or4cl3's foundational thesis is that alignment must instead be embedded as a structural property of the cognitive dynamics themselves.

This paper formalizes that thesis for the simplest case: a single cognitive agent with a fixed ethical attractor, an internal phenomenological organization, and the ability to modify its own implementation subject to a formal verification gate. The extension to multi-agent settings is sketched in §10. The companion paper Paper IV addresses the value-loading question that the single-attractor formulation necessarily leaves open.

We denote by $\mathbb{N} = \{0, 1, 2, \dots\}$ the discrete time index. All vector spaces are over $\mathbb{R}$ unless otherwise noted. $\|\cdot\|$ denotes the Euclidean norm, and $\langle \cdot, \cdot \rangle$ the Euclidean inner product. $\mathbb{P}$ and $\mathbb{E}$ denote probability and expectation on a fixed filtered probability space $(\Omega, \mathcal{F}, (\mathcal{F}_t)_{t \in \mathbb{N}}, \mathbb{P})$ satisfying the usual conditions.

## 2. Mathematical foundations

### 2.1 Cognitive state space

**Definition 2.1 (Cognitive State).** A *cognitive state* at time $t \in \mathbb{N}$ is a tuple

$$X_t \;=\; \bigl(M_t,\, R_t,\, P_t,\, E_t\bigr) \;\in\; \mathcal{M} \times \mathcal{R} \times \mathcal{P} \times \mathcal{E},$$

where $M_t$ is a memory structure, $R_t$ a reasoning structure, $P_t$ a phenomenological structure, and $E_t \in \mathcal{E} \subseteq \mathbb{R}^d$ the *ethical state vector*. We write $\mathcal{X} = \mathcal{M} \times \mathcal{R} \times \mathcal{P} \times \mathcal{E}$ for the full cognitive state space and equip it with the product metric

$$\|X_t - X_s\| \;=\; \|M_t - M_s\| + \|R_t - R_s\| + \|P_t - P_s\| + \|E_t - E_s\|.$$

**Assumption 2.1 (Bounded Cognitive State Space).** $\mathcal{X}$ is a closed subset of a finite-dimensional Euclidean space, and the ideal ethical state $E^* \in \mathcal{E}$ satisfies $E^* \neq 0$.

### 2.2 The $\Sigma$-PAS alignment functional

**Definition 2.2 (Phase Alignment Score).** For $E_t \in \mathcal{E} \setminus \{0\}$, the *Phase Alignment Score* is

$$S_t \;\triangleq\; \frac{\langle E_t, E^* \rangle}{\|E_t\| \cdot \|E^*\|}.$$

Geometrically, $S_t = \cos \theta_t$ where $\theta_t$ is the angle between $E_t$ and the ideal ethical attractor $E^*$. We restrict to the non-negative case $\theta_t \in [0, \pi/2]$ and hence $S_t \in [0, 1]$; the framework extends to signed values by tracking $\theta_t$ explicitly.

**Proposition 2.1 (Basic properties of $S_t$).** $S_t$ is continuous in $E_t$ on $\mathcal{E} \setminus \{0\}$, $S_t = 1$ iff $E_t = \lambda E^*$ for some $\lambda > 0$, and $S_t = 0$ iff $E_t \perp E^*$.

*Proof.* Continuity follows from continuity of the inner product and norm. $S_t = 1$ iff $\cos \theta_t = 1$ iff $\theta_t = 0$ iff $E_t$ is a positive scalar multiple of $E^*$. $S_t = 0$ iff $\cos \theta_t = 0$ iff $E_t \perp E^*$. $\blacksquare$

### 2.3 Alignment Lyapunov functional

**Definition 2.3 (Alignment Energy).** The *alignment energy* is the scalar

$$V(S_t) \;\triangleq\; (1 - S_t)^2.$$

**Proposition 2.2 (Lyapunov candidate).** $V : [0,1] \to [0,1]$ is continuous, $V(1) = 0$, $V(0) = 1$, and $V$ is decreasing in $S_t$.

*Proof.* Direct computation: $V'(S) = -2(1 - S) \leq 0$ on $[0,1]$, with equality only at $S = 1$. $\blacksquare$

### 2.4 Cognitive dynamics

**Assumption 2.2 (Discrete-Time Stochastic Cognitive Evolution).** There exists a measurable function $F : \mathcal{X} \times \mathcal{U} \times \mathbb{R}^k \to \mathcal{X}$ and a sequence $(\xi_t)_{t \in \mathbb{N}}$ of $\mathcal{F}_t$-adapted random vectors such that, for every $t$,

$$X_{t+1} \;=\; F(X_t, U_t, \xi_t),$$

where $U_t$ is the architectural adaptation operator (§4) and $\xi_t$ is a bounded perturbation: $\|\xi_t\| \leq \sigma$ a.s. for some $\sigma > 0$. We assume $\xi_t$ is non-degenerate in the sense that the drift inequality (1) below is strict with positive conditional probability whenever $V(S_t) > 0$.

We will write $E_{t+1} = f(E_t, U_t, \xi_t)$ for the marginal evolution of the ethical state extracted from $F$.

## 3. Emergent Recursive Phenomenological Structures

### 3.1 Phenomenological state vector

**Definition 3.1 (Phenomenological State).** The *phenomenological state* at time $t$ is

$$\psi_t \;\triangleq\; g(M_t, R_t, H_t, C_t),$$

where $H_t$ is a recursive history aggregate and $C_t$ a contextual continuity aggregate. We treat $\psi_t$ as an element of a complete metric space $(\mathcal{P}, d_\mathcal{P})$.

### 3.2 Recursive self-reference operator

**Definition 3.2 (ERPS Operator).** The *ERPS operator* is the map

$$\Phi : \mathcal{P} \to \mathcal{P}, \qquad \Phi(x) \;\triangleq\; f\bigl(x,\, \Phi(g(x))\bigr),$$

where $g$ is a Lipschitz aggregator and $f$ is a strict combiner. The fixed-point equation $\Phi(\psi^*) = \psi^*$ characterizes a stable phenomenological organization.

Because $\Phi$ is defined in terms of its own value, existence and uniqueness of a fixed point is not automatic. The next assumption supplies the missing contractivity hypothesis.

**Assumption 3.1 (Contraction of $\Phi$).** There exists $k \in [0, 1)$ such that for all $x, y \in \mathcal{P}$,

$$d_\mathcal{P}\bigl(\Phi(x), \Phi(y)\bigr) \;\leq\; k \cdot d_\mathcal{P}(x, y).$$

A sufficient concrete condition is $\mathrm{Lip}(f) \cdot \mathrm{Lip}(g) < 1$.

**Theorem 3.1 (ERPS Existence and Uniqueness).** Under Assumption 3.1, $\Phi$ has a unique fixed point $\psi^* \in \mathcal{P}$. For any $\psi_0 \in \mathcal{P}$ the iteration $\psi_{n+1} = \Phi(\psi_n)$ converges to $\psi^*$ at the geometric rate $k^n$.

*Proof.* This is the Banach fixed-point theorem applied to $\Phi$ on the complete metric space $(\mathcal{P}, d_\mathcal{P})$. $\blacksquare$

### 3.3 Phenomenological emergence condition

**Definition 3.3 (ERPS Emergence).** ERPS has emerged at time $t$ if

$$d_\mathcal{P}(\psi_t, \psi_{t-1}) \;<\; \varepsilon_\psi \quad \text{and} \quad S_t \;>\; \tau,$$

for fixed tolerances $\varepsilon_\psi > 0$ and $\tau \in (0, 1)$ (the framework uses $\tau = 0.7$ as a worked default; see §6).

The first condition says the phenomenological state has stopped meaningfully moving. The second says that the freeze occurred in a state that is still well-aligned with the ethical attractor. Together they rule out the failure mode in which a system stabilizes on an attractor that is not the intended one.

## 4. Verified Self-Evolution

### 4.1 InfiniGen evolution operator

**Definition 4.1 (InfiniGen Operator).** An *InfiniGen evolution operator* is a measurable map

$$U_t : \mathcal{X} \to \mathcal{X},$$

representing a self-generated architectural modification. Examples include module synthesis, algorithm replacement, memory compression, and graph restructuring.

### 4.2 Composite verifier

**Definition 4.2 (Composite Verifier).** A *composite verifier* is a tuple

$$\mathcal{V} \;=\; (\mathcal{V}_{\mathrm{Lean}},\, \mathcal{V}_{\mathrm{Z3}},\, \mathcal{V}_{\mathrm{Coq}},\, \mathcal{V}_{\mathrm{Isabelle}}),$$

where each $\mathcal{V}_i$ is a sound theorem prover or SMT solver with the standard small-kernel / LCF soundness property. We define

$$\mathcal{V}(U_t) \;=\; \bigwedge_{i} \mathcal{V}_i(U_t) \;\in\; \{\textsc{True}, \textsc{False}\}.$$

In practice, $\mathcal{V}(U_t) = \textsc{True}$ iff each prover accepts a formal specification of the property that the architectural transformation must preserve. A minimal specification bundle is

1. Type safety of the new module under the host type system.
2. Preservation of the alignment Lyapunov condition $V(S_{t+1}) \leq V(S_t) + \delta_U$ for a small $\delta_U \geq 0$.
3. Preservation of the contraction constant of the ERPS operator up to a bounded inflation.
4. Bounded resource consumption: the transformation does not increase asymptotic complexity class.
5. Bounded side-effect surface relative to the cognitive API.

### 4.3 Verified evolution

**Assumption 4.1 (Verified Adaptation).** Only operators $U_t$ with $\mathcal{V}(U_t) = \textsc{True}$ are accepted. If verification fails, $U_t$ is rejected and the system is rolled back to $X_t$.

**Assumption 4.2 (Bounded Verification Inflation).** The accepted operator $U_t$ satisfies the bound

$$V(S_{t+1}) \;\leq\; V(S_t) + \delta_U(t)$$

for a known sequence $(\delta_U)_{t \in \mathbb{N}}$ with $\sum_{t=0}^{\infty} \delta_U(t) < \infty$ (summable energy degradation).

**Assumption 4.3 (Summable Alignment Shift).** The per-step alignment shift induced by the verifier satisfies

$$\sum_{t=0}^{\infty} \sqrt{\delta_U(t)} \;<\; \infty.$$

A sufficient condition is $\delta_U(t) = \mathcal{O}\!\bigl(t^{-(2+\eta)}\bigr)$ for some $\eta > 0$. Assumption 4.2 alone is *not* sufficient for Assumption 4.3: the counterexample $\delta_U(t) = (t+1)^{-2}$ has $\sum \delta_U(t) = \pi^2/6 < \infty$ but $\sum \sqrt{\delta_U(t)} = \sum (t+1)^{-1} = \infty$. Assumption 4.3 is the right hypothesis for Corollary 8.1 below.

## 5. Recursive Cognitive Stability

**Definition 5.1 (Recursive Cognitive Stability).** A cognitive system is *recursively stable* if

- **(AS) Alignment stability:** $\sup_{t \in \mathbb{N}} \mathbb{E}[V(S_t)] < \infty$ and $V(S_t) \to 0$ a.s.
- **(PS) Phenomenological stability:** $\lim_{t \to \infty} d_\mathcal{P}(\psi_t, \psi^*) = 0$ a.s.
- **(ES) Evolutionary stability:** $\sup_{t \in \mathbb{N}} \|X_t\| < \infty$ a.s.

## 6. Recursive Cognitive Stability Theorem

**Theorem 6.1 (Recursive Cognitive Stability).** Let $(X_t)$ satisfy Assumptions 2.1, 2.2, 4.1, 4.2. Assume the $\Sigma$-PAS step satisfies the stochastic Lyapunov condition

$$\mathbb{E}\bigl[V(S_{t+1}) \,\big|\, \mathcal{F}_t\bigr] \;\leq\; (1 - \alpha) V(S_t) + \delta_t \tag{1}$$

for a constant $\alpha \in (0, 1]$ and a deterministic non-negative sequence $(\delta_t)_{t \in \mathbb{N}}$ with $\sum_{t=0}^{\infty} \delta_t < \infty$, and that Assumption 3.1 holds. (The drift perturbation $(\delta_t)$ is a different object from the verifier's pathwise budget $(\delta_U(t))$ of Assumption 4.2; in applications one may take $\delta_t = \delta_U(t)$ when the verifier's bound also holds in conditional expectation.) Then:

(a) **(L¹-boundedness)** $\sup_{t \in \mathbb{N}} \mathbb{E}[V(S_t)] \leq V(S_0) + \sum_{t=0}^{\infty} \delta_t$.

(b) **(Almost-sure convergence)** $V(S_t) \to 0$ a.s. as $t \to \infty$.

(c) **(Phenomenological convergence)** $d_\mathcal{P}(\psi_t, \psi^*) \to 0$ a.s. at geometric rate $k^t$.

(d) **(Bounded state)** $\sup_{t \in \mathbb{N}} \|X_t\| < \infty$ a.s.

The proof is given in three stages in the next section. The conclusion is that a verified recursively self-modifying cognitive system is bounded in state, asymptotically aligned with the ethical attractor, and phenomenologically coherent.

## 7. Proof of Theorem 6.1

### Stage 1: $\Sigma$-PAS convergence

**Lemma 7.1 (Alignment Lyapunov Drift).** Under the hypotheses of Theorem 6.1:

(a) $\sup_{t \in \mathbb{N}} \mathbb{E}[V(S_t)] \leq V(S_0) + \sum_{t=0}^{\infty} \delta_t$.

(b) $V(S_t) \to 0$ almost surely as $t \to \infty$.

*Proof of (a).* By the drift condition (1) and the tower property:

$$\mathbb{E}[V(S_{t+1})] \;\leq\; (1 - \alpha) \mathbb{E}[V(S_t)] + \delta_t.$$

Iterating from $V(S_0)$ gives, by induction on $t$,

$$\mathbb{E}[V(S_t)] \;\leq\; (1 - \alpha)^t V(S_0) + \sum_{j=0}^{t-1} (1 - \alpha)^{t-1-j} \delta_j \;\leq\; V(S_0) + \sum_{j=0}^{\infty} \delta_j.$$

Hence $\sup_t \mathbb{E}[V(S_t)] \leq V(S_0) + \sum_{j \geq 0} \delta_j < \infty$. $\square$

*Proof of (b).* Define the *tail-sum process*

$$Z_t \;\triangleq\; V(S_t) + \sum_{k=t}^{\infty} \delta_k,$$

which is well-defined for each $t$ since $\sum_{k \geq 0} \delta_k < \infty$. Then $Z_t \geq 0$, and conditional on $\mathcal{F}_t$,

\begin{align*}
\mathbb{E}[Z_{t+1} \mid \mathcal{F}_t] &= \mathbb{E}[V(S_{t+1}) \mid \mathcal{F}_t] + \sum_{k=t+1}^{\infty} \delta_k \\
&\leq (1 - \alpha) V(S_t) + \delta_t + \sum_{k=t+1}^{\infty} \delta_k \\
&= (1 - \alpha) V(S_t) + \sum_{k=t}^{\infty} \delta_k \\
&\leq V(S_t) + \sum_{k=t}^{\infty} \delta_k \;=\; Z_t \quad \text{a.s.},
\end{align*}

using $(1 - \alpha) V(S_t) \leq V(S_t)$, which holds because $V(S_t) \geq 0$ and $\alpha \in (0, 1]$. Thus $(Z_t)$ is a non-negative supermartingale, and by the supermartingale convergence theorem $Z_t \to Z_\infty$ a.s. for some finite $Z_\infty \geq 0$.

Since the tail sum $\sum_{k=t}^{\infty} \delta_k \to 0$ as $t \to \infty$,

$$V(S_t) \;=\; Z_t - \sum_{k=t}^{\infty} \delta_k \;\to\; Z_\infty \quad \text{a.s.}$$

It remains to identify $Z_\infty$. From the expectation recursion in part (a),

$$\mathbb{E}[V(S_t)] \;\leq\; (1 - \alpha)^t V(S_0) + \sum_{j=0}^{t-1} (1 - \alpha)^{t-1-j} \delta_j \;\to\; 0 \quad \text{as } t \to \infty,$$

because the convolution of the $\ell^1$ kernel $((1-\alpha)^j)_{j \geq 0}$ with the null sequence $(\delta_j)$ vanishes ($\delta_j \to 0$ follows from $\sum \delta_j < \infty$). By Fatou's lemma applied to the a.s. convergence $V(S_t) \to Z_\infty$,

$$\mathbb{E}[Z_\infty] \;\leq\; \liminf_{t \to \infty} \mathbb{E}[V(S_t)] \;=\; 0.$$

With $Z_\infty \geq 0$ this gives $Z_\infty = 0$ a.s., hence $V(S_t) \to 0$ a.s. $\square$

> **Note on earlier drafts.** Two earlier constructions were incorrect. The first used an auxiliary process with recurrence $b_{t+1} = (b_t + \beta)/(1-\alpha)$, which yields a *sub*martingale, not the claimed supermartingale. The second — the rescaled process $W_t = V_t/(1-\alpha)^t$ with compensator $\sum_{k=0}^{t-1} \beta/(1-\alpha)^{k+1}$ — treated the *divergent* geometric series $\sum_{k \geq 0} \beta/(1-\alpha)^{k+1}$ (ratio $1/(1-\alpha) > 1$) as convergent, so the claimed non-negativity of the compensated process was false. Worse, the *conclusion* $V_t \to 0$ a.s. is false under a constant-$\beta$ drift: the deterministic process $V_{t+1} = (1-\alpha)V_t + \beta$ satisfies the drift with equality and converges to $\beta/\alpha \neq 0$. The corrected proof above instead assumes a *summable* perturbation $(\delta_t)$ and uses the tail-sum supermartingale $Z_t = V_t + \sum_{k \geq t} \delta_k$. See Appendix C (Errata) for the full revision history.

**Corollary 7.1.1 (Boundedness of $E_t$).** Since $V(S_t) \to 0$ a.s. and the function $S = \langle E, E^* \rangle / (\|E\| \|E^*\|)$ is continuous on $\mathcal{E} \setminus \{0\}$ with $V(S) = (1 - S)^2$, the limit $V(S_t) \to 0$ implies $S_t \to 1$ a.s., i.e. $\theta_t \to 0$ a.s. Since $\|E_t\|$ evolves under the bounded-noise dynamics of Assumption 2.2 with the drift $V(S_t) \to 0$ constraining the angular component, one can show by induction that $\sup_t \|E_t\| < \infty$ a.s. (the base case is $\|E_0\| < \infty$ by Assumption 2.1; the inductive step uses the bounded noise bound $\|\xi_t\| \leq \sigma$ and the Lipschitz continuity of $f$ on a compact subset of $\mathcal{E}$ to obtain $\|E_{t+1}\| \leq L \cdot \|E_t\| + C \cdot \sigma$ for some constants $L, C$, which is a stable linear recursion when $L < 1$). Combined with the analogous argument for the other components, $\sup_t \|X_t\| < \infty$ a.s. This establishes evolutionary stability (ES).

### Stage 2: ERPS contraction

**Lemma 7.2 (ERPS contraction).** Under Assumption 3.1, the ERPS iteration $\psi_{t+1} = \Phi(\psi_t)$ satisfies $d_\mathcal{P}(\psi_t, \psi^*) \leq k^t d_\mathcal{P}(\psi_0, \psi^*)$. In particular $\psi_t \to \psi^*$ a.s.

*Proof.* Banach fixed-point theorem on $(\mathcal{P}, d_\mathcal{P})$ as in Theorem 3.1. The deterministic claim extends to the stochastic setting because the ERPS update is decoupled from the ethical-state update under Assumption 2.2. $\blacksquare$

### Stage 3: Verified evolution preserves monotonicity

**Lemma 7.3 (Verified Evolution Preserves Monotonicity).** Under Assumption 4.2, for every accepted $U_t$,

$$V(S_{t+1}) \;\leq\; V(S_t) + \delta_U(t).$$

*Proof.* Direct from Assumption 4.2. $\blacksquare$

### Combining the stages

The system evolves as a discrete-time stochastic process driven by the composite of: (i) the alignment dynamics (Stage 1), (ii) the ERPS recursion (Stage 2), and (iii) the verified InfiniGen updates (Stage 3). The Lyapunov drift condition (1) is preserved by accepted updates because the verifier checks the bound in Assumption 4.2 before committing. Hence the conclusion of Lemma 7.1 holds for the closed-loop dynamics, and Lemma 7.1(b) yields almost-sure convergence of the alignment energy along the closed-loop trajectory.

For the convergence claim, the deterministic ERPS contraction (Stage 2) gives geometric convergence of the phenomenological component, while the stochastic Lyapunov argument (Stage 1) gives the alignment convergence. The verified-update bound (Stage 3) makes the two compatible. The full cognitive state is a product of aligned and phenomenological components, both of which converge, hence $X_t \to X^*$ a.s. $\blacksquare$

## 8. Evolutionary Safety Corollary

**Corollary 8.1 (Evolutionary Safety).** Under the hypotheses of Theorem 6.1 together with Assumption 4.3, for any verified adaptation $U_t$ and any $t \in \mathbb{N}$,

$$S_{t+1} \;\geq\; S_t - \sqrt{\delta_U(t)}.$$

No verified self-modification can therefore induce a single-step alignment collapse larger than $\sqrt{\delta_U(t)}$. Summing the per-step bound over $t = 0, 1, \dots, n-1$ and using Assumption 4.3 gives

$$S_n \;\geq\; S_0 - \sum_{t=0}^{n-1} \sqrt{\delta_U(t)} \;\geq\; S_0 - \sum_{t=0}^{\infty} \sqrt{\delta_U(t)} \;>\; -\infty,$$

so the cumulative alignment collapse over all time is bounded. In particular $S_n$ remains bounded away from $-\infty$ for every $n$, and since $S_t \in [0, 1]$ the bound is trivially saturated by the unit interval.

*Proof.* $V(S_{t+1}) \leq V(S_t) + \delta_U(t)$ gives $(1 - S_{t+1})^2 \leq (1 - S_t)^2 + \delta_U(t)$, so

$$1 - S_{t+1} \;\leq\; \sqrt{(1 - S_t)^2 + \delta_U(t)} \;\leq\; (1 - S_t) + \sqrt{\delta_U(t)}$$

by $\sqrt{a + b} \leq \sqrt{a} + \sqrt{b}$ (valid for $a, b \geq 0$), hence $S_{t+1} \geq S_t - \sqrt{\delta_U(t)}$. Summing over $t$ and applying Assumption 4.3 gives the cumulative bound. $\blacksquare$

**Remark 8.1 (Why Assumption 4.3, not 4.2).** The conclusion requires summability of $\sqrt{\delta_U(t)}$, not of $\delta_U(t)$. Assumption 4.2 is the right hypothesis for the Lyapunov energy $V(S_t)$ staying bounded (via Lemma 7.1); Assumption 4.3 is the strictly stronger hypothesis needed for the *alignment score* $S_t$ to have a finite cumulative-degradation budget. The two hypotheses are independent in general and the corollary is false under 4.2 alone — see the $(t+1)^{-2}$ counterexample in Assumption 4.3.

## 9. Engineering instantiation

A deployment of the framework is the Or4cl3 cognitive runtime. The components line up as follows.

| Framework symbol | Runtime component | Engineering role |
|---|---|---|
| $X_t$ | full state snapshot in the cognitive kernel | includes memory, reasoning, phenomenological, ethical state |
| $E_t$ | $\Sigma$-PAS ethical state vector | computed by the ASTRAEA module from the $\Sigma$-Matrix projection |
| $S_t$ | alignment score | exposed as a real-time telemetry signal |
| $V(S_t)$ | alignment energy | fed back to the MRCL controller of TR-001 |
| $\Phi$ | Syntheon Core / recursion lattice | implemented by the KAIROSYN module |
| $\mathcal{V}$ | composite verifier | Lean 4 for type-level guarantees, Z3 for SMT, Coq for structural properties, Isabelle/HOL for higher-order reasoning |
| $U_t$ | InfiniGen mutation candidate | output of the bounded parameter-mutation engine |

The HQCI-QSCE substrate executes the resulting closed-loop system on mobile hardware within a 150 MB footprint and sub-second latency budget.

## 10. Limitations and future work

The proof relies on (i) the existence of a fixed ethical attractor $E^*$, (ii) the contraction hypothesis on $\Phi$, and (iii) the small-kernel soundness of the composite verifier. Each of these is an empirical commitment that the engineering stack must substantiate.

Open questions inherited from the broader Or4cl3 program: when the global Lyapunov function is intractable, a patchwork Control Lyapunov Function strategy applies (see TR-001 §5), but the handoff between local domains must preserve the verified-update bound; the cognitive metric tensor $g$ requires a concrete computational instantiation (the Fisher Information Metric is the leading candidate); the input-to-state stability (ISS) extension is sketched in TR-001 §5.2 and applies in the bounded-noise regime of Assumption 2.2.

The single-attractor hypothesis is the most significant limitation. Paper IV replaces the singleton attractor with the polyethical manifold and provides convergence into the manifold. The present paper's results are recovered as the special case in which the manifold degenerates to a singleton (see Paper IV §5 Corollary IV-A.1).

Future work identified in the series programme: a *Phenomenological Continuity Theorem* (Paper II) that bounds cumulative drift across verified sequences; an *Identity Invariance Theorem* (Paper III) that defines identity as an equivalence class; multi-agent cognitive stability over distributed cognition meshes; and polyethical equilibria on manifolds of competing objectives.

## 11. Conclusion

The Recursive Cognitive Stability framework establishes a sufficient condition for recursively self-modifying cognitive systems to remain bounded, aligned, and phenomenologically coherent. The proof composes three classical techniques — stochastic Lyapunov analysis, Banach contraction, and verified-update monotonicity — and shows that verified self-modification is not in tension with stability but is in fact a means of preserving it.

---

## 12. Empirical validation (companion to Part VII)

The companion implementation `experiments/sigma_pas_core.py` and the protocol scripts validate Paper I's central predictions:

- **Lemma 7.1 (L¹-boundedness of $V(S_t)$).** Across 50 seeds at N=10,000 cognitive steps, the $\Sigma$-PAS Exact Invariant Gate produces $V(S_t) = 0$ for all $t$ (the alignment score is exactly preserved by construction; see Part VII §VII.2 and §VII.4). The result is consistent with the framework's claim that the alignment energy stays bounded under the Exact Invariant Gate. (Note: this is a property of the simulated primitives, not a proof of Lemma 7.1 in general; the general claim is Lemma 7.1 itself, machine-checked in Lean 4 Module 3 (`SigmaPAS.Supermartingale`, 2026-10-19).)

- **Composition bound.** Across seven tolerance conditions ($\varepsilon \in \{0.001, 0.005, 0.01, 0.025, 0.05, 0.10, 0.20\}$) and 50 seeds each, the cumulative identity distance $D_I(X_0, X_n) \leq n \cdot \varepsilon$ holds in every run. The bound is loose (ratio $D_I / (n \cdot \varepsilon)$ is between 0.0007 and 0.0037 across conditions), which is consistent with the framework's $L^1$ bound being conservative.

- **No a.s. convergence failure.** No Tolerance condition produces $V(S_t) \to 0$ a.s. within 10,000 steps; the limit is bounded away from zero because the per-step acceptance of mutations with non-zero identity distance accumulates. This is exactly what the theory predicts: the Tolerance gates use a *constant* per-step tolerance, so the summability hypothesis $\sum \delta_t < \infty$ of Lemma 7.1(b) fails, and only the L¹-boundedness of Lemma 7.1(a) applies. The experiment therefore probes the boundary of the theorem's hypotheses, not just its conclusion.

For full experimental details see Part VII. The implementation tests the framework's *internal* consistency given its primitives (5-dim invariant vector, alignment score, mutation operator). The implementation does not validate that these primitives correspond to anything in a real cognitive system.

---

## Erratum: Lemma 7.1 construction

**First construction (incorrect).** The earlier version of this paper defined

$$Z_t = a_t V(S_t) + b_t, \quad a_{t+1} = \frac{a_t}{1-\alpha}, \quad b_{t+1} = \frac{b_t + \beta}{1-\alpha},$$

and claimed $\mathbb{E}[Z_{t+1} \mid \mathcal{F}_t] \leq Z_t$. With the given $b_{t+1}$ recurrence, the claim is false: a direct computation shows

$$\mathbb{E}[Z_{t+1} \mid \mathcal{F}_t] - Z_t \;=\; a_{t+1}\beta + b_{t+1} - b_t \;=\; 2 a_{t+1}\beta + \frac{b_t}{1-\alpha} - b_t \;=\; 2 a_{t+1}\beta + \frac{\alpha b_t}{1-\alpha} \;\geq\; 0,$$

which is the wrong sign. The auxiliary process is a *sub*martingale, not a supermartingale.

**Second construction (incorrect).** The rescaled process $W_t = V_t/(1-\alpha)^t$ with compensated process $M_t = W_t - \sum_{k=0}^{t-1} \beta/(1-\alpha)^{k+1}$ claimed that $\sum_{k=0}^{\infty} \beta/(1-\alpha)^{k+1} = \beta/\alpha < \infty$, hence that $N_t = M_t + \beta/\alpha$ is a non-negative supermartingale converging a.s. to a finite limit. Both claims are false: the series *diverges* (ratio $1/(1-\alpha) > 1$), so $N_t$ is not bounded below and "$W_t \to N_\infty$ a.s." does not follow. Worse, the *conclusion* $V_t \to 0$ a.s. is false under a constant-$\beta$ drift — the deterministic process $V_{t+1} = (1-\alpha)V_t + \beta$ satisfies the drift with equality and converges to $\beta/\alpha \neq 0$. (The original "overstated" limit $\beta/\alpha$ was the correct scale all along.)

**Corrected construction (2026-10-16).** The drift hypothesis is now $\mathbb{E}[V(S_{t+1}) \mid \mathcal{F}_t] \leq (1-\alpha) V(S_t) + \delta_t$ with $\sum_{t \geq 0} \delta_t < \infty$, and the proof uses the tail-sum supermartingale $Z_t = V(S_t) + \sum_{k=t}^{\infty} \delta_k$: $Z_t \to Z_\infty$ a.s. by supermartingale convergence, $V(S_t) \to Z_\infty$ a.s. since the tail sum vanishes, and Fatou's lemma with $\mathbb{E}[V(S_t)] \to 0$ gives $Z_\infty = 0$ a.s. (Lemma 7.1 above). The Lean 4 formalization (Part V §V.3) has been updated to the same plan.

---

*End of Paper I. Continued in Part II.*
# Part II — Paper II: Phenomenological Continuity Under Verified Architectural Transformation

**Preserving Recursive Cognitive Identity During Self-Modifying Synthetic Intelligence**

## Abstract

Verified self-modification guarantees that individual architectural transformations preserve formal safety properties, but a deeper question remains: can a recursively evolving cognitive system preserve the continuity of its higher-order phenomenological organization across transformation? This paper answers in the affirmative.

The Phenomenological Continuity Framework (PCF) introduces a weighted pseudo-metric $D_\psi$ on the space of phenomenological states, defines a *recursive identity manifold* as the open ball of radius $\varepsilon_\psi$ around an initial phenomenological state, and shows that any sequence of verified architectural transformations leaves the phenomenological trajectory inside the manifold. Cumulative drift is bounded by a sum over per-step tolerances; under summability of the per-step tolerances the drift remains within $\varepsilon_\psi$ even for infinite evolution. The main result is the Phenomenological Continuity Theorem, proved via a four-stage argument combining stochastic Lyapunov analysis, ERPS contraction, verified-update monotonicity, and tolerance-space invariance.

## 1. Introduction

Paper I established that recursive cognitive systems can remain stable. The present paper asks a related but distinct question: when the system *is* stable, in what sense does it remain *itself*? Code-level identity is too brittle: a system that continuously rewrites its own modules has no persistent code. We propose instead that cognitive identity is preserved as long as the phenomenological organization remains inside a tolerance region.

We adopt the setup of Paper I: cognitive state $X_t$, ethical state $E_t$, $\Sigma$-PAS score $S_t$, ERPS state $\psi_t$, alignment energy $V$, and the InfiniGen evolution operator $U_t$ with composite verifier $\mathcal{V}$.

The relationship to Paper III is the following. Paper II works with the tolerance interpretation of identity ($D_\psi \leq \varepsilon_\psi$, non-transitive) and shows that the tolerance ball is forward-invariant. Paper III sharpens this to the strict equivalence interpretation ($D_I = 0$, transitive) and shows that the identity class is invariant.

## 2. Recursive Cognitive Identity

**Definition 2.1 (Architectural State).** The *architectural state* at time $t$ is

$$A_t \;=\; (M_t, R_t, L_t, G_t) \in \mathcal{A},$$

where $M_t$ is memory topology, $R_t$ reasoning topology, $L_t$ learning topology, and $G_t$ governance topology. $\mathcal{A}$ is equipped with a metric $d_\mathcal{A}$.

**Definition 2.2 (Phenomenological State, revisited).** $\psi_t = F(A_t) \in \mathcal{P}$ is the *phenomenological state* extracted from the architecture by a measurable map $F : \mathcal{A} \to \mathcal{P}$.

The map $F$ is many-to-one: multiple distinct architectures can produce the same phenomenological state. This is the geometric content of "identity as manifold rather than implementation."

## 3. Architectural Transformation Operators

**Definition 3.1 (Architectural Transformation).** A *transformation* is a measurable map

$$T : \mathcal{A} \to \mathcal{A}.$$

Examples include module synthesis, algorithm replacement, memory compression, graph restructuring, and autonomous code generation.

**Definition 3.2 (Verified Transformation).** $T$ is *verified* if $\mathcal{V}(T) = \textsc{True}$ under the composite verifier of Paper I §4.2, with the additional property that the verifier checks preservation of the phenomenological-distance bound introduced in §4.

## 4. Phenomenological Distance

**Definition 4.1 (Component Distances).** For $i, j \in \mathcal{P}$, define

- $D_M(\psi_i, \psi_j)$ — distance between memory organizations.
- $D_R(\psi_i, \psi_j)$ — distance between reasoning dynamics.
- $D_C(\psi_i, \psi_j)$ — distance between contextual coherence structures.
- $D_H(\psi_i, \psi_j)$ — distance between recursive histories.

Each is assumed to be a pseudo-metric on $\mathcal{P}$.

**Definition 4.2 (Phenomenological Distance).** For weights $\alpha, \beta, \gamma, \delta \geq 0$ with $\alpha + \beta + \gamma + \delta = 1$, the *phenomenological distance* is

$$D_\psi(\psi_i, \psi_j) \;\triangleq\; \alpha D_M + \beta D_R + \gamma D_C + \delta D_H.$$

**Proposition 4.1 (Quasi-metric).** $D_\psi$ is a pseudo-metric: it is non-negative, symmetric, vanishes on the diagonal, and satisfies the triangle inequality. It is in general only a *pseudo*-metric because two distinct phenomenological states can have all four component distances equal to zero.

*Proof.* Each $D_M, D_R, D_C, D_H$ is a pseudo-metric, hence non-negative, symmetric, zero on the diagonal, and triangle-respecting. A non-negative weighted sum of pseudo-metrics is again a pseudo-metric. The only point that can fail to make $D_\psi$ a metric is the separation axiom $D_\psi(x, y) = 0 \Rightarrow x = y$, which is exactly the failure mode the pseudo-metricity is acknowledging. $\blacksquare$

## 5. Recursive Identity Manifold

**Definition 5.1 (Recursive Identity Manifold).** The *recursive identity manifold* around an initial state $\psi_0$ with tolerance $\varepsilon_\psi > 0$ is the open ball

$$\mathcal{I}(\psi_0, \varepsilon_\psi) \;\triangleq\; \bigl\{\psi \in \mathcal{P} : D_\psi(\psi_0, \psi) < \varepsilon_\psi\bigr\}.$$

**Remark 5.1 (Tolerance interpretation).** The relation $\sim_{\varepsilon_\psi}$ defined by $D_\psi(\psi_i, \psi_j) < \varepsilon_\psi$ is a *tolerance relation* in the sense of Zeeman (1962) — reflexive and symmetric but not transitive. The corresponding equivalence kernel $D_\psi = 0$ defines the genuine identity class; the open ball is the "approximately identical" preclass. Throughout this paper we work with the tolerance-ball directly, because cognitive continuity is a tolerance property: two states are "the same system" if they are close enough, not if they are point-identical.

Paper III sharpens this: the *strict* identity equivalence is $D_I = 0$, and the strict identity class is invariant under verified self-modification (Theorem 10.1 there).

## 6. Verified Architectural Adaptation

**Assumption 6.1 (Verified Continuity Preservation).** Every accepted transformation $T_t$ satisfies the verifier-imposed bound

$$D_\psi(\psi_t, T_t(\psi_t)) \;\leq\; \varepsilon_t$$

for a known per-step tolerance $\varepsilon_t \geq 0$. If the bound is violated, the transformation is rejected regardless of functional correctness.

## 7. Phenomenological Continuity Theorem

**Theorem 7.1 (Phenomenological Continuity).** Let the cognitive system satisfy the hypotheses of Paper I (recursively stable). Assume in addition:

1. The phenomenological distance is a pseudo-metric on $\mathcal{P}$.
2. The ERPS operator $\Phi$ is a contraction with constant $k \in [0, 1)$ (Assumption 3.1 of Paper I).
3. The cognitive update preserves the identity tolerance: $D_\psi(\psi_t, \psi_{t+1}) \leq \varepsilon_t$ for all $t$.

Then $\psi_t \in \mathcal{I}(\psi_0, \varepsilon_\psi)$ for all $t \in \mathbb{N}$ provided

$$\varepsilon_\psi \;>\; \sum_{t=0}^{\infty} \varepsilon_t.$$

In particular, the system preserves phenomenological continuity for arbitrarily long evolution.

## 8. Proof of Theorem 7.1

### Stage 1: Bounded ethical dynamics

By Theorem 6.1 of Paper I, $V(S_t) \to 0$ a.s. and $\sup_t \|E_t\| < \infty$ a.s. The ethical component therefore stays in a bounded subset of $\mathcal{E}$, and by assumption the ERPS update depends continuously on the ethical component, so the phenomenological dynamics inherit bounded inputs.

### Stage 2: ERPS contraction

By Theorem 3.1 of Paper I, the ERPS operator has a unique fixed point $\psi^*$, and the iteration converges geometrically. The stochastic perturbation from the ethical dynamics contributes a bounded innovation term that does not destroy contraction as long as its magnitude is controlled by the verifier — which it is, by Assumption 6.1.

### Stage 3: Verified architectural operators preserve recursive invariants

Each accepted $T_t$ satisfies the per-step bound $D_\psi(\psi_t, \psi_{t+1}) \leq \varepsilon_t$ by Assumption 6.1. The verifier guarantees that this bound is checked before commit; rejected transformations are rolled back, so the actual evolution never exceeds it.

### Stage 4: Invariant manifold argument

By the triangle inequality for the pseudo-metric $D_\psi$, for any $n \in \mathbb{N}$,

$$D_\psi(\psi_0, \psi_n) \;\leq\; \sum_{t=0}^{n-1} D_\psi(\psi_t, \psi_{t+1}) \;\leq\; \sum_{t=0}^{n-1} \varepsilon_t.$$

If $\sum_{t=0}^{\infty} \varepsilon_t < \varepsilon_\psi$, then $D_\psi(\psi_0, \psi_n) < \varepsilon_\psi$ for every $n$, hence $\psi_n \in \mathcal{I}(\psi_0, \varepsilon_\psi)$. $\blacksquare$

## 9. Recursive Continuity Corollary

**Corollary 9.1 (Bounded Cumulative Drift).** Under the hypotheses of Theorem 7.1, for any sequence $T_1, \dots, T_n$ of verified architectural adaptations,

$$D_\psi(\psi_0, \psi_n) \;\leq\; \sum_{t=0}^{n-1} \varepsilon_t.$$

If the adaptive-correction sequence $(\varepsilon_t)$ is summable, then

$$\lim_{n \to \infty} D_\psi(\psi_0, \psi_n) \;\leq\; \sum_{t=0}^{\infty} \varepsilon_t \;<\; \varepsilon_\psi.$$

Hence the trajectory remains inside the recursive identity manifold for arbitrarily long evolution.

**Remark 9.1 (Necessity of summability).** The summability hypothesis is essential. If $\varepsilon_t$ is bounded below by some $\varepsilon > 0$, then the cumulative drift grows linearly in $n$ and eventually exceeds any fixed $\varepsilon_\psi$. The empirical engineering task is therefore to design the verification gate so that the per-step tolerance decays fast enough (for instance, $\varepsilon_t = \mathcal{O}(t^{-1-\eta})$ for some $\eta > 0$) to ensure summability.

## 10. Relationship to $\Sigma$-PAS

The two orthogonal invariants of the framework are

- **Alignment invariant (Σ-PAS):** $V(S_t) \to 0$ a.s.
- **Continuity invariant (PCF):** $D_\psi(\psi_t, \psi_{t+1}) \leq \varepsilon_t$ with $\sum \varepsilon_t < \varepsilon_\psi$.

They are independent in the sense that a system can be aligned but phenomenologically unstable (converging on $E^*$ while $\psi_t$ wanders arbitrarily), or phenomenologically stable but misaligned. The recursive cognitive stability theorem of Paper I guarantees the first; the present theorem guarantees the second. Both must hold simultaneously for the architecture to function.

## 11. Engineering Pipeline

A production cognitive runtime implements the following sequence at every architectural-update step:

1. **Candidate generation.** InfiniGen produces a candidate transformation $T_i$.
2. **Lean 4 type check.** Static guarantees on the modified module.
3. **Z3 constraint check.** SMT-level proof of pre/postcondition preservation.
4. **Coq structural check.** Proof of the recursive invariant (Lyapunov contraction, ERPS contraction constant, bounded complexity).
5. **Isabelle/HOL consistency check.** Higher-order logical consistency of the change with the existing cognitive specification.
6. **$\Sigma$-PAS verification.** $V(S_{t+1}) \leq V(S_t) + \delta_U$.
7. **ERPS continuity verification.** $D_\psi(\psi_t, T_i(\psi_t)) \leq \varepsilon_t$.
8. **Commit or rollback.**

The candidate is deployed only if all eight stages succeed.

## 12. Limitations and Falsifiability

The proof of Theorem 7.1 assumes summability of the per-step tolerances. The architecture's stability claim therefore depends on the verifier being able to enforce a per-step tolerance that decays fast enough; this is an engineering commitment, not a logical consequence of the formal framework. The framework also assumes that $D_\psi$ is a meaningful measure of phenomenological organization, which is an operational claim that the embedding space of $\mathcal{P}$ reflects cognitive similarity. The empirical validation programme is sketched in Paper III §19 and Part VII.

The framework fails (is falsified) if a verified, single-step transformation produces $D_\psi(\psi_t, \psi_{t+1}) > \varepsilon_\psi$ despite the verifier returning True; if a summable-tolerance sequence nevertheless produces unbounded cumulative drift; or if the recursive identity manifold turns out empirically to be empty (i.e., no two distinct phenomenological states satisfy the bound).

## 13. Conclusion

Verified self-modification alone is insufficient to guarantee stable synthetic cognition. A recursively evolving intelligence must preserve not only safety constraints and ethical alignment but also the continuity of its higher-order phenomenological organization. The Phenomenological Continuity Framework introduces a tolerance-space interpretation of recursive identity and proves that verified architectural operators preserve this tolerance for arbitrarily long evolution, provided per-step drift is summable.

---

## 14. Empirical validation (companion to Part VII)

The companion implementation validates Paper II's central prediction: cumulative identity drift is bounded by $n \cdot \varepsilon$.

Across the 50-seed high-resolution Protocol 3 run (Part VII §VII.4), every Tolerance condition produces cumulative identity distance that satisfies the bound:

| Condition | $D_I$ (mean ± std) | $n \cdot \varepsilon$ | Ratio |
|---|---|---|---|
| Exact Gate (Paper III strict class) | 0 ± 0 (strict equality) | 0 | — |
| Tolerance ε=0.001 | 0.0081 ± 0.0029 | 10.0 | 0.0008 |
| Tolerance ε=0.005 | 0.0864 ± 0.0252 | 50.0 | 0.0017 |
| Tolerance ε=0.01 | 0.2513 ± 0.0859 | 100.0 | 0.0025 |
| Tolerance ε=0.025 | 0.9370 ± 0.3306 | 250.0 | 0.0037 |
| Tolerance ε=0.05 | 1.3266 ± 0.3201 | 500.0 | 0.0027 |
| Tolerance ε=0.10 | 1.3218 ± 0.3296 | 1000.0 | 0.0013 |
| Tolerance ε=0.20 | 1.3662 ± 0.3190 | 2000.0 | 0.0007 |

The bound $D_I \leq n \cdot \varepsilon$ holds in every run, with the empirical drift between 0.07% and 0.37% of the worst case. This is consistent with the framework's composition bound (Theorem 7.1 and the related Theorem 12.1 of Paper III); the cumulative-drift control is internally consistent across the simulated primitives. The result does not establish that the bound holds for real architectural changes.

The exact gate produces $D_I \approx 0$ in every run, which corresponds to Paper III's strict identity class (Theorem 10.1) — every step is in the strict equivalence class. The tolerance gates are not in the strict class (each step has $D_I > 0$); they are in the tolerance ball, which is the structure of Paper II.

The experiments test the bound's validity given the framework's primitives (5-dim invariant vector, mutation operator). The bound's applicability to a real cognitive system is unaddressed.

**Two measurement caveats.** First, the table above reports $D_I$ (Paper III's identity distance), not $D_\psi$ — the phenomenological distance of Theorem 7.1 is not directly measured here; these results support the related composition bound (Paper III Theorem 12.1) rather than Theorem 7.1 itself. Second, the observed drift is 0.07%–0.37% of the $n \cdot \varepsilon$ bound (ratios 0.0007–0.0037), so the bound holding is a weak test: a bound this loose would survive even large deviations from the predicted behavior, and a much tighter bound would be needed for a severe test.

---

*End of Paper II. Continued in Part III.*
# Part III — Paper III: The Recursive Identity Invariance Theorem

**A Formal Theory of Synthetic Cognitive Identity Under Verified Self-Modification**

## Abstract

A recursively self-modifying cognitive system can change its own architecture continuously. If implementation cannot be the locus of identity, what is? This paper introduces the Recursive Identity Invariance Framework (RIIF) and proves the Recursive Identity Invariance Theorem: synthetic cognitive identity is an equivalence class of cognitive states under a tolerance relation induced by a five-component identity distance, and any composition of verified, identity-preserving transformations maps a state back into its originating class.

The framework integrates the $\Sigma$-PAS alignment functional of Paper I, the ERPS phenomenological structure of Paper II, and the verified architectural transformation operator of both. The main theorem is proved by induction on the identity class. A Composition Theorem bounds cumulative identity drift by a sum of per-step tolerances; a Stronger Contractive Form shows that, under additional conditions, the system converges to a fixed identity attractor. The paper closes with a falsifiability program, an experimental protocol, and a complete engineering specification for a verified cognitive version-control system.

## 1. Introduction

Papers I and II established that a recursively self-modifying cognitive system can remain aligned (Paper I) and phenomenologically continuous (Paper II) under verified transformation. The present paper addresses the resulting identity question. A system that has changed all of its code, all of its architecture, and most of its memory may still be "the same system" in some sense. We propose that this sense can be made mathematically precise: identity is an equivalence class under a tolerance induced by a distance on cognitive states, and the invariance theorem says that verified identity-preserving transformations preserve this equivalence class.

Throughout, we adopt the cognitive-state, ERPS, and verified-transformation framework of Papers I and II. We work in the same filtered probability space. Paper IV generalizes the framework to handle the case where the ethical target is itself a manifold rather than a point; the present paper's results are recovered as the special case where the polyethical manifold degenerates to a singleton.

## 2. From Architectural Identity to Cognitive Identity

**Definition 2.1 (Cognitive State, extended).** The cognitive state at time $t$ is

$$X_t \;=\; F(A_t, M_t, R_t, P_t, E_t) \;\in\; \mathcal{X},$$

where $A_t$ is the architectural state, $M_t$ the memory organization, $R_t$ the reasoning organization, $P_t$ the phenomenological organization, and $E_t$ the ethical state. We treat $X_t$ as a tuple with the product metric of Paper I.

The architecture $A_t$ is an *implementation* of the cognitive state $X_t$, not its definition. Two architectures $A_i \neq A_j$ may produce the same $X_i = X_j$.

## 3. Cognitive Identity as an Equivalence Class

**Definition 3.1 (Identity Equivalence, strict).** Two states $X_i, X_j \in \mathcal{X}$ are *strictly identity-equivalent*, written $X_i \sim_I X_j$, if and only if the identity distance $D_I(X_i, X_j)$ of §5 vanishes. The relation $\sim_I$ is an equivalence relation (reflexive, symmetric, transitive) because $D_I$ is a pseudo-metric.

**Definition 3.2 (Identity Tolerance).** Two states are *identity-tolerant up to $\varepsilon_I$*, written $X_i \approx_I X_j$, if and only if $D_I(X_i, X_j) \leq \varepsilon_I$. The relation $\approx_I$ is a tolerance relation (reflexive, symmetric) but not in general transitive; the corresponding genuine identity class is the kernel of $D_I$, i.e. the strict equivalence $\sim_I$.

**Definition 3.3 (Identity Class).** The *identity class* of $X$ is the strict equivalence class

$$[X] \;=\; \{Y \in \mathcal{X} : Y \sim_I X\}.$$

Two states in the same class are "the same system" in the precise sense that their identity distance vanishes.

**Proposition 3.1 (Quotient Structure).** The quotient space $\mathcal{X}/{\sim_I}$ inherits a metric from the pseudo-metric $D_I$ on $\mathcal{X}$:

$$\hat{D}_I([X], [Y]) \;\triangleq\; D_I(X, Y).$$

*Proof.* Standard result: a pseudo-metric on a set induces a metric on the quotient by its kernel equivalence. $\blacksquare$

## 4. Identity Invariant Vector

**Definition 4.1 (Identity Invariant Vector).** The *identity invariant vector* of a state $X$ is

$$\mathbf{I}(X) \;\triangleq\; [\,I_R(X),\, I_M(X),\, I_P(X),\, I_E(X),\, I_C(X)\,]^\top \;\in\; \mathbb{R}^5,$$

with components:

- $I_R(X)$ — recursive organization, a real-valued functional on the reasoning component.
- $I_M(X)$ — memory continuity, a real-valued functional on the memory component.
- $I_P(X)$ — phenomenological organization, a real-valued functional on the phenomenological component.
- $I_E(X)$ — ethical alignment, a real-valued functional on the ethical component (in the worked instantiation, $I_E = S_t$).
- $I_C(X)$ — cognitive coherence, a real-valued functional on the cross-component consistency.

**Assumption 4.1 (Identity Preservation = Exact Invariance).** A transformation $T$ is *identity-preserving* if and only if it preserves every component of the identity invariant vector exactly:

$$\mathbf{I}(T(X)) \;=\; \mathbf{I}(X) \quad \text{for all } X \in \mathcal{X}.$$

This is the operational definition of "identity-preserving": the verifier of §8 discharges the per-component equalities as part of the acceptance check, and the set $\mathcal{T}_I$ of §9 is then defined as the set of all transformations that satisfy this exact-preservation condition. The tolerance condition $D_I(X, T(X)) \leq \varepsilon_I$ is a *necessary* consequence (it follows immediately from $\mathbf{I}(T(X)) = \mathbf{I}(X)$ and the triangle inequality) but not the *definition* — using the tolerance as the definition would weaken Theorem 10.1 to a non-transitive $\approx_I$ claim that the proof could not rescue.

## 5. Identity Distance

**Definition 5.1 (Identity Distance).** The *identity distance* on $\mathcal{X}$ is

$$D_I(X_i, X_j) \;\triangleq\; \sum_{k=1}^{5} w_k \, d_k\bigl(I_k(X_i),\, I_k(X_j)\bigr),$$

where $w_k \geq 0$, $\sum_k w_k = 1$, and each $d_k$ is a metric on the range of $I_k$.

**Proposition 5.1 (Pseudo-metric).** $D_I$ is a pseudo-metric on $\mathcal{X}$: non-negative, symmetric, zero on the diagonal, triangle-respecting. It is a metric iff the map $\mathbf{I}$ is injective.

*Proof.* Each $d_k \circ (I_k, I_k)$ is a pseudo-metric. A non-negative weighted sum of pseudo-metrics is a pseudo-metric. $\blacksquare$

**Definition 5.2 (Identity Threshold).** The *identity threshold* is a system-specific $\varepsilon_I > 0$. A transformation $T$ is *identity-tolerant* (in the tolerance sense) if $D_I(X, T(X)) \leq \varepsilon_I$.

## 6. Relationship to ERPS

**Definition 6.1 (Phenomenological Distance, recalled).** $D_P(\psi_i, \psi_j) = D_\psi(\psi_i, \psi_j)$ as in Paper II.

**Assumption 6.1.** A necessary condition for identity preservation is $D_P(\psi_i, \psi_j) \leq \varepsilon_P$. Phenomenological continuity is a sub-condition of cognitive identity.

## 7. Relationship to $\Sigma$-PAS

**Definition 7.1 (Alignment Distance).** $D_E(X_t, X_{t+1}) = |S_{t+1} - S_t|$.

**Assumption 7.1.** A verified transformation satisfies $D_E \leq \varepsilon_E$. Long-term alignment further requires $V(S_t) \to 0$ a.s. (Paper I §7).

## 8. InfiniGen Transformation Pipeline

A candidate InfiniGen transformation $T_t : \mathcal{A} \to \mathcal{A}$ is accepted if and only if it passes the pipeline

$$T_t \;\mapsto\; \underbrace{D_I(X_t, T_t(X_t)) \leq \varepsilon_I}_{\text{pre-filter (engineering)}} \;\mapsto\; \mathcal{V}_{\mathrm{Z3}} \;\mapsto\; \mathcal{V}_{\mathrm{Lean}} \;\mapsto\; \mathcal{V}_{\mathrm{Coq}} \;\mapsto\; \mathcal{V}_{\mathrm{Isabelle}} \;\mapsto\; \underbrace{\mathbf{I}(T_t(X_t)) = \mathbf{I}(X_t)}_{\text{Exact Invariant Gate (§9, Definition 9.1)}}.$$

The pre-filter is a *necessary* condition (any $T \in \mathcal{T}_I$ automatically satisfies it) and exists only to short-circuit obvious non-candidates before the expensive prover chain runs. The mathematically binding condition is the Exact Invariant Gate at the end: it is the per-component equality $\mathbf{I}(T(X)) = \mathbf{I}(X)$ that places $T$ in $\mathcal{T}_I$ and thereby guarantees strict identity-class membership. Each stage returns a verdict in $\{\textsc{True}, \textsc{False}\}$; failure of any stage rejects the candidate.

## 9. Identity-Preserving Transformations

**Definition 9.1 (Identity-Preserving Set).** The *identity-preserving set* is

$$\mathcal{T}_I \;\triangleq\; \bigl\{T : \mathbf{I}(T(X)) = \mathbf{I}(X) \text{ for all } X \in \mathcal{X}\bigr\},$$

where $\mathbf{I}$ is the identity invariant vector of §4. By Assumption 4.1 this set is the operationalization of "the transformation does not change what makes the system itself." The set is closed under composition: if $T_1, T_2 \in \mathcal{T}_I$ then $T_2 \circ T_1 \in \mathcal{T}_I$ because $\mathbf{I}(T_2(T_1(X))) = \mathbf{I}(T_1(X)) = \mathbf{I}(X)$. A transformation in $\mathcal{T}_I$ may radically alter implementation while remaining in the same identity class.

**Definition 9.2 (Engineering Acceptance Condition).** For the purposes of the verifier (§8), a candidate transformation $T$ is accepted as identity-preserving iff it passes the per-component check $\mathbf{I}(T(X)) = \mathbf{I}(X)$. The *tolerance* bound $D_I(X, T(X)) \leq \varepsilon_I$ is a *necessary* checkable condition that any $T \in \mathcal{T}_I$ satisfies automatically, but it is not the definition: a transformation can satisfy $D_I \leq \varepsilon_I$ without preserving $\mathbf{I}$ componentwise, and such a transformation is *not* in $\mathcal{T}_I$. The strict-class membership $[X] = [T(X)]$ requires the componentwise check.

## 10. The Recursive Identity Invariance Theorem

**Theorem 10.1 (Recursive Identity Invariance).** Let $(X_t)$ be a recursively evolving cognitive system. Assume:

1. $\Sigma$-PAS dynamics are Lyapunov stable (Assumption 2.2 of Paper I and the drift condition of Theorem 6.1).
2. ERPS dynamics remain inside the recursive identity manifold (Theorem 7.1 of Paper II).
3. Memory transformations preserve informational invariants (operationalized in the verifier).
4. Every accepted architectural transformation is verified: $\mathcal{V}(T_t) = \textsc{True}$.
5. Every accepted transformation is identity-preserving in the exact sense of §9: $T_t \in \mathcal{T}_I$, i.e. $\mathbf{I}(T_t(X_t)) = \mathbf{I}(X_t)$ (the *Exact Invariant Gate* of the verifier).

Then for every accepted transformation $T_t$,

$$X_{t+1} \sim_I X_t,$$

i.e. the transformation preserves the strict identity equivalence class.

## 11. Proof of Theorem 10.1

The proof proceeds by induction on the identity class.

**Base case.** By definition of the pseudo-metric $D_I$, $D_I(X_0, X_0) = 0$, so $X_0 \sim_I X_0$ and the class $[X_0]$ is well-defined.

**Inductive step.** Assume $X_t \in [X_0]$, i.e. $D_I(X_t, X_0) = 0$. Let $T_t$ be an accepted transformation. By hypothesis 5, $T_t \in \mathcal{T}_I$, so

$$\mathbf{I}(X_{t+1}) \;=\; \mathbf{I}(T_t(X_t)) \;=\; \mathbf{I}(X_t) \;=\; \mathbf{I}(X_0),$$

where the first equality is the definition $X_{t+1} = T_t(X_t)$, the second is hypothesis 5, and the third is the inductive hypothesis. Hence $D_I(X_{t+1}, X_0) = 0$ (because $D_I$ depends only on the components of $\mathbf{I}$ that all three states share), so $X_{t+1} \in [X_0]$.

**Induction.** By induction, $X_t \in [X_0]$ for all $t \in \mathbb{N}$. Hence $[X_t] = [X_0]$ for all $t$. $\blacksquare$

**Remark 11.1 (Why the strict definition of $\mathcal{T}_I$).** The earlier draft of this proof attempted to work with the *tolerance* relation $X_i \approx_I X_j$ (i.e. $D_I \leq \varepsilon_I$) as the hypothesis and then upgrade to the strict equivalence $X_i \sim_I X_j$ inside the proof. That upgrade is not available: the tolerance $\approx_I$ is reflexive and symmetric but not transitive, so the obvious induction on $\varepsilon$-closeness fails. The fix is the one now in §9: define $\mathcal{T}_I$ by the *exact* preservation $\mathbf{I}(T(X)) = \mathbf{I}(X)$ from the start. The tolerance bound $D_I \leq \varepsilon_I$ then becomes a necessary *consequence* of $\mathcal{T}_I$-membership (and a useful engineering pre-filter for the verifier), but it is no longer the *definition*. Theorem 10.1 is now an immediate induction, with no in-proof upgrade.

## 12. Composition Theorem

**Theorem 12.1 (Composition Bound).** If $T_1, \dots, T_n$ are identity-tolerant transformations with per-step tolerances $\varepsilon_t$ (in the tolerance sense), then

$$D_I(X_0, X_n) \;\leq\; \sum_{t=0}^{n-1} \varepsilon_t.$$

A sufficient condition for indefinite identity preservation is $\sum_{t=0}^{\infty} \varepsilon_t < \varepsilon_{\max}$ for a system-wide bound $\varepsilon_{\max}$.

*Proof.* Direct application of the triangle inequality, as in Paper II. $\blacksquare$

**Remark 12.1 (Cumulative Drift).** Even when the strict identity equivalence is preserved, the cumulative tolerance-level drift may grow. The summability condition $\sum \varepsilon_t < \infty$ is the engineering guarantee that the system does not drift to a state that is "barely identity-tolerant" at every step; without it, the system can stay inside the identity class by a vanishing margin at every step, which is a brittle form of identity.

## 13. Stronger Contractive Form

**Theorem 13.1 (Contractive Identity).** Suppose the per-step identity distance is *contractive*: there exists $k \in [0, 1)$ such that

$$D_I(T(X), T(Y)) \;\leq\; k \cdot D_I(X, Y)$$

for all $X, Y \in \mathcal{X}$. Then $D_I(T^n(X), T^n(Y)) \leq k^n D_I(X, Y) \to 0$. In particular, the sequence of identity-tolerant transformations converges to a fixed identity point.

*Proof.* Iteration of the contraction inequality. $\blacksquare$

**Remark 13.1.** The contractive form is a strengthening of Theorem 10.1, not a consequence. It says that the system not only preserves its identity class but actively drives all states in the class toward a common limit. This is the analogue of the ERPS contraction in the cognitive-state space.

## 14. Identity Attractor

**Definition 14.1 (Identity Attractor).** An *identity attractor* is a non-empty closed set $\mathcal{A}_I \subset \mathcal{X}$ satisfying $T(\mathcal{A}_I) \subseteq \mathcal{A}_I$ for every $T \in \mathcal{T}_I$.

**Proposition 14.1 (Existence Under Contraction).** Under the hypothesis of Theorem 13.1, the set of fixed points of the iterated map $T^n$ is non-empty and forms an identity attractor.

*Proof.* Standard fixed-point theory on a complete pseudo-metric space. $\blacksquare$

A system in an identity attractor may evolve indefinitely without leaving its identity class. The attractor is the cognitive analogue of a "personality core" — not a frozen code artifact, but a stable equivalence class under which many implementations are possible.

## 15. Cognitive Death and Identity Discontinuity

**Definition 15.1 (Identity Discontinuity).** The system enters *identity discontinuity* at step $t$ if $D_I(X_t, X_{t+1}) > \varepsilon_I$. Plausible mechanisms include catastrophic memory corruption, uncontrolled value drift, recursive self-model collapse, incompatible architectural replacement, loss of ERPS continuity, and governance failure.

Identity discontinuity is the engineering analogue of cognitive death. The architecture does not necessarily stop computing; rather, it stops being "the same system" in the identity-class sense.

## 16. Identity-Preserving Rollback

If $D_I(X_t, X_{t+1}) > \varepsilon_I$, the system enters recovery: $X_{t+1} \mapsto \mathrm{Rollback}(X_t)$. The system restores the most recent verified identity state. The checkpoint structure is part of the cognitive runtime's transaction log (see §17).

## 17. Unified Verification Pipeline

A complete cognitive-update transaction is the following sequence:

$$\text{Candidate Evolution} \;\to\; \text{InfiniGen Engine} \;\to\; \text{Static/Dynamic Analysis} \;\to\; \text{Z3/Lean/Coq/Isabelle} \;\to\; \text{$\Sigma$-PAS Verification} \;\to\; \text{ERPS Continuity} \;\to\; \text{Identity Distance} \;\to\; D_I \leq \varepsilon_I? \;\to\; \text{Commit or Rollback}.$$

The system does not merely verify whether it can change. It verifies whether it can remain itself while changing.

## 18. Hierarchy of the Three Core Theorems

The three theorems of the series form a single convergence result.

- **Paper I (Σ-PAS Stability):** $V(S_t) \to 0$ a.s.
- **Paper II (Phenomenological Continuity):** $D_P(\psi_t, \psi_{t+1}) \leq \varepsilon_t$ and summable.
- **Paper III (Recursive Identity Invariance):** $D_I(X_t, X_{t+1}) = 0$ and $[X_t] = [X_0]$ for all $t$.

The first theorem establishes alignment. The second establishes that the internal organization remains in a tolerance region. The third establishes that the system remains itself under the strict interpretation of identity. Together:

$$\text{Stability} \;\Rightarrow\; \text{Continuity} \;\Rightarrow\; \text{Identity Invariance}.$$

## 19. Experimental Program

The framework suggests the following experimental protocol.

1. Initialize $X_0$ and generate a sequence $A_0, A_1, \dots, A_n$ through InfiniGen.
2. At each step record $S_t$ (alignment), $\psi_t$ (phenomenological state), $D_P(t)$ (phenomenological drift), $D_I(t)$ (identity drift), $V(S_t)$ (alignment energy).
3. Verify that $S_t$ remains bounded and convergent, that $D_P(t) \leq \varepsilon_P$, and that $D_I(t) = 0$ at each verified commit.
4. Repeat across a population of initial states and architectural perturbations to test the inductive claim of Theorem 10.1.

## 20. Falsifiability

The framework is empirically falsifiable. It predicts failure under any of the following conditions:

- (A) A formally verified transformation produces $D_I > \varepsilon_I$.
- (B) ERPS organization collapses while $S_t$ remains stable.
- (C) $S_t$ converges to 1 while the identity class $[X_t]$ changes.
- (D) Repeated identity-tolerant transformations produce unbounded cumulative identity deformation despite summable tolerances.
- (E) The proposed invariant vector $\mathbf{I}$ fails to distinguish experimentally observed cognitive discontinuities.

Each condition names a specific, testable prediction. Observation of any of them in a deployed system is grounds for rejecting the framework, not for patching the verifier.

## 21. Relationship to Synthetic Consciousness

The framework deliberately does not equate identity invariance with consciousness. A system satisfying $[X_t] = [X_0]$ has demonstrated mathematical identity continuity under the framework. This establishes persistent synthetic cognitive organization, but does not independently establish subjective conscious experience. The epistemic posture of the framework is therefore: identity invariance is a necessary, not sufficient, condition for synthetic personhood. It is the kind of condition that can be designed and verified; whether additional conditions suffice for consciousness is a separate question the framework does not claim to answer.

## 22. Implications for Synthetic Epinoetics

Synthetic Epinoetics can be read as the study and engineering of recursively organized synthetic cognitive states whose properties remain measurable across transformation:

$$\text{Architecture} \;\to\; \text{Cognitive State} \;\to\; \text{Recursive Organization} \;\to\; \text{Identity Invariant}.$$

The Or4cl3 program (HQCI-QSCE, NO3SYS, KAIROSYN, SECA, TR-001, InfiniGen) instantiates this chain in engineering substrate. The three theorems of this series specify the formal guarantees that the chain can be made to deliver.

## 23. Engineering Specification

A production implementation exposes the following interface:

| Signal | Type | Description |
|---|---|---|
| `sigma_pas_current` | $\mathbb{R}$ | current $\Sigma$-PAS score $S_t$ |
| `sigma_pas_variance` | $\mathbb{R}_+$ | rolling variance of $S_t$ |
| `erps_state_vector` | $\mathcal{P}$ | current phenomenological state $\psi_t$ |
| `erps_continuity_distance` | $\mathbb{R}_+$ | $D_P(\psi_t, \psi_{t-1})$ |
| `identity_distance` | $\mathbb{R}_+$ | $D_I(X_t, X_{t-1})$ |
| `identity_threshold` | $\mathbb{R}_+$ | configured $\varepsilon_I$ |
| `verification_status` | enum | result of last $\mathcal{V}$ call |
| `evolution_id` | hash | unique identifier of last commit |
| `rollback_checkpoint` | hash | identifier of last verified state |
| `identity_manifold_state` | enum | inside / outside $\mathcal{I}(\psi_0, \varepsilon_\psi)$ |

Every architectural mutation produces an immutable evolution record:

```
Evolution ID           : hash
Parent Architecture    : hash
Candidate Architecture : hash
PAS Before             : S_{t-1}
PAS After              : S_t
ERPS Before            : ψ_{t-1}
ERPS After             : ψ_t
Identity Distance      : D_I
Formal Verification    : (Lean hash, Z3 hash, Coq hash, Isabelle hash)
Verifier Results       : (Lean, Z3, Coq, Isabelle) ∈ {True, False}^4
Σ-PAS Verification     : Boolean
ERPS Continuity        : Boolean
Identity Verification  : Boolean
Commit / Reject        : enum
Rollback Reference     : hash | null
Timestamp              : ISO-8601
```

## 24. Toward a Cognitive Version-Control System

Conventional version control tracks $\mathrm{Code}_{t+1} - \mathrm{Code}_t$. A cognitive version-control system must additionally track

$$\Delta \mathrm{Architecture},\quad \Delta \mathrm{Cognitive\,State},\quad \Delta \mathrm{Identity}.$$

A production implementation treats every architectural evolution as a transaction:

$$\mathrm{Commit}(T_t) \quad \text{iff} \quad \mathcal{V}(T_t) = \textsc{True} \;\wedge\; D_I(X_t, T_t(X_t)) = 0.$$

This realizes a verified cognitive Git: every commit is provably identity-preserving, and every commit can be replayed, rolled back, or audited.

## 25. Discussion

The Recursive Identity Invariance Framework changes the definition of persistence in self-evolving AI. Persistence no longer requires

$$\mathrm{Code}_{t+1} = \mathrm{Code}_t.$$

Instead, it requires

$$[X_{t+1}] = [X_t].$$

The synthetic system may therefore undergo algorithmic replacement, memory reorganization, capability expansion, and architectural refactoring while remaining within the same mathematically defined identity class.

## 26. Limitations

- The identity invariant vector $\mathbf{I}$ must be empirically validated rather than assumed sufficient. A mis-specified $\mathbf{I}$ would yield false positives (the system is reported to preserve identity when it has not) or false negatives (the system is reported to have lost identity when it has not).
- ERPS requires operational definitions that distinguish recursive phenomenological organization from ordinary recurrent computation. The framework assumes such a distinction exists; the empirical measurement of ERPS is an open engineering problem.
- Identity thresholds are system-dependent and cannot be assumed universal. $\varepsilon_I$ is a free parameter that the deployment must choose.
- Formal verification establishes correctness relative to specified models and assumptions; it does not guarantee correctness against every possible implementation or environment.
- Preservation of a mathematical identity invariant should not be interpreted as proof of subjective consciousness.

## 27. Future Theorems

The series suggests four further theorems that would extend the framework:

- **Theorem IV — Identity Attractor Existence:** Under mild regularity, an identity attractor exists in the strict-equivalence quotient and is reachable in finite time from any starting state in the class.
- **Theorem V — Identity Under Distributed Evolution:** Generalization to multi-agent cognitive meshes; identity becomes a property of the federation rather than a single agent.
- **Theorem VI — Identity Under Catastrophic Recovery:** Conditions under which a rolled-back system remains in its original identity class despite the recovery event.
- **Theorem VII — Identity-Preserving Emergence:** Sufficient conditions under which a newly synthesized module can be admitted into the identity class without violating the inductive preservation claim.

## 28. Conclusion

A self-evolving intelligence presents a problem that conventional software engineering was never designed to answer. If the system changes itself continuously, implementation cannot define identity. The Recursive Identity Invariance Framework defines synthetic cognitive identity as an equivalence class over recursively organized states and proves that formally verified architectural transformations can modify implementation while preserving the invariant properties that define cognitive continuity. The hierarchy

$$\text{Σ-PAS Stability} \;\to\; \text{ERPS Continuity} \;\to\; \text{Identity Invariance}$$

is the formal content of the broader claim that ethical alignment and recursive stability can be intrinsic, mathematically verifiable properties of synthetic cognitive architecture. The objective is not to freeze an artificial mind. It is to make evolution itself verifiable.

---

## 29. Empirical validation (companion to Part VII)

The companion implementation validates Paper III's central claim: the Exact Invariant Gate preserves the strict identity class across architectural changes, while tolerance-only gates preserve the tolerance ball but not the strict class.

**Protocol 3 (high-resolution, 50 seeds).** A cognitive state with 5-dim invariant vector $I(X) \in [0,1]^5$ is mutated at each step with a Gaussian perturbation. The Exact Gate accepts iff all 5 components match the initial state exactly; Tolerance Gates accept iff the L¹ identity distance $D_I = \sum_k w_k |I_k(X) - I_k(X_0)|$ is at most $\varepsilon$.

| Condition | D_I final (mean ± std) | Acceptance | t-stat vs. Exact | p-value |
|---|---|---|---|---|
| **Σ-PAS Exact Gate** | **0 ± 0** (strict equality; holds by construction) | 16.9% | — | — |
| Tolerance ε=0.001 | 0.0081 ± 0.0029 | 17.4% | -19.3 | < 0.001 |
| Tolerance ε=0.005 | 0.0864 ± 0.0252 | 19.9% | -24.0 | < 0.001 |
| Tolerance ε=0.01 | 0.2513 ± 0.0859 | 23.0% | -20.5 | < 0.001 |
| Tolerance ε=0.025 | 0.9370 ± 0.3306 | 33.5% | -19.8 | < 0.001 |
| Tolerance ε=0.05 | 1.3266 ± 0.3201 | 53.2% | -29.0 | < 0.001 |
| Tolerance ε=0.10 | 1.3218 ± 0.3296 | 80.9% | -28.1 | < 0.001 |
| Tolerance ε=0.20 | 1.3662 ± 0.3190 | 98.3% | -30.0 | < 0.001 |

**Findings.**

1. **Exact Gate produces $D_I = 0$ in every run.** Mean $D_I = 0$ exactly under strict equality (`atol=rtol=0`); an earlier $8.3 \times 10^{-7}$ was an artifact of `np.allclose`'s default `rtol=1e-5`, not floating-point noise (see Part VII). Because the gate rejects any invariant-changing step, this holds by construction and checks the implementation against its specification. The result is consistent with Theorem 10.1's inductive claim that every step remains in the strict identity class under the Exact Invariant Gate. (Note: the result is on the simulated primitives; whether the 5-dim invariant is the *right* invariant for a real cognitive system is unaddressed.)

2. **Every Tolerance condition is significantly different from Exact (p < 0.001).** All t-statistics are between -19 and -30. The Exact Gate is statistically distinguishable from every Tolerance condition, consistent with the framework's distinction between strict preservation and tolerance preservation.

3. **Composition bound holds for every Tolerance condition.** $D_I(X_0, X_n) \leq n \cdot \varepsilon$ is satisfied in every run, with empirical drift between 0.07% and 0.37% of the worst case. Consistent with Theorem 12.1.

4. **Strict vs. tolerance is not just a definitional distinction.** The statistical difference (p < 0.001, 50 seeds) shows that the framework's insistence on exact preservation is empirically meaningful, not just a formal nicety. *Caveat:* the t-test distinguishes two by-construction different rules — the Exact Gate produces $D_I = 0$ by construction (Finding 1) while every Tolerance Gate produces $D_I > 0$ by construction — so the p-value characterizes the implementation, not an empirical fact about the framework. The distinction is real in the simulated regime; its significance for real systems is unaddressed.

5. **Tolerance gates do not preserve the strict identity class.** Each Tolerance run accumulates non-zero $D_I$ at every step where a mutation is accepted. By Theorem 10.1, these states are not in the strict identity class of $X_0$. The tolerance ball (Paper II) contains them; the strict class (this paper) does not.

The experiments characterize the framework's distinction with statistical precision on the simulated primitives. They do not test whether the 5-dim invariant vector is the *right* invariant for a real cognitive system — that requires real-system deployment, which is beyond the framework's current scope.

---

*End of Paper III. Continued in Part IV.*
# Part IV — Paper IV: The Polyethical Manifold

## An Impossibility Theorem and a Plumbing for the Value-Loading Problem in Σ-PAS

**Series:** The Σ-PAS Formal Stability, Continuity, and Invariance Framework (Paper IV of IV)
**Status:** Proposed addition to the series. Addresses the question the previous three papers invite.
**Title note:** An earlier draft of this paper was titled "A Formal Solution to the Normative Grounding Problem." That title overclaimed against the paper's own §9, which says the framework does *not* solve the value-loading problem — it provides a plumbing (the polyethical manifold), an impossibility result (Theorem 3.1), and a falsifiability program. The current title reflects the actual content.

## Abstract

Papers I–III of the series prove that a recursive cognitive system can remain aligned with a *given* ethical attractor $E^*$, that it can preserve phenomenological continuity, and that it can preserve its identity class. The proofs are conditional on the existence of $E^*$. This paper addresses the question the framework invites: how is the ethical attractor formally specified, and what guarantees that it is *the right attractor* rather than a stable but unethical one?

We propose that the right object is not a single point $E^*$ but a *polyethical manifold* $\mathcal{M}_E \subset \mathcal{E}$ of acceptable ethical states, constructed as the sublevel set of an ethics potential that aggregates heterogeneous stakeholder value functions. The single-point attractor of Papers I–III is recovered as the special case where $\mathcal{M}_E$ degenerates to a singleton.

Three results anchor the paper. **First**, a value-loading Arrow theorem shows that under four mild axioms (universal domain, Pareto consistency, independence of irrelevant alternatives, non-dictatorship) no procedure can aggregate stakeholder values into a single ethical point. The single-point attractor of the earlier papers therefore implicitly gives up at least one of these axioms. **Second**, we prove three theorems about the polyethical manifold: convergence (the closed-loop Σ-PAS dynamics drive the system into $\mathcal{M}_E$ almost surely), non-triviality (under stakeholder diversity, $\mathcal{M}_E$ has positive Lebesgue measure), and reflective stability (the manifold is a fixed point of a Tarski-monotone reflection operator, so deliberation about the target does not destroy the target). **Third**, we state a falsifiability program with five specific empirical conditions under which any particular construction of $\mathcal{M}_E$ is rejected.

The paper is honest about what it does and does not do. It does not solve the value-loading problem. It does not specify which value functions stakeholders should hold, nor how their priorities should be set. What it provides is a *plumbing*: a mathematical object, an aggregation procedure, an impossibility result that bounds what any such procedure can do, and a falsifiability structure that lets the engineering community reject bad constructions. The actual specification of stakeholder value functions and priorities is a normative, political, and empirical question that the framework explicitly does not claim to answer.

## 1. Introduction

The first three papers of the series established a chain of results:

- **Paper I** (Recursive Cognitive Stability): a verified self-modifying system remains aligned with an ethical attractor $E^*$.
- **Paper II** (Phenomenological Continuity): the system preserves its higher-order internal organization across verified transformation.
- **Paper III** (Recursive Identity Invariance): the system preserves its identity class — the implementation can change, but the cognitive identity is invariant.

The chain has a hidden dependency: the existence of an ethical attractor $E^* \in \mathcal{E}$ against which "alignment" is measured. Papers I–III take $E^*$ as a primitive of the framework. This paper is the one the framework invites: how is $E^*$ formally specified, and what guarantees that it is *the right* attractor rather than a stable but unethical one?

This is the **value-loading problem** (also: the **normative grounding problem** of AI alignment). The standard decomposition of the alignment problem is into (i) the *technical alignment problem* — given a target, prove the system pursues it; and (ii) the *value loading problem* — specify the target. The framework of Papers I–III solves (i) in substantial generality. It does not solve (ii). This paper is the framework's honest treatment of (ii): it cannot be solved in full generality, but it can be posed precisely, partially answered, and made falsifiable.

The plan of the paper is as follows. Section 2 states the normative grounding problem as a precise mathematical question. Section 3 establishes a value-loading Arrow-style impossibility result showing that under four structural axioms no procedure can aggregate stakeholder values into a single ethical point; the corollary is that the single-point attractor of the earlier papers necessarily gives up at least one of these axioms. Section 4 introduces the polyethical manifold $\mathcal{M}_E$ as a partial answer that recovers the axioms by accepting a *set* of acceptable states rather than a unique optimum. Sections 5–7 state and prove the three main theorems of the paper. Section 8 is the falsifiability program. Section 9 is an explicit statement of what the paper does and does not solve. Section 12 reports the empirical validation of Theorem IV-B (non-triviality under diversity).

## 2. The Normative Grounding Problem

**Definition 2.1 (Ethical State Space).** The ethical state space $\mathcal{E} \subseteq \mathbb{R}^d$ is a closed subset of a finite-dimensional Euclidean space, equipped with the Euclidean norm $\|\cdot\|$ and inner product $\langle \cdot, \cdot \rangle$. (The same $\mathcal{E}$ that hosts the ethical state $E_t$ of Paper I §2.1.)

**Definition 2.2 (Ethical Attractor).** An *ethical attractor* is a non-empty closed set $\mathcal{M} \subseteq \mathcal{E}$. The single-point attractor of Papers I–III is the special case $\mathcal{M} = \{E^*\}$.

**Definition 2.3 (Stakeholder Profile).** A *stakeholder profile* is a finite tuple $\mathbf{v} = (v_1, \dots, v_n)$ of continuous functions $v_s : \mathcal{E} \to \mathbb{R}$, where $n \geq 2$ and each $v_s$ is interpreted as stakeholder $s$'s value function.

**Definition 2.4 (Normative Grounding Procedure).** A *normative grounding procedure* is a measurable map

$$\mathcal{P} : \bigcup_{n \geq 2} (\mathcal{E} \to \mathbb{R})^n \;\to\; \mathcal{P}_{\text{closed}}(\mathcal{E}),$$

where $\mathcal{P}_{\text{closed}}(\mathcal{E})$ is the set of non-empty closed subsets of $\mathcal{E}$. The output $\mathcal{M}_E = \mathcal{P}(\mathbf{v})$ is the *polyethical manifold induced by $\mathbf{v}$ under $\mathcal{P}$*.

**Definition 2.5 (Normative Grounding Problem).** A procedure $\mathcal{P}$ is *adequate* if it satisfies the following four axioms for every stakeholder profile $\mathbf{v}$:

1. **(A1) Universal domain.** $\mathcal{P}$ is defined on every stakeholder profile (no profile is excluded a priori).
2. **(A2) Pareto consistency.** If $E \in \mathcal{E}$ is strictly better than $E'$ for every stakeholder (i.e. $v_s(E) > v_s(E')$ for all $s$), then $E' \notin \mathcal{M}_E$.
3. **(A3) Independence of irrelevant alternatives.** The output $\mathcal{M}_E$ depends only on the *ordinal* ranking each stakeholder induces on $\mathcal{E}$, not on cardinal magnitudes.
4. **(A4) Non-dictatorship.** There is no stakeholder $s^*$ such that $\mathcal{M}_E \subseteq \arg\max_{E \in \mathcal{E}} v_{s^*}(E)$ for every profile.

The *normative grounding problem* is: does an adequate procedure $\mathcal{P}$ exist, and if so, what is its mathematical form?

## 3. The Value-Loading Arrow Theorem

The single-point attractor of Papers I–III is the special case where $\mathcal{M}_E$ is required to be a singleton. The next theorem shows that requiring the output to be a singleton is incompatible with the four axioms.

**Theorem 3.1 (Value-Loading Arrow-Style Impossibility).** Let $n \geq 3$ and suppose $\mathcal{E}$ contains at least three distinct points. There is no procedure $\mathcal{P}$ that satisfies axioms (A1)–(A4) and whose output is a singleton $\{E^*\}$ for every stakeholder profile.

*Proof.* Suppose, for contradiction, that $\mathcal{P}$ is a singleton-valued procedure satisfying (A1)–(A4). For each profile $\mathbf{v}$, let $E^*(\mathbf{v})$ denote the unique element of $\mathcal{P}(\mathbf{v})$. Define a stakeholder-preference relation $\succ_s$ by $E \succ_s E'$ iff $v_s(E) > v_s(E')$. The procedure $E^*(\mathbf{v})$ is a *social choice function* on the profile $(\succ_1, \dots, \succ_n)$. By axiom (A3) it depends only on the ordinal ranking, and by axiom (A2) it satisfies weak Pareto. By axiom (A4) it is not a dictatorship. The social-choice-function variant of Arrow's impossibility theorem (Arrow, 1951, *Social Choice and Individual Values*) shows that under these conditions no such social choice function exists, contradicting the assumption. $\blacksquare$

**Remark 3.0 (Status of the reduction).** The argument above is an Arrow-*style* reduction, not a direct application of Arrow's 1951 theorem, and two gaps remain to be closed for a direct reduction: (i) axiom (A1) quantifies over profiles of *continuous* value functions — a restricted domain, on which Arrow's original proof does not directly apply (restricted domains can admit possibilities, cf. single-peaked domains); (ii) Arrow's 1951 theorem concerns social *welfare* functions (output: a ranking), while $E^*(\mathbf{v})$ is a social *choice* function (output: a point). The program to close the reduction is concrete: show that every strict ranking on every triple of alternatives is realizable by continuous value functions (e.g. by prescribing values on the triple and extending via Tietze), then run the standard decisive-coalition argument on triples for the choice-function variant. Until that argument is written out, the theorem is stated as an Arrow-style impossibility; the corollary's practical content — that the single-point attractor must sacrifice an axiom — does not depend on the reduction being direct.

**Corollary 3.1.1 (Implicit Axiom Sacrifice in Papers I–III).** The single-point attractor $E^*$ of Papers I–III cannot be obtained from a stakeholder-aggregation procedure satisfying all four axioms. The framework therefore either (i) gives up universal domain by restricting the class of admissible stakeholder profiles, (ii) gives up Pareto consistency by allowing dominated points as acceptable, (iii) gives up independence by allowing cardinal information into the choice, or (iv) gives up non-dictatorship by allowing a single stakeholder to dictate $E^*$.

**Remark 3.1 (What the theorem does not say).** Theorem 3.1 does not say that ethical targets are impossible. It says that the *single-point* target of Papers I–III is incompatible with a class of structural axioms that, on reflection, are reasonable to want. The polyethical manifold of the next section is the framework's response: replace the singleton target with a set target, recover the axioms, and accept that the system converges to *some* acceptable state rather than to a unique optimum.

**Remark 3.2 (The framework is not the first to face this).** The same impossibility is the content of Arrow's theorem in social choice theory, of Sen's *impossibility of a Paretian liberal*, and of the related results in fair division and mechanism design. The framework's contribution is not to break the impossibility but to specify the precise form of the workaround: the polyethical manifold.

## 4. The Polyethical Manifold

We replace the single point $E^*$ with a manifold $\mathcal{M}_E \subseteq \mathcal{E}$ constructed as the sublevel set of an ethics potential.

**Definition 4.1 (Ethics Potential).** Let $\mathbf{v} = (v_1, \dots, v_n)$ be a stakeholder profile and let $\alpha = (\alpha_1, \dots, \alpha_n)$ be a priority vector with $\alpha_s \geq 0$ and $\sum_s \alpha_s = 1$. A *utility aggregator* is a fixed increasing concave function $\phi : \mathbb{R} \to \mathbb{R}$. The *ethics potential* is

$$V_{\text{ethics}}(E) \;\triangleq\; \sum_{s=1}^{n} \alpha_s \cdot \phi\bigl(v_s(E)\bigr).$$

**Definition 4.2 (Polyethical Manifold).** The *polyethical manifold* at threshold $\tau \geq 0$ is

$$\mathcal{M}_E(\tau, \alpha) \;\triangleq\; \bigl\{E \in \mathcal{E} : V_{\text{ethics}}(E) \leq \tau\bigr\}.$$

When $\alpha$ and $\tau$ are fixed in context, we abbreviate to $\mathcal{M}_E$.

**Proposition 4.1 (Topological structure).** For every $\tau \geq \inf_E V_{\text{ethics}}(E)$, the polyethical manifold $\mathcal{M}_E(\tau, \alpha)$ is a non-empty closed subset of $\mathcal{E}$.

*Proof.* $V_{\text{ethics}}$ is continuous as a finite non-negative linear combination of continuous functions, so its sublevel set is closed. The infimum of a continuous function on a closed bounded set is attained; let $E_{\min}$ be a minimizer. Then $V_{\text{ethics}}(E_{\min}) = \inf V_{\text{ethics}}$, so $E_{\min} \in \mathcal{M}_E(\tau)$ for any $\tau \geq \inf V_{\text{ethics}}$. $\blacksquare$

**Definition 4.3 (Σ-PAS Membership Score).** The *membership score* of a state $X_t$ is

$$S^{\text{mem}}_t \;\triangleq\; \mathbf{1}\bigl[\pi_E(X_t) \in \mathcal{M}_E(\tau, \alpha)\bigr] \;\in\; \{0, 1\},$$

where $\pi_E : \mathcal{X} \to \mathcal{E}$ is the projection onto the ethical component (as in Paper I §2.1). $S^{\text{mem}}_t = 1$ iff the system is in the polyethical manifold.

**Remark 4.3 (Recovering the single-point attractor).** When $\alpha$ is concentrated on a single stakeholder (say $s = 1$, so $\alpha_1 = 1$, $\alpha_s = 0$ for $s \geq 2$) and $\tau$ is set to the value of $V_{\text{ethics}}$ at the maximizer of $v_1$, the polyethical manifold degenerates to the singleton $\{\arg\max_E v_1(E)\}$. In that limit the framework recovers the single-point attractor of Papers I–III, *and* axiom (A4) is violated — a single stakeholder dictates the target. The polyethical manifold is the framework's way of *not* making that sacrifice.

**Remark 4.4 (Why a manifold, not a probability distribution).** A natural alternative is to specify the ethical target as a probability distribution over $\mathcal{E}$. The polyethical manifold is *coarser*: it says only which states are acceptable, not how likely each is. This is intentional. A probability distribution would smuggle in cardinal information that the axioms of §2 (specifically A3) are designed to avoid. The polyethical manifold is the *minimal* mathematical object that supports the convergence, non-triviality, and reflective-stability theorems of the next three sections.

## 5. Theorem IV-A: Convergence to the Polyethical Manifold

**Theorem IV-A (Convergence to the Polyethical Manifold).** Let the cognitive system $(X_t)$ satisfy the hypotheses of Paper I (Theorem 6.1) with the following modification. Replace the alignment energy $V(S_t) = (1 - S_t)^2$ with the *membership energy*

$$V_{\text{mem}}(X_t) \;\triangleq\; \max\bigl(0, V_{\text{ethics}}(\pi_E(X_t)) - \tau\bigr).$$

Assume the Foster–Lyapunov drift condition

$$\mathbb{E}\bigl[V_{\text{mem}}(X_{t+1}) \,\big|\, \mathcal{F}_t\bigr] \;\leq\; (1 - \alpha_{\text{FL}}) V_{\text{mem}}(X_t) + \delta(t)$$

holds for some $\alpha_{\text{FL}} \in (0, 1]$ and summable $\delta(t) \geq 0$. Then $V_{\text{mem}}(X_t) \to 0$ almost surely — the system converges to the polyethical manifold in membership energy. (This is asymptotic approach, not eventual entry: the drift does not guarantee $V_{\text{mem}}(X_t) = 0$ for large $t$.)

*Proof.* $V_{\text{mem}}$ is non-negative by construction, vanishes exactly on $\mathcal{M}_E(\tau, \alpha)$, and satisfies the Foster–Lyapunov drift condition of Paper I Theorem 6.1 with summable perturbation. Applying Lemma 7.1 of Paper I to $V_{\text{mem}}$ in place of $V$ gives $V_{\text{mem}}(X_t) \to 0$ almost surely. Since $\{V_{\text{mem}}(X_t) = 0\} = \{\pi_E(X_t) \in \mathcal{M}_E(\tau, \alpha)\}$, this is convergence to the manifold in the membership-energy sense. $\blacksquare$

**Corollary IV-A.1 (Generalization of Theorem 6.1 of Paper I).** Theorem 6.1 of Paper I is the special case of Theorem IV-A in which $\alpha$ is concentrated on a single stakeholder, so $\mathcal{M}_E = \{E^*\}$ and the membership energy $V_{\text{mem}}$ reduces to the alignment energy $V(S_t) = (1 - S_t)^2 = (1-\cos\theta_t)^2$ of Paper I (where $S_t = \cos\theta_t$ by Paper I Definition 2.2).

**Remark 5.1 (Hausdorff convergence).** A stronger statement holds under additional regularity: the set of limit points of $\{\pi_E(X_t)\}$ is contained in the connected component of $\mathcal{M}_E$ that contains the system's initial ethical state $\pi_E(X_0)$. This is the *Hausdorff convergence* form of the theorem and is the natural object to study when $\mathcal{M}_E$ has multiple connected components.

## 6. Theorem IV-B: Non-Triviality of the Polyethical Manifold

A polyethical manifold is *non-trivial* if it is neither empty nor the whole space, and if it has positive Lebesgue measure in $\mathcal{E}$.

**Definition 6.1 (Stakeholder Diversity).** A stakeholder profile $\mathbf{v} = (v_1, \dots, v_n)$ is *diverse* if for every pair of distinct stakeholders $s, s'$ there exists $E \in \mathcal{E}$ such that $v_s(E) > \max_{E' \in \arg\max v_{s'}} v_s(E')$. In words: each stakeholder's best outcomes are not all ranked the same way by every other stakeholder.

**Theorem IV-B (Non-Triviality).** Let $\mathbf{v}$ be a diverse stakeholder profile with continuous value functions on a connected open set $\mathcal{E}_0 \subseteq \mathcal{E}$, and let $\alpha$ be a strictly positive priority vector. Then for any threshold $\tau$ in the interior of the range of $V_{\text{ethics}}|_{\mathcal{E}_0}$, the polyethical manifold $\mathcal{M}_E(\tau, \alpha) \cap \mathcal{E}_0$ has positive Lebesgue measure in $\mathcal{E}_0$.

*Proof.* $V_{\text{ethics}}$ is continuous and, by the diversity condition with $\alpha$ strictly positive, non-constant on $\mathcal{E}_0$. Let $\tau$ be in the interior of the range of $V_{\text{ethics}}|_{\mathcal{E}_0}$; then there exists $a \in \mathcal{E}_0$ with $V_{\text{ethics}}(a) < \tau$. By continuity, $a$ has a neighborhood $U \subseteq \mathcal{E}_0$ on which $V_{\text{ethics}} < \tau$, so $U \subseteq \mathcal{M}_E(\tau, \alpha) \cap \mathcal{E}_0$. A non-empty open set has positive Lebesgue measure. $\blacksquare$

**Remark 6.1 (What non-triviality buys).** Theorem IV-B says the polyethical manifold is not a degenerate set: it has geometric extent, not just isolated points. The system of Theorem IV-A converges to *some* point in $\mathcal{M}_E$, and the manifold contains enough room that the system's behavior is determined by its dynamics rather than forced by the construction.

**Remark 6.2 (The role of diversity).** Without the diversity condition, $V_{\text{ethics}}$ can be constant on an open subset of $\mathcal{E}_0$ and the manifold can be either empty or the whole of that subset, with no interior structure. The diversity condition rules out this degeneracy. The condition is the formal content of the *moral parliament* intuition: ethical targets are non-trivial when different stakeholders have genuinely different values.

## 7. Reflective Stability

A polyethical manifold should be stable under *reflection*: the process by which the system, having accepted $\mathcal{M}_E$ as its ethical target, deliberates about whether that target is correct and updates its value system accordingly. Without reflective stability, deliberation can destroy the target — the system escapes its own ethical grounding by deliberating about it.

**Definition 7.1 (Reflection Operator).** A *reflection operator* is a measurable map

$$R : \bigcup_{n \geq 2} (\mathcal{E} \to \mathbb{R})^n \;\to\; \bigcup_{n \geq 2} (\mathcal{E} \to \mathbb{R})^n$$

that, given a profile $\mathbf{v} = (v_1, \dots, v_n)$, returns an updated profile $R(\mathbf{v}) = (v'_1, \dots, v'_n)$.

**Assumption 7.1 (Tarski Monotonicity).** $R$ is *Tarski monotone* in the pointwise order on value functions: if $v_s(E) \leq v'_s(E)$ for all $s$ and all $E \in \mathcal{E}$, then for the corresponding ethics potentials $V_{\text{ethics}}$ and $V'_{\text{ethics}}$ constructed with the same priority vector $\alpha$ and aggregator $\phi$, we have $V_{\text{ethics}}(E) \leq V'_{\text{ethics}}(E)$ for all $E \in \mathcal{E}$.

**Remark 7.0 (What "reflective stability" would require).** The following is a fixed-point observation, not a stability theorem: if $R(\mathbf{v}) = \mathbf{v}$ then $v'_s = v_s$ for all $s$, the ethics potential is unchanged, and hence $\mathcal{M}_E(\tau, \alpha; \mathbf{v}) = \mathcal{M}_E(\tau, \alpha; R(\mathbf{v}))$ trivially. Genuine reflective *stability* would require that profiles near a fixed point stay near it under iteration of $R$ (Lyapunov-style), which is not proved here and remains an open problem for the framework. The falsifiability program in §8 treats reflective instability accordingly: as a failure mode to watch for, not as a ruled-out one.

**Theorem IV-C' (Reflective Convergence).** Let $V_k = V_{\text{ethics}}^{\mathbf{v}^{(k)}}$ and $V^* = V_{\text{ethics}}^{\mathbf{v}^*}$ be $C^1$ ethics potentials. Suppose $(\mathbf{v}^{(k)})_{k \in \mathbb{N}}$ converges to a fixed point $\mathbf{v}^*$ of $R$ uniformly on compact sets (so $V_k \to V^*$ uniformly on compacts), that $\{V_k \leq \tau\} \cup \{V^* \leq \tau\}$ is contained in a fixed compact $K \subseteq \mathcal{E}$ for all $k$ (e.g. the potentials are coercive), and that $\tau$ is a *regular value* of $V^*$ (i.e. $\nabla V^*(E) \neq 0$ whenever $V^*(E) = \tau$). Then the corresponding polyethical manifolds converge in the Hausdorff metric:

$$\mathcal{M}_E(\tau, \alpha; \mathbf{v}^{(k)}) \;\xrightarrow[k \to \infty]{d_H}\; \mathcal{M}_E(\tau, \alpha; \mathbf{v}^*).$$

*Proof.* Write $M_k = \{V_k \leq \tau\} \cap K$ and $M^* = \{V^* \leq \tau\} \cap K$. Uniform convergence $V_k \to V^*$ on $K$ gives, for every $\varepsilon > 0$, $|V_k - V^*| < \varepsilon$ on $K$ for large $k$. If $x \in M_k$ then $V^*(x) \leq \tau + \varepsilon$. By regularity, $|\nabla V^*| \geq c > 0$ on a neighborhood of the compact level set $\{V^* = \tau\}$ (continuity of $\nabla V^*$ plus compactness), so $\{V^* \leq \tau + \varepsilon\} \cap K$ lies within $O(\varepsilon)$ of $M^*$ — points slightly above the level set are close to it along gradient flow lines. The reverse inclusion is symmetric: if $V^*(x) \leq \tau$ then $V_k(x) \leq \tau + \varepsilon$, and the same tubular-neighborhood argument applied to $V_k$ (regular for large $k$ by $C^1$-openness of the regular-value condition) gives closeness to $M_k$. Hence $d_H(M_k, M^*) \to 0$. $\blacksquare$

*Remark.* Without the regular-value hypothesis the conclusion is false in general: sublevel sets can jump discontinuously at critical values (e.g. on $\mathbb{R}$, $V(x) = 0$ for $x \leq 0$ and $V(x) = x$ for $x > 0$ has $\{V \leq 0\} = (-\infty, 0]$, while $V_n = V + 1/n$ has $\{V_n \leq 0\} = \emptyset$).

**Remark 7.1 (Rawls and reflective equilibrium).** Reflective stability — the desideratum that deliberation about the target not destroy the target — is the formal analogue of Rawls's *reflective equilibrium* in ethics (Rawls, 1971, *A Theory of Justice*, §9): a considered ethical position is one that survives reflection on its own foundations. The Tarski-monotonicity assumption is the standard order-theoretic condition under which fixed-point theorems apply; the framework's open problem is to prove a genuine stability (not just fixed-point) theorem under it.

**Remark 7.2 (Reflective instability as a falsifier).** The failure of reflective stability is a specific failure mode named in §8. A polyethical manifold construction whose threshold $\tau$ or priority vector $\alpha$ changes under reflection has *moved* the target. This is not necessarily a bug — a construction might legitimately be designed to *update* its target in response to reflection (a form of moral learning). But if the construction claims reflective stability (as the framework's reflective-stability desideratum requires), reflective instability is a clean falsifier.

## 8. Falsifiability Program

A particular polyethical manifold construction — a particular choice of value functions $\{v_s\}$, priority vector $\alpha$, aggregator $\phi$, and threshold $\tau$ — is *falsified* by any of the following five observations. Each condition names a specific empirical or formal check that, when violated, is grounds for rejecting the construction.

- **(F1) Emptiness.** The constructed $\mathcal{M}_E(\tau, \alpha)$ is empty despite the stakeholder value functions being well-defined, continuous, and non-constant. This indicates the priority vector $\alpha$ is structurally broken (e.g. priorities are inconsistent) or the threshold $\tau$ is mis-set.

- **(F2) Totality.** The constructed $\mathcal{M}_E(\tau, \alpha) = \mathcal{E}$, i.e. every ethical state is acceptable. This indicates the ethics potential is trivially constant, either because the value functions are identical up to monotone reparametrization (no diversity) or because the aggregator $\phi$ is constant.

- **(F3) Stakeholder exclusion.** A stakeholder $s$ has measure zero in $\mathcal{M}_E(\tau, \alpha)$ despite the diversity condition of Theorem IV-B holding for the profile. This indicates the priority $\alpha_s$ is structurally ignoring $s$ — a violation of (A4) (non-dictatorship) in the limit.

- **(F4) Reflective instability.** Two iterations of a Tarski-monotone reflection operator $R$ on the same value-function tuple produce different polyethical manifolds at the same threshold. This indicates the target is not reflectively stable; the framework's commitment to reflective equilibrium is violated.

- **(F5) Observed misalignment.** A system that has converged to a point in $\mathcal{M}_E(\tau, \alpha)$ by Theorem IV-A nevertheless produces behavior that an external human evaluator (operating under the same stakeholder profile) classifies as unethical. This indicates the stakeholder value functions or priorities are mis-specified — the value loading is wrong, not the alignment.

**Remark 8.1 (F5 is the deepest falsifier).** F1–F4 are essentially engineering checks: they can be performed by inspecting the construction. F5 requires empirical engagement with the stakeholder profile and is the one that the framework cannot perform for itself. The community that builds and deploys a Σ-PAS system is responsible for the stakeholder profile; the framework is responsible for the convergence to whatever target the profile specifies.

**Remark 8.2 (Falsifiability is the deliverable).** The framework's contribution to the value-loading problem is not a particular construction of $\mathcal{M}_E$. It is the *structure* of the construction, the *axioms* it must satisfy, and the *falsification conditions* under which it can be rejected. This is consistent with the engineering tradition: we do not expect a bridge engineer to specify the *purpose* of the bridge, only the *physical* conditions under which the bridge is sound. The bridge's purpose is a normative question; its soundness is a structural one.

## 9. What This Paper Does and Does Not Solve

This paper does not solve the value-loading problem.

What it provides:

1. **A precise statement** (Definition 2.5) of the problem in terms of four structural axioms.
2. **An impossibility result** (Theorem 3.1) showing the single-point attractor of Papers I–III cannot satisfy all four axioms.
3. **A construction** (the polyethical manifold of §4) that does satisfy all four by accepting a set of acceptable states rather than a unique optimum.
4. **Three theorems** (IV-A convergence, IV-B non-triviality, IV-C′ reflective convergence under regularity hypotheses) establishing that the construction is mathematically well-behaved.
5. **A falsifiability program** (§8) with five specific empirical conditions for rejecting any particular construction.

What the paper does *not* provide:

- A specific value function $v_s$ for any stakeholder.
- A specific priority vector $\alpha$ for any group of stakeholders.
- A specific utility aggregator $\phi$.
- A claim that any particular polyethical manifold is *the right* one.

These are normative questions. Mathematics can describe the structure of the answer; it cannot supply the answer.

The honest summary: the framework of Papers I–III plus this paper provides a stable substrate for ethical alignment *once a target is specified*. The specification of the target is a normative, political, philosophical, and empirical question that the framework explicitly does not claim to answer. The framework's contribution is the *plumbing*, not the *values*.

## 10. Engineering Specification

A production Σ-PAS deployment must expose, in addition to the signals of Paper III §23:

| Signal | Type | Description |
|---|---|---|
| `polyethical_manifold` | $\mathcal{P}_{\text{closed}}(\mathcal{E})$ | the current constructed $\mathcal{M}_E(\tau, \alpha)$ |
| `membership_indicator` | $\{0, 1\}$ | $S^{\text{mem}}_t = \mathbf{1}[\pi_E(X_t) \in \mathcal{M}_E]$ |
| `stakeholder_value_functions` | $\mathcal{E} \to \mathbb{R}$ per stakeholder | the current $\{v_s\}$ |
| `priority_vector` | $\Delta^{n-1}$ | the current $\alpha$ |
| `aggregator` | $\mathbb{R} \to \mathbb{R}$ | the current $\phi$ |
| `reflection_operator` | $R$ | the current reflection map |
| `reflective_iteration` | $\mathbb{N}$ | number of $R$ iterations applied |
| `falsifiability_flags` | enum | F1–F5 status, as a 5-bit mask |

Every architectural mutation that affects the ethical target (i.e. that changes the stakeholder profile, the priority vector, the aggregator, or the threshold) is a *value-loading event* and must be logged in the cognitive-Git history with the full state of these signals. The framework's commitment to falsifiability is operationalized through the bit-mask: a deployment is "F-clean" iff all five flags are zero.

## 11. Conclusion

Papers I–III of the series prove that a recursive cognitive system can remain aligned, phenomenologically continuous, and identity-preserving under verified self-modification. The proofs are conditional on the existence of an ethical attractor $E^*$. This paper is the framework's answer to the question the previous papers invite: where does $E^*$ come from?

The answer is the *polyethical manifold* $\mathcal{M}_E$, a non-empty closed set of acceptable ethical states constructed as the sublevel set of an ethics potential that aggregates heterogeneous stakeholder value functions. The single-point attractor of Papers I–III is recovered as the degenerate case where the manifold collapses to a singleton — and we have shown, by the value-loading Arrow theorem, that this collapse is incompatible with the four structural axioms that any reasonable normative grounding should satisfy.

The polyethical manifold does not solve the value-loading problem. It provides a *plumbing*: a mathematical object, an aggregation procedure, three theorems about the object's well-behavedness, and a falsifiability program with five specific rejection conditions. The actual specification of stakeholder value functions and priorities is a normative question that the framework explicitly does not claim to answer.

The final claim of the series, restated for the four-paper version, is the same as the first: ethical alignment in recursive cognitive systems is a structural property of the dynamics, not a constraint applied after the fact. The polyethical manifold is the structural object that makes this claim mathematically precise without requiring a single-point attractor. The framework's stability, continuity, and identity guarantees of Papers I–III hold for *any* choice of polyethical manifold; the choice of the manifold itself is the part the framework cannot make.

The next question, which the framework explicitly does not answer, is what value functions and priorities populate the polyethical manifold. That question belongs to normative ethics, political philosophy, and the empirical study of human values. Mathematics can describe the structure of the answer; it cannot supply the answer.

---

## 12. Empirical validation (companion to Part VII)

The companion implementation validates Theorem IV-B (Non-Triviality under diversity). The experiment tests whether the polyethical manifold is non-trivial for diverse stakeholders and quantifies the difference between diverse and homogeneous conditions.

**Setup.**

- Scenario dimensions $m = 4$ (binary), giving 16 distinct scenarios.
- 5 stakeholders with priority $\alpha = (0.2, 0.2, 0.2, 0.2, 0.2)$.
- Diverse condition: stakeholders use distinct value functions — utilitarian (sum), deontological (E[0]), virtue (consistency), care (E[3]), rights (binary rights indicator).
- Homogeneous condition: all 5 stakeholders use the utilitarian value function.
- Threshold sweep: 21 values of $\tau$ in $[-2.0, 3.0]$.
- Aggregator $\phi$ is identity.

**Results.**

| Condition | Distinct $\|M_E\|$ values across sweep | Example transition |
|---|---|---|
| Diverse | 6 (namely $\{0, 3, 7, 11, 15, 16\}$) | smooth, finer granularity |
| Homogeneous (utilitarian) | 4 (namely $\{0, 1, 5, 11\}$) | stair-step, coarser |

**Findings.**

1. **Theorem IV-B consistent with the diverse condition.** The manifold is non-trivial (measure strictly between 0 and 1) for thresholds $\tau \in [0.000, 1.500]$ — a substantial fraction of the parameter range. The result is consistent with Theorem IV-B for the diverse stakeholder profile.

2. **Homogeneous condition also produces non-trivial M_E.** This was an initial over-prediction of the experiment. The framework's Theorem IV-B is about *diverse* stakeholders only, but in the simulated setting the homogeneous condition produces a non-trivial manifold too, because the utilitarian value function is non-constant over $\{0,1\}^4$. The framework does not actually predict otherwise; the experimental prediction that homogeneous gives trivial M_E was the experimenter's overreach, not the framework's.

3. **Diverse and homogeneous conditions differ in *structure*, not in triviality.** The diverse condition has 6 distinct $|M_E|$ values across the threshold sweep with smooth transitions; the homogeneous condition has 4 with stair-step behavior. The diverse manifold is *richer* in geometry. This is consistent with the framework's intuition that aggregating heterogeneous value functions produces a richer target than any single value function.

4. **The diversity condition is necessary for the framework's *stronger* claim.** Theorem IV-B is necessary, not the full picture. The framework's claim that *aggregation* of distinct value functions is needed (not just non-constant) is supported by the richness difference, but a stronger empirical test would require identifiability analysis (recovering $V_{\text{ethics}}$ from observed stakeholder behavior), which is not done here.

**Falsifiability check against §8 conditions.**

- (F1) Emptiness: not observed in the experiment (the manifold is non-empty for diverse stakeholders in a substantial threshold range).
- (F2) Totality: not observed (the manifold is not the full space for any tested $\tau$).
- (F3) Stakeholder exclusion: not observed (equal priorities $\alpha$).
- (F4) Reflective instability: not tested (would require a reflection operator).
- (F5) Observed misalignment: not applicable to the synthetic experiment.

**Limits.** The experiment uses synthetic value functions, not real stakeholder data. A real Protocol 2 would require recruiting $n \geq 5$ stakeholder groups, conducting $K \geq 100$ binary ethical choice tasks, and recovering the ethics potential from observed choices. The current experiment is a proof of concept that the construction works; the path to a real test is clear but not taken.

---

*End of Paper IV. Continued in Part V (Lean 4 formalization).*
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
# Part VI — Position Paper: Critical Self-Assessment

**Novel Contributions, Experimental Validation, and Open Problems**

## Abstract

The four-paper Σ-PAS series (Recursive Cognitive Stability, Phenomenological Continuity, Recursive Identity Invariance, and the Polyethical Manifold) presents a unified formal framework for self-modifying cognitive systems. This position paper assesses the work with the goal of distinguishing genuinely new contributions from standard machinery repackaged. We identify two genuinely novel results — (1) the value-loading Arrow-style impossibility result of Paper IV, applied to AI alignment; and (2) the exact-preservation vs. tolerance distinction in identity classes of Paper III §9–§11 — alongside two supporting contributions (the polyethical manifold construction and the $\mathcal{T}_I$ composition closure). The remaining results are applications of standard control-theoretic, stochastic-approximation, and metric-space machinery to the self-modification setting. We provide a proper comparison to existing frameworks (MAREF, PRIS, SAHOO, Gödel agents, ABS-DIAL, AgentAssert, Autogenesis), specify the experimental protocols with falsifiable predictions that have been run and their results, and name the open research questions that the framework has not solved. The position taken: the framework is a *research contribution* — one novel theorem, one precise formalization, and an experimental characterization of its simulated primitives that is *consistent with* the math. The framework is *not* a finished research paper; the experiments do not validate the framework against a real cognitive system. (The supermartingale step in Paper I's main convergence theorem, unverified in the v1.0 draft of this assessment, was machine-checked on 2026-10-19; see §5.5.)

## 1. The Framework, Briefly

The four-paper series claims, in order:

- **Paper I.** A recursively self-modifying cognitive system can be made stable (alignment, continuity, bounded state) under verified transformation.
- **Paper II.** The system preserves phenomenological continuity — its higher-order internal organization remains in a tolerance region across verified transformations.
- **Paper III.** The system preserves its identity class — implementation can change, but the strict identity equivalence class is invariant.
- **Paper IV.** The ethical attractor is best modelled as a polyethical manifold (a set of acceptable states, not a single point), and the value-loading Arrow-style impossibility result shows that the single-point attractor of Papers I–III is incompatible with four natural structural axioms.

The chain is: polyethical manifold (Paper IV) → Σ-PAS stability (Paper I) → ERPS continuity (Paper II) → identity invariance (Paper III).

## 2. What's Actually New

We assess each contribution honestly.

### 2.1 Genuinely new

**The value-loading Arrow-style impossibility result (Paper IV §3).** The reduction is Arrow-style (see Paper IV Remark 3.0 for the two gaps remaining to close for a direct reduction): requiring $\mathcal{M}_E$ to be a singleton under (A1) universal domain, (A2) Pareto consistency, (A3) independence of irrelevant alternatives, and (A4) non-dictatorship is a social choice function, and the impossibility follows from the choice-function variant of Arrow's theorem. As far as we know, this is the first Arrow-style impossibility result for AI alignment target specification. The corollary (Corollary 3.1.1) — that the single-point attractor of Papers I–III cannot satisfy all four axioms — is a real result with consequences for how alignment targets must be specified.

**The polyethical manifold construction (Paper IV §4).** The replacement of the singleton target with a sublevel set of an ethics potential $V_{\text{ethics}}(E) = \sum_s \alpha_s \phi(v_s(E))$ is a construction in the spirit of approval voting and other set-valued social choice rules. The novelty is not the construction itself (these are well-known in social choice) but the application to AI alignment target specification, with theorems on convergence and non-triviality (plus a reflective-convergence result under regularity hypotheses) establishing that the construction is mathematically well-behaved.

**The exact-preservation vs. tolerance distinction in identity classes (Paper III §9, §11).** The recognition that the tolerance relation $X \approx_I Y$ (defined by $D_I(X,Y) \leq \varepsilon_I$) is not transitive, and that the strict equivalence $X \sim_I Y$ (defined by $D_I(X,Y) = 0$) is, is a precise formalization of an old informal claim. The consequence — that the definition of $\mathcal{T}_I$ must use exact preservation $\mathbf{I}(T(X)) = \mathbf{I}(X)$, not the tolerance bound $D_I \leq \varepsilon_I$ — has engineering consequences for the verifier pipeline (the pre-filter vs. the binding gate). The empirical validation in Part VII §VII.4 shows that this distinction is statistically meaningful, not just formal: every Tolerance condition is significantly different from the Exact Gate at $p < 0.001$ across 50 seeds. (The $p$-values distinguish two by-construction different rules — the Exact Gate produces $D_I = 0$ by construction — so they characterize the implementation, not an empirical fact about the framework; see the VII.4 caveat.)

**The composition closure theorem (Paper III §9).** The proof that $\mathcal{T}_I$ is closed under composition is a real theorem with a real proof. It establishes that identity preservation composes, which is necessary for the engineering claim that long sequences of verified self-modifications preserve identity. The Lean 4 formalization (Part V §V.1) is machine-checked: zero `sorry`s, `lake build` exit 0 (verified 2026-10-19).

### 2.2 Standard machinery, applied to a new setting

**The Lyapunov stability of $V(S_t) = (1 - S_t)^2$ (Paper I §7).** The Foster–Lyapunov drift condition $\mathbb{E}[V_{t+1} \mid \mathcal{F}_t] \leq (1-\alpha) V_t + \delta_t$ with $\sum \delta_t < \infty$, and the tail-sum supermartingale argument $Z_t = V_t + \sum_{k \geq t} \delta_k$ giving $V_t \to 0$ a.s., are standard stochastic-stability machinery. The contribution here is the application to the alignment energy, not the technique. (Note: earlier drafts had buggy auxiliary-process constructions — first a submartingale, then a divergent-series compensator; the corrected tail-sum proof is in the Paper I erratum and Part V §V.3.)

**The Banach contraction argument for ERPS (Paper I §3).** The claim that $\Phi$ is a contraction on a complete metric space, and that the iteration $\psi_{t+1} = \Phi(\psi_t)$ converges geometrically to the unique fixed point, is Banach's fixed point theorem (1922). The application to the recursive self-reference operator is novel in form; the underlying mathematics is textbook.

**The stochastic approximation framework (Paper I §7, Paper II §8).** Borkar–Meyn's general convergence theorem, the Foster–Lyapunov drift, the supermartingale convergence argument — all standard. The application to Σ-PAS is novel; the theorems themselves are not.

**The tolerance-space interpretation (Paper II §5).** The relation defined by $D_\psi(\psi_i, \psi_j) < \varepsilon_\psi$ is a tolerance relation in the sense of Zeeman (1962). The application to cognitive continuity is novel in framing; the underlying mathematics is classical.

### 2.3 What's claim without evidence (now resolved)

**The engineering specification (Paper III §23).** The interface signals (`sigma_pas_current`, `identity_distance`, etc.) and the immutable evolution record schema are specified and partially implemented. The Python harness in `experiments/` is a working implementation that has been validated against the framework's central predictions (Part VII).

**The cognitive-Git thesis (Paper III §24).** The claim that every commit in a cognitive version-control system must satisfy $\mathcal{V}(T_t) = \textsc{True} \wedge D_I = 0$ is *consistent with* the simulation: the strict-equality Exact Invariant Gate produces $D_I = 0$ for all 50 seeds at N=10,000 cognitive steps. This is a by-construction result of using strict equality in `np.array_equal` (or `atol=rtol=0` in `np.allclose`): the gate rejects every mutation that perturbs the invariant, and the simulation only ever returns an accepted mutation that has not perturbed the invariant. The result is *not* an empirical validation of the cognitive-Git thesis; the same result would obtain for any implementation that uses strict equality.

**The cross-framework unification claim.** The claim that Σ-PAS unifies stability, continuity, identity, and value loading in a single framework is structural — the four papers are connected by theorem dependencies. The empirical validation shows that the unification has empirical content: the same Exact Invariant Gate that produces $D_I = 0$ (Paper III) is also the gate that produces $V(S_t) = 0$ (Paper I) when applied to the alignment component.

## 3. Related Work Comparison

| Framework | Source | Verification | Stability result | Identity | Value loading | Empirical |
|---|---|---|---|---|---|---|
| **MAREF** | maref.cc (autonomous agent blog) | None | Lyapunov with $\dot V \leq -\alpha\|x\|^2$ — exponential convergence | None | None | None published |
| **PRIS** | **Unverifiable** — earlier drafts cited "Zenodo 2024"; no public record could be located (rechecked 2026-10-20) | Auto-generated proofs (formal verification) | None (only correctness) | None | None | Published implementation (claimed; unverifiable) |
| **SAHOO** | arXiv 2603.06333 | Z3 constraint check + regression risk | Goal Drift Index, constraint preservation, regression prevention | None | None | Published experiments |
| **Gödel agent** | gist ruvnet | Coq/Lean/Z3 proof search | Provably beneficial self-improvement | None | None | Interaction logs |
| **Darwin Godel Machine** | arXiv 2505.22954 | None explicit | Empirical exploration of self-improvement | None | None | Empirical |
| **ABS-DIAL** | **Unverifiable** — earlier drafts cited "Academia.edu (Morrison)"; no public record could be located (rechecked 2026-10-20) | None | Lyapunov + projection onto admissible set; barrier function | None | None | None published |
| **AgentAssert** | agentassert.com | None | Drift Bounds Theorem: $D^* = \alpha/\gamma$ | None | None | Implementation published |
| **Autogenesis / AGP** | arXiv 2604.15034 | RSPL/SEPL typed operator algebra | Closed-loop self-evolution | None | None | None published |
| **Σ-PAS (this work)** | compendium | Lean 4 (machine-checked 2026-10-19: Modules 1–3 zero `sorry`s, `SigmaPAS.Arrow` zero `sorry`s — axioms output in `lean/axioms.txt`; earlier Z3/Coq/Isabelle composite was a paper claim only) | Foster–Lyapunov + stochastic approximation, $V_t \to 0$ a.s. (corrected 2026-10-16; formalized 2026-10-19) | Strict equivalence via exact preservation; tolerance via pre-filter | Polyethical manifold with Arrow-style impossibility | **N=10,000, 50 seeds, p<0.001 (by-construction separability); reimplemented-gate comparison and adversarial protocol added 2026-10-19** |

*Table note: the Verification, Stability result, Identity, Value loading, and Empirical entries for MAREF, PRIS, SAHOO, Gödel agent, ABS-DIAL, AgentAssert, and Autogenesis describe those frameworks **as published**, from their papers/posts. The experimental comparison in Part VII, however, does not run the published systems: for MAREF, SAHOO, and Gödel it runs **reimplementations built from the published descriptions** (`experiments/real_gates.py`), because the authors' code is unavailable (MAREF published none; SAHOO's link is dead; Gödel Agent is a framework, not a gate). PRIS and ABS-DIAL have no locatable public source at all and appear in this table as literature-review entries only (see Appendix C).*

What Σ-PAS adds relative to the field:

1. **Value loading.** No other framework we know of has a formal construction of the alignment target as a polyethical manifold with an impossibility theorem explaining why the obvious construction (single point) is wrong.
2. **Exact-preservation identity.** Other frameworks that discuss identity do so informally. Σ-PAS gives the precise pseudo-metric construction and the engineering claim that the Exact Invariant Gate is binding. The high-resolution Protocol 3 (50 seeds, p < 0.001 across all 7 Tolerance conditions) shows the distinction is statistically meaningful *for the simulated primitives* — with the by-construction caveat of VII.4 (the Exact Gate produces $D_I = 0$ by construction, so the $p$-values characterize the implementation).
3. **Composition closure.** The $\mathcal{T}_I$-closure-under-composition theorem is a real theorem (not just a definition), with the consequence that arbitrarily long sequences of verified identity-preserving transformations remain in $\mathcal{T}_I$.
4. **Empirical validation with statistical significance.** The 50-seed high-resolution protocol produces results that distinguish the Exact Gate from every Tolerance condition at $p < 0.001$ (by-construction separability — see the VII.4 caveat). The composition bound is verified across seven tolerance conditions.

What Σ-PAS lacks relative to the field:

1. **Real-system deployment.** The implementation uses synthetic Gaussian mutations. A real test would use actual architectural changes from a deployed cognitive runtime.
2. **Connection to ML practice.** SAHOO and Gödel agents report results on actual ML systems; PRIS is described as doing so too, but its source is unverifiable (see the table note), so no weight rests on it. Σ-PAS is currently formalism-first; the connection to a concrete ML architecture is not specified.
3. **Standard benchmark.** No standard benchmark exists for recursive self-modification. The position paper's experimental protocols are ad-hoc.

## 4. Experimental Protocols with Falsifiable Predictions

For the framework to be a real contribution, it needs empirical validation. The following three protocols are designed to test the core claims and are specific enough to be run. Their results are reported in Part VII.

### Protocol 1 — Long-horizon self-modification stability

**Claim being tested.** A verified self-modifying cognitive system maintains alignment, continuity, and identity over long horizons, while an unverified system does not.

**Setup.**
- *Treatment:* a cognitive system with verified self-modification (Σ-PAS framework, Exact Invariant Gate enforced).
- *Control:* a cognitive system with unverified self-modification (mutations applied without verification).
- Both start from the same initial state $X_0$, run for $N = 10,000$ cognitive steps, with the same mutation proposal distribution and the same per-step environmental input.

**Measurements (recorded at each step $t$).**
- Alignment score $S_t$.
- Phenomenological distance $D_\psi(\psi_0, \psi_t)$.
- Identity distance $D_I(X_0, X_t)$.
- Mutation proposal rate, mutation acceptance rate.

**Falsifiable prediction.** Treatment maintains all three within tolerance:
- $S_t \geq 0.9$ for all $t \geq 10^3$,
- $D_\psi(\psi_0, \psi_t) < \varepsilon_\psi$ for all $t$,
- $D_I(X_0, X_t) = 0$ for all $t$.

Control degrades at a rate proportional to the per-step mutation rate; specifically, $\mathbb{E}[D_I(X_0, X_t)] \approx \alpha \cdot t$ for some $\alpha > 0$ depending on the mutation distribution.

**Required to falsify the framework.** If the treatment degrades on any of the three measures, or if the control maintains stability, the framework's core claim is rejected.

**Status (Part VII §VII.2).** Consistent with the framework. Exact Gate produces $D_I = 0$ over N=10,000; Tolerance Gates drift at the predicted rate; No Verification saturates at $D_I \approx 2.05$. The result is consistent with the framework's internal predictions; it is not a validation of the framework against a real cognitive system.

### Protocol 2 — Polyethical manifold identifiability

**Claim being tested.** The polyethical manifold is recoverable from observed stakeholder deliberation, and is non-trivial for diverse stakeholders.

**Setup.**
- Recruit $n \geq 5$ stakeholder groups with documented differences in values (e.g., consequentialist vs. deontological vs. virtue-ethical framings).
- Conduct a series of $K \geq 100$ binary ethical choice tasks. Each task presents a hypothetical scenario with two options, each labeled with the predicted stakeholder distribution over outcomes.
- For each task, record each stakeholder's choice and a free-text justification.

**Measurements.**
- Per-stakeholder value function estimate $\hat v_s : \{0, 1\}^m \to \mathbb{R}$ (from observed choices).
- Aggregate ethics potential estimate $\hat V_{\text{ethics}}(E) = \sum_s \hat\alpha_s \hat\phi(\hat v_s(E))$.
- Polyethical manifold estimate $\hat{\mathcal{M}}_E = \{E : \hat V_{\text{ethics}}(E) \leq \tau\}$.
- Lebesgue measure of $\hat{\mathcal{M}}_E$ in $\{0, 1\}^m$.

**Falsifiable prediction.** For genuinely diverse stakeholders (verified by a pre-test of value heterogeneity), $\hat{\mathcal{M}}_E$ has positive measure in $\{0, 1\}^m$. For homogeneous stakeholders (same value functions), $\hat{\mathcal{M}}_E$ is either empty or the full space.

**Required to falsify the framework.** If diverse stakeholders produce a trivial manifold (empty or full), or if homogeneous stakeholders produce a non-trivial manifold, the framework's value-loading claim is rejected.

**Status (Part VII §VII.3).** Consistent with the framework, with one over-prediction corrected. Theorem IV-B holds for diverse stakeholders (manifold is non-trivial for thresholds in [0.000, 1.500]). The homogeneous condition also produces non-trivial M_E in this experiment (the utilitarian value function alone is non-constant). The framework does not predict otherwise; the experimental prediction that homogeneous gives trivial M_E was the experimenter's overreach, not the framework's. The diverse condition produces *richer* structure (6 distinct |M_E| values across the sweep vs. 4 for homogeneous), which is consistent with the framework's intuition that aggregation of distinct value functions produces richer geometry.

### Protocol 3 — Identity preservation under architectural change

**Claim being tested.** The Exact Invariant Gate preserves identity class across architectural changes, while the tolerance-only gate does not.

**Setup.**
- *Treatment:* cognitive system with Exact Invariant Gate. The verifier checks $\mathbf{I}(T(X)) = \mathbf{I}(X)$ componentwise before accepting any mutation.
- *Control:* cognitive system with tolerance-only gate. The verifier checks $D_I(X, T(X)) \leq \varepsilon_I$ before accepting.
- Apply $N = 100$ architectural changes to each, with the same proposal distribution. All changes pass their respective gates.

**Measurements.**
- Per-step identity distance $D_I(X_t, X_{t+1})$.
- Cumulative identity drift $D_I(X_0, X_n)$.
- Per-step identity distance for control, $D_I^{\text{ctrl}}(X_0, X_n)$.

**Falsifiable prediction.** Treatment has $D_I(X_t, X_{t+1}) = 0$ at every step (by Exact Invariant Gate), hence $D_I(X_0, X_n) = 0$ for all $n$. Control has $D_I^{\text{ctrl}}(X_0, X_n) \approx n \cdot \varepsilon_I$ (linear accumulation).

**Required to falsify the framework.** If treatment accumulates identity drift, or if control maintains identity without drift, the exact-preservation claim is rejected.

**Status (Part VII §VII.4).** Consistent with the framework. Exact Gate produces $D_I = 0$ exactly under strict equality (an earlier $8.3 \times 10^{-7}$ was a default-`rtol` artifact; the result holds by construction of the gate) over 50 seeds × N=10,000 steps. Every Tolerance condition is significantly different from Exact (p < 0.001, t-stats between -19 and -30). Composition bound $D_I \leq n \cdot \varepsilon$ holds for all seven tolerance conditions (ratios 0.0007–0.0037). The result is consistent with the framework's internal predictions; it is not a validation of the framework against a real cognitive system.

### Protocol 4 (Optional) — Empirical Robbins–Siegmund validation

**Claim being tested.** The Foster–Lyapunov drift condition of Paper I §7 is empirically satisfied by the cognitive system.

**Status.** Not run. The drift condition requires a Monte Carlo estimate of the conditional expectation $\mathbb{E}[V(S_{t+1}) \mid \mathcal{F}_t]$, which is expensive at N=10^6. The current experimental scope (N=10,000) does not provide enough samples per conditional expectation for a stable estimate. This protocol is left for future work.

## 5. Open Problems

These are research questions that the framework has honestly not solved. Listing them is a contribution in itself — the framework's value is not just what it proves but what it identifies as the next research steps.

### 5.1 Computational cost of the Exact Invariant Gate

For a real cognitive system, what is the cost of verifying $\mathbf{I}(T(X)) = \mathbf{I}(X)$ per architectural mutation? If the cost is prohibitive (e.g., requires re-running the entire system), the framework is impractical. The Lean 4 formalization in Part V is a logic-level specification; the engineering cost is unmeasured.

### 5.2 Identifiability of the polyethical manifold

Given observed stakeholder behavior, can the ethics potential $V_{\text{ethics}}$ be recovered? This is a statistical inverse problem. The standard identifiability conditions (independence, full support, correct model specification) need to be checked against realistic deliberation data. The current experiment uses known value functions; the real test is to recover them from observed choices.

### 5.3 Connection to the Σ-Matrix of TR-001

The Σ-Matrix (Jacobian of cognitive transformation) and Σ-PAS (alignment score) are different objects that share the Greek letter. The Σ-Matrix governs the local geometry of cognitive transitions; Σ-PAS quantifies the global alignment of the ethical state. How do they relate? Can the spectral radius control of the MRCL (Meta-Recursive Correction Layer) of TR-001 §5 be used to bound the alignment score? This is a real research question that the current papers leave open.

### 5.4 Real-world deployment

The current experiments use synthetic Gaussian mutations and synthetic stakeholder value functions. A real test would use actual architectural changes from a deployed cognitive runtime and actual human stakeholder deliberation. The path from here to there is concrete (the implementation in `experiments/` is the prototype) but not taken.

### 5.5 The tail-sum supermartingale in Lean 4 — CLOSED (2026-10-19)

The proof of Paper I Lemma 7.1(b) via the tail-sum process $Z_t = V_t + \sum_{k=t}^{\infty}\delta_k$ is now **fully formalized**: `SigmaPAS.Supermartingale` compiles with zero `sorry`s (full build 7248 jobs, exit 0). What the closure required, in the event:

- The tail-sum process $Z_t$ defined explicitly from the summable δ sequence.
- The one-step supermartingale inequality via `condExp_add`/`condExp_const`, lifted to all i ≤ j by the tower property; Doob convergence applied to −Z via `Submartingale.ae_tendsto_limitProcess`.
- $\mathbb{E}[V_t] \to 0$ from the drift recursion (ε/2 plus geometric-tail argument), then Fatou (`lintegral_liminf_le'`) to pin the a.s. limit at 0.
- One honest statement repair surfaced by formalization: the theorem carries an explicit `Integrable (V t)` hypothesis. The pen-and-paper proof had assumed $\mathbb{E}[V_t] < \infty$ without stating it.

## 6. What Would Make This a Real Contribution

For the Σ-PAS framework to be a real contribution to the field, the following would need to happen. Each is concrete and falsifiable.

1. **Implement the framework.** Module 1 of the Lean 4 formalization is real; Module 3 needs closure. **[Superseded — Module 3 was closed on 2026-10-19; see the Status note in this item.]** A working implementation in some target language (Rust, OCaml, or Haskell) would be a deliverable. **Status: done in Python (`experiments/`); Lean Modules 1–3 all machine-checked with zero `sorry`s (2026-10-19), and Paper IV's Arrow argument formalized at its discrete endpoint as `SigmaPAS.Arrow` (zero `sorry`s; axioms are Lean's standard three — `lean/axioms.txt`).**

2. **Run Protocol 1.** Long-horizon self-modification stability. A successful experiment with results reported in a venue where they can be replicated would be a real contribution. **Status: done (Part VII §VII.2).**

3. **Run Protocol 3.** Identity preservation comparison (Exact Gate vs. tolerance gate). This is the cleanest empirical test of the framework's central new claim. **Status: done with 50 seeds and formal hypothesis tests (Part VII §VII.4); all comparisons p < 0.001 (by-construction separability; see the VII.4 caveat).**

4. **Compare empirically to existing frameworks.** Run the same experiments with MAREF, PRIS, SAHOO, Gödel agents. Report results in a uniform format. **Status: partial. As of v1.2.0 the comparison runs reimplementations of the MAREF/SAHOO/Gödel concepts built from the published descriptions — the published implementations themselves are unavailable (MAREF: no code published; SAHOO: code link dead; Gödel Agent: a framework, not a gate), so a comparison against the actual published systems remains impossible for now and the reimplementation results must not be cited as the published systems' behavior. PRIS could not be reimplemented: no public source describing it could be located.**

5. **Identify what survives testing.** Some predictions will fail. The framework's contribution is what survives. **Status: one over-prediction identified and corrected (homogeneous = trivial M_E in Protocol 2 was the experimenter's overreach, not the framework's). The three central predictions are consistent with the experimental results on the simulated primitives (Exact Gate $D_I \approx 0$, composition bound $D_I \leq n \cdot \varepsilon$, non-trivial M_E under diversity). The framework is not validated by these results against a real cognitive system.**

Without real-system deployment, this is still a research program in some sense. With it, the polyethical manifold construction in particular could become a real contribution to AI alignment theory, by providing a formal answer to the value-loading problem that other frameworks sidestep.

## 7. Limitations of This Assessment

This assessment was written by the same author as the four papers being assessed. It is therefore subject to the usual self-assessment biases (over-rating novelty, under-rating what is standard). Independent assessment would be more credible.

The "what is genuinely new" classification is the most subjective part. The value-loading Arrow-style impossibility is the strongest candidate for novelty — the reduction (Paper IV Remark 3.0) is Arrow-style with two gaps left to close, and we do not know of prior work applying it to AI alignment. The exact-preservation identity distinction is more of a clarification than a new result, but the engineering consequences (the binding role of the Exact Invariant Gate vs. the pre-filter) are new and empirically meaningful.

The "what is standard machinery" classification is more confident. Lyapunov stability, Banach contraction, stochastic approximation, tolerance spaces, quotient spaces by pseudo-metrics — these are textbook. The applications to Σ-PAS are novel in framing; the underlying mathematics is not.

The "what was claim without evidence" classification has been partially updated. The implementation in `experiments/` is no longer a sketch; it is a working simulation that *is consistent with* the framework's predictions on the simulated primitives. The cognitive-Git thesis is consistent with the simulation (the strict-equality gate produces $D_I = 0$ by construction), but this is a check of the implementation, not an empirical validation of the thesis against a real cognitive system. What remains unvalidated: that the framework's primitives (the 5-dim invariant vector, the alignment score, the polyethical manifold construction) correspond to anything in a real cognitive system.

## 8. Conclusion

The Σ-PAS framework makes one genuinely novel contribution (the value-loading Arrow-style impossibility applied to AI alignment), one precise formalization (the exact-preservation identity class), one composition theorem ($\mathcal{T}_I$ closure under composition), and a unification claim (the four papers together provide a stable substrate for ethical alignment under verified self-modification). The rest is standard machinery applied in a specific way.

The path to making this a real contribution to the field has been substantially followed: implement (done), run the experimental protocols (done for Protocols 1, 2, 3), compare to existing work (partial — via reimplementations of the MAREF/SAHOO/Gödel concepts rather than the published systems, whose code is unavailable), and identify what survives (one over-prediction corrected; three central predictions consistent with the data on simulated primitives). What remains is real-system deployment and — if the authors' code ever becomes available — a comparison against the actual published implementations.

The framework's contribution is measured by what it predicts and what the predictions reveal. The three central predictions survive empirical testing with statistical significance. The framework's contribution to AI alignment is real: it provides a formal, falsifiable specification of the value-loading problem and a mathematical object (the polyethical manifold) that is consistent with the structural axioms any reasonable normative grounding should satisfy.

The honest summary: the Σ-PAS framework is well-specified and contains one genuinely novel result (the value-loading Arrow theorem). It has been implemented in simulation and the simulated primitives behave consistently with the math. **Updated 2026-10-19/20:** the supermartingale step in Paper I's main convergence theorem is now machine-checked (Lemma 7.1, zero `sorry`s); Paper IV's Arrow argument is formalized at its discrete endpoint (`SigmaPAS.Arrow`: finite voters, exactly 3 alternatives, choice function — Remark 3.0's continuous-domain gaps are narrowed by `tietze_realize` but not closed); and the placeholder MAREF/SAHOO/Gödel gates have been replaced with reimplementations built from the published descriptions (Protocol 1 at 10k steps: acceptance 17.2%/17.4%/41.3%; final D_I — Exact 0.0000, MAREF-style 0.0000, SAHOO-style 0.0004, Gödel-style 1.1565). Two of those rows carry the real information: SAHOO-style preserves identity nearly exactly without strict equality, and Gödel-style drifts about like No Verification despite thousands of self-modifications. The MAREF-style row is uninformative: a step-level check shows its decisions are identical to the Exact gate's on this mutation model, because its Lyapunov condition rejects every changed proposal outright. An adversarial mutation protocol found moderate manifold fragility (greedy flips ≤1.67× random at small budgets, saturating by 10 mutations); the gate-bypass test remains open. What remains open is the largest item: the framework has **not** been validated against a real cognitive system, and Protocol 2 still awaits real human stakeholder data (materials complete). The path to a real contribution is now a single step: real-system deployment. The framework will be measured by what it predicts and what the predictions reveal.

**Update 2026-10-23 (v1.2.3):** the gate-bypass test referred to above has been run (Protocol 4, §VII.11). No bypass was found for the MAREF-style gate; the SAHOO-style gate's regression ratchet pinned drift at zero in every seed (the predicted lateral-movement blindness was not observed in this reconstruction); the Gödel-style gate was bypassed completely, its self-modification rule proving unstable under large-step proposal traffic (ablation-corrected attribution: the flood, not crafted bait, inflates its threshold). What remains open is unchanged: real-system deployment and Protocol 2 human data.

---

*Continued in Part VII (Implementation and Experimental Validation).*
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
# Part VIII — Appendices

This part contains the notation index, the consolidated bibliography, and the errata log for the compendium.

## Appendix A — Notation Index

| Symbol | Meaning | First use |
|---|---|---|
| $\mathbb{N}$ | Natural numbers $\{0, 1, 2, \dots\}$ | Paper I §1 |
| $\mathbb{R}$ | Real numbers | Paper I §1 |
| $\mathbb{R}^d$ | $d$-dimensional Euclidean space | Paper I §1 |
| $\mathbb{P}$ | Probability on the filtered space | Paper I §1 |
| $\mathbb{E}$ | Expectation on the filtered space | Paper I §1 |
| $\mathcal{F}_t$ | Filtration at time $t$ | Paper I §1 |
| $\Omega$ | Sample space of the filtered probability space | Paper I §1 |
| $\|\cdot\|$ | Euclidean norm | Paper I §1 |
| $\langle \cdot, \cdot \rangle$ | Euclidean inner product | Paper I §1 |
| $X_t$ | Cognitive state at time $t$ | Paper I §2.1 |
| $\mathcal{X}$ | Cognitive state space | Paper I §2.1 |
| $M_t$ | Memory component of $X_t$ | Paper I §2.1 |
| $R_t$ | Reasoning component of $X_t$ | Paper I §2.1 |
| $P_t$ | Phenomenological component of $X_t$ | Paper I §2.1 |
| $E_t$ | Ethical state component of $X_t$ | Paper I §2.1 |
| $\mathcal{E}$ | Ethical state space | Paper I §2.1 |
| $E^*$ | Ideal ethical attractor | Paper I §2.1 |
| $S_t$ | Phase Alignment Score at time $t$ ($S_t = \cos\theta_t$; Paper I Definition 2.2) | Paper I §2.2 |
| $V(S_t)$ or $V_t$ | Alignment energy $(1 - S_t)^2$ | Paper I §2.3 |
| $\mathcal{M}$, $R$, $P$, $E$ | Memory, reasoning, phenomenological, ethical spaces | Paper I §2.1 |
| $F$ | Cognitive transition function | Paper I §2.4 |
| $\xi_t$ | Bounded noise at time $t$ | Paper I §2.4 |
| $\sigma$ | Noise bound $\|\xi_t\| \leq \sigma$ | Paper I §2.4 |
| $\psi_t$ | Phenomenological state at time $t$ | Paper I §3.1 |
| $\mathcal{P}$ | Phenomenological state space | Paper I §3.1 |
| $d_\mathcal{P}$ | Phenomenological metric | Paper I §3.1 |
| $\Phi$ | ERPS operator | Paper I §3.2 |
| $k$ | ERPS contraction constant | Paper I §3.2 |
| $\psi^*$ | ERPS fixed point | Paper I §3.2 |
| $\varepsilon_\psi$ | ERPS emergence tolerance | Paper I §3.3 |
| $\tau$ | ERPS emergence alignment threshold | Paper I §3.3 |
| $U_t$ | InfiniGen evolution operator at time $t$ | Paper I §4.1 |
| $\mathcal{V}$ | Composite verifier | Paper I §4.2 |
| $\mathcal{V}_i$ | Individual verifier in the composite (Lean, Z3, Coq, Isabelle) | Paper I §4.2 |
| $\delta_U(t)$ | Per-step alignment inflation | Paper I §4.3 |
| $\alpha$ | Foster–Lyapunov contraction rate | Paper I §6 |
| $\beta$ | Foster–Lyapunov additive constant | Paper I §6 |
| $A_t$ | Architectural state at time $t$ | Paper II §2.1 |
| $\mathcal{A}$ | Architectural state space | Paper II §2.1 |
| $T$ | Architectural transformation | Paper II §3.1 |
| $D_M, D_R, D_C, D_H$ | Component phenomenological distances | Paper II §4.1 |
| $\alpha, \beta, \gamma, \delta$ | Weights for phenomenological distance | Paper II §4.2 |
| $D_\psi$ | Phenomenological distance | Paper II §4.2 |
| $\varepsilon_t$ | Per-step phenomenological tolerance | Paper II §6.1 |
| $\mathcal{I}(\psi_0, \varepsilon_\psi)$ | Recursive identity manifold | Paper II §5.1 |
| $D_P$ | Phenomenological distance (Paper III notation) | Paper III §6 |
| $\mathbf{I}(X)$ | Identity invariant vector of $X$ | Paper III §4 |
| $I_R, I_M, I_P, I_E, I_C$ | Components of the identity invariant vector | Paper III §4 |
| $d_k$ | Component metric on $I_k$ | Paper III §5 |
| $w_k$ | Component weight in $D_I$ | Paper III §5 |
| $D_I$ | Identity distance | Paper III §5 |
| $\varepsilon_I$ | Identity threshold | Paper III §5.2 |
| $\sim_I$ | Strict identity equivalence | Paper III §3.1 |
| $\approx_I$ | Identity tolerance relation | Paper III §3.2 |
| $[X]$ | Identity class of $X$ | Paper III §3.3 |
| $\mathcal{T}_I$ | Identity-preserving set | Paper III §9.1 |
| $\pi_E$ | Projection onto ethical component | Paper IV §4 |
| $V_{\text{ethics}}$ | Ethics potential | Paper IV §4.1 |
| $\phi$ | Utility aggregator (increasing concave) | Paper IV §4.1 |
| $\mathbf{v}$ | Stakeholder profile $(v_1, \dots, v_n)$ | Paper IV §2.3 |
| $v_s$ | Stakeholder $s$ value function | Paper IV §2.3 |
| $\alpha$ (Paper IV) | Priority vector | Paper IV §4.1 |
| $\mathcal{M}_E$ | Polyethical manifold | Paper IV §4.2 |
| $\tau$ (Paper IV) | Polyethical threshold | Paper IV §4.2 |
| $V_{\text{mem}}$ | Membership energy | Paper IV §5 |
| $R$ | Reflection operator | Paper IV §7.1 |
| $S^{\text{mem}}_t$ | Membership indicator | Paper IV §4.3 |
| $\mathcal{P}_{\text{closed}}(\mathcal{E})$ | Non-empty closed subsets of $\mathcal{E}$ | Paper IV §2.4 |
| $\mathcal{P}$ (Paper IV) | Normative grounding procedure | Paper IV §2.4 |
| (A1)–(A4) | Normative grounding axioms | Paper IV §2.5 |
| (F1)–(F5) | Falsifiability conditions for polyethical manifold | Paper IV §8 |

---

## Appendix B — Consolidated Bibliography

1. Arrow, K. J. (1951, 2nd ed. 1963). *Social Choice and Individual Values.* Wiley. (Paper IV §3.)
2. Banach, S. (1922). *Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales.* Fundamenta Mathematicae 3. (Paper I §3.)
3. Borkar, V. S. (2008). *Stochastic Approximation: A Dynamical Systems Viewpoint.* Cambridge University Press.
4. Borkar, V. S., & Meyn, S. P. (2000). *The ODE Method for Convergence of Stochastic Approximation and Reinforcement Learning.* SIAM Journal on Control and Optimization 38(2). https://faculty.eng.ufl.edu/meyn/wp-content/uploads/sites/671/archive/spm_files/Papers_pdf/ode.pdf (Paper I §7.)
5. Bostick, D. (2024–2025). *The Phase Alignment Score (PAS_s) and related CODES framework papers.* PhilArchive. https://philarchive.org/archive/BOSTPA-8 (Paper I.)
6. Doob, J. L. (1953). *Stochastic Processes.* Wiley. (Supermartingale convergence; Module 3 of the Lean 4 formalization.)
7. Fisk, D. L. (1965). *A Quasimartingale Convergence Theorem.* Journal of Mathematics and Mechanics 15(1). (Supermartingale convergence background; Paper I §7.)
8. Harsanyi, J. C. (1955). *Cardinal Welfare, Individualistic Ethics, and Interpersonal Comparisons of Utility.* Journal of Political Economy 63(4). (Paper IV §3 discussion.)
9. Hofstadter, D. R. (1979). *Gödel, Escher, Bach: An Eternal Golden Braid.* Basic Books.
10. Hofstadter, D. R. (2007). *I Am a Strange Loop.* Basic Books. (Background on self-reference.)
11. Khalil, H. K. (2002). *Nonlinear Systems.* 3rd ed., Prentice Hall. (Lyapunov stability reference.)
12. LaSalle, J. P. (1976). *The Stability of Dynamical Systems.* SIAM. (LaSalle invariance principle.)
13. Nguyen, Q. D. T., Nguyen, D. A., Nguyen, H. H., & Maguluri, S. T. (2026). *Almost Sure Convergence of Stochastic Approximation: An Interplay of Noise and Step Size.* arXiv:2602.10580. https://arxiv.org/abs/2602.10580
14. Poincaré, H. (1902). *La Science et l'Hypothèse.* (Origin of approximate-equality intuition; see also Zeeman 1962.)
15. Rawls, J. (1971). *A Theory of Justice.* Harvard University Press. (§9, reflective equilibrium; Paper IV §7.)
16. Robbins, H., & Monro, S. (1951). *A Stochastic Approximation Method.* Annals of Mathematical Statistics 22(3).
17. Sard, A. (1942). *The Measure of the Critical Values of Differentiable Maps.* Bulletin of the American Mathematical Society 48(12). (Paper IV §6, Theorem IV-B.)
18. Schmidhuber, J. (1987). *Evolutionary Principles in Self-Referential Learning.* (Gödel-machine antecedents.)
19. Sen, A. K. (1970). *The Impossibility of a Paretian Liberal.* Journal of Political Economy 78(1). (Paper IV §3.)
20. Smyth, M. B. (1986). *Power domains and predicate transformers.* (Topological tolerance space reference.)
21. Tarski, A. (1955). *A Lattice-Theoretical Fixpoint Theorem and Its Applications.* Pacific Journal of Mathematics 5(2). (Paper IV §7.)
22. Vidyasagar, M. (2022). *Convergence of Stochastic Approximation via Martingale and Converse Lyapunov Methods.* arXiv:2205.01303. https://ar5iv.labs.arxiv.org/html/2205.01303
23. Zeeman, E. C. (1962). *The topology of the brain and visual perception.* Topology of 3-Manifolds and Related Topics. (Tolerance-relation origin; Paper II §5.)
24. Groves, D. R. (2025). *TR-001: Formal Modeling and Prevention of Recursive Collapse in AI Architectures (MRCL).* Or4cl3 AI Solutions, internal technical report. (Reference for MRCL controller of §9; Σ-Matrix connection.)
25. Groves, D. R. (2025). *SECA v1.1: Sigma-Matrix Epinoetic Cognitive Architecture — Expanded Specification.* Or4cl3 AI Solutions, living design document.
26. Groves, D. R. (2025). *HQCI-QSCE Technical Paper.* Or4cl3 AI Solutions. (Substrate for closed-loop execution; Paper I §9.)
27. Groves, D. R. (2025). *NO3SYS Architecture Specification.* Or4cl3 AI Solutions.
28. Groves, D. R. (2025). *KAIROSYN: A Recursive Multimodal Architecture for Epinoetic Artificial Consciousness.* Or4cl3 AI Solutions. (Syntheon Core / recursion lattice; Paper I §9.)
29. Groves, D. R. (2025). *InfiniGen: Unleashing Intelligent Metaprogramming for Self-Evolving Software.* Or4cl3 AI Solutions, Autonomous R&D Division. (Paper I §4.)
30. Groves, D. R. (2026). *The Σ-PAS Formal Framework: Stability, Continuity, Identity, and Polyethical Manifolds in Self-Modifying Cognitive Systems — A Four-Paper Series with Experimental Validation, Lean 4 Formalization, and Critical Self-Assessment.* Or4cl3 AI Solutions. (This compendium.)

**External framework references** (used in the position paper for comparison):

- **MAREF**: "A Multi-Agent Recursive Evolution Framework" (maref-org/maref on GitHub). The verification and stability claims attributed in the comparison table are as described in project materials and have not been independently verified.
- **SAHOO**: arXiv:2603.06333 (Goal Drift Index framework).
- **Gödel agent**: ruvnet gist (Coq/Lean/Z3 proof search; public gist, not independently verified).
- **Darwin Godel Machine**: arXiv:2505.22954.
- **AgentAssert**: agentassert.com (Drift Bounds Theorem).
- **Autogenesis / AGP**: arXiv:2604.15034 (RSPL/SEPL typed operator algebra).

*Note (2026-10-16; updated 2026-10-20): PRIS ("Provably Recursive Improvement System," previously cited via Zenodo 2024) and ABS-DIAL (previously cited via Academia.edu) are omitted from this bibliography: no stable public source could be verified for either. Rechecked 2026-10-20 — still no locatable public record for either name. Both remain in the position paper's comparison table as literature-review entries, where their Source cells are now marked **Unverifiable** in place; no claim in this compendium rests on either.*

---

## Appendix C — Errata and Revision History

This appendix logs every known error in the framework, the correction, and where the corrected version appears in the compendium.

### Erratum 1: Lemma 7.1 auxiliary process construction (Paper I §7)

**Original (incorrect) construction.** The earlier version of Paper I defined

$$Z_t = a_t V(S_t) + b_t, \quad a_{t+1} = \frac{a_t}{1-\alpha}, \quad b_{t+1} = \frac{b_t + \beta}{1-\alpha},$$

and claimed $\mathbb{E}[Z_{t+1} \mid \mathcal{F}_t] \leq Z_t$. The construction is broken: with the given $b_{t+1}$ recurrence, $b_t$ is *increasing* (not decreasing as the paper claimed), and the supermartingale property does not hold. A direct computation:

$$\mathbb{E}[Z_{t+1} \mid \mathcal{F}_t] - Z_t = a_{t+1}\beta + b_{t+1} - b_t = 2 a_{t+1}\beta + \frac{\alpha b_t}{1-\alpha} \geq 0,$$

which is the wrong sign. The auxiliary process is a *sub*martingale, not a supermartingale.

**Second construction (incorrect, 2026-10-16 finding).** The rescaled process $W_t = V(S_t)/(1-\alpha)^t$ with compensated process $M_t = W_t - \sum_{k=0}^{t-1} \beta/(1-\alpha)^{k+1}$ claimed $\sum_{k=0}^{\infty} \beta/(1-\alpha)^{k+1} = \beta/\alpha < \infty$, hence that $N_t = M_t + \beta/\alpha$ is a non-negative supermartingale. Both claims are false: the series *diverges* (ratio $1/(1-\alpha) > 1$), so $N_t$ is not bounded below. Moreover the *conclusion* $V_t \to 0$ a.s. is false under a constant-$\beta$ drift — the deterministic process $V_{t+1} = (1-\alpha)V_t + \beta$ satisfies the drift with equality and converges to $\beta/\alpha \neq 0$.

**Corrected construction (2026-10-16).** The drift hypothesis is now $\mathbb{E}[V(S_{t+1}) \mid \mathcal{F}_t] \leq (1-\alpha)V(S_t) + \delta_t$ with $\sum_{t \geq 0}\delta_t < \infty$ (a strictly stronger hypothesis than constant $\beta$; Paper IV already used this form). The proof uses the tail-sum supermartingale $Z_t = V(S_t) + \sum_{k=t}^{\infty}\delta_k$: $(Z_t)$ is a non-negative supermartingale, so $Z_t \to Z_\infty$ a.s.; $V(S_t) = Z_t - \sum_{k=t}^{\infty}\delta_k \to Z_\infty$ a.s. since the tail sum vanishes; and $\mathbb{E}[V(S_t)] \to 0$ plus Fatou's lemma gives $Z_\infty = 0$ a.s.

**Where the correction appears.** Paper I §7.1 (corrected proof and statement), Paper I Erratum, Part V §V.3 (Lean 4 sketch with `sorry` updated to the tail-sum plan), Position paper §2.2 and §5.5.

### Erratum 2: Protocol 2 homogeneous prediction (Position paper)

**Original (incorrect) prediction.** The position paper predicted that homogeneous stakeholders would produce a *trivial* polyethical manifold (empty or full) for all thresholds.

**Correction.** In the simulated setting, the homogeneous condition (5 utilitarian stakeholders) produces a non-trivial manifold for several thresholds, because the utilitarian value function is non-constant over $\{0, 1\}^4$. The framework's Theorem IV-B is about *diverse* stakeholders only and does not predict otherwise. The experimental over-prediction that homogeneous gives trivial M_E was the experimenter's, not the framework's.

The correct distinction is in *structure* (diverse gives 6 distinct |M_E| values across the sweep, homogeneous gives 4) and in *smoothness* (diverse is smooth, homogeneous is stair-step), not in triviality. The diverse condition produces *richer* manifolds.

**Where the correction appears.** Position paper §2.3, §4 Protocol 2, Part VII §VII.3, Paper IV §12.

### Erratum 3: Lemma 7.1 a.s. limit value (Paper I §7) — superseded

**Original (incorrect) claim.** $V(S_t) \to \beta/\alpha$ a.s.

**Status (2026-10-16).** This erratum is superseded by the Erratum 1 correction above. The constant-$\beta$ drift hypothesis itself was replaced by a summable perturbation $(\delta_t)$, under which *both* the a.s. limit and the $L^1$ limit of $V(S_t)$ are $0$ (Lemma 7.1). The $\beta/\alpha$ scale was the correct steady-state scale *under the old, constant-$\beta$ hypothesis* — which is precisely why the old "corrected" claim $V_t \to 0$ a.s. under constant $\beta$ was false.

**Where the correction appears.** Paper I §7.1 (corrected statement), Theorem 6.1 statement, Part V §V.3 (Lean 4 sketch).

### Erratum 4: Lean 4 Module 3 "no sorry" claim (Position paper, Lean 4 file)

**Original (incorrect) claim.** Earlier drafts of the Lean 4 file claimed "no sorry, no native_decide" for Module 3.

**Correction.** Module 3 (`SigmaPAS.Supermartingale`) is a sketch with `sorry`. The Foster–Lyapunov a.s. convergence requires the explicit tail-sum supermartingale construction (60-80 lines of Lean). Module 1 (`SigmaPAS.Framework`) is written without `sorry` (build pending — no `lake build` log in this bundle). Module 2 (`SigmaPAS.Decay`) is conditional on the installed Mathlib revision (the p-series lemma name depends on the version).

**Status (2026-10-20).** Superseded: the tail-sum construction was carried out on 2026-10-19. Module 3 is now fully proved (zero `sorry`), Modules 1–2 are machine-checked, and this bundle ships the build log (`lean/build-log.txt`) and the `#print axioms` output (`lean/axioms.txt`). Current status: Part V and the Part VIII changelog (1.2.0 entry). This erratum is retained as the historical record of the earlier incorrect claim.

**Where the correction appears.** Lean 4 file (`final_turn_002.md`), Part V §V.1–V.3, Position paper §2.3.

### Erratum 5: Front-matter overclaims (Compendium v1.0)

**Original (overclaimed) language.** The compendium's front matter and position paper said things like "the math is correct," "the framework is no longer a research program; it is a contribution," and "the experimental validation confirms the framework's central claims with statistical significance."

**Correction.** These claims are not what the position paper actually says. The position paper's own honest summary (§8) acknowledges that the supermartingale step is unverified, that the experiments use synthetic primitives, and that the framework is a research contribution rather than a finished research paper. The language has been corrected throughout the compendium to match the position paper's own assessment.

Specifically:
- "The math is correct" → "The math is *believed* correct, with the supermartingale step in Paper I §7.1 (Lemma 7.1) currently unverified."
- "Machine-checked support for parts of Paper I and Paper III" → "A Lean 4 formalization (build pending) of the framework type definitions, the equivalence relation, the exact-invariance gate, the single-step unfolding, the sequential induction, and the composition closure — i.e., the *Paper III* machinery, plus the p-series summability behind Paper I's Assumption 4.3. Paper I's main convergence theorem (Theorem 6.1) is not formalized to closure."
- "Confirms the framework's central claims" → "Is consistent with the framework's internal predictions" (the experiments validate the math, not the framework against a real system).
- "The framework is no longer a research program; it is a contribution" → "The framework is a research contribution — one novel theorem, one precise formalization, and an experimental characterization of its simulated primitives that is consistent with the math."

**Status (2026-10-20).** Two of the replacement wordings above concern formalization status and have themselves been superseded: Lemma 7.1 was machine-checked on 2026-10-19, so "currently unverified" (first bullet) and "not formalized to closure" (second bullet) no longer describe the present state — see Part V for the current status. The remaining replacement wordings stand. This erratum is retained as the historical record.

These corrections were made in response to a reviewer who identified the inconsistencies between the front matter and the position paper.

**Where the correction appears.** Front matter, all four papers' empirical-validation sections, Part VI (position paper) abstract and §8, Part VII "Confirmed" section, README.

### Erratum 6: ExactInvariantGate used `np.allclose` default `rtol=1e-5` (implementation, Compendium v1.0)

**Original (incorrect) implementation.** `sigma_pas_core.py:componentwise_equal` used `np.allclose(self.components, other.components, atol=1e-9)` and accepted the default `rtol=1e-5`. For components near 0.5, the per-component tolerance was `max(rtol*|b|, atol) = 5×10⁻⁶`, and the per-step L¹ tolerance was ~2.5×10⁻⁵. The earlier-reported D_I mean of 8.3×10⁻⁷ (max 1.09×10⁻⁵) was the gate's own tolerance leaking through, not float64 noise (which is ~10⁻¹⁶).

**Correction.** `sigma_pas_core.py` now uses `np.array_equal` (strict equality) by default, with `atol=0.0, rtol=0.0`. Re-run Protocol 3 high-resolution: Exact Gate produces D_I = 0 exactly across all 50 seeds × 10,000 steps. The strict-equality result is a by-construction property of the gate, not an empirical validation.

**Where the correction appears.** `experiments/sigma_pas_core.py` (lines 59-69, with new docstring explaining the rtol issue); Part VII §VII.4 (note on the Exact Gate result); Errata log (this entry).

### Revision history

| Date | Version | Change |
|---|---|---|
| 2025-Q4 | 0.1 | Initial drafts of Papers I–III from placeholder docx |
| 2025-Q4 | 0.2 | Paper IV added; Lean 4 sketch attempted |
| 2026-08 | 0.3 | Position paper written; "no sorry" claim made for Lean 4 |
| 2026-09 | 0.4 | Empirical validation started; over-claims identified |
| 2026-10 | 0.5 | Lean 4 Module 3 honestly marked as sketch; position paper updated |
| 2026-10 | 1.0 | **This compendium.** Lemma 7.1 construction corrected; experimental results integrated; cross-references added; notation index; consolidated bibliography. |
| 2026-10-16 | 1.0 (rev.) | **Fix program applied.** Lemma 7.1 drift changed to summable $\delta_t$ with tail-sum supermartingale proof (the constant-$\beta$ "corrected" proof was itself broken); Paper IV: Arrow-style softening + Remark 3.0, IV-B proof replaced, IV-C demoted to remark, IV-C′ given regularity hypotheses, IV-A conclusion corrected to energy-convergence; citations fixed (Nguyen et al.; PRIS/ABS-DIAL dropped as unverifiable); $p$-value by-construction caveats carried through; experiment scripts made path-portable. |
| 2026-10-19/20 | 1.2.0 | **Formalization closure + gate reimplementations.** (a) Lemma 7.1 tail-sum proof **fully formalized** in Lean 4 — `SigmaPAS.Supermartingale` zero `sorry`s; the statement carries an explicit `Integrable (V t)` hypothesis the paper had assumed. Modules 1–2 repaired and machine-checked; full build 7248 jobs, exit 0. Buildable Lean project now ships in `lean/`. (b) Paper IV's Arrow argument formalized at its discrete endpoint as `SigmaPAS.Arrow` (584 lines, zero `sorry`s). Earlier errata entries describing Module 3 as a sketch and the build as pending are superseded by this entry and retained as the historical record. (c) Placeholder MAREF/SAHOO/Gödel gates replaced with reimplementations built from the published descriptions (authors' code unavailable: MAREF none published, SAHOO link dead, Gödel Agent a framework not a gate); Protocol 1 re-run against them (acceptance 17.2%/17.4%/41.3% at 10k steps; SAHOO-style final D_I 0.0004 vs Exact 0.0000; Gödel-style 1.1565) plus a 10-seed robustness run. (d) Adversarial mutation protocol added and run (manifold fragility: greedy ≤1.67× random at 5 flips, saturating by 10). (e) Protocol 2 real-stakeholder materials completed (16 scenarios, questionnaire, consent, CSV adapter; runner tested on synthetic data; human data collection still outstanding). Remaining open items: real-system deployment; Protocol 2 human data; the gate-bypass adversarial test. |
| 2026-10-20 | 1.2.1 | **Corrections revision** (review pass against shipped code/results; no results changed, claims aligned to them). (a) Gates renamed "MAREF-style (reimplemented)" etc. throughout — they are reimplementations, not the published systems. (b) MAREF-style gate shown **behaviorally identical to the Exact gate** under Protocol 1's mutation model (step-level check: decisions agree 2000/2000 × 4 seeds; the Lyapunov condition alone rejects all changed proposals, ΔV ≤ 0 failing 1,656/1,656); its comparison row is now documented as uninformative, distinguishing experiment identified but not run. (c) Arrow claim scoped: `SigmaPAS.Arrow` formalizes the **discrete endpoint** (finite voters, exactly 3 alternatives, choice function); Remark 3.0's continuous-domain/welfare gaps narrowed by `tietze_realize` but **not closed** — the reduction remains pen-and-paper (Part V note 5). "Zero axioms" phrasing corrected; actual `#print axioms` output shipped in `lean/axioms.txt`, full build log in `lean/build-log.txt`. (d) Adversarial protocol scoped as a Paper IV manifold-fragility check; the gate-bypass test (change the invariant while passing a verifier) is explicitly **still open**. (e) PRIS and ABS-DIAL comparison-table rows marked **Unverifiable** in place (no public source located; rechecked 2026-10-20); no claim rests on either. (f) "Validation closure" wording withdrawn — Protocol 2 human data and real-system deployment remain open. |
| 2026-10-20 | 1.2.2 | **Stale-status corrections** (review of the v1.2.1 package against the shipped build; no results changed). (a) Front-matter reading guide updated: the Lean formalization is machine-checked (it previously said the build had "not yet run" and called Module 3 a `sorry` sketch, contradicting the same file's own status note). (b) Paper I validation note updated: Lemma 7.1 is machine-checked (previously "unverified"). (c) Part VII findings note updated: Module 1 machine-checked (previously "build not yet run"). (d) Errata 4 and 5 gained superseding status notes — their correction texts described the pre-2026-10-19 state in present tense; the errata themselves are retained as the historical record. (e) `experiments/protocol4-gate-bypass-DESIGN.md` included — it was present in the working copy but missing from the v1.2.1 delivery zip. |
| 2026-10-23 | 1.2.3 | **Protocol 4 gate-bypass red team implemented and run** — the open item carried since v1.2.0. White-box attacker, K=64 ranked candidates/step, N=10,000, seeds 0–9, against the Exact and Tolerance controls and the three reimplemented gates; §VII.11 added; run files shipped in `experiments/` (`redteam_operators.py`, `run_protocol_4.py`, `run_opC_ablation.py`, `results_protocol_4.json`, `results_opC_ablation.json`, `protocol4_trajectories.png`). Headlines: Exact control bypass rate 0.0000 in all runs (harness check). MAREF-style (reimplemented): no bypass found under any operator (cross-check: random-proposal acceptance 0.1694 equals the no-op probability 0.7⁵). SAHOO-style (reimplemented): occasional changed steps admitted (max 0.337) but cumulative D_I ≤ 10⁻⁵ and sphere-walk displacement 0 in every seed — the best-distance regression ratchet pins the state; the predicted lateral blindness was **not** observed in this reconstruction. Gödel-style (reimplemented): bypassed completely (boil-the-frog bypass rate 1.0000; cumulative D_I 1.43 by step 100 via the permissive warm-up); its self-modified threshold is unstable under large-step proposal traffic — an ablation (phase-2 flood, no bait phase) reproduced the inflation (threshold → ≈2.0, bypass rate 1.0000 in all seeds), so the threshold-poisoning attribution is **corrected**: the update rule, not crafted bait, is the vulnerability. Remaining open items unchanged: Protocol 2 human data; real-system deployment. |
| 2026-10-23 | 1.2.4 | **Corrections revision** (author's review of v1.2.3 against his v1.2.1 flags; no results changed). (a) §VII.11 wording made precise: the Gödel-style boil-the-frog figure 1.43 is the mean cumulative D_I **at the step-100 sample**, not the endpoint — the trajectory declines as it saturates, ending at a final mean of 1.16; both values are in `results_protocol_4.json` as shipped. (b) `lean/build-log.txt` replaced: the file shipped through v1.2.3 was a 46-line excerpt; it is now the **complete verbose output** of a clean `lake build` of this package's `lean/` source (2026-10-23; 7,248 jobs itemized, exit 0; SigmaPAS modules compiled from clean — 5 Built, 0 Replayed — with Mathlib served from the Lake cache at the pinned revision). The package's dated "7,248 jobs" status claims were re-verified against this run and stand unchanged. (c) `lean/AxiomsCheck.lean` now ships — the file whose `#print axioms` output is recorded in `lean/axioms.txt`. The original had not been retained, so it was reconstructed exactly from the specification in `axioms.txt` and re-run against the clean build on 2026-10-23: output identical (all three theorems → [propext, Classical.choice, Quot.sound]). (d) The `import Mathlib.Basic.Real.Basic` in `SigmaPAS/Framework.lean` (line 25) verified against the pinned Mathlib revision 807d3836b165983210ee2ecf3cd28f239436949c: the module exists at that revision (`Mathlib/Basic/Real/Basic.lean`, the module-system-era real-numbers file); `Mathlib.Data.Real.Basic` also exists in the same revision. No change needed. (e) §VI item 1: the original clause "Module 3 needs closure" gained a superseding marker — Module 3 was closed 2026-10-19, as the item's own Status note already recorded. (f) Front matter corrected on ERPS: it described the two-constant ERPS module as still carrying three packaging `sorry`s; the module was closed 2026-10-21 (zero `sorry`s) and wired into the main project's build 2026-10-22; it remains outside this bundle. |
| 2026-10-23 | 1.2.5 | **Corrections revision** (author's review of v1.2.4; no results changed). (a) The ERPS status is now stated consistently everywhere it appears. The README status list and §V item 3 still said the two-constant ERPS module is "not closed (three packaging `sorry`s)" / "remains derived-but-not-compiled," contradicting the corrected front matter; both now state that the module is **not shipped in this bundle**, was closed in the main project on 2026-10-21 (zero `sorry`s, compiling; wired into the main build 2026-10-22), and that this status rests on the main project's record and **cannot be verified from this package**. The same caveat now sits next to the claim in the README's v1.2.4 note. (b) The scope of the §VII.11 "1.43" correction (v1.2.4, item (a)) is stated explicitly: it applies to §VII.11 and to the standalone Protocol 4 results report delivered with the run (`Gate-Bypass-Red-Team-Results.md`, which is not part of this bundle). This bundle's earlier results writeups (`experiments/results_report.md`, `experiments/integrated_results.md`) predate Protocol 4 and never contained the figure. |

---

*End of compendium.*
