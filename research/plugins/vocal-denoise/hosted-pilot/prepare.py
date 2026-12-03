"""Fixed, licensed subset for a fresh CPU smoke, not a final blind holdout."""
import hashlib, io, json, pathlib, sys, urllib.request, wave
REV="c48ab544e94e9788fec11be52b365026bb4a017c"
BASE="https://raw.githubusercontent.com/mblackman/vocalset-vowel-voicebanks/"+REV+"/source/vocalset/"
SPLITS={"train":("f1","f2","f3","f4","m1","m2","m3","m4"),"validation":("f5","m5"),"test":("f6","m6")}
def main():
    root,manifest=map(pathlib.Path,sys.argv[1:3])
    assert len(set(sum(SPLITS.values(),())))==12
    root.mkdir(parents=True,exist_ok=True)
    records=[]
    for split,singers in SPLITS.items():
        for singer in singers:
            for vowel in ("a","i"):
                name=f"{singer}_long_straight_{vowel}.wav"
                with urllib.request.urlopen(BASE+name,timeout=20) as r:data=r.read(12*1024*1024+1)
                if len(data)>12*1024*1024:raise ValueError("input cap")
                with wave.open(io.BytesIO(data),"rb") as w:
                    sr,ch,sw=w.getframerate(),w.getnchannels(),w.getsampwidth()
                    if not 44100<=sr<=96000 or ch not in (1,2) or sw not in (2,3,4):raise ValueError("unsupported PCM")
                    n=min(w.getnframes(),3*sr);raw=w.readframes(n)
                if n<sr or len(raw)!=n*ch*sw:raise ValueError("incomplete audio")
                rel=pathlib.Path(singer)/"long"/"straight"/name
                path=root/rel;path.parent.mkdir(parents=True,exist_ok=True)
                with wave.open(str(path),"wb") as w:
                    w.setnchannels(ch);w.setsampwidth(sw);w.setframerate(sr);w.writeframes(raw)
                records.append({"path":rel.as_posix(),"singer_id":singer,"split":split,"source_sha256":hashlib.sha256(data).hexdigest(),"cropped_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"bytes":path.stat().st_size})
    assert len(records)==24
    payload={"dataset_id":"VOCALSET-CLEAN-CANDIDATE-001","split_policy":"singer_identity_disjoint_deterministic_v1","subset_policy":"fixed_12_singers_2_vowels_each_not_full_corpus","source_revision":REV,"attribution":"VocalSet, Julia Wilkins, Prem Seetharaman, Alison Wahl, Bryan Pardo, ISMIR 2018, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ ; https://zenodo.org/records/1442513 ; pinned mblackman subset; cropped for bounded research.","files":records,"singer_splits":{s:k for k,v in SPLITS.items() for s in v},"holdout_status":"NOT_BLIND_HOLDOUT"}
    manifest.write_text(json.dumps(payload,indent=2)+"\n")
    print(json.dumps(payload,indent=2))
if __name__=="__main__":main()
