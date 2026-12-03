# CIPI Review Brief

<!-- cipi-review-brief:v1 -->

- Job: `VOCAL-ONE-REAL-VOCAL-001`
- Run: `gha-47140035533-1`
- Brief revision: **1**
- Triage: `VOCAL-ONE-REAL-VOCAL-001:gha-47140035533-1:triage-v1`
- Route: **CONTINUE_RESEARCH**
- Candidate class: **RESEARCH_MORE**
- Existing confirmed review: none
- Automatic final decision: **false**

## Research question

Does the frozen reference auto gain improve objective sustained-vowel level error on a small licensed real-vocal cohort without peak regression?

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
- `attribution`: VocalSet v1.2, Julia Wilkins, Prem Seetharaman, Alison Wahl, Bryan Pardo; CC BY 4.0, https://doi.org/10.5281/zenodo.1442513 ; https://creativecommons.org/licenses/by/4.0/ ; subset mirror mblackman/vocalset-vowel-voicebanks; decoded, cropped and gain-processed for research, derived metrics only.
- `checks.complete_matrix`: True
- `checks.coverage`: True
- `checks.finite`: True
- `checks.mean_level_error_improvement`: True
- `checks.no_case_regression`: True
- `checks.peak_safety`: True
- `evidence_boundary`: REAL_VOCAL_SUSTAINED_VOWEL_OBJECTIVE_ONLY
- `lane`: real_vocal
- `no_training_or_parameter_selection`: True
- `raw_audio_persisted`: False
- `rows[0].baseline_error_db`: 20.43402963861208
- `rows[0].candidate_error_db`: 8.434029638612085
- `rows[0].candidate_peak`: 0.10873593678142701
- `rows[0].clip`: f1_long_straight_a.wav
- `rows[0].finite`: True
- `rows[0].gain_db`: 12
- `rows[0].sample_count`: 132300
- `rows[0].sample_rate`: 44100
- `rows[0].sha256`: e1ff90d89de7e30a4dd717dd642173e57b083832f38e74eb8033d349c02bc340
- `rows[0].singer`: f1
- `rows[1].baseline_error_db`: 20.51586131916082
- `rows[1].candidate_error_db`: 8.515861319160823
- `rows[1].candidate_peak`: 0.09840906010386131
- `rows[1].clip`: f1_long_straight_i.wav
- `rows[1].finite`: True
- `rows[1].gain_db`: 12
- `rows[1].sample_count`: 132300
- `rows[1].sample_rate`: 44100
- `rows[1].sha256`: 27b9cdb2cc4996f13d46b4d611d7b5c73de1e613b75ea7bb02c7f870769dd40f

## Knowledge candidate

Does the frozen reference auto gain improve objective sustained-vowel level error on a small licensed real-vocal cohort without peak regression?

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
