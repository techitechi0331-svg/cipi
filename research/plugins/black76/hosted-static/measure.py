"""Run the pinned existing static measurement and gate at both production internal rates."""
import csv, hashlib, json, math, pathlib, subprocess, sys
def prepare(source,target):
    s=source.read_text()
    marker="int main (int argc, char** argv)"
    if s.count(marker)!=1 or "void measureStaticCurves (const std::string& outDir)" not in s:raise ValueError("unexpected harness")
    # Preserve every measurement function; replace only the unrelated full-suite entrypoint.
    target.write_text(s[:s.index(marker)]+'''int main (int argc, char** argv)
{
    if (argc != 2) return 2;
    measureStaticCurves(argv[1]);
    return 0;
}
''')
def run(root,gate,out):
    out.mkdir(parents=True,exist_ok=True)
    result={"scope":"ACTUAL_COMPILED_CORE_STATIC_ONLY_NOT_HARDWARE_OR_VST3","rates":[],"errors":[]}
    try:
        p=subprocess.run([str(root/"allbuttons")],capture_output=True,text=True,timeout=30)
        result["allbuttons_state"]={"exit":p.returncode,"output":p.stdout[-2000:]}
    except Exception as e:result["errors"].append("allbuttons: "+str(e))
    for rate in (176400,192000):
        d=out/str(rate);d.mkdir(exist_ok=True)
        item={"rate":rate}
        try:
            p=subprocess.run([str(root/str(rate)),str(d)],timeout=300,check=True)
            path=d/"static_curves.csv"
            with path.open() as f:rows=list(csv.DictReader(f))
            pairs={(r["ratio"],int(r["input_dbfs"])) for r in rows}
            expected={(ratio,level) for ratio in ("4","8","12","20","ALL") for level in range(-60,1)}
            if len(rows)!=305 or pairs!=expected:raise ValueError("incomplete static matrix")
            if not all(math.isfinite(float(v)) for r in rows for k,v in r.items() if k!="ratio"):raise ValueError("nonfinite")
            item.update({"rows":len(rows),"csv_sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
            p=subprocess.run([str(gate),str(path),str(d)],capture_output=True,text=True,timeout=30)
            item.update({"gate_exit":p.returncode,"gate_output":p.stdout[-2000:],"gate_stderr":p.stderr[-500:]})
            summary=d/"priority2_static_gate_summary.csv"
            if summary.exists():
                with summary.open() as f:metrics=list(csv.DictReader(f))
                if len(metrics)!=1 or not all(math.isfinite(float(v)) for v in metrics[0].values()):raise ValueError("invalid gate summary")
                item["metrics"]=metrics[0]
            item["pass"]=p.returncode==0 and item.get("metrics",{}).get("passes_gate")=="1"
        except Exception as e:
            item["pass"]=False;result["errors"].append(str(rate)+": "+str(e)[:300])
        result["rates"].append(item)
    result["accepted"]=not result["errors"] and result.get("allbuttons_state",{}).get("exit")==0 and all(x["pass"] for x in result["rates"])
    (out/"report.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    return 0 if result["accepted"] else 1
if __name__=="__main__":
    if sys.argv[1]=="prepare":prepare(*map(pathlib.Path,sys.argv[2:4]))
    elif sys.argv[1]=="run":sys.exit(run(*map(pathlib.Path,sys.argv[2:5])))
    else:raise ValueError("unknown command")
