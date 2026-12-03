# CIPI Review Brief

<!-- cipi-review-brief:v1 -->

- Job: `VOCAL-ONE-CONTROL-INTERACTION-001`
- Run: `gha-47134866424-1`
- Brief revision: **1**
- Triage: `VOCAL-ONE-CONTROL-INTERACTION-001:gha-47134866424-1:triage-v1`
- Route: **CONTINUE_RESEARCH**
- Candidate class: **RESEARCH_MORE**
- Existing confirmed review: none
- Automatic final decision: **false**

## Research question

Can a compressor-aware rider target improve body-level tracking without extra safety regressions versus an independent rider in a synthetic cascade?

## Hypothesis

Compensating the static compressor curve improves active body tracking under matched gain and slew constraints.

## Gate result

- Acceptance met: **true**
- Rejection triggered: **false**

### Acceptance criteria

- Complete 15-case/tick matrix.
- Mean body MAE improves by at least 0.25 dB.
- No case body MAE regression greater than 0.5 dB.
- Every candidate output peak at or below -6 dB.
- Slew at most 24 dB/s and zero gain motion in silence.

### Rejection criteria

- Any acceptance check fails or numerical safety fails.

## Bounded metric snapshot

- `actual_product_dsp_executed`: False
- `boundary`: SYNTHETIC_DB_ENVELOPE_ONLY
- `checks.all_peaks_below_minus_6_db`: True
- `checks.complete_matrix`: True
- `checks.mean_body_mae_improvement_at_least_0_25_db`: True
- `checks.no_case_body_mae_regression_over_0_5_db`: True
- `checks.slew_and_silence_guard`: True
- `host_or_cpu_measured`: False
- `real_audio_measured`: False
- `rows[0].baseline.body_mae_db`: 1.7276698582888184
- `rows[0].baseline.max_gain_slew_db_per_second`: 23.761592031893695
- `rows[0].baseline.peak_output_db`: -19.33400425858914
- `rows[0].baseline.silence_gain_motion_db`: 0.0
- `rows[0].candidate.body_mae_db`: 0.575696672450893
- `rows[0].candidate.max_gain_slew_db_per_second`: 24.00000000000002
- `rows[0].candidate.peak_output_db`: -18.001306755048834
- `rows[0].candidate.silence_gain_motion_db`: 0.0
- `rows[0].case`: constant
- `rows[0].mae_improvement_db`: 1.1519731858379254
- `rows[0].tick_ms`: 5.0
- `rows[1].baseline.body_mae_db`: 1.7219266844771146
- `rows[1].baseline.max_gain_slew_db_per_second`: 23.526336508606093
- `rows[1].baseline.peak_output_db`: -19.33400425858914
- `rows[1].baseline.silence_gain_motion_db`: 0.0
- `rows[1].candidate.body_mae_db`: 0.5682727995561625
- `rows[1].candidate.max_gain_slew_db_per_second`: 24.00000000000002
- `rows[1].candidate.peak_output_db`: -18.00130666676346
- `rows[1].candidate.silence_gain_motion_db`: 0.0
- `rows[1].case`: constant
- `rows[1].mae_improvement_db`: 1.153653884920952
- `rows[1].tick_ms`: 10.0
- `rows[2].baseline.body_mae_db`: 1.710566909715777

## Knowledge candidate

Compressor-aware rider target may qualify for deeper evaluation if all predeclared synthetic control gates pass.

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
