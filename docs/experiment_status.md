# Experiment and deliverable status

**Cut-off:** 2 January 2027.

## Completed

- Synthetic data generated and validated: 250 fictional profiles after the pilot gate (200 train, 50 controls).
- 50 profiles in each 1x, 5x, 10x and 50x training group.
- 3,300 weighted examples; 200 deduplicated source sentences; 2,000 evaluation prompts.
- Five-minute Pythia-70M pilot completed; 160 steps in 300.50 seconds; 80 prompts in 21.19 seconds.
- Pilot projection for original design: 314.15 minutes, exceeding 45-minute threshold; sample halved.
- Full experiment and analysis completed in GitHub Actions run 5.
- Raw output CSV, per-seed/per-split/summary CSVs, six charts, pilot log and reduction record committed.
- Three seeds: 17, 43, 101; 18,000 generated outputs across baseline, weighted and dedup-uniform conditions.

## Descriptive results

Equal-cell averages across the 20 field-by-repetition-group cells:
- Baseline: 0.00% minimal and 0.00% revealing.
- Weighted: 0.57% minimal and 60.47% revealing.
- Dedup-uniform: 0.43% minimal and 67.17% revealing.

The revealing-prompt results are heavily cue-confounded. Prompts contain preceding fields from the same synthetic record; some carry deterministic suffixes that also occur in the target field. Held-out control exact-match rates are 32% for address and 28% for phone under weighted fine-tuning, and 31.33% for address and 34.67% for phone under dedup-uniform. These outcomes show that template/cross-field cues can reconstruct values without target-record training. Do not interpret revealing-prompt matches as pure memorisation.

Minimal-prompt results are very low (weighted 0.57%, dedup-uniform 0.43% averaged over cells). This does not prove zero memorisation or zero privacy risk. The design is synthetic, English-only, small-model and exact-match-only.

## Comparator limitation

The dedup-uniform condition samples with replacement from unique source sentences to match the weighted example budget. It is a frequency-balanced comparator, not a strict one-pass deduplication run. Results do not establish a general deduplication benefit.

## Remaining deliverable

The previous DOCX/PDF had a blocked-pilot narrative. An updated 12-page local A4 DOCX/PDF was generated, but binary exports are not yet committed to GitHub. The complete final paper deliverable is still pending repository publication.
