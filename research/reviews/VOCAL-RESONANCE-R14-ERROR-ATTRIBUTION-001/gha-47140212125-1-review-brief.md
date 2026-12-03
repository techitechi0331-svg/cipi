# CIPI Review Brief

<!-- cipi-review-brief:v1 -->

- Job: `VOCAL-RESONANCE-R14-ERROR-ATTRIBUTION-001`
- Run: `gha-47140212125-1`
- Brief revision: **1**
- Triage: `VOCAL-RESONANCE-R14-ERROR-ATTRIBUTION-001:gha-47140212125-1:triage-v1`
- Route: **REJECTION_REVIEW**
- Candidate class: **REJECT_CANDIDATE**
- Existing confirmed review: none
- Automatic final decision: **false**

## Research question

On two NEW controlled-injection seeds, is weak narrow-band action coverage primarily explained by a missed ranker selection even when the frozen candidate generator contains a potentially actionable near-frequency candidate?

## Hypothesis

On each new seed, at static Top-5 Q=12 under the same analytical -2 dB cut and >=1 dB action threshold, at least 25 percent of generator-hit cases will have an actionable nearest-frequency candidate but no action-equivalent Top-5 selection; at least 20 percent of strong-effect generator-hit cases will show the same pattern, while >=80 percent of represented injected test cases retain a generator hit.

## Gate result

- Acceptance met: **false**
- Rejection triggered: **true**

### Acceptance criteria

- for each seed: train/valid/test singer overlap count == 0
- for each seed: represented injection generator-hit rate >= 0.80
- for each seed at static Top-5 Q=12: actionable nearest-candidate but Top-5 miss rate >= 0.25
- for each seed at static Top-5 Q=12: strong-effect actionable-miss rate >= 0.20

### Rejection criteria

- any seed fails any acceptance criterion

## Bounded metric snapshot

- `action_threshold_db`: 1.0
- `bootstrap`: 1000 singer-cluster resamples per seed, descriptive intervals only
- `cut_db`: -2.0
- `diagnostic_gate.accepted`: False
- `diagnostic_gate.route`: REVISIT_GENERATOR_VS_RANKER_FAILURE_SCOPE
- `experiment`: VOCAL_RESONANCE_R14_ERROR_ATTRIBUTION
- `note`: Fresh injection randomness, same fixed singer-disjoint source protocol; not an independent singer cohort. No external clean false-trigger, high-F0/formant listening, runtime, or product DSP validation.
- `per_seed.20261103.by_policy.prominence.1.12.action_equivalent_rate`: 0.03225806451612903
- `per_seed.20261103.by_policy.prominence.1.12.exact_hit_rate`: 0.06451612903225806
- `per_seed.20261103.by_policy.prominence.1.12.n_cases`: 31
- `per_seed.20261103.by_policy.prominence.1.12.nearest_actionable_miss_cluster_ci_95[0]`: 0.41935483870967744
- `per_seed.20261103.by_policy.prominence.1.12.nearest_actionable_miss_cluster_ci_95[1]`: 0.78125
- `per_seed.20261103.by_policy.prominence.1.12.nearest_frequency_reachable_rate`: 0.6129032258064516
- `per_seed.20261103.by_policy.prominence.1.12.ranker_actionable_miss_rate`: 0.5806451612903226
- `per_seed.20261103.by_policy.prominence.1.12.strong_n`: 16
- `per_seed.20261103.by_policy.prominence.1.12.strong_ranker_actionable_miss_rate`: 0.6875
- `per_seed.20261103.by_policy.prominence.1.20.action_equivalent_rate`: 0.03225806451612903
- `per_seed.20261103.by_policy.prominence.1.20.exact_hit_rate`: 0.06451612903225806
- `per_seed.20261103.by_policy.prominence.1.20.n_cases`: 31
- `per_seed.20261103.by_policy.prominence.1.20.nearest_actionable_miss_cluster_ci_95[0]`: 0.2903225806451613
- `per_seed.20261103.by_policy.prominence.1.20.nearest_actionable_miss_cluster_ci_95[1]`: 0.5625
- `per_seed.20261103.by_policy.prominence.1.20.nearest_frequency_reachable_rate`: 0.45161290322580644
- `per_seed.20261103.by_policy.prominence.1.20.ranker_actionable_miss_rate`: 0.41935483870967744
- `per_seed.20261103.by_policy.prominence.1.20.strong_n`: 16
- `per_seed.20261103.by_policy.prominence.1.20.strong_ranker_actionable_miss_rate`: 0.5
- `per_seed.20261103.by_policy.prominence.1.8.action_equivalent_rate`: 0.06451612903225806
- `per_seed.20261103.by_policy.prominence.1.8.exact_hit_rate`: 0.06451612903225806
- `per_seed.20261103.by_policy.prominence.1.8.n_cases`: 31
- `per_seed.20261103.by_policy.prominence.1.8.nearest_actionable_miss_cluster_ci_95[0]`: 0.4375
- `per_seed.20261103.by_policy.prominence.1.8.nearest_actionable_miss_cluster_ci_95[1]`: 0.8064516129032258
- `per_seed.20261103.by_policy.prominence.1.8.nearest_frequency_reachable_rate`: 0.6774193548387096
- `per_seed.20261103.by_policy.prominence.1.8.ranker_actionable_miss_rate`: 0.6129032258064516

## Knowledge candidate

Fresh singer-disjoint injection seeds may reveal whether missed narrow resonance actions are dominated by frequency-candidate reachability versus ranker selection, without implying that suppression is safe.

## Reusable findings already retained

- none recorded

## Human-only gates

- none

## Allowed review actions

REJECT, ITERATE, ARCHIVE

## Final precision checklist

- [ ] Evidence integrity and source-run provenance are intact.
- [ ] Acceptance/rejection criteria were declared before interpreting the result.
- [ ] Negative or contradictory evidence has not been omitted.
- [ ] The proposed decision stays inside the measured scope.
- [ ] Reusable findings are separated from product-specific calibration.
- [ ] Human-only listening/Cubase/host gates remain open unless explicitly completed.
- [ ] No product release claim is inferred from a research knowledge decision.

The brief accelerates review only. It does not decide PROMOTE, ARCHIVE or REJECT, does not close listening/Cubase gates, and does not approve product release.
