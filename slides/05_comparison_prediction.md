---
marp: true
theme: upol-16x9
lang: en
paginate: true
math: katex
---
<!-- _class: lead -->

# 05 · Structure Comparison & Prediction

KFC/STBI Structural Bioinformatics


Structure Alignment and Prediction
Karel Berka

---
## Outline

<div class="cols">
<div>

- Structural alignment

</div>
<div>

- Structure prediction
  - Homology modelling
    - SwissMODEL, Modeller,
  - threading
    - I-TASSER
  - de novo modelling
    - Robbeta, Quark
  - molecular mechanics
    - protein folding
    - Folding@Home, FoldIt
  - Evolutionary coupling
    - EVcoupling
  - Machine learning
    - AlphaFold
    - RosettaFoldAA

</div>
</div>

---
## Structural Alignment

---
<div class="cols-wide">
<div>

- Are Those Structures Similar?
- By eye
- By algorithm:
  - Structural alignment
- Structural alignment of thioredoxins
- from humans (red) and Drosophila (yellow)
- PDBID: 3TRX and 1XWC.

</div>
<div>

![h:380](img/05_comparison_prediction/s06_img01.png)

</div>
</div>

---
- 5


- Structural Alignment

- To find the best pairing between two structures
- The best -> “smallest RMSD”
- Problem:
  - Quite oftenly it is possible to find only subset of dissimilar atoms – how to discern them?

---
- 6


- Structural Alignment

- Other problems:
  - Nr of aminoacids in both chains
  - fit and RMSD calculation
  - Identity between „aligned residues“
  - Nr of „gaps“
  - Size of proteins
  - Conserved sequence sites
- There are no universal criteria

---
- 7


- Structural alignment

- Warning:
- It is different to RMSD calculation -
- there is not easy correspondance between atoms. => Z Analysis of all possible correspondences
- RMSD is just tool to analyse similarity

---
- 8


- Why to use structural alignment?

- Structure is usually more conserved than sequence (there is smaller number of structural fold families in contrast with sequence clusters)
- Homologous proteins (same ancestor)
  - „gold standard“ for sequence alignment
- Nonhomologous proteins
  - similar substructures (domains)
- 3. Classification to clusters
  - structural similarities (CATH)
  - sequence similarities (Pfam)

---
## CATH vz Pfam

- http://www.cathdb.info/

- http://pfam.xfam.org/

- Pfam 30.0 July 1, 2016
- 16,306 families
  - 22 new and 11 killed families
- 17.7M sequences
  - 11.9M sequences in Pfam 29

- 9

- Sillitoe I, et al. CATH: comprehensive structural and functional annotations for genome sequences.
- Nucleic Acids Res. 2015 doi: 10.1093/nar/gku947

- R.D. Finn et al. The Pfam protein families database: towards a more sustainable future: , Nucleic Acids Research (2016) 44:D279-D285

---
- ABCD 1

- Two proteins share 22 % sequence identity over their whole length. What does that tell you about their structures?


- A

- They will almost certainly be similar — above 20 % is enough.


- B

- You are in the grey zone — the similarity may or may not be real; a more sensitive method is needed.


- C

- They are certainly different.


- D

- Only the length matters, not the identity.

---
- ANSWER 1 · B


- You are in the grey zone — the similarity may or may not be real; a more sensitive method is needed.

- This is why profile–profile methods, HMMs and structure comparison exist.

- What the other three answers mean


- A

- That holds reliably only above roughly 30 %; 22 % is the twilight zone.


- C

- Many well-documented homologies sit below 20 % identity.


- D

- Length enters the statistics of the score, but does not settle the question.

- Sources: Rost, Protein Eng 1999 (twilight zone).

---
- APPLET

- Alignment, superposition, confidence


- 1 · Ask before you touch anything

- Before the DP matrix: ask the class to align two short sequences by hand on the board. Before the PAE map: ask whether the two domains may be claimed to sit as drawn.


- 2 · Then move the slider

- · Raise the gap-open penalty and watch the path through the matrix change
- · Switch BLOSUM62 to the unit matrix — the alignment falls apart
- · On the prediction tab, drag a selection over one domain, then across both
- · Read pLDDT and PAE side by side and let the applet state the verdict

- Applet page: tab "Sekvence a zarovnání / Predikce a AlphaFold" · offline copy: ZS2026-Claude/04-applets/STBI-applets.html

---
- 10


- Types of Structural Alignment

- point methods
- CE (Combinatorial Extension)
- rigid structures, start – largest group of sequentially equivalent atoms
- DALI (Holm, Sander)
- matrix of distances to search for similar patterns to fit correspondences between atoms (without sequence)
- secondary structure methods
- VAST
  - alignment of secondary structures
- FATCAT
- protein is not rigid - hinges can bend

---
## CE (Combinatorial Extension)

<div class="cols">
<div>

- 11

- pairs of protein segments by 8 AA
- comparison by local geometry
- pairs are further enlarged
- results:
  - RMSD
  - z-statistics

- (standard) z-score is
- where:
  - x is a raw score to be standardized;
  - μ is the mean of the population;
  - σ is the standard deviation of the population.

</div>
<div>

![](img/05_comparison_prediction/s16_img02.png)
<span class="cite">Simple mathematical formula expression (non-copyrightable / Wikipedia PD SVG render)</span>

</div>
</div>

---
## Structure Prediction

---
- Knowing structure helps to understand the function *(Guo et al., 2019; Hayer-Hartl et al., 2015)*

![h:175](img/05_comparison_prediction/vatpase_6o7t_pdbe.png) ![h:175](img/05_comparison_prediction/s18_img04.webp)

![h:175](img/05_comparison_prediction/groel_groes_1aon_pdbe.png) ![h:175](img/05_comparison_prediction/s18_img06.webp)

<span class="cite">EMBL-EBI PDBe (6O7T V-ATPase, 1AON GroEL–GroES, CC BY 4.0) · Wikimedia Commons PyMOL renders (PD / CC BY-SA)</span>

---
- Solving 3D structures is expensive...
- https://bair.berkeley.edu/blog/2019/11/04/proteins/
- The gap between numbers of experimental structures and sequences is increasing over time

