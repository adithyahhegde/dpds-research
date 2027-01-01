# Verified legal and technical source audit — updated 2 January 2027

## Current statutory checks

- **India DPDP Act, s. 3(c)(ii):** the enacted text excludes from the Act's application personal data made or caused to be made publicly available by the Data Principal, or by another person under an obligation under a law in force in India to make it publicly available. Mere online accessibility is not the statutory test. The provision is scheduled to commence 18 months after publication of G.S.R. 843(E) on 13 November 2025, i.e. 13 May 2027. It was not operative on the paper's 1 January 2027 research cut-off. Primary sources: https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf and https://egazette.gov.in/WriteReadData/2025/267647.pdf.
- **Section 8(5):** the duty is to take reasonable security safeguards to prevent personal data breach. Schedule item 1 sets a ceiling of up to ₹250 crore for breach of this specific duty. It is not a general penalty for every public-data reuse issue, and should not be described as applying to processing excluded by s. 3(c)(ii) without separate legal analysis. Primary text: https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf.
- **GDPR Article 9(2)(e):** a limited condition for processing special-category data manifestly made public by the data subject. It does not replace the Article 6 lawful-basis analysis and is not a general exemption for all public personal data. Official text: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng.
- **Singapore PDPA:** s. 17(1) permits collection, use or disclosure without consent in circumstances and subject to conditions in the Schedules. First Schedule Part 2, item 1 covers collection, use or disclosure of personal data that is publicly available. The s. 2 definition of “publicly available” and the continuing statutory framework remain relevant; this is not a blanket exclusion from the Act. Current official consolidation (in force from 16 October 2026): https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1. Official provision text is also surfaced at https://sso.agc.gov.sg/Act/PDPA2012?ViewType=Pdf#page=97.

## Experiment evidence now available

GitHub Actions run 5 (53186720363) completed successfully. The committed raw output CSV, per-seed and per-split aggregates, summary CSV, six charts, pilot log, pilot estimate, run log, sample-reduction record and dataset manifest are in the repository. See `docs/empirical_results_run5.md`.

The five-minute pilot measured 160 optimizer steps in 300.50 seconds and 80 prompt evaluations in 21.19 seconds. Its linear projection for the original design was 314.15 minutes, above the 45-minute threshold; the dataset was halved before the full run. The reduced experiment evaluated 18,000 outputs.

**Interpretive boundary:** minimal-prompt exact-match rates are very low. Revealing prompts contain correlated prior fields; held-out controls also have substantial exact matches. Revealing-prompt rates therefore combine memorisation with cue-driven reconstruction and synthetic-template regularities. The experiment does not establish a monotonic repetition-dose effect, a deduplication benefit, real-world PII leakage prevalence or legal status under s. 3(c)(ii). The dedup-uniform comparator samples with replacement and is not a strict one-pass dedup condition.

## Literature and reproducibility caveats

The bounded literature search does not prove absence of India-specific extraction research. Indian PII detection/redaction datasets are not evidence of training-data extraction. The original model revision was not pinned, checkpoint weights are not committed, and cue-matched shuffled controls/paraphrase-resistant tests were not run. These are limitations, not completed follow-up work.
