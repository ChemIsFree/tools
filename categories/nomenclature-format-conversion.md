# Nomenclature and Format Conversion

Resolve chemical names and identifiers, generate systematic names, and convert molecular representations and file formats.

---

## Applications

| Application | Tasks | Access | Interface | Platforms | Status |
|---|---|---|---|---|---|
| [CataList](https://github.com/DionysisKampasis/CataList) | Name/CAS/SMILES lookup; spreadsheet and molecular-file import/export | Free (personal and commercial) | GUI | Desktop | Active |
| [OPSIN](https://www.ebi.ac.uk/opsin/) | Systematic chemical name → structure; SMILES, CML and InChI output | Free / Open Source (MIT) | Web / API / Java / CLI | Web / Linux / macOS / Windows | Active |
| [NCI/CADD Chemical Identifier Resolver](https://cactus.nci.nih.gov/chemical/structure/) | Chemical name and identifier resolution; structure and identifier output | Free Web | Web / API | Web | Active |
| [Orthonym](https://orthonym.decimer.ai/) | Structure → preferred-IUPAC-name candidates with OPSIN round-trip verification | Free / Open Source (MIT) | Web / Python / CLI | Web / Linux / macOS / Windows | Active |
| [OpenClatura](https://github.com/lamalab-org/openclatura) | Rule-based structure → IUPAC name generation with auditable naming traces | Free / Open Source (MIT) | Python / CLI | Linux / macOS / Windows | Beta |
| [iupac-name](https://iupac-name.cheminfo.org/) | Bidirectional name ↔ structure conversion with rule explanations | Free Web | Web | Web | Active |
| [Open Babel](https://openbabel.org/) | Batch molecular-file format conversion; structure and identifier format interconversion | Free / Open Source (GPL-2.0) | GUI / CLI / Python | Linux / macOS / Windows | Active |
| [PubChem Identifier Exchange Service](https://pubchem.ncbi.nlm.nih.gov/idexchange/) | Batch mapping between chemical identifiers, synonyms and structures | Free Web | Web / API | Web | Active |

## Supporting Resources

| Resource | Type | Tasks | Access | Interface |
|---|---|---|---|---|
| [RDKit](https://www.rdkit.org/) | library | Molecular representation parsing, writing, canonicalisation and format handling | Free / Open Source (BSD-3-Clause) | Python / C++ |
| [Chemistry Development Kit](https://cdk.github.io/) | library | Structure and identifier handling; chemical file formats | Free / Open Source (LGPL-2.1) | Java |
| [InChI Software](https://www.inchi-trust.org/downloads/) | identifier software | Generate InChI and InChIKey identifiers | Free; IUPAC/InChI Trust Licence | CLI |
| [PubChem](https://pubchem.ncbi.nlm.nih.gov/) | database | Chemical names, synonyms, registry identifiers and structure cross-references | Free Web | Web / API |

---

## Selection notes

- **OPSIN is a systematic-name parser**, not a universal chemical synonym resolver. For common names, registry identifiers and broad database lookups, use NCI/CADD or PubChem services.
- **Orthonym prioritises verified names**: it tests generated candidates by parsing them back through OPSIN and comparing structure identifiers. It can abstain when it cannot establish a sufficiently reliable result.
- **OpenClatura is still beta** and should be treated as an experimental, auditable naming framework rather than an authoritative nomenclature engine.
- **CataList covers both workflows at desktop level**: identifier-to-structure lookup plus spreadsheet and molecular-file import/export. Name/CAS lookup uses external public services, while other processing is local; do not treat it as a universal converter for every chemical format.
- Validate stereochemistry, salts, tautomers, isotopes and charge state after any name or format conversion. Different services can resolve the same input to different parent/standardised structures.

---

[← Back to ChemIsFree Tools](../README.md)
