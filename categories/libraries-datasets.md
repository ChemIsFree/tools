# Libraries and Datasets

Compound collections, screening libraries, curated reference databases, and scientific datasets.

---

## Applications

| Application | Tasks | Access | Interface | Platforms | Status |
|---|---|---|---|---|---|
| [DUBS](https://github.com/chopralab/lemon/tree/master/dubs) | Structure-Based Virtual Screening; Benchmarks & Datasets | Free / Open Source | CLI | Linux | Curated Resource |
\n## Libraries\n
\n### A. Core cheminformatics libraries\n
| Resource | Type | Primary use | Access | Licence |
|---|---|---|---|---|
| [RDKit](https://www.rdkit.org/) | library | Open-source cheminformatics and machine-learning software for working with molecular structures, descriptors, fingerprints, molecular databases, and related chemical data. | Free / Open Source | BSD-3-Clause |
| [Chemistry Development Kit](https://cdk.github.io/) | library | Open-source modular Java library for cheminformatics and bioinformatics, supporting chemical structures, fingerprints, descriptors, searching, and file formats. | Free / Open Source | LGPL-2.1 |
| [Datamol](https://github.com/datamol-io/datamol) | library | Python toolkit that simplifies common cheminformatics workflows built around RDKit. | Open Source | Apache-2.0 |
| [molfeat](https://github.com/datamol-io/molfeat) | library | Python package for generating molecular features and fingerprints for machine learning. | Open Source | Apache-2.0 |
| [CDPKit](https://github.com/molinfo-vienna/CDPKit) | library | Open-source cheminformatics and molecular modeling toolkit with APIs and command-line utilities. | Free | Not verified |
| [scikit-mol](https://github.com/EBjerrum/scikit-mol) | library | Scikit-learn-compatible molecular featurization and cheminformatics tools. | Free | Not verified |
\n### B. Drug-discovery ML libraries\n
| Resource | Type | Primary use | Access | Licence |
|---|---|---|---|---|
| [DeepChem](https://deepchem.io/) | library | Open-source Python toolkit for applying deep learning and machine learning to drug discovery, quantum chemistry, materials science, and biology. | Free / Open Source | MIT |
| [Therapeutics Data Commons (TDC)](https://tdcommons.ai/) | library | Open AI-ready benchmark datasets, evaluation tasks and model utilities spanning drug discovery, ADMET and related therapeutic prediction problems. | Free / Open Source | MIT |
| [OpenADMET Models](https://openadmet.org/) | library | Open machine-learning workflows and model architectures for building, training and evaluating ADMET predictors, with accompanying examples and benchmark assets. | Free / Open Source | MIT for OpenADMET Models code; data and model assets may use separate licences (often CC BY 4.0) |
\n### C. Molecular modelling and bioinformatics libraries\n
| Resource | Type | Primary use | Access | Licence |
|---|---|---|---|---|
| [Biopython](https://biopython.org/) | library | Python tools and libraries for computational molecular biology and bioinformatics, including sequence analysis, structure handling, databases, and biological data processing. | Free / Open Source | Biopython License Agreement |
| [MDAnalysis](https://www.mdanalysis.org/) | library | Molecular dynamics trajectory analysis and manipulation. | Free / Open Source | MIT |
| [Open Force Field (Sage)](https://openforcefield.org/) | library | Open force-field parameter set and ecosystem for small-molecule molecular mechanics. | Open Source | MIT |
| [PyMBAR](https://github.com/choderalab/pymbar) | library | Python toolkit for multistate Bennett acceptance ratio analysis and free-energy estimation. | Open Source | MIT |
| [deeptime](https://deeptime-ml.github.io/) | library | Python library for statistical analysis and machine learning of molecular dynamics and dynamical systems. | Open Source | BSD-3-Clause |
\n## Databases and compound collections\n
\n### D. Chemical compound, screening, and natural-product collections\n
| Resource | Type | Primary use | Access | Licence |
|---|---|---|---|---|
| [PubChem](https://pubchem.ncbi.nlm.nih.gov/) | database | Open chemistry database providing chemical structures, identifiers, properties, biological activities, safety data, patents, and related chemical information. | Free | public |
| [ZINC](https://cartblanche22.docking.org/) | database | Public chemical database and ligand-discovery resource containing purchasable and annotated compounds for virtual screening and related workflows. | Free | restricted |
| [Enamine REAL](https://enamine.net/compound-collections/real-compounds) | library | Commercial make-on-demand screening compound collection accessible through a searchable catalogue and purchasing workflow. | Commercial | Commercial supplier terms; compound access, bulk download, reuse and ordering depend on Enamine agreements. |
| [ZINC-22](https://cartblanche22.docking.org/) | database | Chemical library resource for purchasable compounds and virtual screening. | Free | Not verified |
| [ZINClick](https://zinclick.zinc.docking.org/) | database | Database and search interface for purchasable click-chemistry building blocks and compounds. | Free | Not verified |
| [GDB-17](https://gdb.unibe.ch/) | dataset | Enumerated database of small organic molecules up to 17 heavy atoms, designed for chemical-space exploration and molecular-generation research. | Free | Access and redistribution conditions are controlled by the database maintainers; verify current research-use terms |
| [NCI Open Database](https://cactus.nci.nih.gov/download/nci/) | database | Publicly accessible collection of small molecules associated with National Cancer Institute chemical resources and screening records. | Free Web | Check source-specific terms and release documentation before bulk redistribution |
| [LOTUS Natural Products Online](https://lotus.naturalproducts.net/) | database | Open natural-products database linking structures to taxonomic and literature information. | Free | Not verified |
| [LOTUS](https://github.com/lotusnprod/lotus-processor) | database | LOTUS is a comprehensive collection of documented structure-organism pairs. Within the frame of current computational approaches in Natural Products research and related fields, these documented structure-organism pairs should allow a more complete understanding of organisms and their chemistry. | Free / Open Source | MIT |
| [COCONUT](https://coconut.naturalproducts.net/) | database | Open collection of natural products with standardized chemical structures and identifiers. | Free | Not verified |
| [Drug Repurposing Hub](https://repo-hub.broadinstitute.org/repurposing) | database | Curated annotation resource for approved drugs, clinical-trial compounds and preclinical tool compounds with mechanisms, targets and indications. | Free Web | Metadata CC BY 4.0 for research use; commercial redistribution restrictions apply, and physical compound library access requires an MTA |
| [Human Metabolome Database (HMDB)](https://hmdb.ca/) | database | Curated database of human metabolites, chemical structures, concentration data and associated biological and clinical information. | Free Web | CC BY-NC 4.0; commercial reuse and redistribution require explicit permission. |
| [FoodDB](https://foodb.ca/) | database | Food database linking food constituents, chemical structures, and associated data. | Free | Not verified |
\n## Bioactivity and target data\n
\n### E. Bioactivity and target databases\n
| Resource | Type | Primary use | Access | Licence |
|---|---|---|---|---|
| [ChEMBL](https://www.ebi.ac.uk/chembl/) | database | Open-access database of manually curated bioactivity data covering small molecules and their biological activities. | Free | CC BY-SA 3.0 |
| [BindingDB](https://www.bindingdb.org/) | database | Public database of measured binding affinities for protein-ligand interactions. | Free | Not verified |
| [PubChem BioAssay](https://pubchem.ncbi.nlm.nih.gov/) | database | Repository of biological screening results and assay descriptions linked to chemical substances and bioactivity records. | Free Web | Source-specific data rights and citations apply to contributing assay records |
| [GPCRdb](https://gpcrdb.org/) | database | Specialist database of GPCR sequence, structure, ligand pharmacology, and mutations. | Free | Not verified |
| [IUPHAR/BPS Guide to Pharmacology (GtoPdb)](https://www.guidetopharmacology.org/) | database | Expert-curated pharmacology database connecting protein targets, ligands, quantitative target-ligand interactions, approved drugs, and supporting literature. | Free | ODbL database; contents CC BY-SA 4.0, with access terms for commercial use. |
| [Pharos](https://pharos.nih.gov/) | database | Target-centric portal that organizes protein targets by knowledge level and links target biology, disease associations, ligands and drug information. | Free | Not specified |
| [DrugBank](https://go.drugbank.com/) | database | Drug knowledgebase connecting drug structures, pharmacological properties, mechanisms of action, drug targets, interactions, and clinical information. | Free | Access and reuse terms vary by use; consult DrugBank licensing terms. |
| [Papyrus](https://data.4tu.nl/articles/dataset/Papyrus_-_A_large_scale_curated_dataset_aimed_at_bioactivity_predictions/16896406) | dataset | Large, curated and standardised small-molecule bioactivity dataset aggregated from multiple public sources for QSAR and proteochemometric modelling. | Free | CC BY-SA 4.0 |
\n## Structural and predictive datasets\n
\n### F. Protein structures and biological reference archives\n
| Resource | Type | Primary use | Access | Licence |
|---|---|---|---|---|
| [RCSB Protein Data Bank (PDB)](https://www.rcsb.org/) | database | Public structural biology archive and web tools for searching, viewing, comparing and downloading experimentally determined macromolecular structures and computed structure models. | Free | Public data; see RCSB/wwPDB terms |
| [AlphaFold Protein Structure Database](https://alphafold.ebi.ac.uk/) | database | Database of predicted protein structures that can provide a fallback structural hypothesis when a suitable experimental structure is unavailable. | Free | CC BY 4.0 |
| [Electron Microscopy Data Bank (EMDB)](https://www.ebi.ac.uk/emdb/) | database | Archive of three-dimensional electron-microscopy maps and associated metadata for biological macromolecules and complexes. | Free Web | Entry- and resource-specific terms; consult the data provenance and terms for reuse |
| [SWISS-MODEL Repository](https://swissmodel.expasy.org/repository/) | database | Repository of automatically generated homology models of protein structures, indexed by sequence and linked to modelling metadata. | Free Web | Repository and individual model records have applicable terms; check the record metadata |
| [ModelArchive](https://modelarchive.org/) | database | Archive for depositing and accessing computationally predicted macromolecular structure models with model metadata and provenance. | Free Web | Per-model terms may apply; inspect the record and archive policies |
| [ModBase](https://modbase.compbio.ucsf.edu/) | database | Database of annotated comparative protein structure models, with alignment and modelling information for model interpretation. | Free Web | Database terms and the underlying template/model source terms apply; verify before redistribution |
| [AlphaFill](https://alphafill.eu/) | database | Resource that transfers ligands, cofactors, and ions into predicted protein structures using homologous experimental structures. | Free | Not verified |
| [UniProt](https://www.uniprot.org/) | database | Protein sequence, gene, and functional annotation database with curated evidence and cross-references for target assessment. | Free | CC BY 4.0 |
\n### G. ADMET, QSAR, and molecular-property datasets\n
| Resource | Type | Primary use | Access | Licence |
|---|---|---|---|---|
| [MoleculeNet](https://moleculenet.org/) | dataset | Benchmark collection for machine-learning tasks in molecular and materials sciences. | Free | Not verified |
| [QMugs](https://www.nature.com/articles/s41597-022-01390-7) | dataset | Dataset of drug-like molecules, conformers and quantum-mechanical properties for molecular modelling and machine-learning research. | Free | Dataset access and reuse terms should be checked at the official release source |
| [Therapeutics Data Commons — ADMET Benchmark Group](https://tdcommons.ai/benchmark/admet_group/overview/) | dataset | Collection of 22 curated ADMET prediction datasets with standardised train/validation/test splits and evaluation metrics for model comparison. | Free | Licensing and redistribution terms vary by underlying dataset; consult each benchmark's source and TDC's current terms. |
| [Therapeutics Data Commons — ADMET Benchmarks](https://tdcommons.ai/) | dataset | Benchmark tasks and datasets for evaluating machine-learning methods on ADMET and related therapeutic data tasks. | Free | Licences vary by dataset and benchmark; inspect each dataset's provenance and terms |
| [Tox21](https://www.epa.gov/comptox-tools/toxicity-forecaster-toxt21) | dataset | Toxicology screening dataset from the Tox21 programme covering multiple toxicity-related in-vitro assays. | Free Web | Public-sector dataset with source-specific terms and citation requirements |
| [DILIrank](https://www.fda.gov/science-research/bioinformatics-tools/dilirank) | dataset | FDA-curated dataset ranking drugs by their potential to cause drug-induced liver injury based on clinical evidence and expert review. | Free Web | FDA data source terms apply; confirm the version and required citations |
| [hERG Central](https://hergcentral.org/) | database | Reference resource for hERG-related pharmacology and ion-channel data used in cardiac-safety assessment and predictive modelling. | Free Web | Database-specific licence and reuse terms should be verified before redistribution |
| [B3DB](https://github.com/theochem/B3DB) | dataset | Curated blood-brain barrier dataset containing molecular structures and experimentally derived BBB permeability labels for machine-learning research. | Free / Open Source | CC0-1.0 |
| [QsarDB](https://qsardb.org/) | database | FAIR repository for QSAR/QSPR data, prediction models and QMRF model documentation, with services for model inspection and prediction. | Free Web | Model-specific; check the terms for each archived model and dataset. |
| [Polaris](https://polarishub.io/) | dataset | Platform and benchmark ecosystem for evaluating molecular-property and drug-discovery models with versioned datasets, tasks and reproducible evaluation workflows. | Free Web | Platform terms apply; each benchmark dataset has its own licence and data-use conditions |
\n### H. Structure-based screening and docking benchmarks\n
| Resource | Type | Primary use | Access | Licence |
|---|---|---|---|---|
| [PDBbind](http://www.pdbbind.org.cn/) | dataset | Collection of protein–ligand complexes associated with experimentally measured binding affinities for docking and affinity-modelling benchmarks. | Free | Release-specific access and redistribution terms apply; check the current dataset agreement |
| [PLINDER](https://github.com/plinder-org/plinder) | dataset | Protein–ligand structure and benchmark resource designed to support evaluation of structure-based drug-discovery methods. | Free | Dataset components and individual source records have separate terms; inspect the precise release |
| [BigBind](https://github.com/molecularmodelinglab/bigbind) | dataset | Large protein–ligand binding dataset and BayesBind virtual-screening benchmark built from structures and activity data. | Free | MIT for repository code; dataset and third-party structure/activity components may carry separate terms. |
| [CrossDocked2020](https://bits.csb.pitt.edu/files/crossdocked_pocket10/) | dataset | Protein–ligand structural dataset for evaluating cross-docking, pose prediction and structure-based modelling methods. | Free | Dataset terms and source PDB record conditions apply; inspect the selected download release |
| [CASF-2016](http://www.pdbbind.org.cn/) | dataset | Comparative assessment benchmark for evaluating protein–ligand scoring, docking and ranking power against a curated complex set. | Free | PDBbind benchmark distribution terms apply |
| [Astex Diverse Set](https://www.ccdc.cam.ac.uk/) | dataset | Curated set of protein–ligand crystal complexes historically used to assess docking pose prediction and molecular recognition. | Free | Structure/source data and redistribution terms may be restricted; check CCDC and source-entry terms |
| [D3R / CSAR Datasets](https://drugdesigndata.org/) | dataset | Community challenge datasets for evaluating computational drug-discovery methods, including protein–ligand affinity prediction and structure-based modelling. | Free Web | Release-specific participant and data-use terms apply; review each challenge archive |
| [DEKOIS 2.0](https://www.dekois.com/) | dataset | Benchmark collection for retrospective virtual-screening evaluation using active compounds and property-matched decoys. | Free Web | Dataset-specific terms; cite the relevant version and original benchmark paper |
| [LIT-PCBA](https://lab.drugdesign.unistra.fr/datasets/lit-pcba/) | dataset | Literature-derived, large-scale protein-target screening benchmark with experimentally confirmed active and inactive compounds for evaluating virtual-screening methods. | Free | Not specified |
| [PoseBusters Benchmark](https://zenodo.org/records/8278563) | dataset | Reference set of experimentally determined protein-ligand complexes used to assess the physical validity and generalisation of predicted docking poses. | Free | CC BY 4.0 |
| [MUV — Maximum Unbiased Validation](https://pubchem.ncbi.nlm.nih.gov/) | dataset | Benchmark dataset designed to evaluate virtual-screening methods using assay-derived actives and carefully constructed decoy sets. | Free Web | Source assay and benchmark terms apply; document the exact MUV release |
\n### I. Generative chemistry and reaction datasets\n
| Resource | Type | Primary use | Access | Licence |
|---|---|---|---|---|
| [GuacaMol](https://github.com/BenevolentAI/guacamol) | dataset | Benchmark suite for evaluating goal-directed molecular generation and distribution-learning models. | Free / Open Source | MIT |
| [MOSES](https://github.com/molecularsets/moses) | dataset | Benchmark suite and datasets for evaluating molecular generation models. | Free / Open Source | MIT |
| [Open Reaction Database](https://open-reaction-database.org/) | dataset | Open schema and repository for sharing machine-readable organic reaction data. | Free Web | CC-BY-SA-4.0 for the data; Apache-2.0 for associated code |
| [USPTO Patent Reaction Dataset](https://www.uspto.gov/ip-policy/economic-research/research-datasets) | dataset | Patent-derived reaction data used to develop and evaluate reaction-prediction and retrosynthesis models. | Free Web | Public patent records are accessible, but extracted reaction datasets and individual releases may have separate terms; verify the specific source. |
\n**Data use:** Availability does not imply unrestricted reuse. Check the original source licence, redistribution terms, provenance, assay units and conditions, dataset version, and train/test leakage before modelling or publication. Predicted structures, experimental archives, vendor catalogues and curated benchmark sets are not interchangeable.\n

---

[← Back to ChemIsFree Tools](../README.md)
