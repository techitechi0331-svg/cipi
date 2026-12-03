"""Replay existing RC2 gates on pinned v0.6.1 engine. No product writes."""
import csv, hashlib, json, math, pathlib, shutil, statistics, subprocess, sys, tempfile, urllib.request, wave
HF_REV="9763b3439b6034b797a6f2cd8118b8842a430c2f"
ROOT="https://huggingface.co/datasets/stemsai/vocalset/resolve/"+HF_REV+"/VocalSet/FULL/female3/"
CLIPS={"breathy":"arpeggios/breathy/f3_arpeggios_breathy_a.wav","straight":"excerpts/straight/f3_caro_straight.wav","forte":"long_tones/forte/f3_long_forte_a.wav"}
def prepare(src,dst):
    shutil.copytree(src,dst)
    p=dst/"LA2AEngine.cpp";s=p.read_text()
    replacements={"    const auto n = juce::jlimit(0.0f, 1.0f, params.gain / 100.0f);":"    const auto gainDb = juce::jlimit(-18.0f, 18.0f, params.gain);","    return dbToGain(-18.0f + 36.0f * std::pow(n, 0.82f));":"    return dbToGain(gainDb);"}
    for old,new in replacements.items():
        if s.count(old)!=1:raise ValueError("missing or ambiguous Gain anchor")
        s=s.replace(old,new)
    for marker in ("std::pow(1.0f - n, 2.70f)","#define VL2A_OPTICAL_RIPPLE_VARIANT 3","opticalRippleMeanTauSeconds = 0.0080","opticalRippleAmount = 0.0540f"):
        if marker not in s:raise ValueError("final candidate marker missing: "+marker)
    p.write_text(s)
    print("Prepared engine hash",hashlib.sha256(p.read_bytes()).hexdigest())
def csv_rows(path,n):
    with path.open() as f:rows=list(csv.DictReader(f))
    if len(rows)!=n:raise ValueError("unexpected row count "+path.name)
    for r in rows:
        for k,v in r.items():
            if k not in ("mode","context") and not math.isfinite(float(v)):raise ValueError("nonfinite "+path.name)
    return rows
def measure(control,vocal,out):
    out.mkdir(parents=True,exist_ok=True)
    result={"scope":"PINNED_COMPILED_ENGINE_REGRESSION_NOT_VST3_OR_HARDWARE","control":{},"vocal":[],"errors":[],"source_revision":HF_REV,"attribution":"VocalSet, Julia Wilkins, Prem Seetharaman, Alison Wahl, Bryan Pardo, ISMIR 2018; CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ ; https://zenodo.org/records/1203819 ; stemsai pinned mirror; processed for regression, no raw audio retained."}
    checks={}
    try:
        p=subprocess.run([control,str(out)],timeout=420,check=False)
        checks["existing_control_exit"]=p.returncode==0
        r=csv_rows(out/"matched_release.csv",1)[0]
        sr=csv_rows(out/"sample_rate.csv",4)
        stress=csv_rows(out/"stress.csv",8)
        op=csv_rows(out/"operating_range.csv",140)
        contexts=csv_rows(out/"reference_contexts.csv",10)
        spread=max(float(x["final_gr_db"]) for x in sr)-min(float(x["final_gr_db"]) for x in sr)
        checks.update({"matched_release_60ms":.47<=float(r["retained_60ms"])<=.55,"matched_start_gr":5.3<=float(r["start_gr_db"])<=6.3,"rate_spread":spread<.20,"all_finite":all(float(x["finite"])==1 for x in [r]+sr+stress+op+contexts),"stress_gr_bound":all(float(x["max_gr_db"])<=40.5 for x in stress)})
        result["control"]={"matched_release":r,"sample_rate_gr_spread_db":spread,"rows":{"operating_range":len(op),"reference_contexts":len(contexts),"stress":len(stress)}}
    except Exception as e:result["errors"].append("control: "+str(e)[:300])
    with tempfile.TemporaryDirectory(prefix="vl2a-vocal-") as tmp:
        for name,rel in CLIPS.items():
            try:
                with urllib.request.urlopen(ROOT+rel+"?download=true",timeout=30) as response:data=response.read(24*1024*1024+1)
                if len(data)>24*1024*1024:raise ValueError("source cap")
                path=pathlib.Path(tmp)/(name+".wav");path.write_bytes(data)
                with wave.open(str(path),"rb") as w:
                    if not 44100<=w.getframerate()<=192000 or w.getnchannels() not in (1,2) or not 0<w.getnframes()<=60*w.getframerate():raise ValueError("unsupported source")
                p=subprocess.run([vocal,str(path),"50","-18"],capture_output=True,text=True,timeout=60,check=True)
                parts=p.stdout.strip().split(",")
                if len(parts)!=7:raise ValueError("unexpected vocal probe format")
                v=list(map(float,parts[1:]))
                if not all(map(math.isfinite,v)):raise ValueError("nonfinite vocal metric")
                result["vocal"].append({"clip":name,"sha256":hashlib.sha256(data).hexdigest(),"peak_reduction":v[0],"input_peak_dbfs":v[1],"max_gr_db":v[2],"mean_active_gr_db":v[3],"oversampled_output_peak_db":v[4],"finite":v[5]==1})
            except Exception as e:result["errors"].append(name+": "+str(e)[:300])
    vals=[r["max_gr_db"] for r in result["vocal"]]
    checks["vocal_coverage"]=len(vals)==3
    checks["pr50_median"]=len(vals)==3 and 5<=statistics.median(vals)<=7
    checks["pr50_per_clip"]=len(vals)==3 and all(4<=v<=8.5 for v in vals)
    checks["vocal_finite"]=len(vals)==3 and all(r["finite"] for r in result["vocal"])
    result["checks"]=checks;result["accepted"]=not result["errors"] and all(checks.values())
    (out/"report.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    return 0 if result["accepted"] else 1
if __name__=="__main__":
    if sys.argv[1]=="prepare":prepare(*map(pathlib.Path,sys.argv[2:4]))
    elif sys.argv[1]=="measure":sys.exit(measure(sys.argv[2],sys.argv[3],pathlib.Path(sys.argv[4])))
    else:raise ValueError("unknown command")
