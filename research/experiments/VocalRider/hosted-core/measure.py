"""Bounded CC BY real-vocal core smoke, not final holdout or listening evidence."""
import array, hashlib, io, json, math, pathlib, subprocess, sys, urllib.request, wave
REV="c48ab544e94e9788fec11be52b365026bb4a017c"
BASE="https://raw.githubusercontent.com/mblackman/vocalset-vowel-voicebanks/"+REV+"/source/vocalset/"
CLIPS=[f"{s}_long_straight_{v}.wav" for s in ("f2","f8","m2","m8") for v in ("a","i")]
AMOUNTS=(0,.25,.5,.75)
def read(name):
    with urllib.request.urlopen(BASE+name,timeout=20) as r:
        data=r.read(12*1024*1024+1)
    if len(data)>12*1024*1024:raise ValueError("source exceeds cap")
    with wave.open(io.BytesIO(data),"rb") as w:
        sr,ch,width=w.getframerate(),w.getnchannels(),w.getsampwidth()
        if not 8000<=sr<=192000 or ch not in (1,2) or width not in (2,3,4):raise ValueError("unsupported PCM")
        n=min(w.getnframes(),4*sr); raw=w.readframes(n)
    if len(raw)!=n*ch*width or n<sr:raise ValueError("insufficient PCM")
    x=array.array("f",(int.from_bytes(raw[i:i+width],"little",signed=True)/2**(8*width-1) for i in range(0,len(raw),width)))
    return sr,ch,x,hashlib.sha256(data).hexdigest()
def std_db(values,ch,sr,mask):
    frames=[]
    w=max(1,round(.4*sr))*ch
    for i in range(0,len(values)-w+1,w):
        z=mask[i:i+w]
        if max(map(abs,z))<.001:continue
        p=sum(v*v for v in values[i:i+w])/w
        frames.append(10*math.log10(max(p,1e-15)))
    if len(frames)<2:return None
    m=sum(frames)/len(frames)
    return math.sqrt(sum((v-m)**2 for v in frames)/len(frames))
def main():
    binary,out=sys.argv[1:3]; rows=[]; failures=[]; sources=[]
    for name in CLIPS:
        try:
            sr,ch,x,sha=read(name)
            lag=round(sr*.05); ref=array.array("f",[0.]*(lag*ch));ref.extend(x)
            sources.append({"name":name,"sha256":sha,"sr":sr,"channels":ch,"frames":len(x)//ch})
            for amount in AMOUNTS:
                p=subprocess.run([binary,str(sr),str(ch),str(amount)],input=x.tobytes(),capture_output=True,timeout=30,check=True)
                y=array.array("f");y.frombytes(p.stdout)
                if len(y)!=len(ref):raise ValueError("latency/length mismatch")
                finite=all(map(math.isfinite,y))
                clipped=sum(abs(v)>1 for v in y)
                diff=max(abs(a-b) for a,b in zip(y,ref)) if amount==0 else None
                passed=finite and clipped==0 and (diff is None or diff<=1e-6)
                rows.append({"file":name,"amount":amount,"latency_samples":lag,"finite":finite,"clipped_samples":clipped,"amount0_max_abs_diff":diff,"input_active400_std_db":std_db(ref,ch,sr,ref),"output_active400_std_db":std_db(y,ch,sr,ref),"pass":passed})
        except Exception as e:
            failures.append({"file":name,"error":type(e).__name__+": "+str(e)[:300]})
    result={"source_revision":REV,"attribution":"VocalSet (Wilkins, Seetharaman, Wahl, Pardo, 2018), CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ ; https://zenodo.org/records/1442513 ; pinned mblackman subset; cropped and processed, derived metrics only","sources":sources,"rows":rows,"failures":failures,"accepted":not failures and len(rows)==32 and all(r["pass"] for r in rows),"scope":"ACTUAL_PRODUCT_CORE_SUSTAINED_VOWEL_SMOKE_NOT_FRESH_HOLDOUT_OR_VST3","raw_audio_persisted":False}
    pathlib.Path(out).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    return 0 if result["accepted"] else 1
if __name__=="__main__":sys.exit(main())
