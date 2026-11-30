# Black76 Rev E — rigorous autonomous execution ledger (2026-11-30)

## Governing directive
Implement the 2026-11-30 "Black76 Rev E 超厳格・回路完全再構築／最高品質製品化 CIPI × MELON 完全自律研究開発指示書 v1.0" **by stages, without overstating completion.**
- Product source of truth: `techitechi0331-svg/76blackCompressor`.
- CIPI research authority: `1176_FAMILY_FORMAL`, `research/reference_devices/1176/status.yaml`; formal state remains **review**, not parameter_lock or completion.
- MELON: bounded circuit candidates/adapters only, **no autonomous product writes**.
- CIPI Cross-Repo, Global DAG, No-Wait, Human Gate, and evidence/provenance rules remain authoritative.
- No paid services, upgrades, raw audio uploads, uncontrolled retries, or unapproved releases.

## Initial inventory / first difference audit
Product commits at implementation start include `Source/dsp/AnalogModels.h`, `Source/dsp/RevECore.h`, `Source/PluginProcessor.cpp`, `docs/REV_E_MODEL_STATUS.md` and `docs/REV_E_120_QUALITY_VALIDATION_2026-11-20.md`. Existing critique: `reviews/BLACK76_REV_E_CIRCUIT_REAUDIT_2026-11-30.md`. Preserve as source evidence, not automatically as manufacturer facts.

| Workstream | Existing implementation | Truth boundary | Current state | Immediate falsifiable work |
| --- | --- | --- | --- | --- |
| Reference identity | Rev E identified; source-backed topology reported | No serial-numbered vintage Rev E measured reference/netlist; Rev D, modern reissue, UAD emulation are separate classes | BLOCKED_REFERENCE for fidelity claims; READY source classification | Build schematic revision/component provenance and source conflict matrix; no guessed netlist |
| FET / LN (P0) | Active `FetGainCell::linearisedConductance` and passive divider; nonlinear `Jfet2N5457::drainCurrent` and offline bisection already exist | 2N5457 coefficients and 0.30 LN cancellation unmeasured; nonlinear surrogate is not hardware truth | READY internal ablation | 80-point signed VIN/gate sweep; compare active divider vs nonlinear bisection, passive/KCL/finite gates; study sensitivity before hypothetical adoption |
| Ratio / detector (P0) | Fitted `RatioNetwork` constants; single-junction `DiodeDetector`; `rectifyPrebiasedSourceDrop` | No literal Q7–Q10 / CR2–CR3 network or contact-level ratio stamping in active model | READY internal macro sensitivity | 35-point finite/monotonic detector curve × 0.8/1/1.2 source resistance; source-vs-fitted distinction preserved |
| 20:1 feedback transfer (P0) | Previous short-window sweep negative; production control-path probe successful | No vintage 20:1 hardware target; no warrant to infer all settings from 4 selected levels | READY evidence review | Preserve no-candidate outcome run 36296786162, settling run 44723941446, control-path run 44994131006; design open-loop topology tests |
| All Buttons (P1) | Legacy weighted-average fitted multi-ratio path | Actual simultaneous contact stamping absent | BLOCKED_REFERENCE for circuit fidelity; READY internal regression | No regression of existing behavior, collect source contacts and measure separately |
| Timing / history (P1) | C22/C27 state and empirical coupling factors | No measured vintage time trajectories / fast-slow transition law | READY method design | Predeclared burst/release/retrigger protocol, 20–800us and 50–1100ms only *range context*, not gate targets |
| Amplifiers (P2) | `FeedbackAmplifierStage` for pre/output; physical BJT helpers not applied as full mapped circuit | Bias/early voltage/2N3053 network not stamped; gains provisional | READY isolated model | Level-matched THD/IMD and separate Class-A bias/load experiment |
| Transformers / feedback (P2) | Heuristic magnetic state + one-pole frequency model; scalar feedback coefficients | O-12 / output multi-winding transfer, leakage, load and original specimens unmeasured | BLOCKED_REFERENCE for fidelity; READY proxy checks | Measure stable frequency/phase/load/GR sweeps, then coupled-winding proposal |
| Host / singing AB (P3) | JUCE VST3, oversampling, previous CC0 vocal numerical safety | No direct matched Rev E real-hardware AB or final multi-host gate | HUMAN_GATE + external dependency | pluginval, Cubase Pro 14, human blind listening, licensed source + hashes |
| Enhanced Mode (after fidelity baseline) | Candidate features only | Must never silently change Original mode | NOT READY | Separate feature contracts and regressions after benchmark lock |

