# Current run status — 1 January 2027

## Completed in this run
- Inspected repository tree and existing generator, runner, validator, legal matrix, README and experiment status before editing.
- Generated the 500-record synthetic corpus locally with fixed seed 20270101.
- Verified 500 unique profiles, 400 train / 100 held-out controls, 6,600 weighted examples, 400 deduplicated source examples and 4,000 prompts.
- Corrected the phone placeholder to `1-FAKE-#####`, which starts with 1 but is deliberately non-dialable. The prior numeric-only phone generator could produce a dialable-looking 10-digit value; the new safe generator avoids that.
- Created a 15-page DOCX and PDF in the current ChatGPT session. The reference PDF was available and inspected; it is a 16-page Letter-sized research paper with Times New Roman body, monochrome headings/tables, a compact running header and centered footer page numbers.
- Verified primary statutory text locally and opened the MeitY commencement PDF, GDPR text, Singapore PDPA consolidation, ACL Anthology records and PMLR papers.

## Pilot
Attempted the 300-second Pythia-70M pilot. It stopped before model/tokenizer loading with `ModuleNotFoundError: No module named transformers`. Environment: Python 3.13.5, PyTorch 2.10.0+cpu, CUDA unavailable. Network/DNS was unavailable for dependency or model download. No training step ran and no prompt was evaluated.

Therefore:
- Pilot completion: NO.
- Runtime estimate: NOT AVAILABLE.
- 45-minute threshold decision: NOT EVALUABLE.
- Sample reduction: NOT APPLIED.
- Model extraction rates: NONE.
- Model-result charts: NONE.
- Experiment status: proposed work pending a usable runner with Transformers and Pythia checkpoint access.

## Interpretation corrections
- DPDP Act s. 3(c)(ii) is enacted but scheduled to commence on 13 May 2027; it is not in force on the 1 January 2027 cut-off.
- DPDP Rules 2025 have phased commencement under r. 1.
- Up to ₹250 crore is the Schedule ceiling for breach of s. 8(5)'s reasonable-security-safeguards duty, not a general penalty for every public-data use.
- India-affiliated PII-leakage work exists (Aditya et al., 2024), but the accessible paper does not verify India-specific datasets. The search did not establish absence of India/Indic work; it is explicitly bounded.
- Exact-match scores under the two current prompt styles would not alone prove memorisation because name/template cues can assist reconstruction.

## Files
See `results/dataset_validation.json`, `results/pilot_status.json`, `docs/source_audit_verified.md`, and `src/prepare_dataset_safe.py`.
