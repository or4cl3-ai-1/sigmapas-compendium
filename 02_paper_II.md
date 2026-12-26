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
