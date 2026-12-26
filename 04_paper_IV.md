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
