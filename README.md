# Σ-PAS Formal Framework — Compendium v1.2.5

**Stability, Continuity, Identity, and Polyethical Manifolds in Self-Modifying Cognitive Systems**

Author: Dustin R. Groves — Founder & Chief Architect, Or4cl3 AI Solutions
Date: October 2026 · This version: 2026-10-23 (v1.2.5 corrections revision)

## Publication note (2026-12-26)

This package is published publicly as the canonical Compendium v1.2.5.
Two packaging items were closed at publication (open item O14); no
results or text changed:

- **`SigmaPAS-Compendium-v1.2.5.pdf`** — the designated canonical PDF,
  rendered 2026-12-26 from `MASTER.md`, which remains the editable
  source of truth.
- **`FILE_MANIFEST.md`** — SHA-256 checksum and size for every file in
  the package, including the canonical PDF (the manifest itself is the
  one file not listed, since a file cannot contain its own checksum).

The `lean/` sources bundled here are the October 2026 four-module
surface this compendium describes. The current expanded proof surface —
adding the ERPS module and deterministic convergence, rebuilt and
axiom-checked 2026-12-26 — is published at
[github.com/or4cl3-ai-1/sigmapas-lean](https://github.com/or4cl3-ai-1/sigmapas-lean).

## What's new in v1.2.5 (corrections, 2026-10-23)

Two consistency fixes from the author's v1.2.4 review. No results changed:

- Every ERPS status line now agrees: the module is not shipped in this
  bundle; it was closed in the main project on 2026-10-21 — a status that
  rests on the main project's record and cannot be verified from the
  package. The README status list and §V item 3 previously still said
  "not closed."
- The scope of the v1.2.4 §VII.11 "1.43" correction is now stated in the
  changelog: §VII.11 and the standalone Protocol 4 results report (not in
  this bundle). The bundle's older results writeups never contained the
  figure.

## What's new in v1.2.4 (corrections, 2026-10-23)

A review pass against the author's v1.2.1 flags. No results changed:

- §VII.11's Gödel-style figure is now stated precisely: 1.43 is the mean
  cumulative D_I at the step-100 sample; the final mean is 1.16.
- `lean/build-log.txt` is now the complete verbose output of a clean build
  (7,248 jobs itemized, exit 0; SigmaPAS modules compiled from clean),
  replacing a 46-line excerpt. The package's "7,248 jobs" claims were
  re-verified against this run and stand.
- `lean/AxiomsCheck.lean` ships — reconstructed from the specification in
  `axioms.txt` (the original had not been retained) and re-verified: its
  output reproduces `axioms.txt` exactly.
- `import Mathlib.Basic.Real.Basic` confirmed present in the pinned Mathlib
  revision (807d3836…) — no change needed; see the Part VIII changelog.
- §VI item 1's "Module 3 needs closure" clause gained a superseding marker,
  and the front matter's ERPS note (three packaging `sorry`s) was corrected
  — that module closed on 2026-10-21. (The ERPS module is not shipped in
  this bundle; its status is per the main project's record and cannot be
  checked from the package.)

## What's new in v1.2.3 (Protocol 4 results, 2026-10-23)

The gate-bypass test — open since v1.0 — has been implemented and run
(Protocol 4, §VII.11):

- A white-box red team (three operators, up to 64 ranked candidate mutations
  per step, N = 10,000, seeds 0–9) attacked the Exact and Tolerance controls
  and the three reimplemented gates. Control check: the Exact gate's bypass
  rate is 0.0000 in every run.
- MAREF-style (reimplemented): no bypass found under any operator.
  SAHOO-style (reimplemented): occasional changed steps admitted, but
  cumulative drift ≤ 10⁻⁵ and sphere-walk displacement zero in every seed —
  the best-distance regression ratchet pins the state; the predicted lateral
  blindness was not observed in this reconstruction.
- Gödel-style (reimplemented): bypassed completely. The threshold-poisoning
  attribution is corrected by an ablation run: the criterion inflation is
  driven by large-step proposal traffic itself, not by crafted bait — the
  gate's self-modification rule is the vulnerability.
- New files: `experiments/redteam_operators.py`, `run_protocol_4.py`,
  `run_opC_ablation.py`, `results_protocol_4.json`,
  `results_opC_ablation.json`, `protocol4_trajectories.png`.
- The two "gate-bypass test remains open" status lines (status list below;
  §VI honest summary) gained dated updates. Remaining open items unchanged:
  Protocol 2 human data; real-system deployment.

## What's new in v1.2.2 (corrections, 2026-10-20)

A verification pass over the v1.2.1 package found four places where the text
still described the pre-formalization state. No results changed; the wording
now matches the shipped build:

- The front-matter reading guide said the Lean build had "not yet run" and
  called Module 3 a `sorry` sketch — contradicting the same file's own
  status note. It now states the machine-checked status.
- A Paper I note called the supermartingale step "unverified," and a Part VII
  note said Module 1's build had "not yet run." Both now state the verified
  status (2026-10-19).
- Errata 4 and 5 (Part VIII) gained superseding status notes: their
  correction texts described the old state in present tense. The errata
  themselves are retained as the historical record.
- The package also gains `experiments/protocol4-gate-bypass-DESIGN.md`
  (design only, not implemented), which was present in the working copy
  but missing from the v1.2.1 delivery zip.

## What's new in v1.2.1 (corrections, 2026-10-20)

A review pass against the shipped code and results found overstatements in
v1.2.0's wording. The results themselves are unchanged; the claims now match
them:

- The gates are named **"MAREF-style (reimplemented)"** etc. throughout —
  they are reimplementations from published descriptions, not the published
  systems (whose code is unavailable).
- The reimplemented MAREF-style gate is **behaviorally identical to the Exact
  gate** under Protocol 1's mutation model (step-level check included), so
  its comparison row is uninformative; SAHOO-style and Gödel-style are the
  informative rows.
- The Arrow formalization is described as what it is: the **discrete
  endpoint** of Paper IV's argument (finite voters, 3 alternatives), not a
  closure of Remark 3.0's continuous-domain gaps.
- The adversarial protocol is scoped as a **manifold-fragility check**; the
  gate-bypass test has since been run (Protocol 4, §VII.11; v1.2.3).
- `lean/` now includes the **build log** and **`#print axioms` output**, so
  the machine-checked status can be inspected without rebuilding.

## What's new in v1.2.0

- **Lemma 7.1 is machine-checked.** The tail-sum supermartingale proof is fully
  formalized in Lean 4 (`SigmaPAS.Supermartingale`, zero `sorry`s). The full
  buildable Lean project ships in `lean/` — `lake build` passes: 7248 jobs,
  exit 0 (log in `lean/build-log.txt`).
- **Paper IV's Arrow argument: discrete endpoint formalized**
  (`SigmaPAS.Arrow`, 584 lines, zero `sorry`s; axioms are Lean's standard
  three — see `lean/axioms.txt`).
- **Gate reimplementations.** The placeholder MAREF/SAHOO/Gödel gates were
  replaced with reimplementations built from the published descriptions
  (`experiments/real_gates.py`), and Protocol 1 was re-run against them,
  including a 10-seed robustness run.
- **Adversarial mutation protocol** added and run (manifold fragility:
  moderate).
- **Protocol 2 real-stakeholder materials** complete (scenarios, questionnaire,
  consent, CSV adapter; human data collection still outstanding).

## Contents

```
sigmapas-compendium-v1.2.5/
├── README.md                            (this file)
├── MASTER.md                            Full unified compendium
├── 00_front_matter.md                   Title, abstract, ToC, citation
├── 01_paper_I.md                        Paper I: Σ-PAS Stability
├── 02_paper_II.md                       Paper II: Phenomenological Continuity
├── 03_paper_III.md                      Paper III: Recursive Identity Invariance
├── 04_paper_IV.md                       Paper IV: Polyethical Manifold
├── 05_lean.md                           Lean 4 formalization (verified status)
├── 06_position.md                       Critical self-assessment
├── 07_experiments.md                    Implementation & experimental results
├── 08_appendices.md                     Notation, bibliography, errata, changelog
├── lean/                                Buildable Lean 4 project (verified)
│   ├── SigmaPAS/Framework.lean          Paper III machinery
│   ├── SigmaPAS/Decay.lean              Summability (Paper I Assumption 4.3)
│   ├── SigmaPAS/Supermartingale.lean    Lemma 7.1 — full proof, zero sorry
│   ├── SigmaPAS/Arrow.lean              Paper IV: Arrow, discrete endpoint
│   ├── build-log.txt                    lake build log — full verbose output (7248 jobs, exit 0)
│   ├── axioms.txt                       #print axioms output for key theorems
│   └── AxiomsCheck.lean                 #print axioms source (v1.2.4)
└── experiments/                         Reproducible code and raw data
    ├── sigma_pas_core.py                Core implementation (285 lines)
    ├── real_gates.py                    MAREF/SAHOO/Gödel reimplementations
    ├── redteam_operators.py             Protocol 4 red-team operators (v1.2.3)
    ├── run_protocol_4.py                Protocol 4: gate-bypass red team (v1.2.3)
    ├── run_opC_ablation.py              Protocol 4 ablation: flood, no bait (v1.2.3)
    ├── protocol4-gate-bypass-DESIGN.md  Protocol 4 design + honest limits
    ├── protocol4_trajectories.png       Protocol 4 drift trajectories (v1.2.3)
    ├── run_protocol_1.py                Protocol 1: 8-gate comparison (v1.0)
    ├── run_protocol_1_real.py           Protocol 1, reimplemented gates (v1.2.0)
    ├── run_protocol_1_real_multiseed.py Multi-seed robustness (v1.2.0)
    ├── adversarial_mutation.py          Adversarial mutation protocol
    ├── run_protocol_2.py                Protocol 2: polyethical manifold
    ├── run_protocol_2_real.py           Protocol 2 with real stakeholders
    ├── protocol2-stakeholder-materials/ Scenarios, questionnaire, consent, adapter
    ├── run_protocol_3.py                Protocol 3 (20 seeds)
    ├── run_protocol_3_highres.py        Protocol 3 (50 seeds + t-tests)
    ├── results_*.json                   Raw results (v1.0 and v1.2.0 runs)
    ├── results_report.md                Earlier results writeup
    ├── protocol_2_report.md             Protocol 2 detailed report
    └── integrated_results.md            Integrated experiments paper
```

## Reading order

1. **`MASTER.md`** — start here. The full compendium in one file.
2. **Papers I → II → III → IV** — the central argument in theorem order.
3. **`05_lean.md`** — formalization status (all modules machine-checked;
   buildable source in `lean/`).
4. **`06_position.md`** — honest assessment of what is new vs. standard.
5. **`07_experiments.md`** — empirical results with statistical analysis,
   including the real-gate comparison (§VII.8) and adversarial protocol (§VII.9).
6. **`08_appendices.md`** — notation, bibliography, errata log, changelog.

## Reproducing the experiments

```bash
cd experiments/
python3 run_protocol_1.py                  # v1.0 placeholder-gate comparison
python3 run_protocol_1_real.py             # v1.2.0 real-gate comparison (10k steps)
python3 run_protocol_1_real_multiseed.py   # 10 seeds × 2k steps robustness
python3 adversarial_mutation.py            # adversarial vs random flips
python3 run_protocol_2.py
python3 run_protocol_3_highres.py
```

Dependencies: Python 3, NumPy, matplotlib (no scipy required).

## Verifying the Lean proofs

```bash
cd lean/
lake exe cache get && lake build   # do NOT run `lake update` — it drifts the pinned Mathlib rev
```

Toolchain `leanprover/lean4:v4.36.0-rc1` (via elan). Expected: build completes,
7248 jobs, zero errors, zero `sorry` warnings.

## Citation

Groves, D. R. (2026). *The Σ-PAS Formal Framework: Stability, Continuity, Identity, and Polyethical Manifolds in Self-Modifying Cognitive Systems — A Four-Paper Series with Experimental Validation, Lean 4 Formalization, and Critical Self-Assessment.* Or4cl3 AI Solutions.

## Known limitations

- **The experiments are consistent with the framework's internal predictions;
  they are not a validation of the framework against reality.** Synthetic
  Gaussian mutations and synthetic stakeholder value functions. The 50-seed
  Protocol 3 high-resolution run produces the by-construction result that the
  strict-equality Exact Gate produces $D_I = 0$ and the Tolerance Gates produce
  $D_I > 0$. The "p < 0.001" is a property of these by-construction different
  rules, not an empirical fact about the framework.
- **The gates are our reimplementations of the published concepts, not the
  authors' code.** MAREF published no code; SAHOO's code link is dead; Gödel
  Agent is a full framework, not a gate. Each gate implements the mechanisms
  its paper describes (see `experiments/real-gates-README.md`).
- **Protocol 2 has no human data yet.** Materials and the real-data runner are
  complete and tested on synthetic CSVs; recruitment is the author's part.
- **The two-constant ERPS Lean module is not part of this compendium's
  verified claims, and is not shipped in this bundle.** It was closed in
  the main project on 2026-10-21 (zero `sorry`s, compiling; wired into
  the main project's build on 2026-10-22). That status rests on the main
  project's record; it cannot be verified from this package's contents.
- **Real-system deployment has not happened.** This is the one remaining item
  on the validation roadmap; everything else on it is done.
- **Paper IV's title is "An Impossibility Theorem and a Plumbing for the
  Value-Loading Problem."** An earlier draft titled "A Formal Solution to the
  Normative Grounding Problem" overclaimed against the paper's own §9.
- **The ExactInvariantGate uses strict equality.** An earlier version used
  `np.allclose` with default `rtol=1e-5`, which leaked a per-component
  tolerance of ~5×10⁻⁶. See Erratum 6 in `08_appendices.md`.

## Revision history

- **1.0 (2026-10)** — first compendium. Lemma 7.1 construction corrected;
  experimental results integrated.
- **1.0 rev. (2026-10-16)** — fix program: Lemma 7.1 proof corrected to the
  summable-δ tail-sum argument (the constant-β "corrected" proof was itself
  broken); Paper IV repairs; citations corrected (Nguyen et al.); p-value
  caveats carried through; scripts made path-portable.
- **1.2.0 (2026-10-19/20)** — Lemma 7.1 formalized; Arrow argument formalized
  (discrete endpoint); gates reimplemented and Protocol 1 re-run; adversarial
  protocol run; Protocol 2 stakeholder materials completed.
  Full detail in `08_appendices.md` (changelog).
- **1.2.5 (2026-10-23)** — corrections revision (see "What's new in v1.2.5"
  above): ERPS status aligned everywhere it appears, with the
  not-in-this-bundle caveat next to the claim; scope of the §VII.11
  "1.43" correction stated in the changelog. No results changed.
- **1.2.4 (2026-10-23)** — corrections revision (see "What's new in v1.2.4"
  above): §VII.11 trajectory figure stated precisely; full clean-build log
  replaces the excerpt; AxiomsCheck.lean shipped and re-verified; Mathlib
  import path confirmed at the pinned revision; two stale status lines
  (§VI item 1, front-matter ERPS note) corrected. No results changed.
- **1.2.3 (2026-10-23)** — Protocol 4 gate-bypass red team implemented and
  run (see "What's new in v1.2.3" above): Exact control clean, MAREF-style
  no bypass found, SAHOO-style drift pinned by its regression ratchet,
  Gödel-style criterion unstable under large-step traffic (ablation-
  corrected attribution); §VII.11 added. Remaining open items unchanged.
- **1.2.2 (2026-10-20)** — stale-status corrections (see "What's new in v1.2.2"
  above): front-matter reading guide, Paper I and Part VII notes aligned to
  the machine-checked status; Errata 4–5 gained superseding status notes;
  Protocol 4 gate-bypass design doc (present in the working copy, missing
  from the v1.2.1 zip) now included. No results changed.
- **1.2.1 (2026-10-20)** — corrections revision (see "What's new in v1.2.1"
  above): gate naming, MAREF-identical-to-Exact finding documented, Arrow
  claim scoped to the discrete endpoint, adversarial protocol scoped,
  build log + axioms output added. No results changed.

**Version note.** An earlier delivery zip was named `v1_2_0` while its
contents were v1.0 — a pipeline artifact. This package's name and contents
agree: both are v1.2.5.

## License

Text, figures, and data: CC BY 4.0. Code (`experiments/`, `lean/`): MIT.
See [`LICENSE.md`](LICENSE.md). (Licensing set at public release,
2026-12-26; earlier private copies were marked internal use.)
