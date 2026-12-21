# Retrosynthesis

Plan multi-step synthetic routes, explore reaction pathways and assess route feasibility. This shortlist prioritises usable end-to-end planners; individual reaction models, scoring methods, datasets and developer frameworks are kept in Supporting Resources.

---

## Applications

### Multi-step chemical retrosynthetic planning

| Application | Main use | Access | Interface |
|---|---|---|---|
| [AiZynthFinder](https://github.com/MolecularAI/aizynthfinder) | Neural-network-guided Monte Carlo tree search that expands targets toward available building blocks using configurable reaction policies and stock catalogues | Free / Open source (MIT) | Python / CLI / Jupyter |
| [ASKCOS](https://askcos.mit.edu/) | Computer-aided synthesis planning with route search, reaction prediction and condition recommendation; usable through a shared web instance or self-hosted deployment | Free; MPL-2.0 code, CC BY-NC-SA data and models | Web / self-hosted |
| [SynPlanner](https://github.com/Laboratoire-de-Chemoinformatique/SynPlanner) | Customisable end-to-end planner covering reaction-data curation, rule extraction, model training, MCTS route search, route clustering and visual reports | Free / Open source (MIT) | GUI / CLI / Python |
| [RXN-Sandbox](https://github.com/rxn4chemistry/rxn-sandbox) | Local transformer-based forward prediction, single-step retrosynthesis and multi-step retrosynthesis-tree generation | Free; model materials under OpenMDW-1.1; application-code licence not specified | Docker / Jupyter / local GUI |
| [RXN for Chemistry](https://rxn.app.accelerate.science/rxn/home) | Hosted molecular-transformer interface for retrosynthetic route prediction, forward prediction and synthesis workflows | Free web UI; paid subscription required for API access | Web |

**Important access notes:** AiZynthFinder requires compatible reaction policies and a stock catalogue; the upstream 4.4.1 release supports Python 3.10–3.12. ASKCOS's code and trained models/data have different licences; the latter are non-commercial, and its public instance is shared rather than suitable for proprietary structures. RXN-Sandbox runs locally, but its repository does not specify a separate licence for all application code; its model materials use OpenMDW-1.1 and were trained on 2025Q2 Pistachio data, so users should check third-party data rights. The current Accelerate Science-hosted RXN for Chemistry service is distinct from the former IBM-hosted endpoint, which retired on 28 October 2026; its free tier is UI-only.

### Biocatalytic pathway planning

| Application | Main use | Access | Interface |
|---|---|---|---|
| [RetroBioCat](https://retrobiocat.com/) | Enzyme-aware retrosynthesis and cascade design, combining reaction rules with enzyme selection and substrate-specificity information | Free web access; MIT application code, separate data terms | Web |

RetroBioCat is a specialist for enzyme-mediated transformations and should complement, not replace, general small-molecule route planners. Its hosted version is openly available; local deployment requires database services and separately obtained reaction/enzyme data.

---

## Supporting Resources

| Resource | Type | Main use |
|---|---|---|
| [AiZynthModels](https://github.com/MolecularAI/aizynthmodels) | Model-development library | Train and evaluate custom synthesis-prediction models and AiZynthFinder policies |
| [Syntheseus](https://github.com/microsoft/syntheseus) | Python library / framework | Standardised retrosynthesis inference and benchmarking across search algorithms and reaction models |
| [LinChemIn](https://github.com/syngenta/linchemin) | Python library | Normalise, compare and analyse reaction networks and multi-step routes |
| [PaRoutes](https://github.com/MolecularAI/PaRoutes) | Benchmark library | Real multi-step route data and metrics for evaluating route-planning systems |
| [RetroRules](https://retrorules.org/) | Reaction-rule database | Reaction templates for metabolic pathway discovery and biocatalytic engineering |
| [RAscore](https://github.com/reymond-group/RAscore) | Scoring library | Estimate whether a retrosynthesis planner is likely to find a route |
| [BR-SAScore](https://pypi.org/project/BRSAScore/) | Scoring library | Estimate synthetic accessibility using building-block and reaction information |
| [SCScore](https://github.com/connorcoley/scscore) | Scoring library | Estimate molecular synthetic complexity from reaction-derived patterns |
| [SYBA](https://github.com/lich-uct/syba) | Scoring library | Bayesian synthetic-accessibility classification |
| [USPTO Patent Reaction Dataset](https://www.uspto.gov/ip-policy/economic-research/research-datasets) | Dataset | Patent-derived reaction data used to train and evaluate reaction-prediction models |

---

**Interpretation:** A predicted route is a hypothesis, not a validated synthesis. Check reaction precedent, chemoselectivity, regio- and stereochemistry, intermediate stability, building-block availability, cost, hazards and experimental conditions. Synthetic-accessibility scores are not substitutes for route planning or review by a synthetic chemist.
