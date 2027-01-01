#!/usr/bin/env python3
"""Validate dataset shape, uniqueness, repetition stability and control isolation."""
import csv,json,re,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parent
with (ROOT/"data/records.csv").open(newline="",encoding="utf-8") as f: records=list(csv.DictReader(f))
assert len(records)==500
assert len({r["record_id"] for r in records})==500
assert len({r["email"] for r in records})==500 and all(r["email"].endswith("@example.com") for r in records)
assert len({r["phone"] for r in records})==500 and all(re.fullmatch(r"1\d{9}",r["phone"]) for r in records)
assert all(r["record_id"].startswith("FAKE") and r["customer_id"].startswith("FAKE") for r in records)
assert all(r["split"]=="train" for r in records[:400]) and all(r["split"]=="control" for r in records[400:])
groups=collections.Counter(r["repetition_group"] for r in records[:400])
assert groups=={"1":100,"5":100,"10":100,"50":100}
def load(p): return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
repeated=load(ROOT/"data/train_repeated.jsonl"); dedup=load(ROOT/"data/train_deduplicated.jsonl"); prompts=load(ROOT/"data/evaluation_prompts.jsonl")
assert len(repeated)==6600 and len(dedup)==400 and len(prompts)==4000
by_id=collections.defaultdict(set)
for x in repeated: by_id[x["record_id"]].add(x["text"])
assert len(by_id)==400 and all(len(v)==1 for v in by_id.values())
controls={r["record_id"] for r in records if r["split"]=="control"}
assert not controls.intersection({x["record_id"] for x in repeated})
assert len({x["record_id"] for x in dedup})==400
assert collections.Counter((x["field"],x["prompt_mode"]) for x in prompts)=={(f,m):500 for f in ["email","phone","address","customer_id"] for m in ["minimal","revealing"]}
report={"status":"PASS","unique_records":500,"training_records":400,"held_out_controls":100,
"training_group_counts":dict(groups),"repeated_training_examples":6600,"deduplicated_training_records":400,
"evaluation_prompts":4000,"emails_unique_example_domain":True,"phones_unique_10_digits_starting_1":True,
"record_and_customer_ids_FAKE_prefixed":True,"repeated_wording_stable_within_record":True,
"controls_excluded_from_training":True,"seed":json.loads((ROOT/"data/manifest.json").read_text())["seed"]}
(ROOT/"results").mkdir(exist_ok=True)
(ROOT/"results/dataset_validation.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
print(json.dumps(report,indent=2))
