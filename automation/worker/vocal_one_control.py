"""Bounded Vocal ONE control-interaction hypothesis, not product DSP."""
from __future__ import annotations
import json
import math
import time

TARGET = -18.0
THRESHOLD = -20.0
RATIO = 3.0
LIMIT = 12.0

def clip(x, lo, hi):
    return min(hi, max(lo, x))

def compress(x):
    return x if x <= THRESHOLD else THRESHOLD + (x - THRESHOLD) / RATIO

def input_target(y):
    return y if y <= THRESHOLD else THRESHOLD + (y - THRESHOLD) * RATIO

def cases():
    return {
        "constant": [-24.0] * 200,
        "steps": [-30.0] * 100 + [-12.0] * 100 + [-24.0] * 100,
        "phrases": ([-80.0] * 40 + [-28.0] * 75 + [-16.0] * 75) * 3,
        "modulated": [-23.0 + 7 * math.sin(i * 0.07) for i in range(400)],
        "short_peaks": [-24.0 if i % 50 not in (0, 1) else -3.0 for i in range(400)],
    }

def simulate(values, dt, aware):
    gain = 0.0
    errors, outputs, deltas = [], [], []
    silence_gain_motion = 0.0
    for index, level in enumerate(values):
        before = gain
        if level > -60:
            desired = clip((input_target(TARGET) if aware else TARGET) - level, -LIMIT, LIMIT)
            # Identical smoothing and slew guard in both arms.
            gain += clip((desired - gain) * (1 - math.exp(-dt / 0.25)), -24 * dt, 24 * dt)
        else:
            silence_gain_motion += abs(gain - before)
        output = compress(level + gain)
        outputs.append(output)
        deltas.append(abs(gain - before) / dt)
        # Exclude silence and isolated high peaks only from the body-target metric;
        # the safety metric includes every frame.
        if -60 < level <= -8:
            errors.append(abs(output - TARGET))
        if not all(math.isfinite(x) for x in (gain, output)) or abs(gain) > LIMIT + 1e-9:
            raise ValueError("nonfinite or out-of-bounds control")
    return {"body_mae_db": sum(errors) / len(errors),
            "peak_output_db": max(outputs), "max_gain_slew_db_per_second": max(deltas),
            "silence_gain_motion_db": silence_gain_motion}

def measure(timeout_seconds):
    started = time.monotonic()
    if timeout_seconds < 1:
        raise ValueError("invalid timeout")
    rows = []
    # 5, 10, 20 ms controller ticks; not audio sample rates. Repeat each
    # 10 ms reference envelope on the selected time grid without randomization.
    for name, levels in cases().items():
        for dt in (0.005, 0.010, 0.020):
            if time.monotonic() - started >= timeout_seconds:
                raise TimeoutError("bounded control research timed out")
            n = int(round(len(levels) * 0.010 / dt))
            series = [levels[min(len(levels)-1, int(i * dt / 0.010 + 1e-9))] for i in range(n)]
            baseline = simulate(series, dt, False)
            candidate = simulate(series, dt, True)
            rows.append({"case": name, "tick_ms": dt * 1000, "baseline": baseline,
                         "candidate": candidate, "mae_improvement_db": baseline["body_mae_db"] - candidate["body_mae_db"]})
    checks = {
        "complete_matrix": len(rows) == 15,
        "mean_body_mae_improvement_at_least_0_25_db": sum(r["mae_improvement_db"] for r in rows) / len(rows) >= 0.25,
        "no_case_body_mae_regression_over_0_5_db": min(r["mae_improvement_db"] for r in rows) >= -0.5,
        "all_peaks_below_minus_6_db": all(r["candidate"]["peak_output_db"] <= -6 for r in rows),
        "slew_and_silence_guard": all(r["candidate"]["max_gain_slew_db_per_second"] <= 24 + 1e-8 and r["candidate"]["silence_gain_motion_db"] == 0 for r in rows),
    }
    accepted = all(checks.values())
    metrics = {"checks": checks, "rows": rows, "boundary": "SYNTHETIC_DB_ENVELOPE_ONLY",
               "actual_product_dsp_executed": False, "real_audio_measured": False,
               "host_or_cpu_measured": False}
    return {"metrics": metrics, "raw_files": {"comparison.json": json.dumps(metrics, indent=2, allow_nan=False) + "\n"},
            "commands": ["allowlisted vocal_one_control_interaction_v1"],
            "acceptance_met": accepted, "rejection_triggered": not accepted,
            "triggered_criteria": [k for k,v in checks.items() if not v],
            "summary": "Synthetic controller-envelope comparison of independent rider vs compressor-aware target. A negative result is retained; no product parameter, sound quality or host conclusion."}

if __name__ == "__main__":
    print(json.dumps(measure(120), indent=2, allow_nan=False))
