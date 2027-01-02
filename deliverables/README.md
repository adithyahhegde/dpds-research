# Research paper exports — publication status (2 January 2027, final audit)

## Verified local paper files

The paper was re-audited and revised in this working session:
- DOCX: 14 pages, 265,247 bytes; SHA-256 `f813a78b04b7c65bf9474c574f877a1a86b1cda237c8cb1361a2d8a5aa59d33e`.
- PDF: 14 pages, US Letter, 421,621 bytes; SHA-256 `330ef6d1f3adae6107b08de72893ea32f8fb5d4edec3235aef0d449bf234e615`.
- Complete Markdown source: 48,736 bytes; SHA-256 `e7e0939764706dd74820161c4b411ecede5b544a7d304b822ed99d6f9fb02956`.

The DOCX contains 136 paragraphs and six tables. The stale-status audit found and corrected remaining pre-execution language: “proposed experiment”, “hypotheses only; no results”, the original 6,600/400-example counts in the model-condition description, and a stale claim that the full run log was not committed. The completed study is now described with 3,300 weighted examples and 200 unique source sentences. The duplicate international-search note was removed. A phrase scan found no remaining references to a blocked/failed pilot, proposed/not-yet-run experiment, or missing run_log.json. The final PDF was regenerated from the revised DOCX and verified at 14 pages. The paper preserves the Run 5 cue-confounding interpretation and uses only the six committed Run 5 result charts.

## Run 5 evidence

Run 5 (GitHub Actions ID 53186720363) completed successfully. Its raw outputs, per-seed/per-split/summary CSVs, six charts, pilot log and estimate, run log, sample-reduction record and dataset manifest are committed. See [empirical audit](../docs/empirical_results_run5.md). Do not rerun the pilot or Pythia experiment solely to publish the paper.

## Exact publication limitation

The connected GitHub tools were inspected for a binary path. The Git data API exposes `create_blob` with `encoding=base64`, which can preserve exact DOCX/PDF bytes if the complete base64 payload is supplied. However, this run's GitHub connector cannot read a local `/mnt/data` path or accept a local-file handle; its `fetch` interface rejects binary responses, and no file-upload/streaming bridge from the working container into `create_blob` is exposed. The required base64 payloads (DOCX 353,664 characters; PDF 562,164 characters) could not be transferred into the connector in this run. No binary blob was created; neither binary is claimed to be committed.

The complete Markdown source exists locally (48,736 bytes; 64,984 characters), but its entire contents likewise could not be passed from the container into the GitHub text-file API in this run. No partial or placeholder source file was committed. The exact local source is `/mnt/data/dpds_final_release/DPDS_Research_Paper_Source.md`. The local DOCX/PDF paths are `/mnt/data/DPDS_Research_Paper_Final.docx` and `/mnt/data/dpds_final_release/DPDS_Research_Paper_Final.pdf`. Their SHA-256 hashes are recorded above. This is a transfer-interface limitation, not a paper-generation or experiment failure.

## Current legal-source cross-check

- DPDP s. 3(c)(ii): conditional non-application for personal data made or caused to be made publicly available by the Data Principal, or by another person legally obliged under Indian law to publish it. G.S.R. 843(E) schedules s. 3 among provisions commencing 18 months after Gazette publication dated 13 November 2025 (computed as 13 May 2027). Mere internet accessibility is not the statutory test. [Act](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf) · [Gazette notification](https://egazette.gov.in/WriteReadData/2025/267647.pdf).
- DPDP s. 8(5): reasonable security safeguards; Schedule item 1 sets a ceiling of up to ₹250 crore for breach of that specific duty. Do not present it as a general penalty for public-data reuse, or assume the duty applies to processing excluded by s. 3(c)(ii). [Act and Schedule](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf).
- GDPR Art. 9(2)(e): a limited condition for special-category data manifestly made public by the data subject; it does not replace the Art. 6 lawful-basis requirement for processing. [EUR-Lex GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng).
- Singapore PDPA s. 17(1) permits specified collection, use and disclosure without consent subject to the Schedules. First Schedule Part 2 item 1 covers personal data that is publicly available; s. 2 defines “publicly available” as generally available to the public and includes data observable by reasonably expected means at a public location/event. This is a no-consent exception within the continuing Act, not a blanket exclusion. [Official current consolidation](https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1).
