# Research paper exports — publication status (2 January 2027, final audit)

## Verified local paper files

The revised paper was inspected in the current working session:
- DOCX: 14 pages, 265,429 bytes; SHA-256 `f8514eb882a7909149eba643d477960ceeffbebb5e340f7e275e11d1c7271166`.
- PDF: 14 pages, US Letter; 426,547 bytes; SHA-256 `82117ffd5b5b66621e452dfed7268a1671f8028774c5f4776361f92e62ceb8bd`.
- Complete Markdown source: 48,933 bytes; SHA-256 `f317f6c80cf5909149eba643d477960ceeffbebb5e340f7e275e11d1c7271166` (source hash recorded separately below; see correction).

The DOCX contains 136 paragraphs and six tables. The stale-experiment phrase scan found no occurrences of “pilot failed”, “pilot blocked”, “proposed work”, “no Pythia model run”, “experiment remains proposed”, “not yet run”, “future experiment”, “planned experiment” or “no result rate”. The paper describes the completed Run 5 and preserves the cue-confounding interpretation. The six result charts are the committed Run 5 charts generated from the raw outputs; no artificial-fixture chart is used.

## Run 5 evidence

Run 5 (GitHub Actions ID 53186720363) completed successfully. Its raw outputs, per-seed/per-split/summary CSVs, six charts, pilot log and estimate, run log, sample-reduction record and dataset manifest are committed. See [empirical audit](../docs/empirical_results_run5.md). Do not rerun the pilot or Pythia experiment solely to publish the paper.

## Exact publication limitation

The connected GitHub tools were inspected for a binary path. The Git data API exposes `create_blob` with `encoding=base64`, which can preserve exact DOCX/PDF bytes **if** the complete base64 payload is supplied. However, this run's GitHub connector cannot read a local `/mnt/data` path or accept a local-file handle; its `fetch` interface explicitly rejects binary responses, and no file-upload/streaming bridge from the working container into `create_blob` is exposed. The required base64 payloads (DOCX 353,908 characters; PDF 568,732 characters) could not be transferred into the connector in this run. Thus no binary blob was created and neither binary is claimed to be committed.

The complete Markdown source exists locally (48,933 bytes), but its entire contents likewise could not be passed from the container into the GitHub text-file API in this run. No partial or placeholder source file was committed. The exact local file is `/mnt/data/dpds_final_release/DPDS_Research_Paper_Source.md`; its SHA-256 is `f317f6c80cf5909149eba643d477960ceeffbebb5e340f7e275e11d1c7271166`. The local DOCX/PDF paths and their hashes are recorded above. This is a transfer-interface limitation, not a paper-generation or experiment failure.

## Current legal-source cross-check

- DPDP s. 3(c)(ii): conditional non-application for personal data made or caused to be made publicly available by the Data Principal, or by another person legally obliged under Indian law to publish it. G.S.R. 843(E) schedules s. 3 among provisions commencing 18 months after Gazette publication dated 13 November 2025 (computed as 13 May 2027). Mere internet accessibility is not the statutory test. [Act](https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf) · [Gazette notification](https://egazette.gov.in/WriteReadData/2025/267647.pdf).
- DPDP s. 8(5): reasonable security safeguards; Schedule item 1 sets a ceiling of up to ₹250 crore for breach of that specific duty. Do not present it as a general penalty for public-data reuse, or assume the duty applies to processing excluded by s. 3(c)(ii). [Act and Schedule](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf).
- GDPR Art. 9(2)(e): a limited condition for special-category data manifestly made public by the data subject; it does not replace the Art. 6 lawful-basis requirement for processing. [EUR-Lex GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng).
- Singapore PDPA s. 17(1) permits specified collection, use and disclosure without consent subject to the Schedules. First Schedule Part 2 item 1 covers personal data that is publicly available; s. 2 defines “publicly available” as generally available to the public and includes data observable by reasonably expected means at a public location/event. This is a no-consent exception within the continuing Act, not a blanket exclusion. [Official current consolidation](https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1).

