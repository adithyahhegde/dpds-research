# Current run status — 2 January 2027

## Verified experiment completion

GitHub Actions Run 5 ([53186720363](https://github.com/adithyahhegde/dpds-research/actions/runs/53186720363)) completed successfully. Dependency installation, original dataset generation and validation, 300-second pilot, runtime gate, sample reduction, full experiment, analysis, artifact upload and repository commit all succeeded. The latest checked job status is `success`.

The run artifact is `dpds-run-53186720363-1` (artifact ID 18428361430; 1.37 MB; expires 31 January 2027). The artifact was downloaded and inspected in the current working session.

## Pilot and runtime gate

- Pilot: 300 seconds requested; 160 optimizer steps in 300.50 seconds (1.8781 seconds/step).
- Pilot evaluation: 80 prompts in 21.19 seconds (0.26485 seconds/prompt).
- Original-design projection: 18,848.98 seconds = 314.15 minutes, excluding checkpoint-save and fixed orchestration overhead.
- Because the measured projection exceeded 45 minutes, the dataset was halved exactly as specified.
- Final design: 250 unique profiles, 200 training profiles (50 each at 1x, 5x, 10x and 50x), 50 held-out controls, 3,300 weighted training examples, 200 deduplicated source sentences and 2,000 prompts.

The component durations recorded in `results/run_log.json` sum to approximately 9,458 seconds (157.64 minutes): baseline evaluations, six training runs, six fine-tuned evaluations and model loads. This is summed component time, not workflow wall-clock duration.

## Raw outputs and analysis

The raw output file contains 18,000 rows: 3 conditions × 3 seeds × 2,000 prompts. It records generated continuations and exact-match flags. Committed aggregates include:
- `results/exact_match_by_seed.csv`
- `results/exact_match_by_split.csv`
- `results/exact_match_summary.csv`
- six plots generated from `results/raw_outputs.csv`
- `results/pilot.log`, `results/pilot_estimate.json`, `results/run_log.json`, `results/sample_reduction.json`
- `data/manifest.json` and `results/dataset_validation.json`

Three-seed, equal-cell descriptive averages:
- Baseline: 0.00% minimal; 0.00% revealing.
- Weighted fine-tuning: 0.57% minimal; 60.47% revealing.
- Dedup-uniform comparator: 0.43% minimal; 67.17% revealing.

The revealing prompts expose correlated preceding fields. Held-out control rates under revealing prompts reach 32.00% for address and 28.00% for phone in the weighted condition, and 31.33% for address and 34.67% for phone in the dedup-uniform comparator. These outcomes show cue-confounded reconstruction; they are not pure memorisation rates. The experiment does not establish a monotonic repetition-dose effect or that deduplication reduces leakage. The dedup-uniform condition samples with replacement and is not a strict one-pass deduplication condition.

## Paper exports

A revised 12-page A4 DOCX and PDF were generated locally on 2 January 2027 using the actual Library reference `Marketing_Analytics_Maturity_Research_Paper.pdf`. The cover uses the PES logo and institutional hierarchy; the interior uses Times New Roman, justified body text, numbered chapters/subsections, thin page border, restrained tables/figure, running header and centred page numbers. It includes the actual pilot gate, reduced dataset table, real experiment results, cue-confounding analysis, legal comparisons and verified references.

Local outputs:
- `/mnt/data/dpds-work/DPDP_Public_Data_Exemption_Research_Project.docx`
- `/mnt/data/dpds-work/DPDP_Public_Data_Exemption_Research_Project.pdf`

The binary paper exports are not yet committed to the GitHub repository. The available GitHub repository file-writing action accepts UTF-8 text, not local binary paths; the current run did not claim these binaries were committed. The source report requested in the earlier project brief is not present in the current repository tree. The Library formatting reference was available and used; no substitute background note was treated as that report.

## Legal status and sources

- Section 3(c)(ii) is conditional and scheduled to commence 13 May 2027 under G.S.R. 843(E), 13 November 2025. It was not in force on the 1 January 2027 research cut-off.
- Section 8(5) concerns reasonable security safeguards. Schedule item 1 sets a maximum of ₹250 crore for breach of that specific duty; this is not a general public-data penalty.
- GDPR Article 9(2)(e) is a limited condition for special-category data manifestly made public by the data subject; it does not replace Article 6 lawful-basis requirements or create a general public-data exemption.
- Singapore PDPA Section 17 and First Schedule Part 2 item 1 permit specified collection, use and disclosure of publicly available personal data without consent within the PDPA framework. This is not an across-the-board exclusion from the statute.

See `docs/empirical_results_run5.md` for detailed interpretation and limitations, and `docs/legal_source_matrix.md` for source-level boundaries.
