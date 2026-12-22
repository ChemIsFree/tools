# Libraries and Datasets

Curated software libraries, chemical and biological reference databases, compound collections, and benchmark datasets for computational chemistry and drug discovery. The list prioritizes broadly useful, maintained resources; specialist benchmarks follow by task.

---

## Libraries

### A. Core cheminformatics libraries

| Library | Primary use | Access |
|---|---|---|
| [RDKit](https://www.rdkit.org/) | Core molecular representation, sanitisation, fingerprints, descriptors, substructure/similarity search, and 2D/3D operations. | Open source · BSD-3-Clause |
| [Chemistry Development Kit (CDK)](https://cdk.github.io/) | Modular Java cheminformatics toolkit for molecular structures, descriptors, fingerprints, searching, and formats. | Open source · LGPL-2.1 |
| [Datamol](https://github.com/datamol-io/datamol) | High-level Python utilities for practical molecule handling, curation, and cheminformatics workflows. | Open source |
| [CDPKit](https://github.com/molinfo-vienna/CDPKit) | C++/Python toolkit for molecular data processing, cheminformatics, and computational chemistry. | Open source |
| [molfeat](https://github.com/datamol-io/molfeat) | Modular molecular featurization and descriptor/fingerprint generation for machine learning. | Open source |
| [scikit-mol](https://github.com/EBjerrum/scikit-mol) | Scikit-learn-compatible wrappers for molecular descriptors and fingerprints. | Open source |

### B. Drug-discovery machine-learning libraries

| Library | Primary use | Access |
|---|---|---|
| [DeepChem](https://deepchem.io/) | Broad machine-learning toolkit for molecular property prediction, molecular modelling, and drug discovery. | Open source · MIT |
| [Therapeutics Data Commons (TDC)](https://tdcommons.ai/) | AI-ready therapeutic datasets, standardised tasks, data splits, benchmarking utilities, and leaderboards. | Open source · MIT |
| [OpenADMET Models](https://openadmet.org/) | Open models and benchmark resources for ADMET and molecular-property prediction. | Free / open source |

### C. Molecular modelling and bioinformatics libraries

| Library | Primary use | Access |
|---|---|---|
| [OpenMM](https://openmm.org/) | Programmable molecular simulation engine with Python and C++ interfaces and CPU/GPU support. | Open source · MIT |
| [MDAnalysis](https://www.mdanalysis.org/) | Analysis and manipulation of molecular-dynamics trajectories and simulation structures. | Open source · MIT |
| [Open Force Field (Sage)](https://openforcefield.org/) | Open force fields and parameterisation tools for molecular simulation. | Open source |
| [Biopython](https://biopython.org/) | Python tools for biological sequences, structures, and computational biology data. | Open source |
| [PyMBAR](https://github.com/choderalab/pymbar) | Statistical analysis and free-energy estimation from molecular simulations. | Open source |
| [deeptime](https://deeptime-ml.github.io/) | Statistical learning and analysis of molecular kinetics and time-series data. | Open source |

---

## Databases and compound collections

### D. Chemical compound, screening, and natural-product collections

| Resource | Primary use | Access |
|---|---|---|
| [PubChem](https://pubchem.ncbi.nlm.nih.gov/) | Broad chemical reference database with structures, identifiers, properties, bioassays, and provenance. | Free |
| [ZINC](https://zinc.docking.org/) | Searchable collection of purchasable compounds for virtual screening. | Free |
| [ZINC-22](https://cartblanche22.docking.org/) | Large, updated purchasable-compound library and search infrastructure for virtual screening. | Free |
| [Enamine REAL](https://enamine.net/compound-collections/real-compounds) | Very large make-on-demand compound collection for screening and synthesis planning. | Catalogue access; commercial supply |
| [ZINClick](https://zinclick.zinc.docking.org/) | Interactive browsing and selection of purchasable compounds from ZINC. | Free |
| [GDB-17](https://gdb.unibe.ch/) | Enumerated database of small organic molecules for chemical-space exploration. | Free |
| [NCI Open Database](https://cactus.nci.nih.gov/download/nci/) | Public collection of chemical structures from the NCI compound database. | Free |
| [COCONUT](https://coconut.naturalproducts.net/) | Curated collection of natural products from diverse sources. | Free |
| [LOTUS Natural Products Online](https://lotus.naturalproducts.net/) | Open natural-product structure database with linked taxonomic and literature information. | Free |
| [Drug Repurposing Hub](https://repo-hub.broadinstitute.org/repurposing) | Annotated collection of approved drugs, clinical candidates, and tool compounds for repurposing research. | Free; check data terms |
| [Human Metabolome Database (HMDB)](https://hmdb.ca/) | Reference data on human metabolites, their structures, concentrations, and biological context. | Free; check data terms |
| [FoodDB](https://foodb.ca/) | Chemical constituents and metabolite data for food and dietary compounds. | Free |

---

## Bioactivity and target data

### E. Bioactivity and target databases

| Resource | Primary use | Access |
|---|---|---|
| [ChEMBL](https://www.ebi.ac.uk/chembl/) | Manually curated drug-like molecules, targets, assays, and quantitative bioactivity data. | Free · CC BY-SA 3.0 |
| [BindingDB](https://www.bindingdb.org/) | Measured protein–ligand binding affinities and associated assay information. | Free |
| [PubChem BioAssay](https://pubchem.ncbi.nlm.nih.gov/) | High-throughput screening and biological assay records linked to PubChem compounds. | Free |
| [GPCRdb](https://gpcrdb.org/) | Curated GPCR sequence, structure, ligand, and pharmacology information. | Free |
| [IUPHAR/BPS Guide to Pharmacology](https://www.guidetopharmacology.org/) | Expert-curated ligand, target, and pharmacological reference data. | Free |
| [Pharos](https://pharos.nih.gov/) | Target-centric portal connecting target biology, disease associations, ligands, and drug information. | Free |
| [DrugBank](https://go.drugbank.com/) | Drug, target, mechanism, and interaction reference database. | Access and reuse terms vary; check the current licence |
| [Papyrus](https://data.4tu.nl/articles/dataset/Papyrus_-_A_large_scale_curated_dataset_aimed_at_bioactivity_predictions/16896406) | Large curated small-molecule bioactivity dataset for activity modelling and QSAR. | Free · CC BY-SA 4.0 |

---

## Structural and predictive datasets

### F. Protein structures and biological reference archives

| Resource | Primary use | Access |
|---|---|---|
| [RCSB Protein Data Bank (PDB)](https://www.rcsb.org/) | Primary archive for experimentally determined macromolecular structures and associated metadata. | Free |
| [AlphaFold Protein Structure Database](https://alphafold.ebi.ac.uk/) | Predicted protein structures and confidence information for broad sequence coverage. | Free · CC BY 4.0 |
| [Electron Microscopy Data Bank (EMDB)](https://www.ebi.ac.uk/emdb/) | Archive of three-dimensional electron-microscopy maps and related metadata. | Free |
| [SWISS-MODEL Repository](https://swissmodel.expasy.org/repository/) | Repository of comparative protein structure models. | Free |
| [ModelArchive](https://modelarchive.org/) | Archive for computationally predicted macromolecular structure models. | Free |
| [ModBase](https://modbase.compbio.ucsf.edu/) | Database of comparative protein structure models. | Free; check access terms |
| [AlphaFill](https://alphafill.eu/) | Adds ligands, cofactors, and ions to predicted protein structures using structural templates. | Free |
| [UniProt](https://www.uniprot.org/) | Reference protein sequences, functional annotations, and cross-references. | Free |

### G. ADMET, QSAR, and molecular-property datasets

| Resource | Primary use | Access |
|---|---|---|
| [MoleculeNet](https://moleculenet.org/) | Standard molecular machine-learning benchmark datasets spanning physical chemistry, bioactivity, and toxicity. | Free |
| [QMugs](https://www.nature.com/articles/s41597-022-01390-7) | Quantum-chemical properties for drug-like molecules, useful for molecular-property modelling. | Free |
| [TDC ADMET Benchmarks](https://tdcommons.ai/benchmark/admet_group/overview/) | Standardised ADMET prediction tasks and evaluation datasets. | Free |
| [B3DB](https://github.com/theochem/B3DB) | Curated blood–brain barrier permeability dataset with classification and regression labels. | Free · CC0 |
| [Tox21](https://www.epa.gov/comptox-tools/toxicity-forecaster-toxt21) | Toxicity screening dataset for computational toxicology and predictive modelling. | Free |
| [DILIrank](https://www.fda.gov/science-research/bioinformatics-tools/dilirank) | Drug-induced liver injury classification resource. | Free |
| [hERG Central](https://hergcentral.org/) | hERG-associated activity data for cardiac safety modelling. | Free |
| [QsarDB](https://qsardb.org/) | Curated QSAR datasets, models, and related documentation. | Free |
| [Polaris](https://polarishub.io/) | Platform for hosting, evaluating, and comparing molecular machine-learning datasets and models. | Free; dataset-specific terms apply |

### H. Structure-based screening and docking benchmarks

| Resource | Primary use | Access |
|---|---|---|
| [PDBbind](http://www.pdbbind.org.cn/) | Protein–ligand complexes with experimentally measured binding-affinity data; a core docking/scoring benchmark. | Free; registration / terms may apply |
| [PLINDER](https://github.com/plinder-org/plinder) | Large protein–ligand interaction dataset and benchmark infrastructure. | Free |
| [BigBind](https://github.com/molecularmodelinglab/bigbind) | Large-scale protein–ligand dataset for docking and structure-based modelling. | Free |
| [CrossDocked2020](https://bits.csb.pitt.edu/files/crossdocked_pocket10/) | Cross-docked protein–ligand structures for docking and pose-prediction evaluation. | Free |
| [CASF-2016](http://www.pdbbind.org.cn/) | Scoring, ranking, docking, and screening power assessment for protein–ligand scoring functions. | Free; registration / terms may apply |
| [Astex Diverse Set](https://www.ccdc.cam.ac.uk/) | Diverse experimentally determined protein–ligand complexes for docking validation. | Access terms may apply |
| [D3R / CSAR Datasets](https://drugdesigndata.org/) | Community challenge datasets for ligand pose prediction, affinity prediction, and related tasks. | Free; registration may apply |
| [DEKOIS 2.0](https://www.dekois.com/) | Benchmark sets for virtual screening with active compounds and decoys. | Free |
| [LIT-PCBA](https://lab.drugdesign.unistra.fr/datasets/lit-pcba/) | Literature-curated, large-scale virtual-screening benchmark with experimentally confirmed actives and inactives. | Free |
| [MUV — Maximum Unbiased Validation](https://pubchem.ncbi.nlm.nih.gov/) | Benchmark dataset designed for validation of virtual-screening methods. | Free |
| [PoseBusters Benchmark](https://github.com/degrado-lab/PoseBusters-Benchmark) | Reference set for testing physical validity and generalisation of predicted protein–ligand poses. | Free |

### I. Generative chemistry and reaction datasets

| Resource | Primary use | Access |
|---|---|---|
| [GuacaMol](https://github.com/BenevolentAI/guacamol) | Benchmark suite and datasets for goal-directed molecular generation. | Free |
| [MOSES](https://github.com/molecularsets/moses) | Standardised molecular generation datasets and evaluation benchmarks. | Free |
| [Open Reaction Database](https://open-reaction-database.org/) | Structured, open-access reaction data for synthesis planning and reaction-model development. | Free · CC BY-SA 4.0 for data |
| [USPTO Patent Reaction Dataset](https://www.uspto.gov/ip-policy/economic-research/research-datasets) | Patent-derived reaction records for reaction prediction and synthesis-model training. | Free; source-specific terms apply |

---

**Use data carefully:** availability does not imply unrestricted reuse. Check the original source's licence, redistribution rules, assay provenance, units, measurement conditions, train/test leakage, and dataset version before building a model or publishing results. Experimental structures, predicted structures, vendor catalogues, and curated benchmark sets are not interchangeable.

---

[← Back to ChemIsFree Tools](../README.md)
