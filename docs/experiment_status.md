# Experiment and deliverable status

**Cut-off:** 1 January 2027.

## Completed

- Fixed-seed synthetic dataset generated: 500 fictional records, 400 training records and 100 held-out controls.
- Four training repetition groups: 100 unique profiles each at 1x, 5x, 10x and 50x.
- Weighted training corpus: 6,600 examples; de-duplicated source corpus: 400 unique sentences.
- Five sentence styles with stable per-record wording; 4,000 prompts across four target fields and two prompt modes.
- Dataset validator: all checks PASS. See results/dataset_validation.json.
- Paper exported to a 15-page A4 DOCX and PDF, styled against the Marketing Analytics reference.
- Results-analysis script smoke-tested using a separate artificial fixture. This tests the analysis code only and is not research evidence.

## Pilot blocker

The requested 300-second Pythia-70M pilot was attempted with:

```bash
python src/run_experiment.py --phase pilot --pilot-seconds 300
```

Execution stopped before tokenizer/model loading: `ModuleNotFoundError: No module named 'transformers'`. Runtime environment: Python 3.13.5, PyTorch 2.10.0+cpu, no CUDA device. Dependency/model acquisition was blocked by unavailable network/DNS access. No model weights loaded, no training step ran and no prompt was evaluated.

Consequences:
- Pilot duration and seconds per optimizer step: unavailable.
- Full experiment runtime estimate: not calculable.
- 45-minute scale gate: not evaluable.
- No sample reduction made; there is no measured basis to halve it.
- No model output CSV, extraction rate, training loss or model-result chart exists.
- Fine-tuning experiment remains proposed work; do not imply it failed to memorise or that it succeeded.

## Next execution gate

Install Transformers and Accelerate and provide the EleutherAI/pythia-70m checkpoint through a working network or local model directory. Re-run the 300-second pilot. Only reduce the dataset to 50 unique records per training group plus 50 controls if the measured projection exceeds 45 minutes. Preserve both manifests and explicitly document the change.