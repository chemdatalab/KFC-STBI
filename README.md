# KFC/STBI — Structural Bioinformatics

Department of Physical Chemistry, Faculty of Science, Palacký University Olomouc · Chemical Data Lab  
Guarantor: doc. RNDr. Karel Berka, Ph.D. *(guest lectures on nucleic-acid structure: RNDr. Miroslav Krepl, Ph.D.)*

## Course Overview

Graduate/advanced undergraduate course introducing biomolecular 3D structures, primary and aggregated structural databases, experimental structure determination, structure comparison and prediction (including AlphaFold / ESMFold), and biomolecular complexes.

The course consists of **7 lecture blocks** and **3 practical computer labs**, supported by self-contained interactive HTML applets and a live **MolViewSpec** 3D story. Small-molecule ligand docking is covered separately in **KFC/DD (Drug Design)**.

## Assessment & Requirements

| Component | Format | What is assessed |
| --- | --- | --- |
| Labs | 3 practical assignments (`labs/lab-01..03*.md`) | Reproducible workflows, API usage, reporting metrics with conditions (RMSD atom set, `ipSAE` PAE cutoff, `DockQ` components) |
| Project | 1–2 page report (hypothesis, brief methodology, conclusions) | Ability to separate what 3D coordinates/models actually support from speculation |
| Exam | Problem solving + oral discussion | Critical judgement across structural methods, validation, and model reliability |

## Syllabus

| # | Topic | Slides | Lab | Interactive Applet / Story |
| --- | --- | --- | --- | --- |
| 01 | Opening & Structural Alignment | [01_opening](slides/01_opening.md) | — | [Struktury a PDB / RMSD & TM-score](applets/STBI-applets.html) |
| 02 | Biomolecular Structure & Hierarchy | [02_biomolecular_structure](slides/02_biomolecular_structure.md) | — | [Struktury a PDB / Co ze struktury vyčteš](applets/STBI-applets.html) |
| 03 | Structural Databases & APIs | [03_databases](slides/03_databases.md) | [Lab 1: Databases & API](labs/lab-01-databases-and-api.md) | [Databáze a PDBe](applets/STBI-applets.html) |
| 04 | Structure Determination & Quality | [04_structure_determination](slides/04_structure_determination.md) | — | [Co ze struktury vyčteš](applets/STBI-applets.html) |
| 05 | Comparison & Structure Prediction | [05_comparison_prediction](slides/05_comparison_prediction.md) | [Lab 2: Modelling & Confidence](labs/lab-02-modelling-and-confidence.md) | [Sekvence, AlphaFold, RMSD vs. TM-score](applets/STBI-applets.html) |
| 06 | Properties, Binding & Challenges | [06_properties_challenges](slides/06_properties_challenges.md) | — | [Interakce a dokování](applets/STBI-applets.html) |
| 07 | Biomolecular Complexes: Prediction & Scoring | [07_complexes](slides/07_complexes.md) | [Lab 3: Complexes, ipSAE & DockQ](labs/lab-03-complexes-ipsae-dockq.md) | [GLP-1 Interactive Deck & MolViewSpec](applets/07_STBI_complexes_ZS2026.html) · [Hodnocení komplexů](applets/STBI-applets.html) |

Pre-computed benchmark structures, sequences, and scoring scripts (`ipsae.py`, `dockq_simple.py`) for Lab 3 are provided in [`labs/complexes-data/`](labs/complexes-data/).

## Interactive Applets & 3D Stories

- **All-in-one offline applet suite (CZ):** [`applets/STBI-applets.html`](applets/STBI-applets.html) — Ramachandran/backbone builder, BLOSUM62 alignment, pLDDT vs. PAE explorer, 2D docking funnel, `ipTM` vs. `ipSAE` disorder slider, RMSD vs. TM-score, PDBe REST API explorer, and PyMOL/Mol* exercises.
- **Interactive HTML5 lecture & MolViewSpec 3D story (EN):** [`applets/07_STBI_complexes_ZS2026.html`](applets/07_STBI_complexes_ZS2026.html) + [`applets/glp1_semaglutide_pdb101.mvsj`](applets/glp1_semaglutide_pdb101.mvsj) — GLP-1 receptor agonists / semaglutide (`6LN2`, `6X18`, `7KI0`, `7FIM`, `6XOX`, based on RCSB PDB-101 MotM #311).

## Key Resources & References

- [wwPDB](https://www.wwpdb.org/) · [PDBe](https://www.ebi.ac.uk/pdbe/) · [PDBe-KB](https://www.ebi.ac.uk/pdbe/pdbe-kb/) · [AlphaFold DB](https://alphafold.ebi.ac.uk/) · [ESM Atlas](https://esmatlas.com/)
- Zhang Y., Skolnick J.: Scoring function for automated assessment of protein structure template quality (TM-score). *Proteins* 57, 702–710 (2004).
- Dunbrack R. L. et al.: `ipSAE` — interface predicted Aligned Error score ([DunbrackLab/IPSAE](https://github.com/DunbrackLab/IPSAE)).
- Basu S., Wallner B.: DockQ: A quality measure for protein-protein docking models. *PLOS ONE* 11(8): e0161879 (2016).

## License

- Lecture slides, texts, and original figures: [CC BY 4.0](LICENSE)
- Code, scripts, and interactive HTML applets: [MIT](LICENSE-CODE)
- Third-party open-licensed figures (e.g. CC BY-SA, CC BY-NC for educational use) and institutional/publisher citation logos retain their original cited licenses and trademarks.
