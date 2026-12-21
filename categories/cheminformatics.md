# Cheminformatics

A deliberately compact set of tools for medicinal chemists: drawing and exchanging structures, standardising compound representations, handling protonation and exploring SAR data.

---

## Applications

### A. Structure drawing, conversion and name-to-structure

| Tool | Practical use |
|---|---|
| [Ketcher](https://github.com/epam/ketcher) | Browser-based 2D structure and reaction editor with stereochemistry and common chemical file formats. |
| [Open Babel](https://openbabel.org/) | Command-line and programmable conversion, searching and processing across common chemical formats. |
| [OPSIN](https://www.ebi.ac.uk/opsin/) | Converts systematic IUPAC names into SMILES, CML and InChI; check parsed output for uncommon or ambiguous nomenclature. |

### B. Structure standardisation and protonation

| Tool | Practical use |
|---|---|
| [ChEMBL Beaker](https://www.ebi.ac.uk/chembl/api/utils/docs) | REST utilities for structure checking, standardisation, parent structures, descriptors and format conversion. |
| [Dimorphite-DL](https://github.com/durrantlab/dimorphite_dl) | Enumerates plausible pH-dependent ionisation states; review unusual chemotypes and the selected pH range. |

### C. SAR, compound data and workflow analysis

| Tool | Practical use |
|---|---|
| [DataWarrior](https://openmolecules.org/datawarrior/) | Desktop chemical data analysis: descriptors, substructure/similarity filtering, SAR plots, clustering and chemical-space exploration. |
| [KNIME Analytics Platform](https://www.knime.com/) | Visual, reproducible data workflows; RDKit nodes provide common structure-processing and descriptor operations. |
| [CataList](https://github.com/DionysisKampasis/CataList) | ChemIsFree desktop project for chemical inventory, structure search and property-based compound review. |

## Supporting libraries and data sources

| Resource | Practical use |
|---|---|
| [RDKit](https://www.rdkit.org/) | The core open-source cheminformatics toolkit for molecular structures, descriptors, fingerprints, substructure search and scripting. |
| [Datamol](https://docs.datamol.io/) | Higher-level Python workflows built on RDKit for molecule handling, standardisation and parallel processing. |
| [ChEMBL](https://www.ebi.ac.uk/chembl/) | Curated bioactivity and assay data for SAR analysis; inspect assay context, endpoint, units and target assignment. |
| [PubChem](https://pubchem.ncbi.nlm.nih.gov/) | Compound records, identifiers, structures and linked assay information. |

---

The shortlist intentionally omits overlapping descriptor packages, archived or poorly maintained utilities, specialist image-to-structure tools and broad developer libraries that most medicinal chemists do not need as standalone applications. Validate structure standardisation, tautomer/protonation choices and stereochemistry before using processed structures in downstream modelling.

[← Back to ChemIsFree Tools](../README.md)
