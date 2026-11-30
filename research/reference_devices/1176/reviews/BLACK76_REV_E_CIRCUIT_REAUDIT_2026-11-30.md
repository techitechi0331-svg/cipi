# Black76 Rev E — critical circuit re-audit (2026-11-30)

## Verdict
**NOT fidelity-validated.** The existing VST3 and physically inspired signal path function numerically in the tested conditions, but a matched, measured vintage **1176LN Rev E** reference dataset does not yet exist in CIPI. No meaningful % of circuit or sound similarity can currently be proven. The earlier informal "75%" is a subjective development estimate and must not be re-used as a fidelity metric.

Product implementation inspected: `techitechi0331-svg/76blackCompressor` main:
- `Source/dsp/AnalogModels.h`
- `Source/dsp/RevECore.h`
- `Source/PluginProcessor.cpp`
- `docs/REV_E_MODEL_STATUS.md`
- `docs/REV_E_120_QUALITY_VALIDATION_2026-11-20.md`

## Crucial code-level findings (source inspection, not measured hardware discrepancy)

1. **FET / LN compensation: high priority.** `Jfet2N5457::drainCurrent(vds,vgs)` and an offline `solveFetNodeBisection` exist, but the active `FetGainCell::processPassive` path computes `linearisedConductance(vin,gateV)` then an algebraic 27-kOhm shunt divider, and `processFast` and `processReference` both call it. The effective LN cancellation `lnVdsCancellation=0.30`, `idssA=5 mA`, `vpV=-3 V` are unmeasured hypotheses. This should not be described as deploying a solved full nonlinear JFET/LN electrical circuit. Offline SPICE/sweep should compare Id–Vds–Vgs, gate-response, attenuation, distortion and temperature/parameter tolerances, with DSP production adoption separately gated.

2. **Ratio switch and detector: high priority.** `RatioNetwork::make` uses four fitted detector drives (1.89041, 3.76926, 3.92961, 5.15069), pre-biases (0.236938, 1.03418, 1.45410, 2.27148) and effective source resistances (630, 2040, 3720, 8220 Ohm). The file explicitly says these are not literal schematic resistors. `DiodeDetector` uses a single Shockley junction and `rectifyPrebiasedSourceDrop` surrogate rather than solving the two phase-opposed arms Q7–Q10 and CR2/CR3, their bias supply and impedance loading. Build a **topology-stamped switch/bias/detector offline reference** for 4/8/12/20; test open-loop subcircuits before feedback integration. Do not silently re-fit four gains to hit a proxy without reference data.

3. **All-buttons is not measured multi-switch stamping.** `RatioNetwork::make(All)` uses a preserved legacy weighted-average gain/bias and scalar correction (1.34, 1.18, 0.08, 145 Ohm), rather than actual simultaneously closed switches. Separate All-Buttons switch and distortion characterization required, without regressing single ratios.

4. **Attack/release is approximated.** `TimingNetwork` uses C27 fast state, C22 control state and RC values with special arbitrary coupling multipliers (e.g. 0.040, 0.055, 1.10, 1.20). Two states are not proof of the attack/release trajectories or sustained-note-dependent fast/slow release transition. Validate impulse, short-burst, sustained burst, up/down level sweeps, attack definitions and control history for every knob position. UA states program-dependent release with fast, slow and transition features.

5. **Preamp and Class-A output transistor topology is still a macro.** A `BjtClassAStage` type exists in `AnalogModels.h` but the processing core instantiates `FeedbackAmplifierStage` for both `signalPreamp` and `lineAmp`: scalar gains, asymmetry, softHeadroom, not the actual discrete Darlington / 2N3053 bias and feedback node network. The working output gain `2.4*2.0*1.55*2.25` is explicitly provisional. Measure/calibrate frequency response and harmonics at different levels and 600-ohm vs other loads before a circuit-model substitution.

6. **Transformers and output feedback are not original coupled windings.** Both instances of `TransformerModel` combine a turns ratio, heuristic magnetic state, DC block and one-pole LP. The output feedback uses arbitrary `0.085`, `0.22`, `0.55` coefficients and 3 vs 5 fixed iterative loops, rather than winding-coupled differential electrical equations. Validate O-12/UA-5002(-family) revision match, impedance, load, transfer, THD/IMD, phase and distortion, then construct a reduced physically constrained coupled-winding model. Original vintage and 2000s reissue must not be conflated.

7. **Input/output control curves are provisional.** `inputGainFor` and `outputGainFor` are empirical powers, source-loading approximation, and an explicit 5.38359-dB center correction. Map hardware pot/t-pad tapers and loading vs knob, then calibrate with source and load specified. Q-bias in the DSP is calibrated by a 1-dB model response, not by checking a measured serial-numbered unit.

