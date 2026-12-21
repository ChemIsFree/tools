# ADMET Prediction

Estimate absorption, distribution, metabolism, excretion, toxicity and related properties during early compound prioritisation. The applications below were selected for distinct, practical workflows rather than broad keyword overlap.

---

## Applications

### Multi-endpoint ADME and physicochemical profiling

| Application | Main use | Access | Interface |
|---|---|---|---|
| [ADMET-AI](https://admet.ai.greenstonebio.com/) | Rapid multi-endpoint ADMET predictions with a hosted interface and open-source Python/API workflow | Free / Open source (MIT) | Web / API / Python |
| [Admetica](https://github.com/datagrok-ai/admetica) | Local prediction toolkit bundling 23 pre-trained ADMET models, with reproducible CLI and REST API workflows | Free / Open source (MIT) | Python / CLI / API |
| [ADMETlab 3.0](https://admetlab3.scbdd.com/) | Broad ADMET and medicinal-chemistry endpoint profiling, including batch prediction and model-confidence information | Free web | Web |
| [admetSAR 3.0](https://lmmd.ecust.edu.cn/admetsar3/) | Search, prediction and optimisation across curated ADMET endpoints | Free web | Web |
| [Deep-PK](https://biosig.lab.uq.edu.au/deeppk/prediction) | Broad pharmacokinetic and toxicity prediction, including batch input and confidence-associated results | Free web | Web / API |
| [pkCSM](https://biosig.lab.uq.edu.au/pkcsm/) | Graph-signature-based pharmacokinetic and toxicity endpoint prediction | Free web | Web |
| [SwissADME](https://www.swissadme.ch/) | Fast physicochemical, lipophilicity, drug-likeness and selected ADME profiling | Free web | Web |

### Toxicity and safety prediction

| Application | Main use | Access | Interface |
|---|---|---|---|
| [OPERA](https://github.com/kmansouri/OPERA) | Open models for physicochemical, environmental and selected ADME/toxicology endpoints, with applicability-domain and confidence assessment | Free / Open source; verify release-specific licence | GUI / CLI |
| [ProTox 3.0](https://tox.charite.de/protox3/) | Toxicity-focused prediction spanning acute toxicity, organ toxicity, toxicological pathways and related endpoints | Free for academic and non-commercial use | Web |

### Metabolism and metabolite prediction

| Application | Main use | Access | Interface |
|---|---|---|---|
| [BioTransformer](https://biotransformer.ca/) | Predicts xenobiotic and drug biotransformation products and plausible metabolic reaction pathways | Free; check package and model terms | Web / CLI |

### Mechanistic PK and PBPK modelling

| Application | Main use | Access | Interface |
|---|---|---|---|
| [Open Systems Pharmacology Suite (PK-Sim/MoBi)](https://www.open-systems-pharmacology.org/) | Mechanistic whole-body PBPK modelling, with MoBi for extending and customising systems models | Free / Open source; verify component licences | Desktop GUI |

---

## Supporting Resources

| Resource | Type | Main use |
|---|---|---|
| [Therapeutics Data Commons (TDC)](https://tdcommons.ai/) | Dataset and benchmark library | Standardised ADMET datasets, benchmark tasks and evaluation protocols |
| [OpenADMET Models](https://github.com/OpenADMET/openadmet-models) | Model/library resource | Open workflows, model architectures and examples for ADMET model development |
| [B3DB](https://github.com/theochem/B3DB) | Dataset | Curated blood-brain barrier permeability data for distribution-related modelling |
| [DILIrank](https://www.fda.gov/science-research/bioinformatics-tools/dilirank) | Dataset | FDA-curated drug-induced liver injury reference labels |
| [hERG Central](https://hergcentral.org/) | Database | hERG and cardiac-safety data for model development and evaluation |
| [Tox21](https://www.epa.gov/comptox-tools/toxicity-forecaster-toxt21) | Dataset | Multi-assay in-vitro toxicity screening data |
| [vNN-ADMET](https://vnnadmet.bhsai.org/) | Prediction resource | Nearest-neighbour ADMET predictions with local-similarity context |

---

**Interpretation:** ADMET predictions are endpoint- and model-domain-specific hypotheses, not experimental measurements. Check the training domain, applicability-domain or confidence output, units, species and assay definitions. Agreement between models trained on overlapping data is not independent validation. Confirm high-impact liabilities experimentally and record the software/model version used.
