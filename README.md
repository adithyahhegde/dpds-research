# DPDP Public-Data Exemption: Residual Privacy and Security Risks

**Research cut-off:** 1 January 2027  
**Repository status checked:** 2 January 2027

## Research question
If personal data qualifies for Section 3(c)(ii) of India's Digital Personal Data Protection Act, 2023, what privacy and security risks remain outside the DPDP Act when it is reused for AI training?

The clause is conditional: it covers personal data made or caused to be made publicly available by the Data Principal, or by another person legally obliged under Indian law to publish it. It is not a blanket exemption for everything accessible online. G.S.R. 843(E), published 13 November 2025, schedules Sections 3–5 and other listed provisions to commence 18 months after publication (13 May 2027). Section 3(c)(ii) is therefore not yet operative on the research cut-off of 1 January 2027. See the [MeitY commencement notification](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) and [DPDP Act](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf).

## Verified dataset design
- Original design: 500 synthetic profiles, 400 training records and 100 held-out controls.
- Four training repetition groups: 100 unique profiles each at 1x, 5x, 10x and 50x.
- Original weighted corpus: 6,600 examples; deduplicated source corpus: 400 sentences.
- Evaluation bank: 4,000 prompts across four target fields and two prompt modes.
- Fixed data seed: 20270101. Emails use example.com; phone placeholders use non-dialable 1-FAKE-#####; identifiers use FAKE prefixes.
- All profiles and contact details are fictional.

## Experiment execution status (checked 2 January 2027)
A GitHub Actions run completed the five-minute Pythia-70M pilot and passed the 45-minute gate. The pilot projection was reported in the preceding run summary as approximately 226.55 minutes, triggering a halving of the planned dataset to 50 unique records per training group and 50 controls (250 total). The reduced full experiment was previously reported as completed, but its raw CSV, analysis outputs and run log were not preserved in the repository or an accessible Actions artifact. Those exact-match results are therefore not reproducible or independently auditable from the currently accessible repository state and must not be used as empirical findings.

A new rerun (GitHub Actions run 5) was triggered by the workflow reliability change. As of the 2 January 2027 check, dependency installation, original-size dataset generation/validation, the five-minute pilot, runtime gate and reduced dataset regeneration had completed; the full experiment was still running. No artifact was yet listed for this run. Check [GitHub Actions](https://github.com/adithyahhegde/dpds-research/actions) for the live status.

**Do not infer a zero-leakage result from missing outputs. Do not report exact-match rates or model-result charts until raw outputs and their analysis files are recovered and checked.**

## Legal and comparative framework
- Section 3(c)(ii) is a conditional scope exclusion, not a declaration that every publicly accessible personal-data use is lawful under all Indian law.
- Section 8(5) requires reasonable security safeguards. Schedule item 1 provides a maximum penalty of up to ₹250 crore for breach of that specific duty; this is not a general penalty for every public-data issue.
- GDPR has no blanket public-data exclusion. Article 9(2)(e) is a limited condition for special-category data manifestly made public by the data subject and does not replace the need for an Article 6 lawful basis.
- Singapore's PDPA provides a no-consent exception for publicly available personal data in First Schedule Part 2, while remaining a continuing statutory framework with other applicable obligations.

Primary/authoritative references: [DPDP Act](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf), [G.S.R. 843(E)](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf), [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), [Singapore PDPA](https://sso.agc.gov.sg/Act/PDPA2012?ValidDate=20261016).

## Reproduction
```bash
pip install -r requirements.txt
python src/prepare_dataset_safe.py --out data --seed 20270101
python validate_dataset_safe.py
python src/run_experiment.py --phase pilot --pilot-seconds 300 --seeds 17 43 101
```
If the measured projection exceeds 45 minutes, regenerate with `--train-per-group 50 --controls 50`, preserve the changed manifest and then run the full experiment. If model loading fails, do not invent a runtime estimate or leakage result.

## Research caveats
- The dedup-uniform comparator samples from unique records with replacement to match the weighted training budget; it is not a strict once-only dedup condition.
- Exact-match success from name/template cues does not alone prove memorisation. Cue-resistant evaluation is needed before stronger claims.
- India/Indic literature search is bounded. Luo et al. (ACL 2026) evaluates PII memorisation across 32 languages, including Hindi, Tamil and Malayalam, using public mC4; it does not test Aadhaar/PAN/UPI or interpret DPDP s. 3(c)(ii). See the detailed [source audit](docs/source_audit_verified.md).
- Earlier paper exports were generated in a ChatGPT working session, but binary DOCX/PDF files are not confirmed as committed in this repository. They must be rebuilt or retrieved and verified before treating them as repository deliverables.
