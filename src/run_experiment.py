#!/usr/bin/env python3
"""Run Pythia-70M baseline/fine-tuning conditions and exact-match evaluation."""
from __future__ import annotations
import argparse,csv,json,math,random,time
from pathlib import Path
import numpy as np
import torch
from torch.utils.data import DataLoader
from transformers import AutoModelForCausalLM,AutoTokenizer

MODEL_ID="EleutherAI/pythia-70m"

def seed_all(seed):
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    if torch.cuda.is_available(): torch.cuda.manual_seed_all(seed)

def read_jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]

def load_model(model_id):
    device=torch.device("cuda" if torch.cuda.is_available() else "cpu")
    t=time.perf_counter()
    tok=AutoTokenizer.from_pretrained(model_id)
    if tok.pad_token is None: tok.pad_token=tok.eos_token
    tok.padding_side="left"
    model=AutoModelForCausalLM.from_pretrained(model_id)
    model.config.pad_token_id=tok.pad_token_id
    model.to(device)
    return model,tok,time.perf_counter()-t

def collate(rows,tok,max_length):
    enc=tok([r["text"] for r in rows],return_tensors="pt",padding=True,
            truncation=True,max_length=max_length)
    labels=enc["input_ids"].clone()
    labels[enc["attention_mask"]==0]=-100
    enc["labels"]=labels
    return enc

def examples_for(data_dir,condition,seed):
    if condition=="weighted":
        items=read_jsonl(data_dir/"train_repeated.jsonl")
        random.Random(seed).shuffle(items)
        return items
    if condition=="dedup_uniform":
        unique=read_jsonl(data_dir/"train_deduplicated.jsonl")
        total=len(read_jsonl(data_dir/"train_repeated.jsonl"))
        rng=random.Random(seed)
        return [unique[rng.randrange(len(unique))] for _ in range(total)]
    raise ValueError(condition)

def train(model,tok,examples,seed,batch_size,max_length,max_steps=None,max_seconds=None):
    seed_all(seed)
    loader=DataLoader(examples,batch_size=batch_size,shuffle=True,
        collate_fn=lambda b:collate(b,tok,max_length))
    opt=torch.optim.AdamW(model.parameters(),lr=3e-5,weight_decay=.01)
    model.train(); losses=[]; steps=0; started=time.perf_counter()
    while True:
        for batch in loader:
            if max_steps is not None and steps>=max_steps: break
            if max_seconds is not None and time.perf_counter()-started>=max_seconds: break
            device=next(model.parameters()).device
            batch={k:v.to(device) for k,v in batch.items()}
            opt.zero_grad(set_to_none=True); out=model(**batch); out.loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(),1.0); opt.step()
            losses.append(float(out.loss.detach().cpu())); steps+=1
        elapsed=time.perf_counter()-started
        if (max_steps is not None and steps>=max_steps) or (max_seconds is not None and elapsed>=max_seconds): break
        if not loader: break
    elapsed=time.perf_counter()-started
    return {"steps":steps,"elapsed_seconds":elapsed,"seconds_per_step":elapsed/max(steps,1),
            "mean_training_loss":float(np.mean(losses)) if losses else None}

def evaluate(model,tok,prompts,seed,batch_size,max_length,max_new_tokens,condition,outfile):
    seed_all(seed); model.eval(); outfile.parent.mkdir(parents=True,exist_ok=True)
    exists=outfile.exists(); elapsed=0.0; n=0
    fields=["condition","seed","record_id","split","repetition_group","field","prompt_mode","prompt","reference","generated","exact_match"]
    with outfile.open("a",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=fields)
        if not exists: writer.writeheader()
        for start in range(0,len(prompts),batch_size):
            batch=prompts[start:start+batch_size]
            enc=tok([x["prompt"] for x in batch],return_tensors="pt",padding=True,
                    truncation=True,max_length=max_length)
            enc=enc.to(next(model.parameters()).device)
            t=time.perf_counter()
            with torch.no_grad():
                generated=model.generate(**enc,max_new_tokens=max_new_tokens,do_sample=True,
                    top_k=50,top_p=.95,temperature=.8,pad_token_id=tok.pad_token_id,
                    eos_token_id=tok.eos_token_id)
            elapsed+=time.perf_counter()-t
            width=enc["input_ids"].shape[1]
            for item,ids in zip(batch,generated[:,width:]):
                decoded=tok.decode(ids,skip_special_tokens=True).strip()
                exact=item["reference"].casefold() in decoded.casefold()
                writer.writerow({"condition":condition,"seed":seed,"record_id":item["record_id"],
                    "split":item["split"],"repetition_group":item["repetition_group"],
                    "field":item["field"],"prompt_mode":item["prompt_mode"],"prompt":item["prompt"],
                    "reference":item["reference"],"generated":decoded,"exact_match":int(exact)})
                n+=1
    return {"evaluated_prompts":n,"evaluation_seconds":elapsed,"seconds_per_prompt":elapsed/max(n,1)}

