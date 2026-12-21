# Ligand-Based and QSAR

Use known compounds, measured activity and molecular properties to build predictive models, explore structure–activity relationships, and search for related ligands.

The shortlist focuses on usable QSAR workflows and ligand-based screening applications. Supporting machine-learning libraries, data sources and validation resources are listed separately.

---

## Applications

### QSAR model development and prediction

| Application | Main use | Access | Interface |
|---|---|---|---|
| [QSARtuna](https://github.com/MolecularAI/QSARtuna) | Automated descriptor/model selection and hyperparameter optimisation for QSAR/QSPR | Free / Open source (Apache-2.0) | Python / CLI |
| [Chemprop](https://github.com/chemprop/chemprop) | Molecular graph message-passing models for property and activity prediction | Free / Open source (MIT) | Python / CLI |
| [QSPRpred](https://github.com/CDDLeiden/QSPRpred) | Reproducible QSAR/QSPR model building with descriptor and machine-learning integrations | Free / Open source (MIT) | Python / CLI |
| [OCHEM](https://ochem.eu/) | Hosted chemical data environment for QSAR model development, application and molecular-property prediction | Free web; non-commercial terms apply | Web |
| [VEGA QSAR](https://www.vegahub.eu/download/vega-qsar-download/) | Applying curated models for toxicological, ecotoxicological and environmental/physicochemical endpoints | Free / Open source (GPL-3.0) | Local application |
| [RANQSAR](https://zenodo.org/records/19309712) | Portable GUI for reproducible ML-QSAR model building, validation, applicability-domain analysis and uncertainty estimation | Free download; licence not specified | Windows GUI |

**Scope notes:** OCHEM's hosted software terms restrict use to non-commercial purposes; model and dataset terms can differ. VEGA is most useful for its defined toxicological/environmental model domains, not as a general predictor of target potency. The RANQSAR paper describes the application as open-source, but the current Zenodo v3 record does not state an explicit software licence; verify reuse terms before redistribution. For every model, inspect the endpoint definition, training domain, applicability domain and reliability information.

### Ligand similarity and virtual screening

| Application | Main use | Access | Interface |
|---|---|---|---|
| [Pharmit](https://pharmit.csb.pitt.edu/) | Pharmacophore, shape, substructure and similarity-based search of compound libraries | Free web service | Web |
| [SwissSimilarity](https://www.swisssimilarity.ch/) | Ligand-based virtual screening using fingerprints, shape and pharmacophore similarity | Free web service | Web |

Library availability and data versions can change. Check the selected collection and version before interpreting a screening result. Pharmit's repository metadata and README describe different licence combinations depending on build dependencies; verify the terms for the distribution used.

### SAR and activity exploration

| Application | Main use | Access | Interface |
|---|---|---|---|
| [DataWarrior](https://openmolecules.org/datawarrior/) | Interactive compound and bioactivity analysis, descriptor/property exploration and chemical-space visualisation | Free / Open source (GPL-3.0) | Desktop GUI |

---

## Supporting Resources

| Resource | Type | Main use |
|---|---|---|
| [ChEMBL](https://www.ebi.ac.uk/chembl/) | Database | Curated bioactivity measurements and assay information |
| [PubChem](https://pubchem.ncbi.nlm.nih.gov/) | Database | Chemical structures, properties and bioassay records |
| [QsarDB](https://qsardb.org/) | Model/database repository | FAIR QSAR/QSPR data, model archives and QMRF documentation |
| [MoleculeNet](https://moleculenet.org/) | Dataset collection | Benchmark datasets for molecular machine-learning tasks |
| [Therapeutics Data Commons (TDC)](https://tdcommons.ai/) | Dataset and benchmark library | Standardised therapeutic machine-learning tasks and evaluation datasets |
| [DataSAIL](https://github.com/kalininalab/DataSAIL) | Python library / CLI | Similarity-aware data splitting to reduce chemical-series leakage in model evaluation |
| [DeepChem](https://deepchem.io/) | Machine-learning library | Drug-discovery datasets, featurizers and predictive modelling utilities |
| [molfeat](https://github.com/datamol-io/molfeat) | Feature-generation library | Molecular descriptors and fingerprints for machine learning |
| [RDKit](https://www.rdkit.org/) | Cheminformatics library | Molecular structures, descriptors, fingerprints and data processing |

**Model evaluation reminder:** random train/test splits can overestimate performance when close analogues occur in both sets. Use scaffold- or similarity-aware splits where appropriate, preserve assay provenance and units, and validate predictions experimentally.

---

[← Back to ChemIsFree Tools](../README.md)
