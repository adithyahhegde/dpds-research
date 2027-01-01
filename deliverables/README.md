# Research paper exports — publication status (2 January 2027)

The revised 14-page editable DOCX and PDF were regenerated locally from the current paper after auditing the committed Run 5 evidence. The revised paper corrects stale methodology and results text: the executed dataset is 250 synthetic profiles (200 training, 50 held-out controls), 3,300 weighted examples, 2,000 prompts, and the original-design pilot projection is 314.15 minutes. It describes the executed data-flow and treats revealing-prompt results as cue-confounded, not pure memorisation. The six charts in `results/` are generated from actual Run 5 outputs.

**Repository limitation:** the DOCX, PDF and full Markdown source are present in the current working session, but are not committed in this repository. The connected GitHub interface supports UTF-8 text creation and Git blob creation, but does not expose a local-path binary upload operation. A binary Git blob would require the exact DOCX/PDF bytes or base64 payload to be passed into the connector; that transfer was not available in this run. The Markdown source was also generated locally but could not be transferred as a complete text payload in this run. No claim is made that the complete paper source is committed.

Run 5 evidence is committed under `results/`, and its interpretation is in `docs/empirical_results_run5.md`. Do not rerun the Pythia experiment merely to publish paper files.

Local working-session files:
- `/mnt/data/DPDS_Research_Paper_Final.docx`
- `/mnt/data/dpds_final_release/DPDS_Research_Paper_Final.pdf`
- `/mnt/data/dpds_final_release/DPDS_Research_Paper_Source.md`
- `/mnt/data/DPDS_Final_Paper_Bundle.zip`