![h:270](img/05_comparison_prediction/uniprot_vs_pdb_growth.png) ![h:270](img/05_comparison_prediction/s19_img08.webp)

<span class="cite">Own plot from public RCSB PDB & UniProt statistics (CC BY 4.0)</span>

---
<div class="cols-wide">
<div>

- z
- Can we use sequence to predict 3D structure?
- C.B. Anfinsen received Nobel prize in Chemistry (1972) for describing the relationship between sequence and structure
  - "The native conformation is determined by the totality of interatomic interactions and hence by the amino acid sequence, in a given environment.”
- it shall be possible to give to predict structure from sequence
- C.B. Anfinsen
- ribonuclease

</div>
<div>

![h:175](img/05_comparison_prediction/s20_img09.webp) ![h:175](img/05_comparison_prediction/s20_img10.webp) ![h:175](img/05_comparison_prediction/s20_img11.webp)
<span class="cite">Public Domain U.S. Federal Government NIH photograph (Wikimedia Commons: Christian B. Anfinsen, NIH portrait, 1969.jpg)</span>

</div>
</div>

---
- Principles of prediction from sequence
- https://www.unil.ch/pmf/en/home/menuinst/technologies/homology-modeling.html
- **Recommended Textbook:** Petsko G. A., Ringe D.: *Protein Structure and Function*, New Science Press / Oxford University Press.

![h:250](img/05_comparison_prediction/msa_coevolution_contacts.svg) ![h:250](img/05_comparison_prediction/homology_modeling_workflow.svg) ![h:250](img/05_comparison_prediction/s21_img15.webp)

<span class="cite">Own schematic (CC BY 4.0)</span>

---
- Structure prediction = simulation of protein folding? Nope


  - Levinthal’s paradox - protein of 100 aa has 1070 available conformations -> it would take 1052 years at the speed of 10-11s to sample one conformation to assume it native shape

![](img/05_comparison_prediction/s22_img16.webp)

---
- How to move the prediction field forward?

- **CASP (`predictioncenter.org`):** biennial blind community-wide experiment testing protein structure prediction since 1994 (chaired by John Moult).

- transparent competition
- provide an “environment” for communication and exchange of experience
- develop metrics for careful examination of predicted structures
- CASP – critical assessment of protein structure prediction
- once in two years since1994
- compare with experimentally solved structures

![](img/05_comparison_prediction/s23_img18.webp)

- John Moult - father of CASP

---
## CASP

- Critical Assessment of protein Structure Prediction

---
## CASP

<div class="cols-wide">
<div>

- Critical Assessment of Techniques for Protein Structure Prediction
- Comparison with prepublished x-ray data
- no prior information for predictors (double-blind)
- http://predictioncenter.org/casp9/index.cgi
- Proteins: Structure, Function, and Bioinformatics Volume 77, Issue S9, Pages 1-228 (2009)

</div>
<div>

![h:175](img/05_comparison_prediction/s25_img19.webp) ![h:175](img/05_comparison_prediction/s25_img20.png) ![h:175](img/05_comparison_prediction/casp1_12_accuracy_trends.png)
<span class="cite">Educational Richardson Lab / Wikipedia structural biology figure · Own schematic summary of CASP Prediction Center trends (CC BY 4.0)</span>

</div>
</div>

---
## CASP

- 21

- tertiary structure prediction (all CASPs)
- secondary structure prediction (dropped after CASP5)
- prediction of structure complexes (CASP2 only; a separate experiment - CAPRI - carries on this subject)
- residue-residue contact prediction (starting CASP4)
- disordered regions prediction (starting CASP5)
- domain boundary prediction (CASP6-CASP8)
- function prediction (starting CASP6)
- model quality assessment (starting CASP7)
- model refinement (starting CASP7)
- high-accuracy template-based prediction (starting CASP7)

---
$$
\text{GDT\_TS} = \frac{P_1 + P_2 + P_4 + P_8}{4} \in [0, 100]
$$
where $P_d$ is the percentage of Cα atoms within $1, 2, 4, 8\text{ Å}$ after superposition.

- How to compare structures?

- https://predictioncenter.org/casp14/doc/presentations/2020_11_30_CASP14_Introduction_Moult.pdf

![](img/05_comparison_prediction/s27_img23.webp)

- GDT_TS = Global distance test - total score (max 100%)
- The conventional GDT_TS total score in CASP is the average result of cutoffs at 1, 2, 4, and 8 Å falling within experimental position

---
- ABCD 2

- Why does TM-score divide by d₀ = 1.24·∛(L−15) − 1.8, a quantity that depends on chain length?


- A

- To keep the score between 0 and 1.


- B

- So that two random structures score the same regardless of length — otherwise longer proteins would look more similar.


- C

- Because longer proteins are solved at higher resolution.


- D

- For compatibility with RMSD.

---
- ANSWER 2 · B


- So that two random structures score the same regardless of length — otherwise longer proteins would look more similar.

- This is what makes the 0.5 threshold mean the same thing for an 80-residue and an 800-residue protein.

- What the other three answers mean


- A

- The function 1/(1+(d/d₀)²) already does that.


- C

- Chain length and resolution are unrelated.


- D

- TM-score exists precisely because RMSD is not normalised this way.

- Sources: Zhang & Skolnick, Proteins 2004.

---
- 2018: AlphaFold enters...
- https://predictioncenter.org/casp14/doc/presentations/2020_11_30_CASP14_Introduction_Moult.pdf

![h:250](img/05_comparison_prediction/casp13_alphafold1_trend.png) ![h:250](img/05_comparison_prediction/demis_hassabis_commons.jpg) ![h:250](img/05_comparison_prediction/s30_img26.webp)

<span class="cite">Own schematic summary of CASP13 trends (CC BY 4.0) · Wikimedia Commons: File:Demis_Hassabis_Royal_Society.jpg (CC BY-SA 4.0)</span>

---
- 2020: AlphaFold2 wins
- https://predictioncenter.org/casp14/doc/presentations/2020_11_30_CASP14_Introduction_Moult.pdf

