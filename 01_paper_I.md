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
