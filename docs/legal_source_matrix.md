# Legal and Technical Source Matrix

**Research cut-off:** 1 January 2027. **Verification refresh:** 2 January 2027. This is an academic research summary, not legal advice.

| Proposition used | Primary / authoritative source | Boundary and status |
|---|---|---|
| DPDP Act s.3(c)(ii) excludes qualifying personal data made or caused to be made publicly available by the Data Principal, or by another person legally obliged under Indian law to publish it. | India Code, Digital Personal Data Protection Act, 2023, s.3(c)(ii): https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf | Statutory text. Not a blanket exclusion for all data found online; actor and legal publication obligation matter. |
| Sections 3–5, including s.3(c)(ii), are scheduled to commence 18 months after publication of G.S.R. 843(E) on 13 Nov 2025. | MeitY, G.S.R. 843(E), 13 Nov 2025: https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf | Eighteen months computes to 13 May 2027. s.3(c)(ii) was not in force on the 1 Jan 2027 research cut-off. |
| DPDP Act s.8(5) requires reasonable security safeguards; Schedule item 1 sets a maximum penalty of ₹250 crore for breach of that specific duty. | DPDP Act, s.8(5) and Schedule item 1: https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf | Do not describe ₹250 crore as a general penalty for public-data reuse or for every breach. |
| GDPR has no general exclusion for all publicly available personal data. Article 6 lawful basis and Article 5 principles remain relevant; Article 9(2)(e) is a limited condition for special-category data manifestly made public by the data subject. | Regulation (EU) 2016/679, Arts. 5, 6, 9(2)(e), 14: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng | Article 9(2)(e) does not replace Article 6. Article 14 concerns indirectly obtained data and contains specified exceptions; it is not a public-data exemption. |
| Singapore PDPA allows specified collection, use and disclosure without consent for publicly available personal data. | Singapore Statutes Online, PDPA 2012, ss.13, 17 and First Schedule Part 2 item 1: https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1&ValidDate=20261016 | A no-consent exception within the Act’s framework, not a general exclusion from the PDPA. The consolidation is in force from 16 Oct 2026. |
| Language models can reproduce training examples under particular attack conditions. | Carlini et al. (2021), USENIX Security: https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting | Technical possibility under tested GPT-2 and attack conditions; not a universal leakage rate. |
| Duplication is associated with increased memorisation/extraction risk in studied settings; deduplication can mitigate risk in those settings. | Kandpal, Wallace, & Raffel (2022), ICML/PMLR: https://proceedings.mlr.press/v162/kandpal22a.html | Findings are specific to evaluated corpora, models and attacks; do not predetermine this experiment’s result. |
| PII reconstruction can be driven by lexical cues; low-cue evaluation is important. | Luo, Chen, Li, & Bjerva (2026), ACL Anthology: https://aclanthology.org/2026.acl-long.1560/ | Peer-reviewed ACL 2026 paper. Its multilingual findings do not establish Indian statutory compliance or real-world DPDP outcomes. |
| PII leakage can be studied across multiple pretrained LLM settings. | Nakka et al. (2025), PII-Scope, IJCNLP/AACL: https://doi.org/10.18653/v1/2025.ijcnlp-long.195 | Supports technical literature review; reported results are not India-specific prevalence estimates. |
| Pythia provides a research model suite including a 70M checkpoint. | Biderman et al. (2023): https://arxiv.org/abs/2304.01373 ; model card: https://huggingface.co/EleutherAI/pythia-70m | Pythia-70M is a controlled research subject, not representative of all deployed assistants. |

## Interpretive boundary

Section 3(c)(ii), once commenced and where its conditions are met, removes qualifying processing from the DPDP Act’s scope. It does not itself decide whether another Indian statute, contract, confidentiality obligation, intellectual-property rule, platform term or sectoral requirement applies. Whether a particular record qualifies is fact-specific. The paper does not give a binding interpretation.

## Experimental boundary

The Pythia experiment uses synthetic records only. Revealing prompts include correlated preceding fields and held-out controls produce substantial exact matches, so those rates are cue-confounded. They must not be reported as pure memorisation. The dedup-uniform comparator samples with replacement; it is not a strict one-pass deduplicated condition. No real-world Indian PII leakage rate is inferred.
