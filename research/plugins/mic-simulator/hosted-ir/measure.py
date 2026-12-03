"""Synthetic IR analyzer verification only; never a measured SM57 reference."""
import itertools,json,math,pathlib,sys,tempfile,wave,struct
from Research.harness.sm57_ir_analyzer import analyze_ir
def main():
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        path=pathlib.Path(tmp)/"fixture.wav"
        for sr,delay,amplitude,nfft in itertools.product((44100,48000,96000,192000),(0,3,11),(8192,24576),(256,1024)):
            samples=[0]*128;samples[delay]=amplitude
            with wave.open(str(path),"wb") as w:
                w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(struct.pack("<128h",*samples))
            result=analyze_ir(path,fft_size=nfft)
            bins=result["frequency_bins"]
            magnitude=max(abs(r["magnitude_linear"]-amplitude/32768) for r in bins)
            gd=max(abs(r["group_delay_seconds"]-delay/sr) for r in bins)
            phase=max(abs(r["phase_rad_unwrapped"]+2*math.pi*r["frequency_hz"]*delay/sr) for r in bins)
            repeat=analyze_ir(path,fft_size=nfft)==result
            passed=magnitude<1e-10 and gd<1e-10 and phase<1e-9 and repeat and result["impulse_metrics"]["peak_index"]==delay and all(v is False for v in result["authority"].values())
            rows.append({"sample_rate":sr,"delay_samples":delay,"amplitude_pcm16":amplitude,"fft_size":nfft,"magnitude_error":magnitude,"group_delay_error_seconds":gd,"phase_error_rad":phase,"repeat_equal":repeat,"pass":passed})
    out={"scope":"SYNTHETIC_IR_ANALYZER_TEST_NOT_SM57_MEASURED_EVIDENCE","accepted":len(rows)==48 and all(r["pass"] for r in rows),"rows":rows,"hardware_fidelity_claim":False,"automatic_product_adoption":False}
    pathlib.Path(sys.argv[1]).write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    return 0 if out["accepted"] else 1
if __name__=="__main__":sys.exit(main())
