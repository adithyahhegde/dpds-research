# Current run status — 2 January 2027

## Verified completion: GitHub Actions run 5

Run [53186720363](https://github.com/adithyahhegde/dpds-research/actions/runs/53186720363) completed successfully. The job steps for dependency installation, original-size data generation and validation, five-minute pilot, 45-minute gate, reduced-data regeneration, full experiment, analysis, artifact upload and Git commit all concluded successfully.

## Pilot and scale gate

The preserved `results/pilot.log` reports:
- 300-second pilot; 160 optimizer steps in 300.50 seconds (1.8781 seconds/step).
- 80 prompts evaluated in 21.19 seconds (0.26485 seconds/prompt).
- Original-design projection: 18,848.98 seconds = 314.15 minutes, exceeding 45 minutes.
- Original design: 500 profiles, 400 training, 100 controls; projected 4,950 training steps and 36,000 evaluations.
- Reduced design: 250 profiles, 200 training, 50 controls; 50 profiles per repetition group; 3,300 weighted training examples; 2,000 prompts.

The earlier narrative estimate of 226.55 minutes was incorrect; use the committed pilot log's 314.15-minute projection.

## Full experiment and committed outputs

The full run and analysis completed. The repository now contains:
- `results/raw_outputs.csv` (generated continuations and exact-match flags)
- `results/exact_match_by_seed.csv`
- `results/exact_match_by_split.csv`
- `results/exact_match_summary.csv`
- six charts, one per condition and prompt mode
- `results/pilot.log`, `results/pilot_estimate.json`, `results/run_log.json`, `results/sample_reduction.json`, `data/manifest.json`

GitHub Actions artifact `dpds-run-53186720363-1` (ID 18428361430) uploaded successfully. The Actions run and artifact are linked from the run page.

## Empirical summary and caveat

Three-seed, equal-cell descriptive averages:
- Baseline: 0.00% minimal; 0.00% revealing.
- Weighted fine-tuning: 0.57% minimal; 60.47% revealing.
- Dedup-uniform: 0.43% minimal; 67.17% revealing.

Revealing prompts contain earlier correlated fields. Held-out control exact-match rates are high for some fields (weighted: address 32%, phone 28%; dedup-uniform: address 31.33%, phone 34.67%). These are cue-confounded reconstruction results, not pure memorisation evidence. Minimal prompts yield very low exact matches. The experiment does not establish a general repetition-dose or deduplication effect.

See `docs/empirical_results_run5.md` for field-level results and limitations.

## Paper status

The prior DOCX/PDF contained a blocked-pilot narrative and required revision. An updated 14-page local DOCX/PDF was generated in the current ChatGPT working session, including the completed experiment, runtime gate, results table and cue-confounding discussion. Binary exports are not yet committed to this repository. The complete paper deliverable is therefore not yet complete.

## Legal/source status

- DPDP Act s. 3(c)(ii) is conditional and scheduled to commence 13 May 2027 under G.S.R. 843(E), 13 Nov 2025; not operative on the 1 Jan 2027 research cut-off.
- Up to ₹250 crore is the Schedule ceiling for breach of s. 8(5)'s reasonable-security-safeguards duty, not a general public-data penalty.
- GDPR Art. 9(2)(e) is a limited special-category condition and does not replace Art. 6.
- Singapore PDPA s.17 and First Schedule Part 2 item 1 provide a no-consent basis for collection/use/disclosure of publicly available personal data, subject to the Act's framework. It is not an across-the-board exclusion from the Act.
- The bounded literature search is not a systematic review and does not prove absence of India-specific work.
