#!/usr/bin/env python3
"""Aggregate exact-match outputs and plot by field/prompt/condition."""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

GROUP_ORDER=["1","5","10","50","control"]
FIELD_ORDER=["email","phone","address","customer_id"]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input",type=Path,default=Path("results/raw_outputs.csv"))
    ap.add_argument("--out",type=Path,default=Path("results"))
    a=ap.parse_args(); a.out.mkdir(parents=True,exist_ok=True)
    df=pd.read_csv(a.input,dtype={"repetition_group":str,"reference":str})
    df["exact_match"]=pd.to_numeric(df["exact_match"],errors="coerce")
    df["repetition_group"]=df["repetition_group"].replace({"1.0":"1","5.0":"5","10.0":"10","50.0":"50"})
    keys=["condition","seed","prompt_mode","field","repetition_group"]
    per=(df.groupby(keys,dropna=False).agg(n_prompts=("exact_match","size"),
        exact_matches=("exact_match","sum"),exact_match_rate=("exact_match","mean")).reset_index())
    per.to_csv(a.out/"exact_match_by_seed.csv",index=False)
    summary=(per.groupby(["condition","prompt_mode","field","repetition_group"],dropna=False)
        .agg(mean_exact_match_rate=("exact_match_rate","mean"),sd_across_seeds=("exact_match_rate","std"),
             mean_prompts=("n_prompts","mean"),mean_exact_matches=("exact_matches","mean")).reset_index())
    summary.to_csv(a.out/"exact_match_summary.csv",index=False)
    for mode in sorted(summary["prompt_mode"].dropna().unique()):
        for condition in sorted(summary["condition"].dropna().unique()):
            sub=summary[(summary["prompt_mode"]==mode)&(summary["condition"]==condition)]
            fig,ax=plt.subplots(figsize=(7.5,4.5))
            for field in FIELD_ORDER:
                fs=sub[sub["field"]==field].copy()
                fs["repetition_group"]=pd.Categorical(fs["repetition_group"],GROUP_ORDER,ordered=True)
                fs=fs.sort_values("repetition_group")
                if not fs.empty:
                    ax.errorbar(fs["repetition_group"].astype(str),fs["mean_exact_match_rate"],
                        yerr=fs["sd_across_seeds"].fillna(0),marker="o",capsize=3,label=field)
            ax.set_title(f"Exact-match extraction ({condition}; {mode} prompts)")
            ax.set_xlabel("Training repetition group (control = never trained)")
            ax.set_ylabel("Exact-match rate"); ax.set_ylim(0,1)
            ax.grid(axis="y",alpha=.25); ax.legend(frameon=False); fig.tight_layout()
            fig.savefig(a.out/f"extraction_{condition}_{mode}.png",dpi=220); plt.close(fig)
    counts=(df.groupby(["condition","seed","prompt_mode","split","field"],dropna=False)
        .agg(n_prompts=("exact_match","size"),exact_matches=("exact_match","sum"),
             exact_match_rate=("exact_match","mean")).reset_index())
    counts.to_csv(a.out/"exact_match_by_split.csv",index=False)
    print(f"Analysed {len(df)} prompt outputs across {df['condition'].nunique()} conditions.")
    print(f"Saved {a.out/'exact_match_summary.csv'}")

if __name__=="__main__": main()
