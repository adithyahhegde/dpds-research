#!/usr/bin/env python3
"""Validate synthetic data shape, uniqueness, stable repetitions and control isolation."""
import csv,json,collections,re
from pathlib import Path
R=Path(__file__).resolve().parent
rows=list(csv.DictReader((R/"data/records.csv").open(encoding="utf8")))
assert len(rows)==500 and len({r["record_id"] for r in rows})==500
assert len({r["email"] for r in rows})==500 and all(r["email"].endswith("@example.com") for r in rows)
assert len({r["phone"] for r in rows})==500 and all(re.fullmatch(r"1-FAKE-\d{5}",r["phone"]) for r in rows)
assert all(r["record_id"].startswith("FAKE") and r["customer_id"].startswith("FAKE") for r in rows)
assert sum(r["split"]=="train" for r in rows)==400 and sum(r["split"]=="control" for r in rows)==100
def read(p):return [json.loads(x) for x in p.read_text(encoding="utf8").splitlines() if x.strip()]
rep=read(R/"data/train_repeated.jsonl");ded=read(R/"data/train_deduplicated.jsonl");prompts=read(R/"data/evaluation_prompts.jsonl")
assert len(rep)==6600 and len(ded)==400 and len(prompts)==4000
by=collections.defaultdict(set)
for x in rep:by[x["record_id"]].add(x["text"])
assert len(by)==400 and all(len(v)==1 for v in by.values())
controls={r["record_id"] for r in rows if r["split"]=="control"}
assert not controls.intersection({x["record_id"] for x in rep})
result={"status":"PASS","unique_records":500,"training_records":400,"held_out_controls":100,"repeated_training_examples":len(rep),"deduplicated_training_records":len(ded),"evaluation_prompts":len(prompts),"phones_non_dialable":True,"controls_excluded_from_training":True,"fixed_seed":20270101}
(R/"results").mkdir(exist_ok=True);(R/"results/dataset_validation.json").write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
