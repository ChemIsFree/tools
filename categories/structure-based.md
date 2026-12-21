# Structure-Based

Structure-guided small-molecule discovery using three-dimensional target structures, binding sites, and protein–ligand complexes. This category is intentionally curated to a focused shortlist rather than inheriting every loosely tagged registry entry.

## A. Protein structure preparation and target modelling — 8

Tools for obtaining, modelling, validating, and preparing protein structures and metal-containing target sites.

| Tool | Main use |
|---|---|
| [AlphaFold Server](https://alphafoldserver.com/) | Hosted biomolecular complex structure prediction. |
| [ColabFold](https://github.com/sokrypton/ColabFold) | Accessible local AlphaFold-family structure prediction. |
| [SWISS-MODEL](https://swissmodel.expasy.org/) | Homology modelling and model quality estimation. |
| [PDBFixer](https://github.com/openmm/pdbfixer) | Repairing missing atoms, residues, and common structure-file issues. |
| [PDB2PQR / APBS](https://www.poissonboltzmann.org/) | Assigning protonation, charges, and calculating continuum electrostatics. |
| [PROPKA](https://github.com/jensengroup/propka) | Protein residue pKa estimation for protonation-state assessment. |
| [Meeko](https://github.com/forlilab/Meeko) | Ligand/receptor preparation and PDBQT handling for AutoDock workflows. |
| [CheckMyMetal](https://cmm.minorlab.org/) | Validation of metal-site coordination geometry and donor distances. |

## B. Binding-site and pocket identification — 8

Tools for identifying orthosteric, allosteric, cryptic, and potentially druggable sites.

| Tool | Main use |
|---|---|
| [P2Rank / PrankWeb](https://prankweb.cz/) | Machine-learning pocket prediction with a web interface and visualisation. |
| [fpocket](https://github.com/Discngine/fpocket) | Geometric pocket detection and characterisation. |
| [ProteinsPlus / DoGSiteScorer](https://proteins.plus/) | Pocket detection, characterisation, and druggability scoring. |
| [FTMap](https://ftmap.bu.edu/) | Computational solvent mapping to identify ligand-binding hot spots. |
| [CavityPlus](http://pkumdl.cn/cavityplus/) | Cavity detection, pharmacophore analysis, and allosteric-site prediction. |
| [lacuna](https://github.com/mooreneural/lacuna) | Cryptic-pocket detection across protein conformational ensembles. |
| [PocketMiner](https://github.com/mickdub/gvp) | Prediction of cryptic pockets from protein structures. |
| [DeepPocket](https://github.com/devalab/DeepPocket) | Deep-learning pocket detection and segmentation. |

## C. Molecular docking and virtual screening — 19

Established docking engines, accessible web services, GPU-accelerated screening, and newer structure-prediction-based docking methods.

| Tool | Main use |
|---|---|
| [AutoDock Vina](https://autodock-vina.readthedocs.io/) | General-purpose molecular docking and virtual screening. |
| [GNINA](https://github.com/gnina/gnina) | Docking with CNN-based scoring and pose optimisation. |
| [DOCK 6](https://dock.compbio.ucsf.edu/) | Flexible docking, ligand placement, and grid-based scoring. |
| [AutoDock-GPU](https://github.com/ccsb-scripps/AutoDock-GPU) | GPU-accelerated AutoDock4 docking. |
| [Uni-Dock](https://github.com/dptech-corp/Uni-Dock) | High-throughput GPU-accelerated docking. |
| [DockThor](https://dockthor.lncc.br/) | Web-based docking and virtual screening. |
| [CB-Dock3](https://cadd.labshare.cn/cb-dock3/) | Automated pocket identification and blind docking. |
| [SwissDock](https://www.swissdock.ch/) | Web-based protein–ligand docking. |
| [PyRx](https://pyrx.sourceforge.io/) | GUI workflow for ligand-library preparation and virtual screening. |
| [VirtualFlow](https://virtual-flow.org/) | Large-scale virtual screening across HPC and cloud infrastructure. |
| [DockM8](https://github.com/DrugBud-Suite/DockM8) | Consensus docking, pose selection, rescoring, and ranking. |
| [Pharmit](https://pharmit.csb.pitt.edu/) | Interactive pharmacophore and shape-based screening. |
| [DiffDock](https://github.com/gcorso/DiffDock) | Diffusion-based protein–ligand pose prediction. |
| [FlowDock](https://github.com/BioinfoMachineLearning/FlowDock) | Generative docking and affinity-prediction framework. |
| [DynamicBind](https://github.com/luwei0917/DynamicBind) | Ligand-specific complex prediction with receptor conformational changes. |
| [Protenix-Dock](https://github.com/bytedance/Protenix-Dock) | Trainable end-to-end protein–ligand docking framework. |
| [PocketVina](https://github.com/BIMSBbioinfo/PocketVina) | GPU docking with automated multi-pocket conditioning. |
| [FlexAID](https://github.com/NRGlab/FlexAID) | Flexible protein–ligand docking using genetic-algorithm optimisation. |
| [MetalDock](https://github.com/MatthijsHak/MetalDock) | Docking and optimisation of metal-containing and organometallic ligands. |

## D. Fragment-based and generative structure-based design — 8

Tools for fragment growing, pocket-conditioned molecular generation, and docking-guided design. Several are research-stage methods and should be treated as experimental rather than established replacements for conventional docking.

| Tool | Main use |
|---|---|
| [Fragmenstein](https://github.com/matteoferla/Fragmenstein) | Merging, linking, and placing compounds using crystallographic fragment-hit coordinates. |
| [FrAG / FragPELE](https://github.com/carlesperez94/frag_pele) | Fragment growing and hit-to-lead optimisation in the protein environment. |
| [Pocket2Mol](https://github.com/pengxingang/Pocket2Mol) | Equivariant 3D molecular generation conditioned on a binding pocket. |
| [DiffSBDD](https://github.com/arneschneuing/DiffSBDD) | Diffusion-based ligand generation inside protein pockets. |
| [TargetDiff](https://github.com/guanjq/targetdiff) | Pocket-conditioned 3D molecular generation. |
| [PocketFlow](https://github.com/Saoge123/PocketFlow) | Autoregressive flow-based molecular generation in binding pockets. |
| [MolCRAFT](https://github.com/GenSI-THUAIR/MolCRAFT) | Continuous-space generative modelling for structure-based design. |
| [CReM-dock](https://github.com/ci-lab-cz/crem-dock) | Docking-guided generation of chemically reasonable molecules. |

## E. Protein–ligand interaction analysis and pose validation — 7

Tools for interpreting predicted complexes, analysing interaction patterns, validating poses, and managing screening results.

| Tool | Main use |
|---|---|
| [PLIP](https://github.com/pharmai/plip) | Automated detection and reporting of protein–ligand interactions. |
| [ProLIF](https://github.com/chemosim-lab/ProLIF) | Interaction fingerprints from complexes, docking poses, and trajectories. |
| [PoseBusters](https://github.com/maabuu/posebusters) | Chemical and physical plausibility checks for predicted poses. |
| [PoseCheck](https://github.com/cch1999/posecheck) | Strain, steric-clash, and interaction checks for generated complexes. |
| [Ringtail](https://github.com/forlilab/Ringtail) | Storage, filtering, and analysis of large docking-result collections. |
| [Open Drug Discovery Toolkit (ODDT)](https://oddt.readthedocs.io/) | Rescoring, interaction fingerprints, and virtual-screening evaluation. |
| [DockingPie](https://github.com/paiardin/DockingPie) | PyMOL plugin for GUI-based docking and consensus-docking analysis. |

---

## Databases

Structural and interaction datasets that support target assessment, structure retrieval, pocket analysis, and screening-library selection. These are resources, not docking applications.

| Database | Main content |
|---|---|
| [RCSB Protein Data Bank (PDB)](https://www.rcsb.org/) | Experimental macromolecular structures. |
| [AlphaFold Protein Structure Database](https://alphafold.ebi.ac.uk/) | Predicted protein structures. |
| [GPCRdb](https://gpcrdb.org/) | GPCR structures, ligands, mutations, and conformational states. |
| [KLIFS](https://klifs.net/) | Kinase structures and kinase–ligand interactions. |
| [BioLiP2](https://github.com/kad-ecoli/mmCIF2BioLiP) | Curated biologically relevant protein–ligand interactions. |
| [Binding MOAD](http://www.bindingmoad.org/) | Protein–ligand complexes and binding-affinity data. |
| [ProBiS-Dock Database](http://probis-dock-database.insilab.org/) | Small-molecule protein binding sites. |
| [PrePCI](https://honiglab.c2b2.columbia.edu/prepci.html) | Predicted protein–compound interactions. |
| [ProxyBind](https://polymorph.sgc.utoronto.ca/proxybind/index.php) | Binding sites for proximity-induced pharmacology. |
| [ConSurf-DB](https://consurfdb.tau.ac.il/) | Evolutionary conservation profiles for proteins. |
| [ZincBind](https://zincbind.net/) | Curated zinc-binding sites. |
| [MetalPDB](https://metalpdb.cerm.unifi.it/) | Protein metal-binding sites and coordination environments. |
| [CavitySpace](http://www.pkumdl.cn:8000/cavityspace/) | Potential ligand-binding sites across the human proteome. |
| [HProteome-BSite](https://galaxy.seoklab.org/hproteome-bsite/database/) | Human-proteome ligand-binding sites. |
| [PDEStrIAn](https://www.pdestrian.net/) | Phosphodiesterase structures and inhibitor interactions. |
| [RPocket](http://zhaoserver.com.cn/RPocket/RPocket.html) | RNA pocket topology and RNA–ligand resources. |
| [SAbDab / SAbPred](https://opig.stats.ox.ac.uk/webapps/sabdab-sabpred/sabdab/) | Structural antibody database and associated analysis resources. |
| [CovPDB](http://www.pharmbioinf.uni-freiburg.de/covpdb/) | Covalent protein–ligand complex structures. |
| [PLBD](https://plbd.org/) | Protein–ligand binding thermodynamic and kinetic data. |
| [RNAapt3D](https://rnaapt3d.medals.jp/) | RNA aptamer 3D-structural information. |
| [PSnpBind](https://psnpbind.org/) | Mutated protein binding-site complexes. |
| [ATLAS](https://www.dsimb.inserm.fr/ATLAS) | Standardised protein molecular-dynamics trajectories and analyses. |
| [ZINC](https://cartblanche22.docking.org/) | Purchasable and make-on-demand compounds prepared for virtual screening. |
| [SuperNatural 3.0](http://bioinf-applied.charite.de/supernatural_3) | Natural products and natural-product derivatives. |

## Datasets and benchmarks

| Dataset | Main use |
|---|---|
| [Astex Diverse Set](https://www.ccdc.cam.ac.uk/) | Reference protein–ligand complexes for docking validation. |
| [BigBind](https://github.com/molecularmodelinglab/bigbind) | Large protein–ligand structure/activity collection and screening benchmark. |
| [CASF-2016](http://www.pdbbind.org.cn/) | Benchmark for scoring, ranking, docking, and affinity prediction. |
| [CrossDocked2020](https://bits.csb.pitt.edu/files/crossdocked_pocket10/) | Cross-docking structures for pose prediction and training. |
| [D3R / CSAR datasets](https://drugdesigndata.org/) | Community benchmarks for computational drug discovery. |
| [DEKOIS 2.0](https://www.dekois.com/) | Benchmark sets for virtual-screening evaluation. |
| [LIT-PCBA](https://drugdesign.unistra.fr/LIT-PCBA/) | Unbiased virtual-screening benchmark based on dose-response assays. |
| [PDBbind](http://www.pdbbind.org.cn/) | Protein–ligand complexes with binding-affinity data. |
| [PLINDER](https://github.com/plinder-org/plinder) | Protein–ligand interaction data and benchmark infrastructure. |
| [PoseBench](https://github.com/BioinfoMachineLearning/PoseBench) | Benchmarking of protein–ligand structure-prediction methods. |

## Supporting libraries

| Library | Main use |
|---|---|
| [RDKit](https://www.rdkit.org/) | Molecular structure handling and cheminformatics. |
| [Chemistry Development Kit (CDK)](https://cdk.github.io/) | Programmable chemistry and molecular-structure processing. |

---

[← Back to ChemIsFree Tools](../README.md)
