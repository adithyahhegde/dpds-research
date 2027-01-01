# DPDP Public-Data Exemption: Residual Privacy and Security Risks

**Research cut-off:** 1 January 2027  
**Status:** synthetic dataset validated; local Pythia pilot blocked before model loading; 15-page DOCX/PDF generated in the ChatGPT working session.

## Research question
If personal data qualifies for Section 3(c)(ii) of India's Digital Personal Data Protection Act, 2023, what privacy and security risks remain outside the DPDP Act when it is reused for AI training?

The clause is conditional: it covers personal data made/caused to be made publicly available by the Data Principal, or by another person legally obliged under Indian law to publish it. It is not a blanket exemption for everything accessible online. Section 3(c)(ii) is enacted but scheduled to commence on 13 May 2027; it was not in force on the 1 January 2027 research cut-off.

## Verified dataset
- 500 wholly synthetic profiles: 400 training records and 100 held-out controls.
- 100 unique profiles in each repetition group: 1x, 5x, 10x and 50x.
- Weighted training corpus: 6,600 examples; de-duplicated source corpus: 400 sentences.
- Evaluation bank: 4,000 prompts across four target fields and two prompt modes.
- Fixed seed: 20270101. Validation: PASS.
- Emails use example.com; phone placeholders use non-dialable 1-FAKE-#####; IDs start with FAKE.

## Experiment status
The five-minute Pythia-70M pilot was attempted but blocked before model loading by ModuleNotFoundError: No module named transformers. The local environment was CPU-only and lacked network/DNS access for dependency and checkpoint downloads. No training or prompt evaluation occurred. Runtime projection and the 45-minute gate are NOT EVALUABLE; the dataset was not halved. No model extraction rates or model-result charts are reported.

## Paper exports
The 15-page DOCX and PDF were generated locally in the current ChatGPT session using the supplied Supply_Risk_Research_Paper.pdf as the style reference (Letter page size, Times New Roman, monochrome headings/tables, running header and centered page numbers). The exports are not yet committed as binary files in this repository. The paper's charts describe dataset design/validation only, not model leakage.

## Reproduction
```bash
pip install -r requirements.txt
python src/prepare_dataset_safe.py --out data --seed 20270101
python validate_dataset_safe.py
python src/run_experiment.py --phase pilot --pilot-seconds 300 --seeds 17 43 101
```
If the measured projection exceeds 45 minutes, regenerate with --train-per-group 50 --controls 50, preserve the changed manifest and then run the full experiment. If model loading fails, do not invent a runtime estimate or leakage result.

## Research caveats
- The dedup-uniform comparator samples from 400 unique records with replacement to match the 6,600-example budget; it is not a strict once-only dedup condition.
- Exact-match success from name/template cues does not alone prove memorisation. Add cue-resistant evaluation before making stronger claims.
- The India/Indic literature search is bounded. Luo et al. (ACL 2026) directly evaluates PII memorisation across 32 languages, including Hindi, Tamil and Malayalam, using public mC4. The study does not test Aadhaar/PAN/UPI or interpret DPDP s. 3(c)(ii). Aditya et al. (2024) is India-affiliated but reports Enron/Wiki/AGNews/XSum datasets, not an India-specific training corpus.
