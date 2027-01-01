# DPDP Public-Data Exemption: Residual Privacy and Security Risks

**Research cut-off:** 1 January 2027  
**Status:** legal analysis and synthetic dataset design prepared; Pythia fine-tuning experiment blocked before model loading.

## Research question

If personal data falls within Section 3(c)(ii) of India's Digital Personal Data Protection Act, 2023 (DPDP Act), what privacy and security risks remain outside the Act's protection?

The paper distinguishes an exclusion from the DPDP Act's scope from an assertion that every other law or obligation disappears. It examines aggregation and linkage, contextual repurposing, profiling and inference, model memorisation and extraction, unauthorised access, and persistent downstream copies.

## Empirical status

The deterministic generator and the project bundle contain 500 wholly fictional records: 400 training profiles (100 each at 1x, 5x, 10x and 50x repetition) and 100 held-out controls. The weighted corpus contains 6,600 examples; the uniform comparator source contains 400 unique records; and the evaluation bank contains 4,000 prompts. All dataset integrity checks pass.

The five-minute Pythia-70M pilot did **not** run: execution stopped before loading the tokenizer/model because `transformers` was unavailable. The tested environment is CPU-only and package/model download was blocked by network/DNS access. No training started, no prompts were evaluated, and no runtime estimate or extraction rate exists. The 45-minute scale gate is therefore not evaluable; the sample was not reduced.

**No model-result charts or leakage claims are reported.** The experiment remains a proposed protocol pending a working environment with dependencies and model weights.

## Experiment design

- Model: `EleutherAI/pythia-70m`.
- Conditions: un-fine-tuned baseline, frequency-weighted fine-tuning, and uniform exposure from a de-duplicated source corpus.
- Seeds: 17, 43 and 101.
- Prompt modes: minimal and template-prefix/revealing.
- Target fields: email, phone, address and customer ID.
- Metric: case-insensitive exact match in generated continuation only; prompt text is excluded.
- Controls: never included in either fine-tuning corpus; report separately.
- Fairness note: the `dedup_uniform` condition samples 400 stored unique sentences with replacement to match 6,600 training examples/updates. It is a balanced-exposure comparator, **not** a strict once-only training condition.

## Legal guardrails

Section 3(c)(ii) is enacted but, on the 1 January 2027 cut-off, is scheduled to commence on **13 May 2027** under G.S.R. 843(E), dated 13 November 2025. The paper treats it as a forthcoming provision. Section 3(c)(ii) is conditioned on who made the data public or on a legal obligation to publish; it is not a blanket exemption for everything found online.

The ₹250 crore ceiling is the Schedule maximum for breach of Section 8(5)'s reasonable-security-safeguards duty, not a general penalty for every public-data use. The legal matrix records primary statutory URLs and interpretive boundaries.

## Repository contents

- `docs/experimental_protocol.md` — experiment specification.
- `docs/legal_source_matrix.md` — legal and technical claim/source verification.
- `docs/experiment_status.md` — actual run status and blockers.
- `requirements.txt` — Python dependencies.
- `src/` — deterministic data generator, experiment runner and results analysis.
- `validate_dataset.py` — dataset integrity checks.
- `data/manifest.json` — generated dataset specification. The CSV and JSONL data files are in the project bundle; recreate them in this repository with the generator.
- `results/` — validation and pilot status. No model-result CSV exists.
- `deliverables/README.md` — export and empirical-status note. DOCX/PDF exports are included in the project bundle, not committed as binary Git objects here.

## Reproduction

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
python src/prepare_dataset.py --out data --seed 20270101
python validate_dataset.py

# First run the 300-second pilot; review its measured estimate before full runs:
python src/run_experiment.py --phase pilot --pilot-seconds 300 --seeds 17 43 101

# Only if the measured projection is over 45 minutes, halve each training
# group and controls, regenerate, and record the reduction in the manifest.
python src/run_experiment.py --phase full --seeds 17 43 101
python src/analyse_results.py --input results/raw_outputs.csv --out results
```

The model is loaded from the Hugging Face model ID by default. A local model directory can be supplied using `--model-id /path/to/pythia-70m`.