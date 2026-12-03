# vocal_one Continuity

- Authority: **CONTEXT_RECONSTRUCTION_ONLY**
- Freshness: **STALE**
- CIPI source commit: 57c39201ed8804b45554e3a8a5829fe095691837
- Source-state digest: 44721b20335eaab7f9c6867f2e2d9fc05d8ba2ecfb29890431cc01d3804f9894
- Product: techitechi0331-svg/Vocal-ONE@main
- Product commit: UNVERIFIED

## Current position
- Phase: **REFRESH_REQUIRED**
- Resume mode: **REFRESH_REQUIRED**
- Can autonomously resume: **false**
- Recommended action: REFRESH_PRODUCT_REF

## READY
- VOCAL-ONE-EQ-ORDER-001 — READY
- VOCAL-ONE-AUTOMIX-001 — READY
- VOCAL-ONE-GRAPH-001 — READY
- VOCAL-ONE-CPU-001 — READY
- VOCAL-ONE-REAL-VOCAL-001 — READY

## BLOCKED
- none

## Human gates
- VOCAL-ONE-P0-BYPASS-001: HUMAN_GATE

## Must not repeat
- VOCAL-ONE-CONTROL-INTERACTION-001

## Important decision refs
- research/decisions/VOCAL-ONE-CONTROL-INTERACTION-001/gha-47134866424-1-auto.yaml
- research/decisions/MICRODOUBLE-V03-PRODUCT-GATE-001/gha-36071901483-1-review.yaml

## Unresolved questions
- Does source-informed corrective EQ before compression reduce injected rumble and compressor disturbance versus compression-first?
- Can bounded feature-driven gain and compression improve synthetic vocal level stability compared with a fixed manual baseline without clipping?
- Does explicit delay compensation recover sample alignment of a parallel path, including variable callback sizes and reset?
- What is the measured reference implementation cost and callback timing across sample-rate/block-size configurations?
- Does the frozen reference auto gain improve objective sustained-vowel level error on a small licensed real-vocal cohort without peak regression?

## Re-entry rule
Validate schema, source-state digest, product ref, Human Gates, and READY/BLOCKED state before acting.
Do not infer PROMOTE, REJECT, product adoption, listening results, or release approval from this projection.
