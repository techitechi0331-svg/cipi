# CIPI Review Brief

<!-- cipi-review-brief:v1 -->

- Job: `VOCAL-ONE-AUTOMIX-001`
- Run: `gha-47135024345-1`
- Brief revision: **1**
- Triage: `VOCAL-ONE-AUTOMIX-001:gha-47135024345-1:triage-v1`
- Route: **CONTINUE_RESEARCH**
- Candidate class: **RESEARCH_MORE**
- Existing confirmed review: none
- Automatic final decision: **false**

## Research question

Can bounded feature-driven gain and compression improve synthetic vocal level stability compared with a fixed manual baseline without clipping?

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
- `checks.finite`: True
- `checks.mean_level_error_improvement`: True
- `checks.no_case_regression`: True
- `checks.peak_safety`: True
- `evidence_boundary`: SYNTHETIC_REFERENCE_ONLY
- `lane`: automix
- `raw_audio_persisted`: False
- `rows[0].baseline_error_db`: 13.051499783199056
- `rows[0].candidate_error_db`: 1.0514997831990627
- `rows[0].candidate_peak`: 0.09952676738423563
- `rows[0].f0`: 110
- `rows[0].finite`: True
- `rows[0].gain_db`: 12
- `rows[0].input_amplitude`: 0.025
- `rows[0].rate`: 44100
- `rows[1].baseline_error_db`: 0.35080225314661817
- `rows[1].candidate_error_db`: 0.0
- `rows[1].candidate_peak`: 0.11233494774818154
- `rows[1].f0`: 110
- `rows[1].finite`: True
- `rows[1].gain_db`: -0.5733249643126861
- `rows[1].input_amplitude`: 0.12
- `rows[1].rate`: 44100
- `rows[2].baseline_error_db`: 5.363760082634126
- `rows[2].candidate_error_db`: 0.5405898239805325
- `rows[2].candidate_peak`: 0.12559428970691044
- `rows[2].f0`: 110
- `rows[2].finite`: True
- `rows[2].gain_db`: -12

## Knowledge candidate

Can bounded feature-driven gain and compression improve synthetic vocal level stability compared with a fixed manual baseline without clipping?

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