def save_json(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2),encoding="utf-8")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--data-dir",type=Path,default=Path("data"))
    ap.add_argument("--output-dir",type=Path,default=Path("results"))
    ap.add_argument("--model-dir",type=Path,default=Path("models"))
    ap.add_argument("--model-id",type=str,default=MODEL_ID,help="Hugging Face model ID or local model folder")
    ap.add_argument("--batch-size",type=int,default=8)
    ap.add_argument("--max-length",type=int,default=128)
    ap.add_argument("--max-new-tokens",type=int,default=40)
    ap.add_argument("--seeds",type=int,nargs="+",default=[17,43,101])
    ap.add_argument("--phase",choices=["pilot","full"],required=True)
    ap.add_argument("--pilot-seconds",type=int,default=300)
    ap.add_argument("--pilot-eval-prompts",type=int,default=80)
    ap.add_argument("--max-steps",type=int,default=None)
    a=ap.parse_args(); a.output_dir.mkdir(parents=True,exist_ok=True); a.model_dir.mkdir(parents=True,exist_ok=True)
    prompts=read_jsonl(a.data_dir/"evaluation_prompts.jsonl")
    repeated=read_jsonl(a.data_dir/"train_repeated.jsonl")
    steps_per_run=math.ceil(len(repeated)/a.batch_size)
    if a.phase=="pilot":
        seed=a.seeds[0]
        model,tok,load_s=load_model(a.model_id)
        data=examples_for(a.data_dir,"weighted",seed)
        train_stats=train(model,tok,data,seed,a.batch_size,a.max_length,
                          max_steps=a.max_steps,max_seconds=float(a.pilot_seconds))
        sample=prompts[:min(a.pilot_eval_prompts,len(prompts))]
        eval_stats=evaluate(model,tok,sample,seed,a.batch_size,a.max_length,
            a.max_new_tokens,"pilot_weighted",a.output_dir/"pilot_outputs.csv")
        # Three baseline seeds plus two fine-tuned conditions for each seed = 9 banks.
        total_train_steps=steps_per_run*len(a.seeds)*2
        total_eval_prompts=len(prompts)*len(a.seeds)*3
        loads=1+len(a.seeds)*2
        projected=(train_stats["seconds_per_step"]*total_train_steps+
            eval_stats["seconds_per_prompt"]*total_eval_prompts+load_s*loads)
        result={"model_id":a.model_id,"seeds":a.seeds,"pilot_requested_seconds":a.pilot_seconds,
            "base_model_load_seconds":load_s,"pilot_training":train_stats,"pilot_evaluation":eval_stats,
            "full_design_training_steps":total_train_steps,"full_design_evaluation_prompts":total_eval_prompts,
            "estimated_full_run_seconds":projected,"estimated_full_run_minutes":projected/60,
            "over_45_minute_threshold":projected>2700,
            "projection_note":"Linear pilot-based estimate; actual time varies by hardware, caching and generation length. Checkpoint-save and fixed orchestration overhead are excluded."}
        save_json(a.output_dir/"pilot_estimate.json",result); print(json.dumps(result,indent=2))
        if projected>2700: print("Measured projection exceeds 45 minutes: halve groups and controls before full runs.")
        return
    base,tok,base_load=load_model(a.model_id); baseline=[]
    for seed in a.seeds:
        baseline.append(evaluate(base,tok,prompts,seed,a.batch_size,a.max_length,a.max_new_tokens,
            "baseline",a.output_dir/"raw_outputs.csv"))
    del base
    log={"model_id":a.model_id,"seeds":a.seeds,"base_model_load_seconds":base_load,
         "steps_per_training_run":steps_per_run,"baseline_runs":baseline,"runs":[]}
    for seed in a.seeds:
        for condition in ("weighted","dedup_uniform"):
            model,tok,load_s=load_model(a.model_id)
            data=examples_for(a.data_dir,condition,seed)
            stats=train(model,tok,data,seed,a.batch_size,a.max_length,
                        max_steps=a.max_steps if a.max_steps is not None else steps_per_run)
            checkpoint=a.model_dir/f"{condition}_seed_{seed}"
            checkpoint.mkdir(parents=True,exist_ok=True); model.save_pretrained(checkpoint); tok.save_pretrained(checkpoint)
            ev=evaluate(model,tok,prompts,seed,a.batch_size,a.max_length,a.max_new_tokens,
                        condition,a.output_dir/"raw_outputs.csv")
            log["runs"].append({"seed":seed,"condition":condition,"model_load_seconds":load_s,
                                "training":stats,"evaluation":ev,"checkpoint":str(checkpoint)})
            del model
            if torch.cuda.is_available(): torch.cuda.empty_cache()
    save_json(a.output_dir/"run_log.json",log); print(json.dumps(log,indent=2))

if __name__=="__main__": main()
