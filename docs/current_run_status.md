# Current run status — 2 January 2027

## Repository and workflow check
- Inspected the repository tree, README, experiment runner, manifest, legal-source audit and current workflow before making this update.
- Latest reliability change: commit `01e84cef2ae4cd811ff983f7173d8382471614f2`; it adds Actions artifact upload and fetch/rebase retry before pushing generated results.
- The README was corrected in commit `0a35a5c6dcfd2841d34db081850c8fed26377495` to remove stale claims that the cloud pilot was blocked and to distinguish missing outputs from a negative result.

## Experiment state
- The five-minute Pythia-70M pilot and runtime gate completed in the earlier run. The preceding run summary reported a 226.55-minute projection, above the 45-minute threshold.
- The workflow halved the design to 50 unique records per repetition group and 50 held-out controls (250 total; 200 train, 50 controls).
- A previous full run was reported as computationally complete, with analysis executed, but its raw output CSV and summary artefacts were not preserved in the repository or available in the Actions artifact listing. Therefore its exact-match results cannot be independently inspected and are not reported as empirical findings.
- New rerun: GitHub Actions run 5, ID `53186720363`. As of this check, dependencies, dataset generation/validation, pilot, gate and reduced-dataset regeneration were complete; the full experiment step remained in progress. No artifact was yet listed.
- Live link: https://github.com/adithyahhegde/dpds-research/actions/runs/53186720363

## Non-negotiable reporting rule
Missing raw outputs are not a zero-leakage result. Do not report extraction rates, comparative memorisation claims or model-result charts until the raw CSV, run log and analysis outputs are recovered and validated.

## Legal/source audit
- DPDP Act s.3(c)(ii) is conditional and scheduled to commence 13 May 2027 under G.S.R. 843(E), 13 Nov 2025; it is not in force on the 1 Jan 2027 research cut-off.
- Up to ₹250 crore is the Schedule ceiling for breach of s.8(5)'s reasonable-security-safeguards duty, not a general penalty for all public-data use.
- GDPR Art.9(2)(e) is a limited special-category condition and does not replace Art.6 lawful-basis requirements.
- Singapore PDPA First Schedule Part 2 contains a publicly-available-data no-consent exception; this is not a wholesale exclusion from the Act.
- See `docs/source_audit_verified.md` and `docs/legal_source_matrix.md` for references and verification boundaries.

## Deliverables
- Scripts and legal/methodology documentation are in the repository.
- Dataset generation/validation is reproducible.
- No actual raw model-output CSV or validated model-result chart is currently confirmed in the repository.
- Earlier DOCX/PDF exports were created in a ChatGPT working session, but binary files are not confirmed as committed. Rebuild and inspect exports before marking the paper deliverable complete.