8. **Test pass vs product match:** CIPI completed action `BLACK76-RATIO20-CONTROL-PATH-20261122-001`, run `44994131006`, verified all 305 probe rows finite and 12 reported 4/12/20 points. This establishes numeric viability only. In selected rows at -15 to -5dBFS, 20:1 measured gain-reduction changes 20.1159 -> 28.2424 dB over +10dB of input, suggesting an effective two-point *output* slope around (10 - 8.1265)/10 = 0.18735 (approx 5.34:1), **NOT** a hardware-calibrated sustained 20:1 ratio; confirm against a longer steady-state and annotated external target before ascribing failure to FET control saturation. `gate_clamp_fraction_hint=0` does not rule out dynamic headroom/other saturations.
   - Run `44723941446` showed 14ms vs 1500ms gain-window differences <= 0.0828219091 dB under four production control points. This is not proof that the previous 14ms/8ms, different-candidate source-loading sweeps were unbiased or that historical rejected ratio20 candidate family passed.
   - Earlier ratio20 source-loading sweep `36296786162` rejected the searched compact family at two internal processing rates. Preserve negative result.
   - Vocal safety run `44697262896` passed DSP render and numerical check but failed artifact upload due storage quota. Do not convert workflow failure to PASS.

9. **Host and audio limitations.** Independent stereo channels do not reproduce a calibrated hardware stereo-link setup. 4x/2x/1x oversampling varies by host rate; establish invariant measurements at matched internal rates, CPU/denormal/automation/latency/aliasing tests. Human Cubase Pro 14, pluginval, level-matched singing AB, artifact checks and a vintage Rev-E reference remain open.

## Scientific priorities / bounded DAG

### P0 — Freeze provenance and scope (research only)
- Pick **one vintage Rev E topology/schematic and serial-specific unit**. Original Rev E, Rev D, reissue 1176LN and UA 1176LN Rev E software are **different evidence classes**; manufacturer schematic from reissue is not automatic proof of original component constants.
- Build a revision/pin/component table for the input pad, Q1 and LN network, Q7–Q10 detector arms, ratio contacts, C22/C27, Class-A output and tapped transformer.
- Annotate each component constant SOURCE_FACT / REISSUE_ONLY / IMPLEMENTATION_FIT / NOT_MEASURED.
- Manufacturer manual: https://media.uaudio.com/assetlibrary/1/1/1176ln_manual.pdf ; vintage revision logs: https://www.mixonline.com/recording/1176-revision-history-372048. Historical original scanned schematics must be manually reviewed for legibility before claiming exact values.

### P1 — Independent ratio / rectifier / FET falsification (no product edits)
- Model two phase-opposed detector branches, diode characteristics, bias-ladder network and contact combinations as an offline circuit and compare the current fitted macro under **identical fixed input, operating point, sample rate, temperature, mode**.
- Falsification gate: finite, deterministic, voltage/current laws and graph topology satisfy basic circuit conservation; comparing only transfer curves is insufficient to claim circuit equivalence.
- Run controlled ablations: original detector vs circuit-stamped, scalar LN vs nonlinear FET, and joint circuit. Reject spurious "improvements" that worsen other ratios, Q-bias or All-Buttons.
- Publish exact source reference, limits, settings and confidence for each experiment.

### P2 — Dynamics and feedback / distortion
- Measured GR vs input level (-60..0 dBFS; upward/downward) and time-domain 20–800us attack / 50–1100ms release bounds as manufacturer **range only**, not exact hardware values.
- Burst/release-memory tests (transient vs sustained vocal) and harmonic H2–H10, THD/IMD vs GR, speed, level, ratio, especially 4:1 and ALL.
- Rebuild Class-A stage and multi-winding transformer/feedback only when distinctive deviations are reproducibly localized and the CPU model remains bounded.

### P3 — Reference match and human gates
- A *single measured, provenance-labelled vintage Rev E* reference is essential for any **hardware-fidelity** percentage. If unavailable, report circuit-conformance and internal regression separately; use published 1176-family trends as qualitative constraints only.
- Matched vocal ABX and Cubase/pluginval remain Human Gates; no product release.
- CIPI retains orchestration; MELON candidates are suggestions only. Existing CIPI health at audit time: IDLE, no READY local job; this document alone **does not dispatch experiments**.

## External evidence distinction
- Original physical topology vs reissue diagram: https://media.uaudio.com/assetlibrary/1/1/1176ln_manual.pdf
- Manufacturer software manual for attack OFF and program-dependent release: https://help.uaudio.com/hc/en-us/articles/4419447352980-UA-1176-Classic-Limiter-Collection-Manual
- Distortion and perceptual research uses an **UA reissue**, not a serial-matched vintage Rev E: https://www.mdpi.com/2076-3417/10/7/2350
- AES 2017 modeling paper uses a **built circuit clone** as reference, not a verified vintage Rev E original: https://aes.org/publications/elibrary/elibrary-page/?id=19249
- CIPI current formal status: `research/reference_devices/1176/status.yaml` is REVIEW; parameter lock / measurements / audio AB / final review are OPEN.

## Scope of action
Audit and research plan only; **no product DSP parameters altered**, no CI triggered or false fidelity success claimed.