![h:320](img/05_comparison_prediction/casp14_alphafold2_trend.png) ![h:320](img/05_comparison_prediction/s31_img28.webp)

<span class="cite">Own schematic summary of CASP14 trends (CC BY 4.0)</span>

---
- GDT_TS = 96.5
- How does good prediction look like?

![h:320](img/05_comparison_prediction/casp14_high_accuracy_7n1x_pdbe.png) ![h:320](img/05_comparison_prediction/s32_img30.webp)

<span class="cite">EMBL-EBI PDBe (7N1X, CC BY 4.0)</span>

---
<div class="cols">
<div>

- **Worst CASP14 cases (`GDT_TS ~ 45`):** multi-domain relative orientation uncertainty when inter-domain contacts are sparse or flexible.

- GDT_TS = 44.6

- The worst prediction of AlphaFold 2 in CASP 14

</div>
<div>

![](img/05_comparison_prediction/s33_img32.webp)

</div>
</div>

---
- GDT_TS= 87
- Side chain predictions– orf8 covid19
- so how it works?

![h:250](img/05_comparison_prediction/s34_img33.png) ![h:250](img/05_comparison_prediction/s34_img34.webp) ![h:250](img/05_comparison_prediction/s34_img35.webp)

<span class="cite">Official CASP14 Prediction Center open results page plot (predictioncenter.org/casp14)</span>

---
## Prediction of Protein Tertiary Structure

- Structure Prediction
  - from known structures
    - Homology modelling
      - SwissMODEL, I-TASSER
    - threading
      - Modeller
  - from physical models
    - de novo modelling (ab initio)
      - Quark, Robbeta,
      - protein folding
      - Folding@Home, FoldIt

- Protein evolution
  - Evolutionary coupling
- Machine learning
  - AlphaFold
  - Xfolds…

---
## Homology modelling

- 29

- also known as comparative or knowledge-based modelling
- based on template structure
- Swiss-MODEL
  - http://www.expasy.org/spdbv/
- Modeller
  - http://salilab.org/modeller/

![](img/05_comparison_prediction/s36_img36.png)

- **MODELLER (`salilab.org/modeller`):** comparative modeling by satisfaction of spatial restraints derived from template alignments.

<!--
karel.berka@upol.cz
0523
-->

---
## Typical protocol

- 30

- template selection
  - sequence alignment
- target-template alignment
  - pair comparisons (usually iterative refinement of alignment)
- model construction
  - main chain construction
  - loops
  - side chain construction -> rotamers
  - energy minimization
- model assessment
  - stereochemical control (PROCHECK, Ramachandran plot)
  - statistics – scoring function, z-score, probability of failure...

---
## SwissModel

<div class="cols-wide">
<div>

- Model representation
  - visual
  - InterproScan to detect domains
  - Sequence-based searches of the template library
  - Secondary structure and disorder prediction of the target protein.
  - Anolea mean force potential plot allows for quality assessment
- Arnold et al. The SWISS-MODEL workspace: a web-based environment for protein structure homology modelling. Bioinformatics (2016) 22, 195–201. doi:10.1093/bioinformatics/bti770

</div>
<div>

![h:220](img/05_comparison_prediction/s38_img38.png) ![h:220](img/05_comparison_prediction/swissmodel_homology_pipeline.svg)
<span class="cite">Own schematic of template-based modeling (CC BY 4.0)</span>

</div>
</div>

---
## Modeller

- 32

- homology modelling with constraints (NMR, EM, apod)
  - i-Sites (short pieces with known structure)
- http://salilab.org/modeller/

- Comparative protein modelling by satisfaction of spatial restraints. Šali A, Blundell TL. J Mol Biol. 1993 Dec 5;234(3):779-815.

- **Spatial Restraints:** Cα–Cα distances and dihedral angles transferred from aligned templates + stereochemical restraints.

---
## When to use Homology modelling?

<div class="cols">
<div>

- 33

- if there is enough similarity between target and template sequences
- CASP
  - at least
- 30% IDENTITY

</div>
<div>

![](img/05_comparison_prediction/homology_twilight_zone_rmsd.png)
<span class="cite">Own schematic based on Chothia & Lesk (EMBO J 1986)</span>

</div>
</div>

---
## Threading

<div class="cols">
<div>

- 34

- or fold recognition
- tries to model onto common folds (not just one target) and tries to find out which one is the best
- I-Tasser
  - http://zhanglab.ccmb.med.umich.edu/I-TASSER

</div>
<div>

![](img/05_comparison_prediction/s41_img42.png)

</div>
</div>

---
## threading function

- 35

- energy-like function to find out amino acid preference for specific positions

