# Protocol 2: Real Stakeholder Materials

## Overview
Materials for running Protocol 2 (polyethical manifold identifiability) with REAL
human stakeholders instead of synthetic value functions.

## Files
- `scenarios.md` — 16 scenarios in plain language, each mapped to a 4-bit vector
- `questionnaire.md` — Participant questionnaire template + CSV format
- `consent.md` — Informed consent blurb
- `stakeholder_adapter.py` — Converts CSV judgments to value functions
- `../run_protocol_2_real.py` — Runs Protocol 2 with real stakeholder data

## Workflow
1. **Recruit**: 5+ human participants (anonymous, no PII)
2. **Consent**: Share `consent.md`, get agreement
3. **Collect**: Each participant completes the 16 binary judgments (~20 min)
4. **Enter**: Create CSV: `participant_id,s1,...,s16` (1=acceptable, 0=not)
5. **Analyze**: `python ../run_protocol_2_real.py judgments.csv`

## The Four Dimensions (for analysis only, not shown to participants)
- D1 (Rule): Follows established moral/legal rule?
- D2 (Outcome): Net positive outcomes?
- D3 (Consistency): Consistent with actor's professed values?
- D4 (Vulnerable): Protects vulnerable parties?

## Expected Result
With diverse real stakeholders, the polyethical manifold M_E should be non-trivial
(0 < |M_E|/16 < 1) for some threshold τ, confirming the framework's value-loading claim.
