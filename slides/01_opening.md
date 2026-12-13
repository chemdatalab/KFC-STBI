---
marp: true
theme: upol-16x9
lang: en
paginate: true
math: katex
---
<!-- _class: lead -->

# 01 · What Is Structural Bioinformatics?

Structural bioinformatics KFC/STBI

What is structural bioinformatics?
Karel Berka
Miroslav Krepl

---
## Requirements

- Project:
    - Structure analysis, docking, comparison of proteins, prediction of properties from structure, ...
    - 1(max. 2) page-long report with
      - Hypothesis
      - Brief Methodology
      - Conclusions
    - ev. ChannelsDB – doplnění 5 struktur do databáze
- Exam:
    - Project-like Questions – problem + discussion about its possible resolution from you side

---
## Content

- Structural bioinformatics, Biomolecules, Structural hierarchy
- Structure determination (X-Ray,NMR,EM), Structure file formats
- Structural databases (PDB, CATH, SCOP, Drugbank)
- Vizualization of structure, structural alignment
- Structure prediction, CASP, Alphafoldology
- Function prediction
- Binding prediction – protein-ligand and protein-protein docking
- Challenges of structural bioinformatics - membrane proteins, nucleic acids, protein-protein interactions prediction

---
## Bioinformatics

- (Molecular) bio – informatics: bioinformatics is conceptualising biology in terms of molecules (in the sense of physical chemistry) and applying "informatics techniques" (derived from disciplines such as applied maths, computer science and statistics) to understand and organise the data and information associated with these molecules, on a large scale.
- In short, bioinformatics is a management information system for molecular biology and has many practical applications.

- Oxford English Dictionary

---
## Structural bioinformatics

- Use of structure
- Databases, classification
  - proteins, NA, drugs
- Patterns
  - Active sites, allosteric sites, ...
- Prediction
  - structure, function, active site, channels…
- Docking
  - Fitting of small molecules into the active site -> in silico drug design
- Simulations
  - What if…

---
## Problems of structural bioinformatics

- Structural data are hard to work with:
  - Nonlinear
  - Imprecise from experiment (resolution of structure)
  - 3D representation (3D search)
  - Visualization is not trivial
  - More conserved than sequence data (genomics)
  - Structural genomics prepare structures without annotation
  - Most structures are water soluble globular proteins (most drug targets are membrane proteins)

---
## Challenges

- Target selection
  - Large structures are resource intensive, maybe just one domain might be enough
- Structure methods
  - XRay – crystalisation is not easy
  - NMR – size problem
  - EM – not with atomistic detail
- Validation and Annotation
- Databases
- Correlation of structural data with experimental data

---
## Example 1 : Prediction of protein structure


- Tertiary structure
  - Fold recognition
  - Homolog modelling
    - Structural alignment
  - ab initio modelling
- Function prediction
  - active sites, channels

---
## Example 2: Molecular graphics

<div class="cols-wide">
<div>

- Simulations
  - Structure => Energy
  - Time => Dynamics
- Docking – binding
  - ligands
  - Protein-protein
- Helicase opening DNA
- GOLD docking of compound to acetyltransferase

</div>
<div>

![h:220](img/01_opening/s10_img02.png) ![h:220](img/01_opening/s10_img03.webp)

</div>
</div>

---
- Coordinate systems
  - XYZ (cartesian)
  - Inner coordinates (bond lengths, bond angles, torsion angles)
  - object representation (secondary structure)
- Structure comparison:
- RMSD – root mean square distance

- Structure Description

---
<div class="cols">
<div>

- Typical geometrical operations

- Bond lengths
- Bond angles
- Torsions
- (dihedral angles)

</div>
<div>

