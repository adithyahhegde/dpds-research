# DPDP Public-Data Exemption: Residual Privacy and Security Risks

**Research cut-off:** 1 January 2027  
**Repository status checked:** 2 January 2027

## Research question

If personal data qualifies for Section 3(c)(ii) of India's Digital Personal Data Protection Act, 2023, what privacy and security risks remain outside the DPDP Act when it is reused for AI training?

The clause is conditional: it covers personal data made/caused to be made publicly available by the Data Principal, or by another person legally obliged under Indian law to publish it. It is not a blanket exemption for everything accessible online. G.S.R. 843(E), published 13 November 2025, schedules Sections 3–5 and other listed provisions to commence 18 months after publication (13 May 2027). Section 3(c)(ii) was not operative on the 1 January 2027 research cut-off.

## Dataset and experiment

- Synthetic-only dataset: original 500 profiles; pilot gate triggered reduction to 250 (200 training, 50 held-out controls).
- Four repetition groups: 50 profiles each at 1x, 5x, 10x and 50x.
- Reduced weighted corpus: 3,300 examples; deduplicated source corpus: 200 unique sentences.
- Evaluation: 2,000 prompts per seed/condition; three conditions; three seeds; 18,000 generated outputs.
- Fixed data seed: 20270101; model seeds: 17, 43, 101.
- Emails use example.com; phone placeholders use non-dialable 1-FAKE-#####; identifiers use FAKE prefixes.
- All profiles and contact details are fictional.

## Verified run 5

GitHub Actions run [53186720363](https://github.com/adithyahhegde/dpds-research/actions/runs/53186720363) completed successfully. The five-minute pilot measured 160 optimizer steps in 300.50 seconds and 80 prompt evaluations in 21.19 seconds. Its linear projection for the original design was 314.15 minutes, exceeding the 45-minute limit; the dataset was halved as specified.

Committed outputs include `results/raw_outputs.csv`, `results/exact_match_by_seed.csv`, `results/exact_match_by_split.csv`, `results/exact_match_summary.csv`, six result charts, `results/pilot.log`, `results/pilot_estimate.json`, `results/run_log.json` and `results/sample_reduction.json`. See [field-level interpretation](docs/empirical_results_run5.md).

## Main results — descriptive, synthetic-only

Equal-cell averages across the 20 field-by-repetition-group cells:
- Baseline: 0.00% minimal prompts; 0.00% revealing prompts.
- Weighted fine-tuning: 0.57% minimal; 60.47% revealing.
- Dedup-uniform comparator: 0.43% minimal; 67.17% revealing.

**Critical limitation:** revealing prompts include earlier correlated fields from the same profile. Held-out controls also produce substantial exact matches (for example, address 32% and phone 28% under weighted fine-tuning). This indicates cue-driven reconstruction from the synthetic templates and correlated fields. Revealing-prompt results are not pure memorisation estimates. Minimal-prompt exact matches are very low. The experiment does not establish a general repetition-dose effect or that deduplication reduces leakage.

The dedup-uniform comparator samples from unique source sentences with replacement to match the weighted training budget; it is not a strict one-pass dedup condition.

## Legal framework

- DPDP s. 3(c)(ii): conditional scope exclusion; commencement scheduled for 13 May 2027.
- DPDP s. 8(5): up to ₹250 crore is the Schedule ceiling for breach of the reasonable-security-safeguards duty, not a general penalty for every public-data issue.
- GDPR: no general public-data exclusion; Art. 9(2)(e) is a limited special-category condition and does not replace Art. 6.
- Singapore PDPA: s.17 and First Schedule Part 2 item 1 allow collection, use or disclosure without consent for publicly available personal data, within the continuing Act framework.

Primary sources: [DPDP Act](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf), [G.S.R. 843(E)](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf), [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), [Singapore PDPA](https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1).

## Deliverables

The updated 12-page DOCX and PDF were generated in the current ChatGPT working session. They include the completed run and the cue-confounding limitation, but binary exports have not yet been committed to GitHub. See `docs/current_run_status.md` and `docs/paper_delivery_status.md` for the remaining binary-publication status.
