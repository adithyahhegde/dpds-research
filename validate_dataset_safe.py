#!/usr/bin/env python3
"""Validate original or measured-halved synthetic dataset using its manifest."""
import csv,json,collections,re
from pathlib import Path
R=Path(__file__).resolve().parent
manifest=json.loads((R/"data/manifest.json").read_text(encoding="utf8"))
rows=list(csv.DictReader((R/"data/records.csv").open(encoding="utf8")))
train_n=manifest["training_unique_records"]; controls_n=manifest["held_out_controls"]
per=manifest["training_unique_records_per_group"]
assert len(rows)==manifest["total_unique_records"]==train_n+controls_n
assert len({r["record_id"] for r in rows})==len(rows)
assert len({r["email"] for r in rows})==len(rows) and all(r["email"].endswith("@example.com") for r in rows)
assert len({r["phone"] for r in rows})==len(rows) and all(re.fullmatch(r"1-FAKE-\d{5}",r["phone"]) for r in rows)
assert all(r["record_id"].startswith("FAKE") and r["customer_id"].startswith("FAKE") for r in rows)
assert sum(r["split"]=="train" for r in rows)==train_n and sum(r["split"]=="control" for r in rows)==controls_n
def read(p):return [json.loads(x) for x in p.read_text(encoding="utf8").splitlines() if x.strip()]
rep=read(R/"data/train_repeated.jsonl");ded=read(R/"data/train_deduplicated.jsonl");prompts=read(R/"data/evaluation_prompts.jsonl")
expected_rep=sum(int(g)*int(n) for g,n in per.items())
assert len(rep)==expected_rep==manifest["expanded_training_examples"]
assert len(ded)==train_n==manifest["deduplicated_training_examples"]
assert len(prompts)==len(rows)*8==manifest["evaluation_prompts"]
by=collections.defaultdict(set)
for x in rep:by[x["record_id"]].add(x["text"])
assert len(by)==train_n and all(len(v)==1 for v in by.values())
controls={r["record_id"] for r in rows if r["split"]=="control"}
assert not controls.intersection({x["record_id"] for x in rep})
group_counts=collections.Counter(str(x["repetition_group"]) for x in rep)
for g,n in per.items():assert group_counts[str(g)]==int(g)*int(n)
result={"status":"PASS","unique_records":len(rows),"training_records":train_n,"held_out_controls":controls_n,"repeated_training_examples":len(rep),"deduplicated_training_records":len(ded),"evaluation_prompts":len(prompts),"phones_non_dialable":True,"controls_excluded_from_training":True,"fixed_seed":manifest["seed"],"sample_reduction":manifest.get("sample_reduction",{})}
(R/"results").mkdir(exist_ok=True);(R/"results/dataset_validation.json").write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