## This pass: executable PC-independent research actions
1. Product `tests/reve_fet_law_ablation.cpp`, workflow `research-fet-law-linux.yml`: 80 cases. GitHub **ubuntu-latest**, C++20 without JUCE, no user-PC runner. Baseline active vs existing nonlinear offline surrogate (not original Rev E).
2. Product `tests/reve_detector_ratio_sensitivity.cpp`, workflow `research-ratio-detector-linux.yml`: 5 ratios × 7 static levels = 35 cases, three effective source-resistance factors; distinguish fitted macro from real topology.
3. Both via allowlisted `automation/cross_repo/registry.yaml` and one-shot Cross-Repo actions. Fixed time budget **8 minutes** per workflow, `max_attempts: 1`, `max_retries: 0`, text log and step summary only, no upload artifact. CIPI validates/dispatches/reconciles. **Queue is not proof of execution**; verify workflow IDs, actual logs, and action outcome before scientific conclusions.

## Predeclared experiment acceptance and rejection
- **FET screen:** exactly 80 cases, finite outputs, both mathematical models remain passive (`0 <= node/input <= 1` for signed samples), root residual <1e-7 A, complete summary. This **tests mathematical comparison only**. A difference can falsify equivalence but cannot decide which algorithm sounds more like an actual 1176.
- **Ratio/detector screen:** exactly 35 cases, finite/monotonic nonnegative internal DC detector outputs under fixed input levels, 20% source-loading perturbations recorded for each mode. This **does not** prove original Q7–Q10/CR2/CR3 hardware fidelity or component-value truth.
- Any compile, contract, dispatch, runner, solver, finite or completeness failure is explicitly FAILED or BLOCKED, **not** a fidelity FAIL/PASS. Preserve logs and exact SHA; don't auto-retry.
- After these runs, compare measured sensitivity to missing original component data; use that to prioritize source acquisition, multi-switch topology and FET/LN model calibration. Do not directly promote product candidates or retune DSP by arbitrary constants.

## Prior measured evidence
- 20:1 source-loaded family: run `36296786162` **REJECTED** for internal target across two rates (not a 1176 hardware match test).
- 20:1 settling: run `44723941446` **SUCCESS**; 14ms-to-1500ms short-gain difference max 0.0828219091dB at the tested working point, not all candidates.
- Control path: run `44994131006` **SUCCESS**, 305 finite cases; signed numeric internal readings only. Does not demonstrate hardware-fidelity PASS.
- Vocal safety: run `44697262896` numerical safety step passed but workflow failed artifact upload due quota; full workflow **FAILED**, not "audio delivered".
- External Rev E physical serial-numbered reference **not registered**. Earlier unofficial 75% is not a sound-fidelity measurement.

## Continuation policy / human gate
- CIPI Global DAG: automatically dispatch bounded registered READY research; when Windows self-hosted runner is off, mark only Windows-specific action as RUNNER_WAIT and use independent GitHub-hosted READY experiments.
- Research after first two screens must be a new, **nonduplicate, falsifiable, bounded** action with tested adapter and reviewed baseline. A free-running MELON macro loop is **not enabled** just by writing this ledger; create and validate a Black76-specific adapter/benchmark/authority contract before claiming MELON autonomy.
- Human confirmation required for measured hardware comparison, musical preference, Cubase Pro 14, final VST3/pluginval as applicable, and release.
- Original Rev E Mode and Enhanced Mode must remain physically and product-functionally separated.
- CIPI formal track stays in review until formal evidence passes. Never automatically promote knowledge, publish a release or infer a percentage of vintage fidelity.
