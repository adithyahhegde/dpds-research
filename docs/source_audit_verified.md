# Verified legal and technical source audit — updated 2 January 2027

The prior source audit remains applicable except that the experiment has now completed. Replace the earlier sentence “No Pythia model run occurred, and no result rate is asserted” with this update:

## Experiment evidence now available

GitHub Actions run 5 completed successfully. The repository contains the raw output CSV, per-seed and per-split aggregates, summary CSV and six charts. The pilot log records a 314.15-minute projection for the original design; the design was halved before the full run. See `docs/empirical_results_run5.md`.

The experiment is synthetic-only and cue-confounded for the revealing prompt condition. It does not establish real-world PII leakage or a general causal effect of repetition/deduplication. The full run log JSON is not committed separately; the raw outputs and analysis summaries are.

## Singapore statutory precision

The current Singapore PDPA consolidation (as at 1 January 2027) defines “publicly available” in s.2(1). Section 17(1) authorises specified no-consent collection, use and disclosure under the First Schedule and Second Schedule. First Schedule Part 2, item 1 covers collection, use or disclosure of personal data that is publicly available. This is an exception within the continuing PDPA framework, not a blanket exclusion from the Act. Official text: https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1

All prior bounded-search and literature caveats remain: the search does not prove absence of India-specific extraction research; self-published Indian PII detection datasets are not training-data extraction studies.
