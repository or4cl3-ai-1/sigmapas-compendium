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
