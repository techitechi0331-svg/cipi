# CIPI Review Brief

<!-- cipi-review-brief:v1 -->

- Job: `VOCAL-ONE-CPU-001`
- Run: `gha-47136231025-1`
- Brief revision: **1**
- Triage: `VOCAL-ONE-CPU-001:gha-47136231025-1:triage-v1`
- Route: **CONTINUE_RESEARCH**
- Candidate class: **RESEARCH_MORE**
- Existing confirmed review: none
- Automatic final decision: **false**

## Research question

What is the measured reference implementation cost and callback timing across sample-rate/block-size configurations?

## Hypothesis

The reference candidate will satisfy all predeclared checks within this bounded pilot.

## Gate result

- Acceptance met: **true**
- Rejection triggered: **false**

### Acceptance criteria

- All named executable checks pass; reference experiment only.

### Rejection criteria

- Any named executable check fails; preserve negative evidence.

## Bounded metric snapshot

- `actual_product_dsp_executed`: False
- `actual_vst3_tested`: False
- `checks.complete_matrix`: True
- `checks.finite_audio`: True
- `checks.finite_timing`: True
- `checks.sample_count`: True
- `evidence_boundary`: REFERENCE_PYTHON_TIMING_ONLY
- `lane`: cpu
- `raw_audio_persisted`: False
- `rows[0].baseline.max_ns`: 1563
- `rows[0].baseline.p50_ns`: 260
- `rows[0].baseline.p95_ns`: 711
- `rows[0].block`: 16
- `rows[0].callback_budget_ns`: 362811.79138321994
- `rows[0].candidate.max_ns`: 16050
- `rows[0].candidate.p50_ns`: 13665
- `rows[0].candidate.p95_ns`: 14898
- `rows[0].rate`: 44100
- `rows[0].reference_p95_fraction`: 0.0410626125
- `rows[0].samples`: 16
- `rows[1].baseline.max_ns`: 22031
- `rows[1].baseline.p50_ns`: 361
- `rows[1].baseline.p95_ns`: 1062
- `rows[1].block`: 64
- `rows[1].callback_budget_ns`: 1451247.1655328798
- `rows[1].candidate.max_ns`: 63218
- `rows[1].candidate.p50_ns`: 52127
- `rows[1].candidate.p95_ns`: 53150
- `rows[1].rate`: 44100
- `rows[1].reference_p95_fraction`: 0.036623671875
- `rows[1].samples`: 64
- `rows[2].baseline.max_ns`: 942

## Knowledge candidate

What is the measured reference implementation cost and callback timing across sample-rate/block-size configurations?

## Reusable findings already retained

- none recorded

## Human-only gates

- none

## Allowed review actions

ITERATE, ARCHIVE

## Final precision checklist

- [ ] Evidence integrity and source-run provenance are intact.
- [ ] Acceptance/rejection criteria were declared before interpreting the result.
- [ ] Negative or contradictory evidence has not been omitted.
- [ ] The proposed decision stays inside the measured scope.
- [ ] Reusable findings are separated from product-specific calibration.
- [ ] Human-only listening/Cubase/host gates remain open unless explicitly completed.
- [ ] No product release claim is inferred from a research knowledge decision.

The brief accelerates review only. It does not decide PROMOTE, ARCHIVE or REJECT, does not close listening/Cubase gates, and does not approve product release.
