---
marp: true
theme: upol-16x9
lang: en
paginate: true
math: katex
---
<!-- _class: lead -->

# 02 · Biomolecules & Structural Hierarchy

Structural bioinformatics KFC/STBI

Biomolecules and how to understand their structures
Karel Berka
Miroslav Krepl

---
## Biomolecules

<div class="cols">
<div>

- proteins
- NA – DNA, RNA
- lipids
- polysaccharides
- Small molecules (hormones, drugs)

</div>
<div>

![](img/02_biomolecular_structure/s04_img01.webp)

![](img/02_biomolecular_structure/bdna_1bna_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1BNA, CC BY 4.0)</span>

</div>
</div>

---
![](img/02_biomolecular_structure/structural_hierarchy.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

- Lodish, Molecular Cell Biology, 5th Ed.

- Structural Hierarchy


<!--
- pokracovat Lehninger, str. 116
-->

---
## Proteins

<div class="cols-wide">
<div>

- Amino acids
- Backbone and Sidechains
- Primary structure
  - sequence of amino acids
- Secondary structure
  - Local structural patterns
- Tertiary structure
  - Domain Fold
- Quarternary structure
  - Multichain organization
- http://cs.wikipedia.org/wiki/Soubor:ProteinStructures.png

</div>
<div>

![h:380](img/02_biomolecular_structure/s06_img04.png)
<span class="cite">Wikimedia Commons File:ProteinStructures.png (CC BY-SA 3.0)</span>

</div>
</div>

---
## Amino acids


![](img/02_biomolecular_structure/amino_acids_20_rdkit.png)
<span class="cite">Own depiction (RDKit)</span>

---
<div class="cols-wide">
<div>

- Primary Structure of Protein

| Group | Amino Acids | Side-Chain Character |
| --- | --- | --- |
| Nonpolar (aliphatic / aromatic) | `Gly`, `Ala`, `Val`, `Leu`, `Ile`, `Pro`, `Met`, `Phe`, `Trp` | Hydrophobic core, van der Waals packing |
| Polar uncharged | `Ser`, `Thr`, `Cys`, `Tyr`, `Asn`, `Gln` | H-bond donors/acceptors, disulfide (`Cys`) |
| Acidic (− at pH 7.4) | `Asp`, `Glu` | Carboxylate salt bridges & metal coordination |
| Basic (+ at pH 7.4) | `Lys`, `Arg`, `His` | Cationic H-bonds, `His` pKa ≈ 6.0 catalytic |

- Alberts, Molecular Biology of the Cell, 5th Ed.

</div>
<div>

![h:220](img/02_biomolecular_structure/s08_img07.webp) ![h:220](img/02_biomolecular_structure/polypeptide_repeat_rdkit.png)
<span class="cite">Own depiction (RDKit)</span>

</div>
</div>

---
<div class="cols">
<div>

- Secondary structure of Proteins

- Local folding
- Secondary structure depends on amino acid sequence
  - α-helix
  - 3-10 helix
  - β-sheet
  - β-turn, loop

</div>
<div>

![h:360](img/02_biomolecular_structure/backbone_torsions_phi_psi.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---

## α-Helix Geometry

<div class="cols-wide">
<div>

- **Right-handed spiral:** `3.6 residues / turn`, helical pitch `5.4 Å` (`1.5 Å` rise/residue)
- **Backbone H-bonds:** `C=O(i) ··· H–N(i+4)` aligned parallel to the helix axis
- **Side chains (`R`):** project outward every `~100°`, avoiding steric clashes inside the core

</div>
<div>

![h:390](img/02_biomolecular_structure/alpha_helix_geometry.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
- ABCD 1

- Which region of the Ramachandran plot do collagen and many disordered segments occupy?


- A

- The α region, φ ≈ −60°, ψ ≈ −45°.


- B

- The polyproline II region, φ ≈ −75°, ψ ≈ +145°.


- C

- The left-handed α region, φ ≈ +57°, ψ ≈ +47°.


- D

- They have no preferred region — that is what disorder means.

---
- ANSWER 1 · B


- The polyproline II region, φ ≈ −75°, ψ ≈ +145°.

- A left-handed, extended helix with no internal hydrogen bonds — the default local conformation of disordered chains.

- What the other three answers mean


- A

- That is the right-handed α-helix — compact, with internal hydrogen bonds.


- C

- Sterically unfavourable for L-amino acids; found mostly at glycines and in tight turns.


- D

- Disorder means no single persistent conformation, not the absence of local preferences.

- Sources: Adzhubei et al., J Mol Biol 2013 (polyproline II).

---
- APPLET

- Secondary structure is a consequence, not a definition


- 1 · Ask before you touch anything

- Ask the class to place collagen on the Ramachandran plot before you show it. Then ask what distinguishes PPII from a β-strand — both are "extended".


- 2 · Then move the slider

- · Compare rise per residue: β ≈ 3.3 Å, PPII ≈ 3.1 Å, α ≈ 1.5 Å
- · Show that PPII comes out left-handed while α comes out right-handed
- · Switch to the claim cards and sort three statements about quaternary structure

- Applet page: tab "Struktury a PDB" · offline copy: ZS2026-Claude/04-applets/STBI-applets.html

---
![](img/02_biomolecular_structure/s13_img10.png)

- Ramachandran plot

---
## PROCHECK summary for `1aaq`

```text
Ramachandran Plot statistics           No. of residues   %-tage
-------------------------------------- --------------- --------
Most favoured regions [A,B,L]                    146    92.4%
Additional allowed regions [a,b,l,p]              12     7.6%
Generously allowed regions [~a,~b,~l,~p]           0     0.0%
Disallowed regions [XX]                            0     0.0%
-------------------------------------- --------------- --------
Non-glycine and non-proline residues             158   100.0%
End-residues (excl. Gly and Pro)                   2
Glycine residues                                  26
Proline residues                                  12
-------------------------------------- ---------------
Total number of residues                         198
```

---
- ABCD 2

- A loop has B-factors around 90 Å², the rest of the protein around 20 Å². What does that most likely mean?


- A

- The crystallographer made a mistake there.


- B

- The atoms of that loop are smeared — they move, or occupy several positions in the crystal.


- C

- The loop is charged, hence the high B-factors.


- D

- The loop was modelled without data.

---
- ANSWER 2 · B


- The atoms of that loop are smeared — they move, or occupy several positions in the crystal.

- B-factors mix thermal motion, static disorder and partial occupancy. It is evidence of flexibility, not proof of it.

- What the other three answers mean


- A

- A high B-factor describes the data, not an error; every well-refined structure has mobile regions.


- C

- Charge does not set B-factors; the correlation with exposed charged residues is indirect.


- D

- That describes residues missing from the model altogether, not high B-factors.

- Sources: wwPDB validation reports; Laskowski et al., J Appl Cryst 1993 (PROCHECK).

---
- Tertiary Structure

![](img/02_biomolecular_structure/s17_img11.webp)

- fold
  - globular
  - membrane
  - Fibrilar
  - IUP
- Necessary for FUNCTION
- domains

---
<div class="cols">
<div>

- Cuff A L et al. Nucl. Acids Res. 2011;39:D420-D426

- The distribution of all non-homologous structures (2386) within CATH v3.3
- Classes:
- pink (mainly α),
- yellow (mainly β),
- green (αβ)
- brown (little secondary structure).
- Proportion of structures within any given architecture (inner circle)
- Fold group (outer circle).

- ‘CATHerine wheels’.

</div>
<div>

![](img/02_biomolecular_structure/s18_img12.webp)

![](img/02_biomolecular_structure/s18_img13.webp)
<span class="cite">Cuff A L et al., Nucleic Acids Research 2011;39:D420-D426 (OUP Open Access, CC BY-NC 2.5)</span>

</div>
</div>


<!--
‘CATHerine wheels’. Segments are coloured according to class, namely pink (mainly α), yellow (mainly β), green (αβ) and brown (little secondary structure). The size of each of the segments represents the proportion of structures within any given architecture (inner circle) or fold group (outer circle). (a) The distribution of all non-homologous structures (2386) within CATH v3.3. Superfolds are represented as MOLSCRIPTS adjacent to the wheel. (b) The distribution of the 223 new non-homologous structures in CATH v3.3 (when compared with CATH v3.2).
-->

---
- ABCD 3

- The asymmetric unit contains four copies of chain A. Is the protein a tetramer?


- A

- Yes — the number of copies in the file defines the oligomeric state.


- B

- No. Without further evidence you do not know; the biological assembly has to be established separately.


- C

- No — the protein is a monomer and the other copies are crystallisation artefacts.


- D

- Yes, provided all four copies are identical.

---
- ANSWER 3 · B


- No. Without further evidence you do not know; the biological assembly has to be established separately.

- That is exactly the difference between the asymmetric unit and the deposited biological assembly (interface analysis, SEC-MALS, SAXS, native MS).

- What the other three answers mean


- A

- The asymmetric unit is a crystallographic quantity: it may hold several copies, or half a dimer.


- C

- The opposite extreme. A crystal interface may or may not be biologically relevant.


- D

- Identical copies say nothing about whether they stay together in solution.

- Sources: wwPDB biological assembly annotation; Krissinel & Henrick, J Mol Biol 2007 (PISA).

---
## CATH update 2022

- Structural diversity in CATH Superfamilies (left) and expanded by AF2 models (right).
- Bordin N et al.: AlphaFold2 reveals commonalities and novelties in protein structure space for 21 model organisms. bioRxiv 2022, doi:10.1101/2022.06.02.494367v1.full

![h:360](img/02_biomolecular_structure/s21_img14.webp)

<span class="cite">Figure from Bordin et al. (2023), Communications Biology (doi:10.1038/s42003-023-04488-9, PMC9908985), licensed under CC BY 4.0 (also in bioRxiv preprint doi:10.1101/2022.06.02.494367 cited on slide)</span>

---
<div class="cols">
<div>

- Petsko, Ringe – Protein structure and function

- Quarternary Structure

- asociace více řetězců:
  - Kooperativita
    - (asociace zesílí vazebné vlastnosti)
    - hemoglobin
  - Kolokalizace funkce
    - (každá podjednotka dělá něco jiného)
    - tryptophansyntáza
  - Kombinace podjednotek
    - (přizpůsobování)
    - imunoglobuliny
  - Skládání větších struktur
    - (podjednotky uspořádávají procesem self-assembly)
    - aktin,
    - virové kapsidy

</div>
<div>

![](img/02_biomolecular_structure/hemoglobin_1hho_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1HHO, CC BY 4.0)</span>

</div>
</div>

---
## And now for something different – Nucleic acids


- 14

![](img/02_biomolecular_structure/mrna_vs_myoglobin_scale.svg)
<span class="cite">Own schematic after Milo & Phillips (CC BY 4.0)</span>

---
## Nucleic Acids (NA)

<div class="cols">
<div>

- Primary structure
  - sequence of NA basis in chains
- Secondary structure
  - set of interactions between nucleic basis
- Tertiary structure
  - 3D localization of atoms
- Quarternary structure
  - Higher organization levels
    - DNA in chromatin
    - Interaction of RNA units in ribosome or spliceosome.

</div>
<div>

![](img/02_biomolecular_structure/s24_img17.png)
<span class="cite">Wikimedia Commons File:Nucleotides_1.svg (Public Domain)</span>

</div>
</div>

---
- DNA – DeoxyriboNucleic Acid

- bases, deoxyribose sugar, phosphate – nucleotide
- Bases are flat → stacking
- pYrimidines – C, T
- puRines – A, G

![](img/02_biomolecular_structure/nucleobases_purine_pyrimidine_rdkit.png)
<span class="cite">Own depiction (RDKit)</span>

- http://www.umass.edu/molvis/tutorials/dna/, http://ich.vscht.cz/~svozil/teaching.html

---
<div class="cols">
<div>

- O3‘

- O5‘

- C3‘

- C5‘

- base

- sugar

- Nucleoside

</div>
<div>

![](img/02_biomolecular_structure/s26_img19.webp)
<span class="cite">Wikimedia Commons File:Desoxyadenosin.svg by NEUROtiker (Public Domain simple chemical formula)</span>

</div>
</div>

---
## Nucleotide

<div class="cols-wide">
<div>

- Nucleosides are interconnected by a 3'→5' phosphodiester bond
- Nucleoside monophosphate = nucleotide (sugar + base + phosphate)
- Backbone torsion angles α, β, γ, δ, ε, ζ + glycosidic angle χ

</div>
<div>

![h:390](img/02_biomolecular_structure/nucleoside_torsions_own.webp)
<span class="cite">Own VMD render (CC BY 4.0)</span>

</div>
</div>

---
<div class="cols-wide">
<div>

- Bases complement each other.
- Chargaffs’ rules
- amount of G = C
- amount of A = T
- Watson-Crick pairing

</div>
<div>

![h:175](img/02_biomolecular_structure/s28_img20.png) ![h:175](img/02_biomolecular_structure/s28_img21.png) ![h:175](img/02_biomolecular_structure/dna_major_minor_groove.svg)
<span class="cite">Wikimedia Commons File:AT_DNA_base_pair.svg by Isilanes (Public Domain) · Wikimedia Commons File:GC_DNA_base_pair.svg by Isilanes (Public Domain) · Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Párování


![](img/02_biomolecular_structure/dna_helical_parameters_3dna.svg)
<span class="cite">Own schematic based on Lu & Olson (CC BY 4.0)</span>

---
- DNA backbone
- 5’ – end
- 3’ – end

![h:270](img/02_biomolecular_structure/s30_img24.webp) ![h:270](img/02_biomolecular_structure/s30_img25.png)

---
## Base at sugar dihedrals (χ)

<div class="cols">
<div>

![h:240](img/02_biomolecular_structure/s31_img26.webp) ![h:240](img/02_biomolecular_structure/s31_img27.png)
<span class="cite">Glycosidic torsion χ definition &amp; steric preference</span>

</div>
<div>

![h:240](img/02_biomolecular_structure/glycosidic_anti_own.webp) ![h:240](img/02_biomolecular_structure/glycosidic_syn_own.webp)
<span class="cite">**Anti** (left) vs. **Syn** (right) — Own VMD renders (CC BY 4.0)</span>

</div>
</div>

---
- Sugar conformation
- orientation with respect to C5’
- same side – endo
- opposite side – exo

![h:200](img/02_biomolecular_structure/s32_img28.png) ![h:200](img/02_biomolecular_structure/s32_img29.png)

![h:200](img/02_biomolecular_structure/s32_img30.png) ![h:200](img/02_biomolecular_structure/s32_img31.png)

---
<div class="cols">
<div>

- Maderia M et al. Nucl. Acids Res. 2007;35:1978-1991
- Pseudorotational cycle for furanose ring puckers

![h:310](img/02_biomolecular_structure/sugar_pucker_prosit_polar.png)
<span class="cite">Altona &amp; Sundaralingam (1972); CSD/NIH PROSIT distribution</span>

</div>
<div>

![h:260](img/02_biomolecular_structure/s33_img32.webp) ![h:260](img/02_biomolecular_structure/s33_img33.webp)
<span class="cite">Maderia M et al., Nucleic Acids Research 2007;35:1978-1991 (OUP Open Access, CC BY-NC 2.0 UK)</span>

</div>
</div>


<!--
Pseudorotational cycle for nucleoside furanose ring puckers. Ring puckers for standard nucleosides are typically either in the ‘Northern’ or ‘Southern’ hemispheres (illustrated by blue cones). Depictions of the N and S conventions along with the structure of an LNA monomer are shown. The pseudorotational positions for the N-MCT and S-MCT analogs are shown on the left half of the wheel.
-->

---
<div class="cols">
<div>

- AATCGCTA
- TTAGCGAT

- 5’

- 3’

- 3’

- 5’

- antiparallel

- DNA Double helix

</div>
<div>

![](img/02_biomolecular_structure/s34_img34.png)
<span class="cite">Wikimedia Commons File:DNA_chemical_structure.svg by Madprime (CC BY-SA 3.0)</span>

</div>
</div>

---
- 26

![](img/02_biomolecular_structure/dna_bdna_vs_zdna_handedness.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

---
<div class="cols-wide">
<div>

- B-DNA
- A-DNA
- Z-DNA
- B
- A
- Z
- Types of DNA

</div>
<div>

![h:165](img/02_biomolecular_structure/s36_img36.webp) ![h:165](img/02_biomolecular_structure/s36_img37.webp)

![h:165](img/02_biomolecular_structure/s36_img38.webp) ![h:165](img/02_biomolecular_structure/s36_img39.webp)
<span class="cite">Wikimedia Commons File:A-DNA,_B-DNA_and_Z-DNA.png (cropped B-DNA) by Richard Wheeler / Zephyris (CC BY-SA 3.0) · Wikimedia Commons File:A-DNA,_B-DNA_and_Z-DNA.png (cropped A-DNA) by Richard Wheeler / Zephyris (CC BY-S…</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
- Biological role of different DNAs

- B-DNA
  - canonical DNA
  - predominant
- A-DNA
  - Conditions of lower humidity, common in crystallographic experiments. However, they’re artificial.
  - In vivo – local conformations induced e.g. by interaction with proteins.
- Z-DNA
  - No definite biological significance found up to now.
  - It is commonly believed to provide torsional strain relief (supercoiling) while DNA transcription occurs.
  - The potential to form a Z-DNA structure also correlates with regions of active transcription.


<!--
- A comparison of regions with a high sequence-dependent, predicted propensity to form Z-DNA in human chromosome 22 with a selected set of known gene transcription sites suggests there is a correlation. (Champ PC, Maurice S, Vargason JM, Camp T, Ho PS (2004). "Distributions of Z-DNA and nuclear factor I in human chromosome 22: a model for coupled transcriptional regulation". Nucleic Acids Res. 32 (22): 6501–6510. doi:10.1093/nar/gkh988)
-->

---
- 29

![](img/02_biomolecular_structure/dna_afm_reference_1bna_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1BNA, CC BY 4.0) · AFM comparison: Pyne et al., Small 2014 (CC BY 3.0)</span>

---
- Different sets of DNA

- nuclear DNA
  - cell’s nucleus
  - majority of functions cell carries out
  - sequencing the genome – scientists mean nuclear DNA
- mitochondrial DNA
  - mtDNA
  - circular, in human very short (17 kbp) with 37 genes (controling cellular metabolism)
  - all mtDNA comes from mom
- chloroplast DNA
  - cpDNA
  - circular and fairly large (120 – 160 kbp), with only 120 genes
  - inheritance is either maternal, or paternal

---
## RNA - ribonucleic acid

- hammerhead ribozyme 2GOZ
- primární struktura
- sekundární struktura
- terciární struktura

![h:210](img/02_biomolecular_structure/s40_img41.png) ![h:210](img/02_biomolecular_structure/s40_img42.webp) ![h:210](img/02_biomolecular_structure/s40_img43.webp)

<span class="cite">Wikimedia Commons File:RNA_chemical_structure.GIF by Narayanese (CC BY-SA 3.0) · Wikimedia Commons File:Ciliate_telomerase_RNA.JPG by Narayanese derived from Rfam (Public Domain)</span>

---
## RNA

<div class="cols-wide">
<div>

- http://en.wikipedia.org/wiki/List_of_RNAs
- pre-mRNA hairpin
- 50S-ribozome
- hammerhead ribozyme
- 2GOZ

</div>
<div>

![h:165](img/02_biomolecular_structure/s41_img44.webp) ![h:165](img/02_biomolecular_structure/s41_img45.png)

![h:165](img/02_biomolecular_structure/s41_img46.png) ![h:165](img/02_biomolecular_structure/s41_img47.png)
<span class="cite">Wikipedia 'List of RNAs' (CC BY-SA 3.0/4.0) · Wikimedia Commons File:50S-subunit_of_the_ribosome_3CC2.png by Yikrazuul (CC BY-SA 3.0)</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
## RNA

![](img/02_biomolecular_structure/rna_leontis_westhof_edges.svg)
<span class="cite">Own schematic after Leontis & Westhof (CC BY 4.0)</span>

- N. B. Leontis, E. Westhof, RNA (2001), 7:499-512

---
## RNA sekundární struktura


| Interacting Edges | *cis* Orientation | *trans* Orientation |
| --- | --- | --- |
| Watson–Crick / Watson–Crick (`WW`) | Filled circle (`cWW`, canonical A-U / G-C / G-U) | Open circle (`tWW`) |
| Watson–Crick / Hoogsteen (`WH`) | Filled circle + square (`cWH`) | Open circle + square (`tWH`) |
| Watson–Crick / Sugar (`WS`) | Filled circle + triangle (`cWS`) | Open circle + triangle (`tWS`) |
| Hoogsteen / Sugar (`HS`) & Sugar / Sugar (`SS`) | Filled symbols (`cHS`, `cSS`) | Open symbols (`tHS`, `tSS`) |

- N. B. Leontis, E. Westhof, RNA (2001), 7:499-512

---
## RNA Representations


![](img/02_biomolecular_structure/rna_3d_2d_1d_levels.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

- Mokdad A , Leontis N B Bioinformatics 2006;22:2168-2170

---
- Richardson J S et al. RNA 2008;14:465-481
- Copyright © 2008 RNA Society
- RNA Backbone

![h:250](img/02_biomolecular_structure/s45_img51.webp) ![h:250](img/02_biomolecular_structure/rna_backbone_suites.svg) ![h:250](img/02_biomolecular_structure/rna_tetraloop_1zih_pdbe.png)

<span class="cite">Own schematic after Richardson et al. (CC BY 4.0) · EMBL-EBI PDBe (1ZIH GCAA tetraloop, CC BY 4.0)</span>

<!--
RNA backbone with dihedral angles labeled and divisions into suite, nucleotide (residue), and dinucleotide marked. The modular heminucleotide units are shown along the right edge, which receive letter or number designations in the new nomenclature.
-->

---
- Hsiao C et al. Nucl. Acids Res. 2006;34:1481-1491
- RNA Tetraloop Family Tree.

![h:250](img/02_biomolecular_structure/s46_img54.webp) ![h:250](img/02_biomolecular_structure/s46_img55.webp) ![h:250](img/02_biomolecular_structure/s46_img56.webp)

<span class="cite">Hsiao C et al., Nucleic Acids Research 2006;34:1481-1491 (OUP Open Access non-commercial)</span>

<!--
Tetraloop Family Tree. Forty three tetraloops of 1JJ2 are distributed by type of position of DevLS. Insertion positions are indicated in red text. Deletion positions are indicated in green text. The positions of deleted residues are marked by underscores. Number of occurrences is indicated in black, with line widths proportional to frequency. There are eight groups (boxed). The residue number of the first residue and the sequence is given for each tetraloop. The consensus sequence for the s-Tl and d2-Tl tetraloops are indicated by a sequence Logo representation (53). Entries 196, 671, 873 were described by Huang (46). These were not detected by our methods and are outliers in conformation and molecular interactions.
-->

---
## Lipids &amp; Main Phospholipids

<div class="cols">
<div>

- M. Paloncyová, Lipid membranes report, 2010
- Amphipathic headgroup + acyl/sphingosine chains self-assemble into bilayers

![h:290](img/02_biomolecular_structure/s47_img57.png)
<span class="cite">Wikimedia Commons File:Phospholipids_aqueous_solution_structures.svg by LadyofHats (Public Domain)</span>

</div>
<div>

![h:370](img/02_biomolecular_structure/main_phospholipids_rdkit.png)
<span class="cite">Own RDKit depiction (CC BY 4.0)</span>

</div>
</div>

---
## Membrane proteins

- 39

![](img/02_biomolecular_structure/membrane_protein_classes.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

---
## Polysaccharides

<div class="cols-wide">
<div>

- role:
  - Energy storage
  - Molecular recognition
- Harder to read in sequences than NA or proteins
- Quite often on extracellular proteins
- glycogen

</div>
<div>

![h:380](img/02_biomolecular_structure/s49_img59.png)
<span class="cite">Wikimedia Commons File:Glycogen_structure.svg by Mikael Häggström (Public Domain)</span>

</div>
</div>

---
## Glycoproteins

---
## Glycosylation types

- N-glycosylation - amide of Asn
- O-glycosylation – oxygen on Ser, Thr, Tyr, or non-canonical hydroxyLys, hydroxyPro
- P-glycosylation - phosphorus on phosphoSer
- C-glycosylation – carbon - mannose to Trp
- S-glycosylation - beta-GlcNAc to sulfur of Cys
- Glypiation - GPI glycolipid to C-terminus of polypeptide (membrane anchor)
- Glycation (non-enzymatic glycosylation) - sugars are covalently bonded to a protein or lipid molecule, without the controlling action of an enzyme, through a Maillard reaction.

- 42

| Sugar | Abbrev. |
| --- | --- |
| β-D-Glucose | Glc |
| β-D-Galactose | Gal |
| β-D-Mannose | Man |
| α-L-Fucose | Fuc |
| N-Acetyl galaktosamine | GalNAc |
| N-Acetyl glukosamine | GlcNAc |
| N-Acetyl neuraminic acid | NeuNAc |
| Xylose | Xyl |

---
## Glycoproteins - sugars

---
## Glycolipids - Glycomics

- Glycomics is the comprehensive study of glycomes - a subset of glycobiology
- Uses:
  - cell surface play a critical role in bacterial and viral recognition.
  - involved in cellular signaling pathways and modulate cell function.
  - important in innate immunity.
  - determine cancer development.
  - orchestrate the cellular fate, inhibit proliferation, regulate circulation and invasion.
  - affect the stability and folding of proteins.
  - affect the pathway and fate of glycoproteins.
  - many glycan-specific diseases, often hereditary diseases.

---
## Small molecules

<div class="cols-wide">
<div>

- NTP
  - Cell energy transporter (ATP)
  - Basic stones for NA
- Messengers, Agonists, antagonists
  - (cAMP, xenobiotics)
- caffeine
- ibuprofen

</div>
<div>

![h:165](img/02_biomolecular_structure/s54_img60.png) ![h:165](img/02_biomolecular_structure/s54_img61.webp) ![h:165](img/02_biomolecular_structure/s54_img62.png)

![h:165](img/02_biomolecular_structure/s54_img63.webp) ![h:165](img/02_biomolecular_structure/s54_img64.png)
<span class="cite">Wikimedia Commons File:ATP_chemical_structure.png by cacycle (GFDL / Public Domain simple 2D chemical formula) · Wikimedia Commons File:Caffeine.svg / Coffein_-_Caffeine.svg (Public Domain simple 2D chemical formula) …</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
## Drugs and where to find them

- Drugbank
- ChEBI
- ChEMBL
- PubChem
- IDSM

---
- GROUP WORK AT THE BOARD

- Which level of the hierarchy answers it?

- Each group receives three statements about a protein and decides which structural level they belong to — and which of them cannot be read from the file at all.


- 1

- Sequence and numbering


- 2

- Secondary structure and its assignment


- 3

- Domain architecture (CATH / SCOP)


- 4

- Assembly and interfaces

- Collect the statements that nobody could place — they are usually the interesting ones.

---
- EXIT TICKET

- Your file contains four chains. Write down two things you would need in order to claim the protein is a tetramer in solution.

- One of them is a computation, the other an experiment.

- Before the lab: create a free PDBe account is not needed — but do open one entry in Mol* and find its biological assembly.