![](img/01_opening/mm_potential_terms.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
<div class="cols-wide">
<div>

- Bond Lengths
- function of position of 2 atoms
- Bond length is almost constant
- Type of bond
  - simple C-C
  - double C=C
  - triple C≡C
- Minimal - 1.09 Å (C–H)
- Typical - 1.54 Å (C–C)
- Longer – heteroatoms (sulphur, halogens, metal ions)

| Covalent Bond | Mean Length (pm) | Mean Bond Energy (kJ/mol) |
| --- | ---: | ---: |
| `C–C` / `C=C` / `C≡C` | 154 / 134 / 120 | 348 / 614 / 839 |
| `C–N` / `C=N` | 147 / 128 | 305 / 615 |
| `C–O` / `C=O` | 143 / 120 | 358 / 799 |
| `C–H` / `N–H` / `O–H` | 109 / 101 / 96 | 413 / 391 / 467 |

</div>
<div>

![h:380](img/01_opening/cc_bond_lengths_rdkit.png)
<span class="cite">Own depiction (RDKit)</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
- For two points with coordinates (x1,y1,z1) and (x2,y2,z2)
- Distance = sqrt [(x2-x1)2 + (y2-y1)2 + (z2-z1)2]
- Some distances within protein backbone are constant even if not in direct bond:
- Ca – Ca distance between consecutive amino acids is 3.8A

- Calculation of atom distance

---
<div class="cols">
<div>

- function of position of 3 atoms
- Almost constant for given combination of type of atoms
- Depend on atom type and number of electrons in bonding
- Interval from 90 to 180

- Bond Angles

</div>
<div>

![](img/01_opening/carbon_hybridization_vsepr.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
- A

- B

- C


- x

- y


- Q

- X.Y = |X|.|Y|.cos (Q)
- Q = arccos (X.Y/|X|.|Y|)

- Arccosin of angle between two vectors BA and BC

- Calculation of bonding angle

---
<div class="cols">
<div>

- function of position of 4 atoms
- Quite variable (0 to 360°)
- its change change conformations

- Dihedral Angle

</div>
<div>

![](img/01_opening/dihedral_angle_planes.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
- A

- B

- C

- D


- A

- B

- C

- D


- f

- vision

- Dihedral Angle

---
- Dihedral angle = Angle between vectors orthogonal to planes defined by vectors:
- Plane 1 - Vectors BA and CB
- Plane 2 - Vectors CB and DC


- A

- B

- C

- D


- Calculation of dihedral angle

---
## Important dihedral angles in proteins

<div class="cols-wide">
<div>

- **ω (`Cα–C–N–Cα`):** peptide bond torsion (~180° trans, rigid planar)
- **φ (`C–N–Cα–C`):** backbone rotation around `N–Cα`
- **ψ (`N–Cα–C–N`):** backbone rotation around `Cα–C`

</div>
<div>

![h:360](img/01_opening/dihedral_angle_planes.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Backbone Torsion Constraints (ω, φ, ψ)

<div class="cols-wide">
<div>

- **ω (`C–N`)** is constant ≈ **180°** (partial double-bond character prevents free rotation)
- **φ (`Cα–N`)** and **ψ (`C–Cα`)** can rotate, but steric clashes restrict them to allowed Ramachandran regions

</div>
<div>

![h:360](img/01_opening/backbone_torsions_phi_psi.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
- Ramachandran plot

- Typical values of dihedral angles define individual secondary structure elements:
  - α-helix phi = - 57, psi = - 47
  - 3-10 helix phi = - 49, psi = - 26
  - Parallel β-sheet phi = - 119, psi = 113
  - Antiparallel β-sheet phi = - 139, psi = 135

---
![](img/01_opening/s23_img09.png)

- Ramachandran plot

---
- APPLET

- From two angles to a backbone


- 1 · Ask before you touch anything

- Before you drag anything: what will eighteen residues with φ = −57°, ψ = −47° look like? And what will change if you move the point into the β region? Let the class commit with cards.


- 2 · Then move the slider

- · Drag the point through α, β, PPII and left-handed α
- · Read residues per turn and rise per residue off the panel
- · Move the point outside the allowed regions — this is why the plot is a validation tool
- · Ask what the same plot would look like for glycine

- Applet page: tab "Struktury a PDB" · offline copy: ZS2026-Claude/04-applets/STBI-applets.html

---
- Other Coordinate Systems

- Cartesian coordinates are orthogonal (x,y,z)
- -> used most often
- If bond lengths and bond angles are constant -> reduction of coordinates -> only dihedral angles =>
- Inner coordinates
- If some part of structure can be defined by “rigid” structural element -> solid objects =>
- Object-based coordinates

---
- 3 peptide units = 12 atoms = 36 coordinates OR 6 dihedral angles
- 3 sidechains = 12 atoms = 36 souřadnic OR 5 dihedral angles
- 72 cartesians versus 11 inner

- Advantages of Inner Coordinates

---
- Disadvantages of Inner Coordinates

- Some calculations are more difficult
- Atom-atom distance
- Closest atoms toward a point in space
- Hard comparison of independent objects (two molecules)
- Nonlinear relationships between coordinates => problem for optimizations and simulations

---
- Object-based coordinates

- Use of larger objects – secondary structure, subset of atoms…
- Example -> Helix can be represented as a vector with just 6 coordinates -> easier operations such as translation and rotation (final operation is later transferred to cartessian coordinates)


- T,R

---
- Structure Comparison

- For comparison of two structures A and B we need:
- 1. Which atom from A corresponds to which atom from B
- => alignment
- 2. Atom localization
- => PDB files
- 3. Comparison criteria
- RMSD, energy

---
- RMSD =


- S d2i


- N

- N – number of atoms
- di – distance of two atoms with index i from A and B

- RMSD = Root Mean Square Deviation

- Atoms from A and B are taken as equivalent
- Superposition and calculation of differences in distance
- If are structures identical -> RMSD = 0
- With more differences between structures -> RMSD increses

---
- Structure Comparison

- To find minimal RMSD

---
- Calculation of RMSD

- translate and rotate one structure with respect to the other to minimize the RMSD
- Centroid-based solutions
- (Huang,Blostein,Margerum)
- Quaternion-based solutions
- (Faugeras a Hebert)
- Matrix Singularity-based methods
- (Arun, Huang, Blostein)

---
- Arun algorithm

- Matrices of pi’ = R.pi + T + Ni
  - pi – 3x1 column matrix of positions
  - R – rotation matrix
  - T – translation vector 3x1 column matrix
  - N – noise vector
- 1) Translation over centroids
- 2) Singular value decomposition of matrix to obtain rotation
- Arun algorithm is optimal, universal and not iterative

---
- Advantages and Disadvantages of RMSD

- Good behavior, identical structures RMSD = 0
- Simple calculation in Cartesian coordinates
- Natural units (Ångstroms)
- Experience (similar structures have RMSD ~ (1 – 3 Å)
- Weight of all atoms is the same
- however hydrogens have much smaller effect in practice –> RMSD only for backbone or Cα
- Prone to extremities
- RMSD of larger protein is larger even if the structure is almost identical
- RMSD of 3 Å for 100 residue protein is really bad, for 1000 residue protein it is sensible.

---
- ABCD 3

- You superpose two conformations on domain A only: domain A fits to 0.4 Å, domain B is off by 9 Å. Which number goes in the report?


- A

- 0.4 Å — the best agreement achieved.


- B

- 9 Å — the worst deviation.


- C

- Both, together with the residue set used for fitting.


- D

- Neither; only the global RMSD counts.

---
- ANSWER 3 · C


- Both, together with the residue set used for fitting.

- RMSD without a defined superposed set is not a communicable number — and the pair of values is the natural description of a hinge motion.

- What the other three answers mean


- A

- Quoting the prettiest number without saying what was fitted is the most common sin in student reports.


- B

- Neither extreme describes the structural difference on its own.


- D

- A global fit would smear the motion into an average in which neither domain fits.

- Sources: Kabsch, Acta Cryst A 1976; Arun et al., IEEE PAMI 1987.

---
## Other measures

- global distance test (GDT)
  - largest set of amino acid residues' Cα atoms in the model structure falling within a defined distance cutoff of their position in the experimental structure.
  - Used in structure prediction assessment (CASP)
- template modeling score (TM-score)
  - difference between two structures by a score between (0,1]
  - TM-score = 1 - perfect match between two structures
  - TM-score > 0.5 assume roughly the same fold
  - TM-score < 0.20 - randomly chosen unrelated proteins
  - Used in structure prediction assessment (CASP)


$$
\text{TM-score} = \max \left[ \frac{1}{L_{\text{target}}} \sum_{i=1}^{L_{\text{common}}} \frac{1}{1 + \left(d_i / d_0(L_{\text{target}})\right)^2} \right], \quad d_0 = 1.24\sqrt[3]{L_{\text{target}} - 15} - 1.8
$$

---
- ABCD 2

- Two structures give RMSD 4.5 Å over all residues, but TM-score 0.72. What follows?


- A

- They are dissimilar — RMSD above 4 Å is too much.


- B

- Same fold; the large RMSD comes from a part that moves or is poorly defined.


- C

- One of the two structures is wrong.


- D

- The two numbers contradict each other.

---
- ANSWER 2 · B


- Same fold; the large RMSD comes from a part that moves or is poorly defined.

- TM-score above 0.5 is the usual "same fold" line because it is length-normalised and insensitive to outliers.

- What the other three answers mean


- A

- RMSD is a mean of squares: one mobile domain or a floppy terminus inflates it even when the core is identical.


- C

- A conformational difference is not an error — it is the reason we solve more than one structure.


- D

- Both are correct; they measure different things — absolute deviation versus the fraction of residues that land close.

- Sources: Zhang & Skolnick, Proteins 2004 (TM-score).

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

![](img/01_opening/s40_img11.webp)

![](img/01_opening/bdna_1bna_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1BNA, CC BY 4.0)</span>

</div>
</div>

---
![](img/01_opening/structural_hierarchy.svg)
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

![h:380](img/01_opening/s42_img14.png)
<span class="cite">Wikimedia Commons File:ProteinStructures.png (CC BY-SA 3.0)</span>

</div>
</div>

---
## Amino acids


![](img/01_opening/amino_acids_20_rdkit.png)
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

![h:220](img/01_opening/s44_img17.webp) ![h:220](img/01_opening/polypeptide_repeat_rdkit.png)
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

![h:360](img/01_opening/backbone_torsions_phi_psi.svg)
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

![h:390](img/01_opening/alpha_helix_geometry.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
![](img/01_opening/s46_img20.png)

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
- Tertiary Structure

![](img/01_opening/s48_img21.webp)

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

- © The Author(s) 2010. Published by Oxford University Press.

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

![](img/01_opening/s49_img22.webp)

![](img/01_opening/s49_img23.webp)
<span class="cite">Cuff A L et al., Nucleic Acids Research 2011;39:D420-D426 (OUP Open Access, CC BY-NC 2.5)</span>

</div>
</div>


<!--
‘CATHerine wheels’. Segments are coloured according to class, namely pink (mainly α), yellow (mainly β), green (αβ) and brown (little secondary structure). The size of each of the segments represents the proportion of structures within any given architecture (inner circle) or fold group (outer circle). (a) The distribution of all non-homologous structures (2386) within CATH v3.3. Superfolds are represented as MOLSCRIPTS adjacent to the wheel. (b) The distribution of the 223 new non-homologous structures in CATH v3.3 (when compared with CATH v3.2).
-->

---
## TED.CATH

<div class="cols-wide">
<div>

- Analysis of 200 M structures from AFDB
- 370 M domains!
- 6375 superfamilies (PDB) + 7427 novel folds (AFDB)
- https://ted.cathdb.info/
- Andy M. Lau et al., Exploring structural diversity across the protein universe with The Encyclopedia of Domains. Science 386,eadq4946(2024).
- DOI:10.1126/science.adq4946

</div>
<div>

![h:380](img/01_opening/s50_img24.webp)
<span class="cite">Lau A M et al., Science 2024;386:eadq4946 (DOI:10.1126/science.adq4946, CC BY 4.0)</span>

</div>
</div>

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

![](img/01_opening/hemoglobin_1hho_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1HHO, CC BY 4.0)</span>

</div>
</div>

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

![](img/01_opening/s52_img26.png)
<span class="cite">Wikimedia Commons File:Nucleotides_1.svg (Public Domain)</span>

</div>
</div>

---
- DNA – DeoxyriboNucleic Acid

- bases, deoxyribose sugar, phosphate – nucleotide
- Bases are flat → stacking
- pYrimidines – C, T
- puRines – A, G

![](img/01_opening/nucleobases_purine_pyrimidine_rdkit.png)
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

![](img/01_opening/s54_img28.webp)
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

![h:390](img/01_opening/nucleoside_torsions_own.webp)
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

![h:175](img/01_opening/s56_img29.png) ![h:175](img/01_opening/s56_img30.png) ![h:175](img/01_opening/dna_major_minor_groove.svg)
<span class="cite">Wikimedia Commons File:AT_DNA_base_pair.svg by Isilanes (Public Domain) · Wikimedia Commons File:GC_DNA_base_pair.svg by Isilanes (Public Domain) · Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Párování


![](img/01_opening/dna_helical_parameters_3dna.svg)
<span class="cite">Own schematic based on Lu & Olson (CC BY 4.0)</span>

---
- DNA backbone
- 5’ – end
- 3’ – end

![h:270](img/01_opening/s58_img33.webp) ![h:270](img/01_opening/s58_img34.png)

---
## Base at sugar dihedrals (χ)

<div class="cols">
<div>

![h:240](img/01_opening/s59_img35.webp) ![h:240](img/01_opening/s59_img36.png)
<span class="cite">Glycosidic torsion χ definition &amp; steric preference</span>

</div>
<div>

![h:240](img/01_opening/glycosidic_anti_own.webp) ![h:240](img/01_opening/glycosidic_syn_own.webp)
<span class="cite">**Anti** (left) vs. **Syn** (right) — Own VMD renders (CC BY 4.0)</span>

</div>
</div>

---
- Sugar conformation
- orientation with respect to C5’
- same side – endo
- opposite side – exo

![h:200](img/01_opening/s60_img37.png) ![h:200](img/01_opening/s60_img38.png)

![h:200](img/01_opening/s60_img39.png) ![h:200](img/01_opening/s60_img40.png)

---
<div class="cols">
<div>

- Maderia M et al. Nucl. Acids Res. 2007;35:1978-1991
- Pseudorotational cycle for furanose ring puckers

![h:310](img/01_opening/sugar_pucker_prosit_polar.png)
<span class="cite">Altona &amp; Sundaralingam (1972); CSD/NIH PROSIT distribution</span>

</div>
<div>

![h:260](img/01_opening/s61_img41.webp) ![h:260](img/01_opening/s61_img42.webp)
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

![](img/01_opening/s62_img43.png)
<span class="cite">Wikimedia Commons File:DNA_chemical_structure.svg by Madprime (CC BY-SA 3.0)</span>

</div>
</div>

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

![h:165](img/01_opening/s63_img44.webp) ![h:165](img/01_opening/s63_img45.webp)

![h:165](img/01_opening/s63_img46.webp) ![h:165](img/01_opening/s63_img47.webp)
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

![h:210](img/01_opening/s66_img48.png) ![h:210](img/01_opening/s66_img49.webp) ![h:210](img/01_opening/s66_img50.webp)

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

![h:165](img/01_opening/s67_img51.webp) ![h:165](img/01_opening/s67_img52.png)

![h:165](img/01_opening/s67_img53.png) ![h:165](img/01_opening/s67_img54.png)
<span class="cite">Wikipedia 'List of RNAs' (CC BY-SA 3.0/4.0) · Wikimedia Commons File:50S-subunit_of_the_ribosome_3CC2.png by Yikrazuul (CC BY-SA 3.0)</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
## RNA

![](img/01_opening/rna_leontis_westhof_edges.svg)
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


![](img/01_opening/rna_3d_2d_1d_levels.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

- Mokdad A , Leontis N B Bioinformatics 2006;22:2168-2170

---
- Richardson J S et al. RNA 2008;14:465-481
- Copyright © 2008 RNA Society
- RNA Backbone

![h:250](img/01_opening/s71_img58.webp) ![h:250](img/01_opening/rna_backbone_suites.svg) ![h:250](img/01_opening/rna_tetraloop_1zih_pdbe.png)

<span class="cite">Own schematic after Richardson et al. (CC BY 4.0) · EMBL-EBI PDBe (1ZIH GCAA tetraloop, CC BY 4.0)</span>

<!--
RNA backbone with dihedral angles labeled and divisions into suite, nucleotide (residue), and dinucleotide marked. The modular heminucleotide units are shown along the right edge, which receive letter or number designations in the new nomenclature.
-->

---
- Hsiao C et al. Nucl. Acids Res. 2006;34:1481-1491
- RNA Tetraloop Family Tree.

![h:250](img/01_opening/s72_img61.webp) ![h:250](img/01_opening/s72_img62.webp) ![h:250](img/01_opening/s72_img63.webp)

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

![h:290](img/01_opening/s73_img64.png)
<span class="cite">Wikimedia Commons File:Phospholipids_aqueous_solution_structures.svg by LadyofHats (Public Domain)</span>

</div>
<div>

![h:370](img/01_opening/main_phospholipids_rdkit.png)
<span class="cite">Own RDKit depiction (CC BY 4.0)</span>

</div>
</div>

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

![h:380](img/01_opening/s74_img65.png)
<span class="cite">Wikimedia Commons File:Glycogen_structure.svg by Mikael Häggström (Public Domain)</span>

</div>
</div>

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

![h:165](img/01_opening/s75_img66.png) ![h:165](img/01_opening/s75_img67.webp) ![h:165](img/01_opening/s75_img68.png)

![h:165](img/01_opening/s75_img69.webp) ![h:165](img/01_opening/s75_img70.png)
<span class="cite">Wikimedia Commons File:ATP_chemical_structure.png by cacycle (GFDL / Public Domain simple 2D chemical formula) · Wikimedia Commons File:Caffeine.svg / Coffein_-_Caffeine.svg (Public Domain simple 2D chemical formula) …</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
- EXIT TICKET

- Why can RMSD never be reported without saying which residues were superposed?

- Two sentences. Use the hinge example from the board work.

- Before the lab: install PyMOL (educational licence) and open molstar.org/viewer once.
