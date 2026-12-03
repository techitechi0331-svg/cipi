# CIPI Review Brief

<!-- cipi-review-brief:v1 -->

- Job: `VOCAL-ONE-GRAPH-001`
- Run: `gha-47136139889-1`
- Brief revision: **1**
- Triage: `VOCAL-ONE-GRAPH-001:gha-47136139889-1:triage-v1`
- Route: **CONTINUE_RESEARCH**
- Candidate class: **RESEARCH_MORE**
- Existing confirmed review: none
- Automatic final decision: **false**

## Research question

Does explicit delay compensation recover sample alignment of a parallel path, including variable callback sizes and reset?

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
- `checks.block_invariance`: True
- `checks.complete_matrix`: True
- `checks.negative_control`: True
- `checks.null_error`: True
- `checks.reset`: True
- `evidence_boundary`: SYNTHETIC_REFERENCE_ONLY
- `lane`: graph
- `raw_audio_persisted`: False
- `rows[0].baseline_error`: 0.4316081985301404
- `rows[0].block`: 16
- `rows[0].block_invariant`: True
- `rows[0].delay_samples`: 1
- `rows[0].null_error`: 0.0
- `rows[0].rate`: 44100
- `rows[0].reset`: True
- `rows[1].baseline_error`: 0.4316081985301404
- `rows[1].block`: 64
- `rows[1].block_invariant`: True
- `rows[1].delay_samples`: 1
- `rows[1].null_error`: 0.0
- `rows[1].rate`: 44100
- `rows[1].reset`: True
- `rows[2].baseline_error`: 0.4316081985301404
- `rows[2].block`: 257
- `rows[2].block_invariant`: True
- `rows[2].delay_samples`: 1
- `rows[2].null_error`: 0.0
- `rows[2].rate`: 44100
- `rows[2].reset`: True
- `rows[3].baseline_error`: 0.4316081985301404

## Knowledge candidate

Does explicit delay compensation recover sample alignment of a parallel path, including variable callback sizes and reset?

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
