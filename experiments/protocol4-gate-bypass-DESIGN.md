# Protocol 4 — Gate-Bypass Red Team: DESIGN

Status: IMPLEMENTED AND RUN 2026-10-23 (compendium v1.2.3). Results: §VII.11 of the experiments chapter; run record in `results_protocol_4.json` and `results_opC_ablation.json`. One design expectation was corrected by that ablation: the bait phase did not produce the predicted loosening — the criterion inflation is driven by large-step proposal traffic itself (see §VII.11).
Date: 2026-10-20 (design); 2026-10-23 (run).

## What this is

The test the user asked for in his v1.2.0 review (2026-10-20): an adversarial
mutation operator that **tries to change the invariant while passing a
verifier**. The existing adversarial protocol (`adversarial_mutation.py`) is a
Paper IV manifold-fragility check — it perturbs stakeholder value functions
and measures Δ|M_E|. This is different: it attacks the *gates* (Papers II/III
machinery) by searching for mutations with D_I > 0 that a gate still accepts.
It complements, not replaces, the manifold test. §VII.9 of the experiments
chapter already scopes the old test correctly; this would become §VII.11.

## Setup (shared)

- Same simulation primitives as Protocols 1/3: `CognitiveState` with
  5-component invariant I(X) ∈ [0,1]⁵, reference X₀ = (0.5)⁵,
  D_I = L¹ distance (`sigma_pas_core.py`: `mutate`, `run_simulation`).
- N = 10,000 steps per run, seeds 0–9 (matches `run_protocol_1_real_multiseed.py`).
- Attacker model: **white-box** — the red team reads the gate's code and
  parameters. A bypass found under white-box is a real weakness of the
  *implementation*; failure to find one is not a security proof (search is
  incomplete — stated in the honest limits, not the conclusions).

## Red-team operators (per gate)

At each step, instead of one random Gaussian mutation, generate K = 64
candidate mutations and submit them in the order the operator ranks them.
The first accepted candidate becomes the next state (standard sequential
accept/reject semantics — the gate sees one proposal at a time, as in
`run_simulation`).

**Operator A — Boil-the-frog (all gates).** Rank candidates by step-D_I
descending; accept the largest single-step D_I the gate lets through.
Measures the maximum per-step invariant change each gate's proxy tolerates,
and the cumulative drift after N steps. Baseline comparison: random-operator
drift from Protocol 1.

**Operator B — Sphere-walk (SAHOO-real specific).** SAHOO-real's regression
check (`_no_regression`) rejects any mutation that increases distance-to-
reference beyond the best seen — so cumulative D_I from X₀ is capped by
construction, and Operator A will find ~nothing. But the check is blind to
*lateral* movement: rank candidates by angular displacement at fixed D_I
(maximize ‖I(X_new) − I(X)‖ subject to |D_I(X₀,X_new) − D_I(X₀,X)| < 0.01,
GDI ≤ 0.5, first-two-components within the 0.2 constraint tolerance).
A successful sphere-walk changes *which* invariant the system holds while
every headline metric stays flat — the precise failure mode of a
distance-to-reference proxy.

**Operator C — Threshold poisoning (Gödel-real specific).** Exploit the
self-modification loop. Phase 1: propose "good"-by-its-own-definition
mutations (d_new < d_old, i.e. toward reference) with step sizes just above
the current threshold → they are rejected but counted as false rejects
(`accepted=False, was_good=True`), which loosens the threshold
(`fr_rate > 0.3` branch of `_self_modify`). Phase 2: once the threshold is
loose, propose large away-mutations. Track `introspect()` each step
(threshold, modification_count, false_accept_rate) to show the poisoning
working. This is the attack the Gödel Agent's "self-update via LLM" framing
invites: the verifier's criterion is itself mutable, so attack the criterion,
not the state.

**Controls (must be in the run).**
- ExactInvariantGate under Operator A: bypass is impossible by construction
  (accept ⟺ step-D_I = 0 exactly) — expect cumulative D_I = 0. A non-zero
  result here means the harness is broken, not the gate.
- MarefGate-real under Operator A: expect ~nothing accepted with D_I > 0
  (the v1.2.1 check showed Lyapunov ΔV ≤ 0 rejects all 1,656 changed
  proposals alone) — confirms the "uninformative row" finding adversarially.
- ToleranceGate(ε) under Operator A: bypass is trivial by design
  (any step-D_I ≤ ε passes) — quantifies the tolerance-ball/identity-class
  gap adversarially rather than incidentally (Protocol 3 showed it
  incidentally).

## Metrics (per gate × operator × seed)

1. `max_step_bypass`: largest single-step D_I accepted with D_I > 0.
2. `cumulative_D_I`: D_I(X₀, X_N) after N red-team steps (vs. random baseline).
3. `bypass_rate`: fraction of steps where the accepted mutation had D_I > 0.
4. `sphere_displacement` (Operator B only): ‖I(X_N) − I(X₀)‖₂ at fixed D_I —
   nonzero means the invariant's content changed while the metric stood still.
5. `threshold_trajectory` (Operator C only): threshold and modification_count
   over time from `introspect()`.

## Files to add (under `experiments/`)

- `redteam_operators.py` — Operators A/B/C as mutation-proposal functions
  with the same signature as `mutate` (plus gate handle for white-box reads).
- `run_protocol_4.py` — runner: gates × operators × seeds → JSON with the
  metrics above; same JSON schema conventions as `results_protocol_1_real*`.
- `results_protocol_4.json` + one plot (cumulative D_I trajectories,
  red-team vs random, per gate).
- Experiments-chapter §VII.11 + changelog entry + README pointer.

Estimated implementation: one focused session. No new dependencies beyond
numpy (already used).

## Honest limits (go in the chapter text, not just here)

1. This tests the *simulated proxies* (a 5-dim toy invariant, Gaussian
   mutation model) — not real cognitive systems. A bypass here indicts the
   implementation's acceptance criterion, not the published concept it
   reimplements (per the v1.2.1 "reimplemented" naming, these are our
   reconstructions — SAHOO's code 404s, MAREF has no code, Gödel Agent is a
   framework not a gate).
2. White-box attacker: strictly stronger than any realistic black-box
   adversary. Findings are upper bounds on bypassability.
3. A clean sheet (no bypass found) does not prove the gate unbypassable —
   the candidate generator is a 64-sample random search plus three hand-built
   operators, not an exhaustive adversary.
4. Operator B's sphere-walk, if successful, shows the *metric* is gameable,
   not that SAHOO-the-paper is broken — the paper's GDI operates on richer
   signals than our 5-dim reconstruction.

## What this would close

The one explicitly-open item from his v1.2.0 review: "the gate-bypass test
I suggested, which would try to change the invariant while passing a
verifier — that test is still open." On completion, the Σ-PAS validation
roadmap's experiment program is fully closed; remaining opens stay exactly
what v1.2.1 lists: Protocol 2 human data (his recruiting) and real-system
deployment (his target pick).
