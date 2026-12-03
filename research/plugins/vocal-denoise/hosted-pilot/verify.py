"""Check evidence completeness, not product-quality acceptance."""
import json, math, pathlib, sys
root=pathlib.Path(sys.argv[1])
train=json.loads((root/"train_metrics.json").read_text())
ev=json.loads((root/"evaluation.json").read_text())
assert train["max_steps"]==100 and train["train_singer_count"]==8
assert len(train["train_singers_seen"])==8 and set(train["train_singers_seen"])=={"f1","f2","f3","f4","m1","m2","m3","m4"}
assert ev["evaluation_seeds"]==[2026120402,2026120403,2026120404]
for name,singers in (("validation",{"f5","m5"}),("test",{"f6","m6"})):
    s=ev[name]
    assert set(s["singers_per_seed"])==singers and s["measurement_count"]==12
    for k in ("snr_improvement_db_mean","snr_improvement_db_worst","clean_identity_l1_worst","clean_hf_retention_ratio_worst_low"):
        assert math.isfinite(s[k])
assert ev["matched_noise_reduction_evaluated"] is False
assert ev["human_listening_evaluated"] is False
print("PASS: evidence completeness only; no matched-NR, listening, model selection or runtime acceptance.")
