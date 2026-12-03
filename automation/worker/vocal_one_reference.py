"""Vocal ONE independent reference experiments. No VST3, product adoption or perceptual claims."""
from __future__ import annotations
import hashlib
import io
import json
import math
import random
import statistics
import time
import urllib.request
import wave
from collections import deque

RATES = (44100, 48000, 96000, 192000)
BLOCKS = (16, 64, 257, 1024)
SOURCE_REV = "c48ab544e94e9788fec11be52b365026bb4a017c"
SOURCE = "https://raw.githubusercontent.com/mblackman/vocalset-vowel-voicebanks/" + SOURCE_REV + "/source/vocalset/"
ATTRIBUTION = "VocalSet v1.2, Julia Wilkins, Prem Seetharaman, Alison Wahl, Bryan Pardo; CC BY 4.0, https://doi.org/10.5281/zenodo.1442513 ; https://creativecommons.org/licenses/by/4.0/ ; subset mirror mblackman/vocalset-vowel-voicebanks; decoded, cropped and gain-processed for research, derived metrics only."
CLIPS = tuple(f"{s}_long_straight_{v}.wav" for s in ("f1","f9","m1","m9") for v in ("a","i"))
def db(x): return 20*math.log10(max(abs(x),1e-12))
def rms(x): return math.sqrt(sum(v*v for v in x)/max(1,len(x)))
def clip(x,a,b): return min(b,max(a,x))
def gain(x,g): return [v*10**(g/20) for v in x]
def peak(x): return max(map(abs,x),default=0.0)
def finite(x): return all(map(math.isfinite,x))
def check_time(deadline):
    if time.monotonic() >= deadline: raise TimeoutError("bounded research deadline")
def hp(x,fs,hz=85):
    # first-order RC high-pass; reference only
    a=math.exp(-2*math.pi*hz/fs); prev=0.; y=0.; out=[]
    for v in x:
        y=a*(y+v-prev); prev=v; out.append(y)
    return out
def comp(x,fs,threshold=-20,ratio=3):
    a=math.exp(-1/(.008*fs)); r=math.exp(-1/(.09*fs)); env=0.; out=[]
    for v in x:
        z=abs(v); k=a if z>env else r
        env=k*env+(1-k)*z
        gr=max(0.,db(env)-threshold)*(1-1/ratio)
        out.append(v*10**(-gr/20))
    return out
def tone(fs,f,n,amp):
    return [amp*math.sin(2*math.pi*f*i/fs) for i in range(n)]
def amp_at(x,fs,f):
    # exact least-squares-like coherent projection on the fixed 0.2 s tone window
    n=len(x)
    s=sum(v*math.sin(2*math.pi*f*i/fs) for i,v in enumerate(x))
    c=sum(v*math.cos(2*math.pi*f*i/fs) for i,v in enumerate(x))
    return 2*math.hypot(s,c)/n
