# Molecular Dynamics

A curated set of practical tools for setting up, running and analysing biomolecular simulations, including enhanced sampling and binding free-energy workflows.

---

## Applications

### A. Simulation engines and workflow automation

| Tool | Primary use |
|---|---|
| [GROMACS](https://www.gromacs.org/) | High-performance biomolecular molecular-dynamics simulations and trajectory handling. |
| [NAMD](https://www.ks.uiuc.edu/Research/namd/) | Parallel MD simulations of large biomolecular systems. |
| [AmberTools](https://ambermd.org/AmberTools.php) | Simulation preparation and analysis utilities across the AMBER ecosystem. |
| [OpenMM](https://openmm.org/) | Programmable MD engine and Python toolkit for custom simulations. |
| [CHAPERONg](https://github.com/abeebyekeen/CHAPERONg) | Guided GROMACS-based simulation and analysis workflows. |
| [BioBB Workflows](https://github.com/bioexcel/biobb_workflows) | Reproducible, modular biomolecular modelling and simulation pipelines. |
| [QwikMD](https://www.ks.uiuc.edu/Research/vmd/plugins/qwikmd/) | Guided preparation and execution of simulations through the VMD/NAMD ecosystem. |

### B. System preparation and ligand parameterization

| Tool | Primary use |
|---|---|
| [CHARMM-GUI](https://www.charmm-gui.org/) | Web-based preparation of biomolecular systems and simulation inputs. |
| [ACPYPE](https://github.com/alanwilter/acpype) | Generation of AMBER/GROMACS topology files for small molecules. |
| [CGenFF](https://cgenff.umaryland.edu/) | CHARMM-compatible atom typing and parameters for drug-like molecules. |
| [LigParGen](https://zarbi.chem.yale.edu/ligpargen/) | OPLS-compatible parameters and simulation files for small molecules. |
| [Espaloma](https://github.com/choderalab/espaloma) | Machine-learning force-field parameterization for molecular mechanics. |
| [OpenMMDL](https://github.com/wolberlab/OpenMMDL) | OpenMM workflows for preparing and analysing ligand-bound biomolecular simulations. |
| [Packmol](https://github.com/m3g/packmol) | Construction of initial molecular configurations for simulations. |

### C. Trajectory analysis and visualization

| Tool | Primary use |
|---|---|
| [VMD — Visual Molecular Dynamics](https://www.ks.uiuc.edu/Research/vmd/) | Visualization and analysis of biomolecular structures and trajectories. |
| [cpptraj / pytraj](https://ambermd.org/AmberTools.php) | AMBER trajectory processing and analysis through command-line and Python interfaces. |
| [ProLIF](https://github.com/chemosim-lab/prolif) | Protein–ligand interaction fingerprints from simulation trajectories. |
| [MDANCE](https://github.com/mqcomplab/MDANCE) | Efficient trajectory clustering, frame comparison and pathway analysis. |

### D. Enhanced sampling and free-energy calculations

| Tool | Primary use |
|---|---|
| [PLUMED](https://www.plumed.org/) | Enhanced sampling, collective variables and free-energy analysis with supported MD engines. |
| [OpenFE](https://openfree.energy/) | Reproducible alchemical free-energy calculations for molecular binding and relative ligand comparisons. |
| [gmx_MMPBSA](https://github.com/Valdes-Tresanco-MS/gmx_MMPBSA) | MM/PBSA and MM/GBSA post-processing for GROMACS trajectories. |
| [MMPBSA.py](https://ambermd.org/AmberTools.php) | AMBER end-state MM/PBSA and MM/GBSA calculations. |

## Supporting libraries

| Resource | Primary use |
|---|---|
| [MDAnalysis](https://www.mdanalysis.org/) | Python framework for manipulating and analysing trajectories from multiple MD engines. |
| [Open Force Field (Sage)](https://openforcefield.org/) | Open small-molecule force-field parameters and tooling. |
| [PyMBAR](https://github.com/choderalab/pymbar) | Multistate Bennett acceptance ratio and free-energy estimation. |
| [deeptime](https://deeptime-ml.github.io/) | Statistical analysis, Markov state models and machine-learning methods for dynamical systems. |

---

MD is computationally demanding: define the scientific question first, validate the force field and system preparation, and assess equilibration, sampling and replicate consistency. MM/PBSA or MM/GBSA estimates are approximate end-state methods and should not be presented as rigorous binding free energies.

[← Back to ChemIsFree Tools](../README.md)
