# De Novo Design

A compact selection of molecular generators and hit-expansion tools with clear medicinal-chemistry workflows. The focus is on property-directed design, fragment/pharmacophore-guided design and synthesis-aware generation.

---

## Applications

### A. Goal-directed and multi-objective generation

| Tool | Practical use |
|---|---|
| [REINVENT4](https://github.com/MolecularAI/REINVENT4) | De novo generation, scaffold hopping, R-group replacement, linker design and molecular optimization using configurable multi-component scoring, transfer learning and reinforcement learning. |
| [DrugEx](https://github.com/CDDLeiden/DrugEx) | Multi-objective generative design using RNN, transformer and graph-based generators with customizable scoring and optimization workflows. |

### B. Pharmacophore- and fragment-guided design

| Tool | Practical use |
|---|---|
| [CReM-pharm](https://github.com/ci-lab-cz/crem-pharm) | Grows starting fragments to satisfy 3D pharmacophore features, with control over synthetic feasibility and fragment exploration. |
| [Fragmenstein](https://github.com/matteoferla/Fragmenstein) | Merges or links crystallographic fragment hits and places follow-up molecules using their observed binding poses; requires suitable structural hit data. |

### C. Synthesis-aware molecular generation

| Tool | Practical use |
|---|---|
| [SyntheMol](https://github.com/swansonk14/SyntheMol) | Generates candidates from building blocks and reaction templates, guided by activity-prediction models and synthetic pathways. |
| [RxnFlow](https://github.com/SeonghwanSeo/RxnFlow) | Uses generative flow networks and reaction templates to propose diverse, synthesis-aware molecules; the upstream v2 release includes a documented preparation and training workflow. |

## Supporting evaluation resources

| Resource | Practical use |
|---|---|
| [GenBench3D](https://github.com/bbaillif/genbench3d) | Evaluates 3D geometry and conformational plausibility of molecules generated in binding pockets. Some optional scoring backends require separate commercial software or reference data. |
| [GuacaMol](https://github.com/BenevolentAI/guacamol) | Established benchmarks for distribution-learning and goal-directed molecular generation. |
| [MOSES](https://github.com/molecularsets/moses) | Reference dataset and metrics for validity, uniqueness, novelty and diversity of generated molecules. |

---

These tools generate hypotheses, not validated drug candidates. Define scoring objectives carefully, track seeds and model configurations, measure diversity and novelty, and independently check stereochemistry, strain, synthesizability, ADMET uncertainty and target-relevant activity. Synthesis-aware models depend on the building blocks and reaction templates supplied; access to commercial building-block collections may require separate terms. Benchmark scores are useful for method comparison but do not establish biological performance.

[← Back to ChemIsFree Tools](../README.md)