def eq_order(deadline):
    rows=[]
    for fs in RATES:
        for rumble in (0.,.08,.25):
            check_time(deadline); n=fs//2
            body=tone(fs,220,n,.10); low=tone(fs,30,n,rumble)
            x=[a+b for a,b in zip(body,low)]
            b=hp(comp(x,fs),fs); c=comp(hp(x,fs),fs)
            # last 0.2 s, integer cycles of both tones
            sl=slice(-fs//5,None); reference=comp(hp(body,fs),fs)[sl]
            row={"rate":fs,"rumble_input":rumble,"baseline_peak":peak(b),"candidate_peak":peak(c),
                 "baseline_body_error_db":abs(db(amp_at(b[sl],fs,220))-db(amp_at(reference,fs,220))),
                 "candidate_body_error_db":abs(db(amp_at(c[sl],fs,220))-db(amp_at(reference,fs,220))),
                 "candidate_rumble_db":db(amp_at(c[sl],fs,30)),
                 "input_rumble_db":db(amp_at(x[sl],fs,30)),"finite":finite(b+c)}
            rows.append(row)
    checks={"complete_matrix":len(rows)==12,"finite":all(r["finite"] for r in rows),
       "rumble_attenuation":all(r["candidate_rumble_db"] <= r["input_rumble_db"]-6 for r in rows if r["rumble_input"]),
       "body_preservation":all(r["candidate_body_error_db"]<=r["baseline_body_error_db"]+.5 for r in rows),
       "no_peak_regression":all(r["candidate_peak"]<=max(.95,r["baseline_peak"]) for r in rows)}
    return rows,checks
def auto_gain(x):
    # Offline whole-excerpt feature; not causal realtime auto-MIX.
    if rms(x)<1e-6:return x[:],0.
    g=clip(-22-db(rms(x)),-12,12)
    if peak(x)>0:g=min(g,db(.89/peak(x)))
    return gain(x,g),g
def automix(deadline):
    rows=[]
    for fs in RATES:
        for f in (110,220,440):
            for level in (.025,.12,.5):
                check_time(deadline)
                x=tone(fs,f,fs//5,level)
                a=comp(x,fs); z,g=auto_gain(x); b=comp(z,fs)
                rows.append({"rate":fs,"f0":f,"input_amplitude":level,"gain_db":g,
                  "baseline_error_db":abs(db(rms(a))+22),"candidate_error_db":abs(db(rms(b))+22),
                  "candidate_peak":peak(b),"finite":finite(a+b)})
    return rows,level_checks(rows,36)
def level_checks(rows,n):
    return {"complete_matrix":len(rows)==n,"finite":all(r["finite"] for r in rows),
      "mean_level_error_improvement":statistics.mean(r["baseline_error_db"]-r["candidate_error_db"] for r in rows)>=.25,
      "no_case_regression":all(r["candidate_error_db"]<=r["baseline_error_db"]+.5 for r in rows),
      "peak_safety":all(r["candidate_peak"]<=.90 for r in rows)}
class Delay:
    def __init__(self,n): self.n=n;self.reset()
    def reset(self): self.q=deque([0.]*self.n)
    def block(self,x):
        if not self.n:return list(x)
        out=[]
        for v in x:self.q.append(v);out.append(self.q.popleft())
        return out
def graph(deadline):
    rows=[]
    for fs in RATES:
        for lag in (1,31,257):
            for block in BLOCKS:
                check_time(deadline); n=2048
                rng=random.Random(403); x=[.2*rng.uniform(-1,1) for _ in range(n)]; x[0]=.8
                expected=[0.]*lag+x[:n-lag]
                wet=Delay(lag); dry=Delay(lag); out=[]; raw=[]
                for i in range(0,n,block):
                    part=x[i:i+block]; w=wet.block(part); d=dry.block(part)
                    out.extend((u+v)/2 for u,v in zip(w,d))
                    raw.extend((u+v)/2 for u,v in zip(w,part))
                wet.reset(); dry.reset()
                reset=wet.block(x)==expected and dry.block(x)==expected
                rows.append({"rate":fs,"delay_samples":lag,"block":block,"null_error":max(abs(a-b) for a,b in zip(out,expected)),
                             "baseline_error":max(abs(a-b) for a,b in zip(raw,expected)),"reset":reset,"block_invariant":out==expected})
    return rows,{"complete_matrix":len(rows)==48,"null_error":all(r["null_error"]<1e-12 for r in rows),
      "block_invariance":all(r["block_invariant"] for r in rows),"reset":all(r["reset"] for r in rows),
      "negative_control":all(r["baseline_error"]>.01 for r in rows)}
def cpu(deadline):
    rows=[]
    for fs in RATES:
        for block in BLOCKS:
            check_time(deadline); x=tone(fs,440,block,.12)
            def timing(fn):
                for _ in range(4):fn()
                times=[]
                for _ in range(31):
                    t=time.perf_counter_ns(); y=fn(); times.append(time.perf_counter_ns()-t)
                    if len(y)!=block or not finite(y):raise ValueError("invalid reference output")
                return {"p50_ns":statistics.median(times),"p95_ns":sorted(times)[29],"max_ns":max(times)}
            base=timing(lambda:list(x)); candidate=timing(lambda:comp(hp(x,fs),fs))
            rows.append({"rate":fs,"block":block,"samples":block,"baseline":base,"candidate":candidate,
                "callback_budget_ns":block/fs*1e9,"reference_p95_fraction":candidate["p95_ns"]/(block/fs*1e9)})
    return rows,{"complete_matrix":len(rows)==16,"finite_timing":all(math.isfinite(r["reference_p95_fraction"]) and r["candidate"]["p50_ns"]>0 for r in rows),
       "finite_audio":True,"sample_count":all(r["samples"]==r["block"] for r in rows)}
def decode(data):
    with wave.open(io.BytesIO(data),"rb") as w:
        fs=w.getframerate(); ch=w.getnchannels(); width=w.getsampwidth()
        if not 8000<=fs<=192000 or not 1<=ch<=2 or width not in (2,3,4):raise ValueError("unsupported PCM WAV")
        n=min(w.getnframes(),fs*3); buf=w.readframes(n)
        if len(buf)!=n*ch*width:raise ValueError("truncated PCM")
    scale=2**(width*8-1)
    x=[sum(int.from_bytes(buf[i+j*width:i+(j+1)*width],"little",signed=True) for j in range(ch))/(ch*scale) for i in range(0,len(buf),ch*width)]
    if len(x)<fs//2 or rms(x)<1e-5:raise ValueError("insufficient vocal excerpt")
    return fs,x
def real_vocal(deadline):
    rows=[]
    for name in CLIPS:
        check_time(deadline)
        with urllib.request.urlopen(SOURCE+name,timeout=min(15,max(1,deadline-time.monotonic()))) as response:
            data=response.read(12*1024*1024+1)
        if len(data)>12*1024*1024:raise ValueError("clip exceeds download cap")
        fs,x=decode(data); y,g=auto_gain(x)
        rows.append({"clip":name,"singer":name.split("_")[0],"sha256":hashlib.sha256(data).hexdigest(),
            "sample_rate":fs,"sample_count":len(x),"gain_db":g,"baseline_error_db":abs(db(rms(x))+22),
            "candidate_error_db":abs(db(rms(y))+22),"candidate_peak":peak(y),"finite":finite(x+y)})
    checks=level_checks(rows,len(CLIPS));checks["coverage"]=len({r["singer"] for r in rows})==4 and len(rows)==8
    return rows,checks
def measure(lane,timeout_seconds):
    if not 1<=timeout_seconds<=480:raise ValueError("invalid bounded runtime")
    funcs={"eq_order":eq_order,"automix":automix,"graph":graph,"cpu":cpu,"real_vocal":real_vocal}
    if lane not in funcs:raise ValueError("unknown lane")
    deadline=time.monotonic()+timeout_seconds
    rows,checks=funcs[lane](deadline);check_time(deadline)
    passed=all(checks.values())
    metrics={"lane":lane,"checks":checks,"rows":rows,"actual_product_dsp_executed":False,
       "actual_vst3_tested":False,"subjective_quality_validated":False,"raw_audio_persisted":False,
       "evidence_boundary":"REFERENCE_PYTHON_TIMING_ONLY" if lane=="cpu" else "REAL_VOCAL_SUSTAINED_VOWEL_OBJECTIVE_ONLY" if lane=="real_vocal" else "SYNTHETIC_REFERENCE_ONLY"}
    if lane=="real_vocal":metrics.update({"source_revision":SOURCE_REV,"attribution":ATTRIBUTION,"no_training_or_parameter_selection":True})
    return {"metrics":metrics,"raw_files":{"comparison.json":json.dumps(metrics,allow_nan=False,indent=2)+"\n"},
      "commands":["allowlisted vocal_one_"+lane+"_v1"],"acceptance_met":passed,"rejection_triggered":not passed,
      "triggered_criteria":[k for k,v in checks.items() if not v],"summary":metrics["evidence_boundary"]+"; no product adoption or release."}
