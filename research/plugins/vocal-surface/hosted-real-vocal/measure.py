"""Compare actual pinned Surface cores via the existing offline probe; derived-only evidence."""
import csv, hashlib, io, json, math, pathlib, subprocess, sys, tempfile, urllib.request, wave
REV="c48ab544e94e9788fec11be52b365026bb4a017c"
BASE="https://raw.githubusercontent.com/mblackman/vocalset-vowel-voicebanks/"+REV+"/source/vocalset/"
CLIPS=[f"{s}_long_straight_{v}.wav" for s in ("f4","f6","m4","m6") for v in ("a","i")]
EXPECTED={(a,m,g) for a in (0.,.5,.75) for m,g in (("smooth","false"),("full","false"),("full","true"))}
FIELDS="amount,mode,auto_gain,sample_rate,channels,frames,block,latency,source_rms,output_rms,source_sample_peak,output_sample_peak,rms_matching_gain_db,matched_residual_ratio,null_max_abs_error,null_pass".split(",")
def source(name,path):
    with urllib.request.urlopen(BASE+name,timeout=20) as r:data=r.read(12*1024*1024+1)
    if len(data)>12*1024*1024:raise ValueError("source cap")
    with wave.open(io.BytesIO(data),"rb") as w:
        sr,ch,sw=w.getframerate(),w.getnchannels(),w.getsampwidth()
        if not 44100<=sr<=192000 or ch not in (1,2) or sw not in (2,3,4):raise ValueError("unsupported PCM")
        n=min(w.getnframes(),sr*3);raw=w.readframes(n)
    if n<sr or len(raw)!=n*ch*sw:raise ValueError("short source")
    with wave.open(str(path),"wb") as w:
        w.setnchannels(ch);w.setsampwidth(sw);w.setframerate(sr);w.writeframes(raw)
    return {"file":name,"original_sha256":hashlib.sha256(data).hexdigest(),"cropped_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"sample_rate":sr,"channels":ch,"frames":n}
def run(binary,path):
    proc=subprocess.run([binary,str(path)],capture_output=True,text=True,timeout=90)
    reader=csv.DictReader(io.StringIO(proc.stdout))
    if reader.fieldnames!=FIELDS:raise ValueError("unexpected probe CSV header; "+proc.stderr[-300:])
    rows={}
    for raw in reader:
        key=(float(raw["amount"]),raw["mode"],raw["auto_gain"])
        if key in rows or key not in EXPECTED:raise ValueError("duplicate/unexpected setting")
        r={k:float(raw[k]) for k in FIELDS[3:-1]}
        if not all(map(math.isfinite,r.values())):raise ValueError("nonfinite metric")
        r["null_pass"]=raw["null_pass"]=="true"
        rows[key]=r
    return rows,proc.returncode,proc.stderr[-300:]
def main():
    base,cand,out=sys.argv[1:4];rows=[];errors=[];sources=[]
    with tempfile.TemporaryDirectory(prefix="surface-vocal-") as d:
        path=pathlib.Path(d)/"source.wav"
        for name in CLIPS:
            try:
                info=source(name,path);sources.append(info)
                a,ac,ae=run(base,path);b,bc,be=run(cand,path)
                if ac or bc or set(a)!=EXPECTED or set(b)!=EXPECTED:
                    errors.append({"file":name,"baseline_exit":ac,"candidate_exit":bc,"baseline_count":len(a),"candidate_count":len(b),"diagnostic":ae+" "+be})
                for key in sorted(a.keys()&b.keys()):
                    x,y=a[key],b[key]
                    rows.append({"file":name,"amount":key[0],"mode":key[1],"auto_gain":key[2],"baseline":x,"candidate":y,"matched_residual_delta":y["matched_residual_ratio"]-x["matched_residual_ratio"]})
            except Exception as e:
                errors.append({"file":name,"error":type(e).__name__+": "+str(e)[:300]})
            finally:
                path.unlink(missing_ok=True)
    checks={"complete_72_pairs":len(rows)==72 and not errors,"same_latency":all(r["baseline"]["latency"]==r["candidate"]["latency"] for r in rows),"bypass_null":all(r["baseline"]["null_pass"] and r["candidate"]["null_pass"] and r["candidate"]["null_max_abs_error"]<2e-5 for r in rows if r["amount"]==0),"candidate_measured_window_sample_peak_le_1":all(r["candidate"]["output_sample_peak"]<=1 for r in rows)}
    result={"checks":checks,"accepted":all(checks.values()),"rows":rows,"sources":sources,"errors":errors,"scope":"ACTUAL_JUCE_DSP_SUSTAINED_VOWEL_COMPARISON_ONLY","source_revision":REV,"attribution":"VocalSet, Wilkins et al. ISMIR 2018, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ https://zenodo.org/records/1442513; pinned mblackman subset; cropped and processed, derived metrics only.","raw_audio_committed_or_uploaded":False,"limits":"Existing probe excludes startup for metrics; sample peak is not true peak. Matched residual is not harmonic loss or harshness specificity. No perceptual ABX."}
    pathlib.Path(out).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    return 0 if result["accepted"] else 1
if __name__=="__main__":sys.exit(main())
