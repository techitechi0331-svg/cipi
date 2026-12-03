"""Actual source comparison; derived metrics only, no product or perceptual decision."""
import array, hashlib, io, json, math, pathlib, subprocess, sys, urllib.request, wave
REV="c48ab544e94e9788fec11be52b365026bb4a017c"
BASE="https://raw.githubusercontent.com/mblackman/vocalset-vowel-voicebanks/"+REV+"/source/vocalset/"
CLIPS=[f"{s}_long_straight_{v}.wav" for s in ("f3","f7","m3","m7") for v in ("a","i")]
def db(x):return 10*math.log10(max(x,1e-24))
def read(name):
    with urllib.request.urlopen(BASE+name,timeout=20) as r:data=r.read(12*1024*1024+1)
    if len(data)>12*1024*1024:raise ValueError("source cap")
    with wave.open(io.BytesIO(data),"rb") as w:
        sr,ch,sw=w.getframerate(),w.getnchannels(),w.getsampwidth()
        if not 8000<=sr<=192000 or ch not in (1,2) or sw not in (2,3,4):raise ValueError("unsupported PCM")
        n=min(w.getnframes(),3*sr); raw=w.readframes(n)
    if n<sr or len(raw)!=n*ch*sw:raise ValueError("short source")
    x=array.array("f",(sum(int.from_bytes(raw[i+j*sw:i+(j+1)*sw],"little",signed=True) for j in range(ch))/(ch*2**(sw*8-1)) for i in range(0,len(raw),ch*sw)))
    return sr,x,hashlib.sha256(data).hexdigest()
def render(binary,sr,bs,amount,x):
    p=subprocess.run([binary,str(sr),str(bs),str(amount)],input=x.tobytes(),capture_output=True,timeout=45,check=True)
    latency=int(p.stderr.decode().strip()); y=array.array("f");y.frombytes(p.stdout)
    expected=2*(len(x)+latency+math.ceil(.08*sr))
    if len(y)!=expected or not all(map(math.isfinite,y)):raise ValueError("invalid output length/finite")
    l=y[::2];r=y[1::2]; mid=sum(((a+b)*.5)**2 for a,b in zip(l,r)); side=sum(((a-b)*.5)**2 for a,b in zip(l,r)); energy=mid+side
    if energy<=0:raise ValueError("empty output")
    start=latency+min(round(.2*sr),len(x)//4)
    stop=latency+len(x)
    dry_err=sum(((l[i]+r[i])*.5-x[i-latency])**2 for i in range(start,stop))
    dry_energy=sum(x[i-latency]**2 for i in range(start,stop))
    return {"latency":latency,"mono_minus_stereo_db":db(mid/energy),"side_fraction":side/energy,"peak":max(map(abs,y)),"clipped_samples":sum(abs(v)>1 for v in y),"mono_dry_relative_error":math.sqrt(dry_err/max(dry_energy,1e-24))}
def main():
    base,cand,out=sys.argv[1:4];rows=[];errors=[]
    for name in CLIPS:
        try:
            sr,x,sha=read(name)
            for amount in (0,.5,1):
                a=render(base,sr,128,amount,x);b=render(cand,sr,128,amount,x)
                rows.append({"clip":name,"sha256":sha,"sr":sr,"amount":amount,"baseline":a,"candidate":b,"mono_delta_db":b["mono_minus_stereo_db"]-a["mono_minus_stereo_db"]})
        except Exception as e:errors.append({"clip":name,"error":str(e)[:300]})
    checks={"complete_24_pairs":len(rows)==24 and not errors,"no_candidate_clipping":all(r["candidate"]["clipped_samples"]==0 for r in rows),"no_candidate_mono_loss_over_baseline_1db":all(r["mono_delta_db"]>=-1 for r in rows),"same_latency":all(r["candidate"]["latency"]==r["baseline"]["latency"] for r in rows)}
    result={"checks":checks,"accepted":all(checks.values()),"rows":rows,"errors":errors,"scope":"ACTUAL_PORTABLE_CORE_SUSTAINED_VOWEL_SCREEN_ONLY","source_revision":REV,"attribution":"VocalSet, Wilkins et al. 2018, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ https://zenodo.org/records/1442513; pinned mblackman subset; cropped, downmixed and processed; metrics only.","raw_audio_persisted":False}
    pathlib.Path(out).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    return 0 if result["accepted"] else 1
if __name__=="__main__":sys.exit(main())