![](img/05_comparison_prediction/statistical_potential_scheme.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>


- **Orientation- & Distance-Dependent Potentials (DOPE / DFIRE):** score radial and angular distributions of atom pairs observed in high-resolution PDB structures.

---
## threading function

- 36

- **Miyazawa–Jernigan Contact Matrix:** 20×20 residue–residue interaction energies capturing hydrophobic transfer and desolvation effects.

- Boltzmann formula
  - wij – free energy
  - ρij(r) – density of contacts between aminoacids i and j at distance r
  - ρ* - reference density at separation
- Phenomenological potential1
- [1] Miyazawa, S. & Jernigan, R.L. PROTEINS,1999, (36)357–369

$$
\Delta E(i, j, r) = -k_B T \ln \frac{P_{\text{obs}}(i, j, r)}{P_{\text{ref}}(r)}
$$

---
## Protein threading

<div class="cols">
<div>

- DB of structural templates
  - from PDB, FSSP, SCOP, or CATH, after removing protein structures with high sequence similarities.
- Scoring function preparation
  - measure the fitness between target sequences and templates based on the knowledge of the known relationships between the structures and the sequences.
  - A good scoring function should contain mutation potential, environment fitness potential, pairwise potential, secondary structure compatibilities, and gap penalties.
  - The quality of the energy function is closely related to the prediction accuracy, especially the alignment accuracy.

</div>
<div>

- Threading alignment
  - Align the target sequence with each of the structure templates by optimizing the designed scoring function.
  - solving the optimal alignment problem derived from a scoring function considering pairwise contacts.
- Threading prediction
  - statistically most probable alignment => threading prediction
  - construct a structure model for the target by placing the backbone atoms of the target sequence at their aligned backbone positions of the selected structural template.

</div>
</div>

---
## I-TASSER

<div class="cols">
<div>

- 38

- Best automated server for prediction of 3D structure
- http://zhanglab.ccmb.med.umich.edu/I-TASSER/

</div>
<div>

![](img/05_comparison_prediction/threading_plm_ares_methods.svg)
<span class="cite">Own schematic comparing I-TASSER, RGN2 & ARES (CC BY 4.0)</span>

![](img/05_comparison_prediction/s45_img48.png)

</div>
</div>

---
## I-TASSER

<div class="cols">
<div>

- 39

- LOMETS
  - metaserver pro 8 methods of prediction for tertiary structure of fragments
- use of fragments from identified templates
  - replica-exchange Monte Carlo simulations
  - threading of not homologous regions (loops)
    - with ab initio modeling
- SPICKER – clustering of best results
- again LOMETS on individual clusters
- TM-align - sequence-order independent protein structure alignment

</div>
<div>

![](img/05_comparison_prediction/s46_img49.png)

</div>
</div>

---
## energy terms

<div class="cols">
<div>

- contact_cut.comm: Residue contact cutoff parameters
- contact_profile.comm: Side-chain contacts environment profile
- contact3.comm: Orientation-dependent side-chain contact potential
- CA13.comm: Short-range C-alpha correlation of (i,i+2)
- CA14.comm: Short-range C-alpha correlation of (i,i+3)
- CA15.comm: Short-range C-alpha correlation of (i,i+4)
- CA14s.comm: Short-range C-alpha correlation of (i,i+3) for strands
- CA14h.comm: Short-range C-alpha correlation of (i,i+3) for helices
- CA15s.comm: Short-range C-alpha correlation of (i,i+4) for strands
- CA15h.comm: Short-range C-alpha correlation of (i,i+4) for helices
- CB.comm: C-beta positions
- sidechain.comm: Sidechain center positions

</div>
<div>

![h:260](img/05_comparison_prediction/s47_img50.png)

</div>
</div>

<style scoped>section { font-size: 18px; line-height: 1.28; }</style>

---
## When to use threading?

- 41

- If there is not enough sequence identity to one template
- by individual domains
- fold recognition by consensus from several programs – meta methods
- use as much as experimental evidence as possible – to discern which fold is true

---
## Ab initio modeling

<div class="cols">
<div>

- 42

- ab initio = without template
- masive search for right conformation
- (pseudo-)physical energy function for free energy
- http://robetta.bakerlab.org/
- ab initio and comparative models of protein domains
- The least precise, but the only one which can be use when no template is known

</div>
<div>

![](img/05_comparison_prediction/s49_img51.webp)

</div>
</div>

---
## Molecular mechanics

- 43

- total energy is function of atom positions

![](img/05_comparison_prediction/forcefield_energy_terms.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

---
## Force-field

<div class="cols-wide">
<div>

- **Bond stretch:** $E_{\text{bond}} = \sum k_b (r - r_0)^2$ (harmonic restraint around equilibrium bond length $r_0$).
- **Angle bend:** $E_{\text{angle}} = \sum k_\theta (\theta - \theta_0)^2$ (harmonic restraint around equilibrium angle $\theta_0$).
- **Dihedral torsion:** $E_{\text{torsion}} = \sum V_n [1 + \cos(n\phi - \gamma)]$ (periodic barrier governing rotamers).
- **Non-bonded:** $E_{\text{nb}} = \sum_{i<j} \left[ 4\varepsilon\left((\sigma/r_{ij})^{12} - (\sigma/r_{ij})^6\right) + \frac{q_i q_j}{4\pi\varepsilon_0 r_{ij}} \right]$.

</div>
<div>

![h:380](img/05_comparison_prediction/s51_img53.webp)
<span class="cite">U.S. federal government NIH Center for Molecular Modeling tutorial (cmm.info.nih.gov/intro_simulation/node15.html, Public Domain)</span>

</div>
</div>

---
## Conformations

<div class="cols-wide">
<div>

- Potential energy surface (PES)
  - barriers, minima
  - global vz. local
- folding -> movement over PES
  - folding funnel
  - methods:
    - energy optimization
    - molekular dynamics
    - simulated heating
    - metadynamics
    - Monte Carlo
- **Funnel interpretation:** native contacts progressively lower free energy $E$ while restricting conformational entropy $S$, guiding folding along multiple parallel pathways.

</div>
<div>

![h:380](img/05_comparison_prediction/folding_funnel_3d_landscape.png)
<span class="cite">Own Matplotlib 3D funnel plot (CC BY 4.0)</span>

</div>
</div>

---
## Use of MM/MD

- 46

- protein folding
  - search for global minima
  - too resource intensive
  - usable only for small proteins
  - + can be used to study process of folding and its kinetics
  - + model raffination

---
## Distributed computing projects

<div class="cols">
<div>

- Folding@Home
- http://foldingathome.stanford.edu/
- simulates protein folding, computational drug design, and other types of molecular dynamics
- determine the mechanisms of protein folding
- Pande Lab at Stanford U
- 100 petaFLOPS on May 11, 2016

</div>
<div>

- Rossetta@Home
- http://boinc.bakerlab.org/
- protein structure prediction
- on the Berkeley Open Infrastructure for Network Computing (BOINC)
- Baker lab at UWashington
- predict protein–protein docking and design new proteins with the help of
- ~60 000 active computers over 210 teraFLOPS on average as of July 29, 2016

</div>
</div>

---
## Evolutionary Couplings

<div class="cols-wide">
<div>

- EVcouplings
  - multiple alignment -> functional site
- EVfold
  - Folds the protein when unknown structure
- EVcomplex
  - Finds and joins partner sequences from the two MSAs
- **EVfold / Direct Coupling Analysis:** distinguishes direct physical contacts from indirect transitive chains in deep MSAs.
- **EVcomplex:** extends coevolutionary couplings across paired MSAs of two interacting proteins to predict complex interfaces.
- http://evfold.org/

</div>
<div>

![h:380](img/05_comparison_prediction/evcouplings_coevolution_3d.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## AlphaFold2

- under the hood

---
<div class="cols">
<div>

> *Nature News (30 Nov 2020):* "'It will change everything': DeepMind's AI makes gigantic leap in solving protein structures."

> *Science News (30 Nov 2020):* "'The game has changed.' AI triumphs at solving protein structures."

> *Český tisk (prosinec 2020):* "Umělá inteligence AlphaFold dosáhla vědeckého průlomu v řešení skládání proteinů."

> *Český tisk (prosinec 2020):* "Průlom v biologii: AI určila 3D struktury proteinů s přesností blízkou experimentu."

</div>
<div>

![](img/05_comparison_prediction/s57_img67.webp)

</div>
</div>

---
## AlphaFold2

<div class="cols-wide">
<div>

- Input: sequence
- extended by MSA + structural templates
- Evoformer and Structure model (w MD simulation)
- plDDT - predicted local confidence prediction
- https://www.nature.com/articles/s41586-021-03819-2

</div>
<div>

![h:220](img/05_comparison_prediction/s58_img68.webp) ![h:220](img/05_comparison_prediction/s58_img69.webp)
<span class="cite">Jumper et al. 2021 Nature (10.1038/s41586-021-03819-2), verified Open Access under CC BY 4.0</span>

</div>
</div>

<!--
Fig. 1: AlphaFold produces highly accurate structures.
a, The performance of AlphaFold on the CASP14 dataset (n = 87 protein domains) relative to the top-15 entries (out of 146 entries), group numbers correspond to the numbers assigned to entrants by CASP. Data are median and the 95% confidence interval of the median, estimated from 10,000 bootstrap samples. b, Our prediction of CASP14 target T1049 (PDB 6Y4F, blue) compared with the true (experimental) structure (green). Four residues in the C terminus of the crystal structure are B-factor outliers and are not depicted. c, CASP14 target T1056 (PDB 6YJ1). An example of a well-predicted zinc-binding site (AlphaFold has accurate side chains even though it does not explicitly predict the zinc ion). d, CASP target T1044 (PDB 6VR4)—a 2,180-residue single chain—was predicted with correct domain packing (the prediction was made after CASP using AlphaFold without intervention). e, 

Model architecture. Arrows show the information flow among the various components described in this paper. Array shapes are shown in parentheses with s, number of sequences (Nseq in the main text); r, number of residues (Nres in the main text); c, number of channels.

https://www.nature.com/articles/s41586-021-03819-2/figures/1
-->

---
## MSA - multiple sequence alignment

<div class="cols-wide">
<div>

- using standard tools - jackhammer, HHBlits
- sequence DBs:
  - UniRef90
    - reference sequences from UniProt
  - UniClust30
    - for sequence self-distillation
- metagenomicsDBs - fully cover classes low in UniRef90
  - Big Fantastic database (BFD)
    - 66M protein families from 2.2G protein sequences
  - clustered MGnify
    - more than 260k genomes
- needed at least 30 sequences per MSA otherwise quality deteriorated>
- https://www.nature.com/articles/s41586-021-03819-2

</div>
<div>

![h:195](img/05_comparison_prediction/s59_img70.webp) ![h:195](img/05_comparison_prediction/s59_img71.webp)
<span class="cite">Jumper et al. 2021 Nature (10.1038/s41586-021-03819-2), verified Open Access under CC BY 4.0 (occ=2)</span>

</div>
</div>

---
## Training

<div class="cols">
<div>

- PDB database + PDB70 clusters
- training db:
- 40% identity clusters, crop to 258 residues, batches by 128 per Tensor processing unit (TPU)
- enhance accuracy by noisy student self-distillation
- predict 350000 structures from UniRef30 using trained network
- filter to high confidence subset
- then train again from scratch with mixture of PDB and UniRef30
- => effective use of unlabelled sequence data
- randomly mask or mutate individual residues from MSA using BERT (bidirectional encoder representations from Transformers => to predict masked elements within MSA
- https://www.nature.com/articles/s41586-021-03819-2

</div>
<div>

![h:266](img/05_comparison_prediction/s60_img72.webp)

</div>
</div>

---
## EvoFormer

<div class="cols-wide">
<div>

- mixing MSA and pairs via updates
- graph inference problem in 3D space
  - edges = residues in proximity
  - updates per each block (48 blocks) separately (AF1 updated all network at once)
- using triangles (instead of just pairs)
- https://www.nature.com/articles/s41586-021-03819-2

</div>
<div>

![h:220](img/05_comparison_prediction/s61_img73.webp) ![h:220](img/05_comparison_prediction/s61_img74.webp)
<span class="cite">Jumper et al. 2021 Nature (10.1038/s41586-021-03819-2), verified Open Access under CC BY 4.0 (occ=3)</span>

</div>
</div>

---
## Structure model

<div class="cols-wide">
<div>

- prioritize backbone positions+orientations
  - residue gas - free floating rigid body rotations and translation
  - updates
    - IPA (invariant point attention) - neural activations only in rigid 3D
    - equivariant update using updated activations
- later fix backbone geometry
  - avoid loop closure problem)
- sidechain final refinement:
  - OpenMM with Amber 99sb forcefield
- https://www.nature.com/articles/s41586-021-03819-2

</div>
<div>

![h:220](img/05_comparison_prediction/s62_img75.webp) ![h:220](img/05_comparison_prediction/s62_img76.webp)
<span class="cite">Jumper et al. 2021 Nature (10.1038/s41586-021-03819-2), verified Open Access under CC BY 4.0 (occ=3)</span>

</div>
</div>

---
## Effect of cross-chain contacts.

- prediction is worse for heterotropic contacts (large complexes where 3D structure is dictated by other chains in complex)
- homotropics yields high-accuracy even when chains are intertwinned
- PDB 6SKO

![h:270](img/05_comparison_prediction/s63_img77.webp) ![h:270](img/05_comparison_prediction/s63_img78.webp)

<span class="cite">Jumper et al. 2021 Nature (10.1038/s41586-021-03819-2), verified Open Access under CC BY 4.0 (occ=2)</span>

<!--
a, Backbone accuracy (lDDT-Cα) for the redundancy-reduced set of the PDB after our training data cut-off, restricting to proteins in which at most 25% of the long-range contacts are between different heteromer chains. We further consider two groups of proteins based on template coverage at 30% sequence identity: covering more than 60% of the chain (n = 6,743 protein chains) and covering less than 30% of the chain (n = 1,596 protein chains). MSA depth is computed by counting the number of non-gap residues for each position in the MSA (using the Neff weighting scheme; see Methods for details) and taking the median across residues. The curves are obtained through Gaussian kernel average smoothing (window size is 0.2 units in log10(Neff)); the shaded area is the 95% confidence interval estimated using bootstrap of 10,000 samples. b, An intertwined homotrimer (PDB 6SK0) is correctly predicted without input stoichiometry and only a weak template (blue is predicted and green is experimental).
-->

---
## Timings

<div class="cols">
<div>

- one GPU minute per model with 384 residues
- => allows proteome-scale studies
- 1500 residues trimer (SARS-CoV2 S protein) - about a day on ELIXIR CZ Metacentrum pipeline

- 57

</div>
<div>

![](img/05_comparison_prediction/s64_img79.webp)

</div>
</div>

---
## AlphaFoldDB

---
- ABCD 3

- Both domains of a predicted complex have pLDDT ≈ 93, but the PAE between them is 24 Å. What may you claim?


- A

- The whole model is reliable, including the relative position of the domains.


- B

- Each domain is reliable on its own; their relative orientation in the model is essentially arbitrary.


- C

- The model is unreliable overall and not worth using.


- D

- High PAE means the domains are actually far apart.

---
- ANSWER 3 · B


- Each domain is reliable on its own; their relative orientation in the model is essentially arbitrary.

- That is precisely what PAE estimates: the error in the position of residue i when the model is superposed on the neighbourhood of residue j.

- What the other three answers mean


- A

- High pLDDT is local — inside each domain. It says nothing about how they sit relative to one another.


- C

- The individual domains are usable — for finding a binding site, or for molecular replacement.


- D

- PAE is uncertainty, not distance. They may well be in contact; the model simply does not know.

- Sources: Jumper et al., Nature 2021; AlphaFold DB documentation.

---
- https://www.alphafold.ebi.ac.uk/

![h:320](img/05_comparison_prediction/s68_img80.webp) ![h:320](img/05_comparison_prediction/s68_img81.webp)

<span class="cite">Official EMBL-EBI / AlphaFold DB open portal screenshot</span>

---
- Complete structures of 20 model organisms

![h:320](img/05_comparison_prediction/s69_img82.webp) ![h:320](img/05_comparison_prediction/s69_img83.webp)

<span class="cite">Official EMBL-EBI / AlphaFold DB open portal screenshot</span>

---
![h:320](img/05_comparison_prediction/s70_img84.webp) ![h:320](img/05_comparison_prediction/s70_img85.webp)

<span class="cite">Official EMBL-EBI / AlphaFold DB open portal screenshot</span>

---
- Alphafold tells you where is it right!

![h:320](img/05_comparison_prediction/s71_img86.webp) ![h:320](img/05_comparison_prediction/s71_img87.webp)

<span class="cite">Official EMBL-EBI / AlphaFold DB open portal output graphic</span>

---
- How good are the predictions of human proteins?
- pLDDT - per-residue estimate of its confidence on a scale from 0 - 100
- model’s predicted score on the lDDT-Cα metric (local superposition-free score for comparing protein structures and models using distance difference tests).

![h:270](img/05_comparison_prediction/s72_img88.webp) ![h:270](img/05_comparison_prediction/s72_img89.webp)

<span class="cite">Tunyasuvunakool et al. 2021 Nature (10.1038/s41586-021-03828-1), verified Open Access under CC BY 4.0</span>

---
## Usages

---
## AlphaFold in Google Colab

- https://colab.research.google.com/github/sokrypton/ColabFold/
- Github enabled JupyterNotebooks running in Google Colab environment
- limitation in size
- Mirdita M, Ovchinnikov S, Steinegger M. ColabFold - Making protein folding accessible to all. bioRxiv, 2021

![h:210](img/05_comparison_prediction/s74_img90.png) ![h:210](img/05_comparison_prediction/s74_img91.webp) ![h:210](img/05_comparison_prediction/s74_img92.webp)

<span class="cite">Official ColabFold open-source project mascot/logo (github.com/sokrypton/ColabFold, MIT) · Open-source ColabFold GitHub repository interface screenshot</span>

---
<div class="cols">
<div>

- Alphafold on ELIXIR CZ

- Alphafold needs good GPU/TPU to run -> not many people have it on their PC
- Alphafold has been installed on ELIXIR CZ hardware
  - /storage/brno11-elixir/projects/alphafold
- Elixir is accessible through Metacentrum
  - https://wiki.metacentrum.cz/wiki/AlphaFold
- speed is dependent on size of predicted protein but can be in order of tens of minutes

</div>
<div>

![](img/05_comparison_prediction/s75_img93.webp)

</div>
</div>

---
<div class="cols-wide">
<div>

- Alphafold is just a start...
- use Alphafold ideas for development of their own 3D structure predictions - RoseTTAfold
- prediction of designed proteins
- prediction of RNA structures
- prediction of orphan proteins
- molecular replacement
- interpretation of cryoEM
- pLDDT can act as IDP predictor
- ...
- as of 9.9.2021

</div>
<div>

![h:220](img/05_comparison_prediction/s76_img94.webp) ![h:220](img/05_comparison_prediction/s76_img95.webp)
<span class="cite">Official Europe PMC open-access literature portal screenshot</span>

</div>
</div>

---
## Accurate prediction of protein structures and interactions using a three-track neural network

- **Publication:** Baek M. et al., *Science* 373(6557):871–876 (2021), `doi:10.1126/science.abj8754` (CC BY 4.0).
- https://www.science.org/doi/full/10.1126/science.abj8754

![h:320](img/05_comparison_prediction/s77_img97.webp) ![h:320](img/05_comparison_prediction/s77_img98.webp)

<span class="cite">Baek et al. 2021 Science (10.1126/science.abj8754), verified Open Access under CC BY 4.0</span>

---
- 69

- **Early De Novo Design Check:** Moffat et al. (*bioRxiv* 2021) demonstrated AlphaFold2 sequence-inversion / design evaluation before ProteinMPNN & BindCraft.

![](img/05_comparison_prediction/s78_img100.webp)

---
## Geometric deep learning of RNA structure

- https://www.science.org/doi/10.1126/science.abe5650

![h:250](img/05_comparison_prediction/rna_structure_1zih_pdbe.png) ![h:250](img/05_comparison_prediction/ares_rna_scoring_pipeline.svg) ![h:250](img/05_comparison_prediction/s79_img103.webp)

<span class="cite">EMBL-EBI PDBe (1ZIH RNA stem-loop, CC BY 4.0) · Own schematic summarizing ARES, RGN2 & threading (CC BY 4.0)</span>

---
<div class="cols">
<div>

- 71

- Single-sequence protein structure prediction using language models from deep learning

- **RGN2 (Chowdhury et al., *Nature Biotech* 2022):** uses protein language model embeddings (`AminoBERT`) + differentiable geometry without MSAs, excelling on orphan/designed sequences.

- https://www.youtube.com/watch?v=eobc7cMMpeY&feature=youtu.be

</div>
<div>

![](img/05_comparison_prediction/s80_img105.webp)

</div>
</div>

---
## AlphaFold and Implications for Intrinsically Disordered Proteins

- Ruff KM, Pappu RV ,AlphaFold and Implications for Intrinsically Disordered Proteins,
- J Mol Biol. 2021, https://doi.org/10.1016/j.jmb.2021.167208.

![h:320](img/05_comparison_prediction/idp_ensemble_vs_static.svg) ![h:320](img/05_comparison_prediction/alphafold_ordered_vs_idp_note.png)

<span class="cite">Own schematic (CC BY 4.0) · EMBL-EBI PDBe (1CRN well-ordered fold, CC BY 4.0) · Note: IDRs show low pLDDT ribbons in AlphaFold DB</span>

---
## AlphaFold in MobiDB


- 73

![](img/05_comparison_prediction/s82_img108.webp)
<span class="cite">Official MobiDB open database portal screenshot (CC BY 4.0)</span>

---
## MrParse: Finding homologues in the PDB and the EBI AlphaFold database for Molecular Replacement and more


<div class="cols">
<div>

- 74

- Adam J. Simpkin, Jens M. H. Thomas, Ronan M. Keegan, Daniel J. Rigden
- doi: https://doi.org/10.1101/2021.09.02.458604

</div>
<div>

![](img/05_comparison_prediction/s83_img109.webp)
<span class="cite">Open-source MrParse / CCP4 web tool output screenshot</span>

</div>
</div>

---
## ALPHAFOLD Limitations

---
<div class="cols">
<div>

- Are structural biologists and bioinformaticians on the job market?

- Alphafold can not do multiprotein complexes – interactions
- Alphafold can not do point mutations - design of functions
- Alphafold can not do conformational changes or dynamics
- Alphafold can not do effects of post-translational protein modifications
- Alphafold can not do ligand effects
- Alphafold is not good with orphan sequences
- Alphafold does not tell much about folding process

</div>
<div>

![](img/05_comparison_prediction/s85_img110.webp)

</div>
</div>

---
<div class="cols-wide">
<div>

- Are the models good enough for drug design?
- we do not know yet
- average RMSD for Alphafold2 models is 1.3 Å
- average RMSD of X-Ray structures is 0.3 - 0.5 Å
- best Alphafold prediction has RMSD 0.6 Å
- locally AlphaFold2 might be there
- T1064

</div>
<div>

![h:220](img/05_comparison_prediction/s86_img111.png) ![h:220](img/05_comparison_prediction/s86_img112.webp)

</div>
</div>

---
<div class="cols">
<div>

- Summary

- Alphafold2 made a huge leap in prediction accuracy
- Role of open science and publicly available data can not be overstated
- CASP competition was a driver of the change
- Alphafold2 is publicly available and can be run from many places including ELIXIR CZ
- Alphafold has inspired many tools already – ESMfold, OpenFold, ColabFold, …
- Alphafold limits are yet to be fully described

</div>
<div>

![](img/05_comparison_prediction/s87_img113.webp)

</div>
</div>

---
## Quality Control

- CAMEO, CASP
- CAPRI
- CAFA

---
- GROUP WORK AT THE BOARD

- One protein, two conformations, six numbers

- Groups superpose 1AKE and 4AKE in PyMOL and report RMSD with the residue set they used. Every group uses a different command or selection.


- 1

- align (default, with outlier rejection)


- 2

- align, cycles=0 (no rejection)


- 3

- super (structure-based)


- 4

- align on CORE only (residues 1–29, 60–121, 160–214)

- Four numbers for one pair of structures. Which one goes into a paper — and what has to be written next to it?

---
## Quality control of protein models - CASP, CAMEO

- CASP - Critical Assessment of techniques for protein Structure Prediction - runs every two years - http://www.predictioncenter.org/casp13 - large QA for whole protein modelling field - establishes the criteria and ranks prediction teams, programs and servers - last round not yet published - special Proteins 2019 issue
- CAMEO - Continuous Automated Model EvaluatiOn - runs every week - https://www.cameo3d.org/ - tests 3D structure prediction, Quality of Model Estimation, Contact Prediction - 3D - based on IDDT (Local Distance Difference Test - model vz exp. 0-100(best) - QE - predicted IDDT>60

---
## CAMEO - best 3D and QE

<div class="cols-wide">
<div>

- 3D

| Server | time | IDDT | IDDT-BS |
| --- | --- | --- | --- |
| Robetta | 23 h | 69.1 ± 13.6 | 65.77 |
| IntFOLD5-TS | 35 h | 67.7 ± 15.5 | 71.61 |
| RaptorX | 10 h | 66.8 ± 15.3 | 67.87 |
| HHpredB | 38 min | 63.9 ± 17.2 | 67.14 |
| SwissModel | 7 min | 63.1 ± 21.1 | 69.24 |
| ... |  |  |  |
| Phyre2 | 2 h | 52.9 ± 21.6 | 65.12 |

- QE
- ModFOLD7
- QMEANDisCo

</div>
<div>

![h:380](img/05_comparison_prediction/s91_img114.webp)
<span class="cite">official open CAMEO portal (cameo3d.org)</span>

</div>
</div>

---
## QMEAN4 (QMEAN6)

<div class="cols-wide">
<div>

- composite scoring of aspects of QA of model
  - all-atoms -
  - Cβ -
  - solvation -
  - torsions -
  - (ss_aggreement) -
  - (acc_agreement) -
- Benchmarked to PDB reference set (cross validated) z-score - good models ~ -1, bad models < -4
- Bioinformatics, 27(3) 2011, 343–350, https://doi.org/10.1093/bioinformatics/btq662

</div>
<div>

![h:195](img/05_comparison_prediction/s92_img115.png) ![h:195](img/05_comparison_prediction/qmean_zscore_distribution.png)
<span class="cite">Wikimedia Commons 'The Normal Distribution.svg', verified Public Domain · Own schematic of QMEAN Z-score vs PDB reference (CC BY 4.0)</span>

</div>
</div>

---
## CAPRI

<div class="cols">
<div>

- Critical Assessment of Prediction of Interactions
- http://www.ebi.ac.uk/msd-srv/capri/

- 83

</div>
<div>

![](img/05_comparison_prediction/s93_img117.webp)
<span class="cite">Official CAPRI / EMBL-EBI open portal screenshot</span>

</div>
</div>

---
## CAFA

- **CAFA (`biofunctionprediction.org`):** Critical Assessment of Functional Annotation — blind community benchmark for Gene Ontology (`MF`, `BP`, `CC`) prediction.

- Critical Assessment of Function Annotation
  - large-scale assessment of computational methods dedicated to predicting protein function.
  - http://biofunctionprediction.org/

- 84

- P. Radivojac et al A large-scale evaluation of computational protein function prediction. Nat Methods, 10(3):221–227, 2013.

---
<div class="cols">
<div>

- Summary

- Alphafold2 made a huge leap in prediction accuracy
- Role of open science and publicly available data can not be overstated
- CASP competition was a driver of the change
- Alphafold2 is publicly available and can be run from many places including ELIXIR CZ
- Alphafold has inspired many tools already
- Alphafold limits are yet to be fully described

</div>
<div>

![](img/05_comparison_prediction/s95_img119.webp)

</div>
</div>

---
## Acknowledgement

- Marian Novotný

- 86

![](img/05_comparison_prediction/s96_img120.png)

---
## And now something completely different...

---
- 88

![](img/05_comparison_prediction/proteostasis_chaperone_limits.svg)
<span class="cite">Own schematic summarizing context limits of folding models (CC BY 4.0)</span>

---
## FoldIt

- 89

- protein folding as a game
- http://fold.it/portal/

- **Foldit (`fold.it`):** interactive citizen-science game where players optimize Rosetta energy functions to fold and design proteins.

---
## Extra slides

- AlphaFold

---
## Architectural details.


- 91

![](img/05_comparison_prediction/s101_img123.webp)
<span class="cite">Jumper et al. 2021 Nature (10.1038/s41586-021-03819-2), verified Open Access under CC BY 4.0 (occ=3)</span>

<!--
Fig. 3: Architectural details.
a, Evoformer block. Arrows show the information flow. The shape of the arrays is shown in parentheses. 
b, The pair representation interpreted as directed edges in a graph. 
c, Triangle multiplicative update and triangle self-attention. The circles represent residues. Entries in the pair representation are illustrated as directed edges and in each diagram, the edge being updated is ij. 
d, Structure module including Invariant point attention (IPA) module. The single representation is a copy of the first row of the MSA representation. e, Residue gas: a representation of each residue as one free-floating rigid body for the backbone (blue triangles) and χ angles for the side chains (green circles). The corresponding atomic structure is shown below. f, Frame aligned point error (FAPE). Green, predicted structure; grey, true structure; (Rk, tk), frames; xi, atom positions.
-->

---
## Interpreting the neural network

- https://www.nature.com/articles/s41586-021-03819-2
- depth of neural network - it is usually quick, but for challenging targets it can be quite deep

![h:250](img/05_comparison_prediction/s102_img124.webp) ![h:250](img/05_comparison_prediction/s102_img125.webp) ![h:250](img/05_comparison_prediction/s102_img126.webp)

<span class="cite">Jumper et al. 2021 Nature (10.1038/s41586-021-03819-2), verified Open Access under CC BY 4.0 (occ=2)</span>

<!--
a, Ablation results on two target sets: the CASP14 set of domains (n = 87 protein domains) and the PDB test set of chains with template coverage of ≤30% at 30% identity (n = 2,261 protein chains). Domains are scored with GDT and chains are scored with lDDT-Cα. The ablations are reported as a difference compared with the average of the three baseline seeds. Means (points) and 95% bootstrap percentile intervals (error bars) are computed using bootstrap estimates of 10,000 samples. 
b, Domain GDT trajectory over 4 recycling iterations and 48 Evoformer blocks on CASP14 targets LmrP (T1024) and Orf8 (T1064) where D1 and D2 refer to the individual domains as defined by the CASP assessment. Both T1024 domains obtain the correct structure early in the network, whereas the structure of T1064 changes multiple times and requires nearly the full depth of the network to reach the final structure. Note, 48 Evoformer blocks comprise one recycling iteration.
-->

---
- EXIT TICKET

- You predict a point mutant known to destabilise the protein. The model is unchanged and pLDDT stays high. Why?

- What quantity would you actually need, and is it a property of one structure?

- Before the lab: download the AlphaFold DB model for the adenylate kinase UniProt entry.
