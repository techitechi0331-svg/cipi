# CIPI Review Brief

<!-- cipi-review-brief:v1 -->

- Job: `VOCAL-ONE-EQ-ORDER-001`
- Run: `gha-47134971498-1`
- Brief revision: **1**
- Triage: `VOCAL-ONE-EQ-ORDER-001:gha-47134971498-1:triage-v1`
- Route: **CONTINUE_RESEARCH**
- Candidate class: **RESEARCH_MORE**
- Existing confirmed review: none
- Automatic final decision: **false**

## Research question

Does source-informed corrective EQ before compression reduce injected rumble and compressor disturbance versus compression-first?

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
- `checks.body_preservation`: True
- `checks.complete_matrix`: True
- `checks.finite`: True
- `checks.no_peak_regression`: True
- `checks.rumble_attenuation`: True
- `evidence_boundary`: SYNTHETIC_REFERENCE_ONLY
- `lane`: eq_order
- `raw_audio_persisted`: False
- `rows[0].baseline_body_error_db`: 0.0
- `rows[0].baseline_peak`: 0.09898276118280198
- `rows[0].candidate_body_error_db`: 0.0
- `rows[0].candidate_peak`: 0.09898276118280198
- `rows[0].candidate_rumble_db`: -240.0
- `rows[0].finite`: True
- `rows[0].input_rumble_db`: -240.0
- `rows[0].rate`: 44100
- `rows[0].rumble_input`: 0.0
- `rows[1].baseline_body_error_db`: 1.4028833533266152
- `rows[1].baseline_peak`: 0.11786191551469534
- `rows[1].candidate_body_error_db`: 3.552713678800501e-15
- `rows[1].candidate_peak`: 0.11916506518815521
- `rows[1].candidate_rumble_db`: -31.54665694818874
- `rows[1].finite`: True
- `rows[1].input_rumble_db`: -21.938200260161125
- `rows[1].rate`: 44100
- `rows[1].rumble_input`: 0.08
- `rows[2].baseline_body_error_db`: 5.489272533787588
- `rows[2].baseline_peak`: 0.15088540077499774
- `rows[2].candidate_body_error_db`: 1.235855199399154
- `rows[2].candidate_peak`: 0.17134680523265058

## Knowledge candidate

Does source-informed corrective EQ before compression reduce injected rumble and compressor disturbance versus compression-first?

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
