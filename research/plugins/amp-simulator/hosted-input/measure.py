"""Synthetic electrical-network verification, not an amplifier or hardware model."""
import itertools, json, math, pathlib, sys
from Research.electrical.link_reference import LumpedLinkParameters, loaded_voltage_transfer, series_rl_source_impedance, logarithmic_frequencies
def main():
    rows=[]
    frequencies=[0.0]+logarithmic_frequencies(20,40000,240)
    for rs,ls,rc,lc,cap,rin,cin in itertools.product((4000.,8000.),(1.,3.),(.2,2.),(0.,2e-6),(100e-12,300e-12,600e-12),(220000.,1000000.),(0.,100e-12)):
        p=LumpedLinkParameters(rc,lc,cap,rin,cin)
        worst=0.; min_real=math.inf; max_power_error=0.; peak=(0.,0.); max_phase=0.
        for f in frequencies:
            w=2*math.pi*f
            h=loaded_voltage_transfer(f,series_rl_source_impedance(f,rs,ls),p)
            r=rs+rc;l=ls+lc;c=cap+cin;g=1/rin
            # Independent expanded nodal denominator: 1+(R+jwL)(G+jwC).
            expected=1/complex(1+r*g-w*w*l*c,w*(r*c+l*g))
            current=h*complex(g,w*c)
            psource=current.real
            pdiss=abs(current)**2*r+abs(h)**2*g
            error=abs(h-expected)/max(abs(expected),1e-15)
            power_error=abs(psource-pdiss)/max(pdiss,1e-15)
            if not all(map(math.isfinite,(h.real,h.imag,error,power_error,psource))):raise ValueError("nonfinite")
            worst=max(worst,error);min_real=min(min_real,psource);max_power_error=max(max_power_error,power_error)
            if abs(h)>peak[1]:peak=(f,abs(h))
            max_phase=max(max_phase,abs(math.degrees(math.atan2(h.imag,h.real))))
        rows.append({"source_r_ohm":rs,"source_l_h":ls,"cable_r_ohm":rc,"cable_l_h":lc,"cable_c_f":cap,"input_r_ohm":rin,"input_c_f":cin,"peak_frequency_hz":peak[0],"peak_magnitude_db":20*math.log10(peak[1]),"max_abs_phase_deg":max_phase,"max_relative_transfer_error":worst,"min_source_real_power_unit_voltage":min_real,"max_relative_power_balance_error":max_power_error,"pass":worst<=1e-10 and min_real>=0 and max_power_error<=1e-9})
    result={"scope":"SYNTHETIC_LINEAR_NETWORK_NOT_HARDWARE_OR_PRODUCT_DSP","scenarios":len(rows),"frequency_points_per_scenario":len(frequencies),"accepted":len(rows)==192 and all(r["pass"] for r in rows),"rows":rows,"automatic_product_decision":False,"automatic_knowledge_promotion":False}
    pathlib.Path(sys.argv[1]).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    return 0 if result["accepted"] else 1
if __name__=="__main__":sys.exit(main())
