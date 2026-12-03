"""UA610 independent periodic nonlinear proxy; not hardware, product DSP or deployable oversampling."""
from __future__ import annotations
import json
import math
import time

N = 64
REFERENCE_FACTOR = 64
FUNDAMENTAL_BINS = (3, 9, 13)
LEVELS = (0.1, 0.5, 0.95)
SHAPES = ((1.0, 0.0), (2.0, 0.0), (2.0, 0.2))
FACTORS = (1, 2, 4, 8)

def transfer(x, drive, bias):
    # Analytic memoryless asymmetric proxy; DC offset at zero removed.
    return (math.tanh(drive*x+bias)-math.tanh(bias))/(drive*(1-math.tanh(bias)**2))

def periodic_samples(n, k, amplitude, drive, bias):
    return [transfer(amplitude*math.sin(2*math.pi*k*i/n),drive,bias) for i in range(n)]

def coefficients(values, max_bin):
    n=len(values)
    return [complex(sum(v*math.cos(2*math.pi*k*i/n) for i,v in enumerate(values)),
                    -sum(v*math.sin(2*math.pi*k*i/n) for i,v in enumerate(values)))/n
            for k in range(max_bin+1)]

def energy_error(actual, reference):
    # Parseval on common passband excluding Nyquist, with DC counted once.
    return abs(actual[0]-reference[0])**2+2*sum(abs(a-b)**2 for a,b in zip(actual[1:],reference[1:]))

def measure(timeout_seconds):
    if not 1<=timeout_seconds<=180:raise ValueError("invalid timeout")
    deadline=time.monotonic()+timeout_seconds
    rows=[]
    for k in FUNDAMENTAL_BINS:
        for amplitude in LEVELS:
            for drive,bias in SHAPES:
                if time.monotonic()>deadline:raise TimeoutError("bounded proxy")
                ref=coefficients(periodic_samples(N*REFERENCE_FACTOR,k,amplitude,drive,bias),N//2-1)
                power=abs(ref[0])**2+2*sum(abs(z)**2 for z in ref[1:])
                errors={}
                for factor in FACTORS:
                    values=periodic_samples(N*factor,k,amplitude,drive,bias)
                    co=coefficients(values,N//2-1)
                    errors[str(factor)]=energy_error(co,ref)/max(power,1e-30)
                h1=abs(ref[k]); h2=abs(ref[2*k]) if 2*k<len(ref) else None
                rows.append({"fundamental_fraction_of_rate":k/N,"amplitude":amplitude,
                    "drive":drive,"bias":bias,"relative_alias_error_power":errors,
                    "dc":ref[0].real,"h1":h1,"h2_over_h1":h2/max(h1,1e-30) if h2 is not None else None})
    # Analytic identity is a negative control for the alias metric; not a nonlinear baseline.
    x=[math.sin(2*math.pi*3*i/N) for i in range(N)]
    z=[math.sin(2*math.pi*3*i/(N*8)) for i in range(N*8)]
    identity_error=energy_error(coefficients(x,N//2-1),coefficients(z,N//2-1))
    checks={"complete_matrix":len(rows)==27,
        "identity_negative_control":identity_error<1e-22,
        "finite_nonnegative_errors":all(math.isfinite(v) and v>=0 for r in rows for v in r["relative_alias_error_power"].values()),
        "eightfold_not_worse_than_native":all(r["relative_alias_error_power"]["8"]<=r["relative_alias_error_power"]["1"]+1e-14 for r in rows),
        "stress_improvement":all(r["relative_alias_error_power"]["8"]<=r["relative_alias_error_power"]["1"]*.1+1e-14 for r in rows if r["relative_alias_error_power"]["1"]>1e-8),
        "zero_transfer":all(abs(transfer(0,d,b))<1e-15 for d,b in SHAPES)}
    passed=all(checks.values())
    metrics={"checks":checks,"rows":rows,"identity_error":identity_error,
        "reference_factor":REFERENCE_FACTOR,"evidence_boundary":"PERIODIC_IDEAL_PASSBAND_PROXY_ONLY",
        "actual_product_dsp_executed":False,"real_audio_measured":False,
        "hardware_reference_measured":False,"cpu_or_latency_measured":False,
        "note":"Fourier projection is an ideal periodic bandlimit oracle. It is not a deployable resampler. Nyquist bin excluded for all arms."}
    return {"metrics":metrics,"raw_files":{"comparison.json":json.dumps(metrics,indent=2,allow_nan=False)+"\n"},
        "commands":["allowlisted ua610_periodic_alias_screen_v1"],"acceptance_met":passed,
        "rejection_triggered":not passed,"triggered_criteria":[k for k,v in checks.items() if not v],
        "summary":"Bounded periodic proxy alias/harmonic diagnostic only; no hardware matching or product parameter decision."}

if __name__=="__main__":
    print(json.dumps(measure(180),allow_nan=False))
