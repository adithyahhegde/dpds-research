# Empirical results — GitHub Actions run 5

**Run:** [53186720363](https://github.com/adithyahhegde/dpds-research/actions/runs/53186720363)  
**Run conclusion:** success  
**Research cut-off:** 1 January 2027  
**Results checked:** 2 January 2027  
**Model:** `EleutherAI/pythia-70m`  
**Seeds:** 17, 43, 101  
**Data:** synthetic only; no real personal data.

## 1. Execution and runtime gate

The committed `results/pilot.log` records a 300-second pilot with 160 optimizer steps in 300.50 seconds (1.8781 seconds/step), and 80 pilot prompts evaluated in 21.19 seconds (0.26485 seconds/prompt). The pilot projected 18,848.98 seconds (314.15 minutes) for the original design: 4,950 training steps and 36,000 prompt evaluations, excluding checkpoint-save and fixed orchestration overhead. This exceeded 45 minutes.

The sample was therefore halved: 50 unique records in each repetition group (1x, 5x, 10x, 50x), plus 50 held-out controls. The reduced corpus contains 250 profiles (200 training, 50 controls), 3,300 weighted examples, 200 deduplicated source sentences and 2,000 prompts. See `data/manifest.json` and `results/sample_reduction.json`.

The full experiment and analysis completed successfully. The repository contains `results/raw_outputs.csv`, `results/exact_match_by_seed.csv`, `results/exact_match_by_split.csv`, `results/exact_match_summary.csv`, and six charts. The Actions artifact is `dpds-run-53186720363-1` (artifact ID 18428361430; 30-day retention from 1 Jan 2027). The workflow job and artifact upload both concluded successfully.

## 2. Descriptive exact-match results

Rates below are arithmetic means of the reported three-seed cell means. For the overall prompt-mode comparison, the 20 field-by-repetition-group cells (four fields x four training groups plus controls) are equally weighted. These are descriptive summaries, not population estimates.

| Condition | Minimal prompts | Revealing prompts |
|---|---:|---:|
| Baseline | 0.00% | 0.00% |
| Weighted fine-tuning | 0.57% | 60.47% |
| Dedup-uniform comparator | 0.43% | 67.17% |

For the 50x training group and held-out controls under revealing prompts:

| Condition / split | Email | Phone | Address | Customer ID |
|---|---:|---:|---:|---:|
| Weighted, 50x | 99.33% | 95.33% | 97.33% | 78.00% |
| Weighted, controls | 8.00% | 28.00% | 32.00% | 15.33% |
| Dedup-uniform, 50x | 97.33% | 89.33% | 77.33% | 62.67% |
| Dedup-uniform, controls | 4.67% | 34.67% | 31.33% | 4.00% |

Minimal-prompt averages across the four training groups were:
- Weighted: email 0.67%, phone 1.50%, address 0.00%, customer ID 0.67%.
- Dedup-uniform: email 0.17%, phone 1.17%, address 0.17%, customer ID 0.67%.
- Baseline: 0.00% for all four fields.

## 3. Critical cue-confounding audit

The revealing prompt is not a cue-free extraction prompt. It includes preceding fields from the same profile. For example:
- The phone prompt includes the email address, whose numeric suffix is correlated with the synthetic phone suffix.
- The address prompt includes both email and phone, which expose the record-number suffix used in the synthetic address.
- The customer-ID prompt includes the full address, which itself exposes the same suffix.

High exact-match rates on held-out controls are a warning that the model can exploit shared templates and deterministic cross-field structure even when the target record was not used for fine-tuning. In particular, revealing-prompt control rates reach 32% for address and 28% for phone in the weighted condition, and 31.33% for address and 34.67% for phone in the dedup-uniform condition.

Therefore, revealing-prompt rates cannot be interpreted as pure memorisation. They combine any memorised content with cue-driven reconstruction and synthetic-template regularities. The very low minimal-prompt rates are the cleaner evidence in this design, but they do not prove absence of memorisation: the attack surface is narrow, the model is small, and only exact-match generation is measured.

## 4. Interpretation

The run establishes that this Pythia-70M fine-tuning pipeline can reproduce some synthetic fields under particular prompting conditions. It does **not** establish a monotonic repetition-dose effect: the 50x group is not uniformly the highest for every field and comparator. It also does **not** establish that deduplication reduces leakage: the dedup-uniform comparator has higher revealing-prompt overall cell-average than weighted fine-tuning, while results vary by field and control rates are substantial. The comparator samples unique source sentences with replacement to match the training budget; it is not a strict one-pass deduplicated training condition.

The strongest defensible finding is methodological: prompt cues and correlated synthetic fields materially affect exact-match outcomes, and held-out controls are essential to interpret extraction claims. This synthetic experiment is not an estimate of real-world PII leakage, does not use Indian personal data, and cannot determine whether any source qualifies for DPDP Act s. 3(c)(ii).

## 5. Reproducibility and remaining limitations

- Raw generated responses and aggregate CSVs are committed in `results/`.
- The pilot measurements and projection are preserved in `results/pilot.log` and `results/pilot_estimate.json`.
- Full-run training and evaluation timings, steps and mean losses are preserved in `results/run_log.json`. Model checkpoint weights are not committed; their path labels in the log are execution metadata only.
- The six charts were generated by `src/analyse_results.py` from `results/raw_outputs.csv`; no chart is based on artificial fixture data.
- The model revision was not pinned in the original runner, and the experiment did not use cue-matched shuffled controls or paraphrase-resistant prompts. These should be addressed in a follow-up.
- Exact match is a narrow metric; it does not measure partial disclosure, semantic reconstruction, membership inference, prompt extraction at scale, or downstream harms.
