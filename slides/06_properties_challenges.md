---
marp: true
theme: upol-16x9
lang: en
paginate: true
math: katex
---

<!-- _class: lead -->

# 06 · Properties, Binding & Current Challenges

KFC/STBI Strukturní bioinformatika

06_predikce vlastností
a
výzvy strukturní bioinformatiky
Karel Berka

---

## Co vše lze zjistit z 3D struktury?


![](img/06_properties_challenges/insights_from_3d_structure.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

---

## Funkce

---

## Definice funkce

- EC – enzymatická klasifikace
  - (čtyři úrovně popisu)
- Oxidoreduktázy (EC 1)
  - substrát je oxidován jde o donor buď vodíku, nebo elektronů
    - jaký substrát
      - typ akceptoru
- jen pro enzymy
- 1 enzym – více funkcí (lze)
  - methylenetetrahydrofolate dehydrogenase/cyclohydrolase (EC 1.5.1.5 a 3.5.4.9)

- GO - Gene Ontology
- Anotace genomů
  - Biologický proces
    - obecný (cell growth)
    - specifický (glykolýza)
  - Molekulární funkce
    - obecný (enzym)
    - specifický (hexokináza)
  - Buněčná kompartmentace
    - kde je gen aktivní

![](img/06_properties_challenges/s06_img02.webp)
<span class="cite">Official EMBL-EBI PDBe web page structure image (CC BY 4.0)</span>

- katalytická doména
- NADPH vazebná doména

---

## Human enzymes

|  | Human | Blood | Skin | Liver |
| --- | --- | --- | --- | --- |
| Proteins | 20429 | 12431 | 2491 | 2364 |
| EC1 | 468 | 337 | 80 | 169 |
| EC2 | 1310 | 1052 | 189 | 198 |
| EC3 | 888 | 656 | 131 | 150 |
| EC4 | 114 | 84 | 19 | 36 |
| EC5 | 93 | 81 | 14 | 14 |
| EC6 | 86 | 80 | 7 | 14 |
| EC7 | 67 | 50 | 12 | 9 |
| Total EC | 3026 | 2340 | 452 | 590 |
| EC proteins | 2570 |  |  |  |

- Berka K – EC functions of human proteins

![](img/06_properties_challenges/s07_img03.png)

---

## Hledání funkce - ProFunc

![](img/06_properties_challenges/s08_img04.webp)
<span class="cite">Official EMBL-EBI ProFunc web documentation (CC BY 4.0)</span>

- http://www.ebi.ac.uk/thornton-srv/databases/ProFunc/

---

## Gene3D

- anotace genomů pomocí informace z CATH

![](img/06_properties_challenges/s09_img05.webp)
<span class="cite">Official CATH/Gene3D documentation and NAR Open Access resource (CC BY 4.0)</span>

---

## Hledání funkce - střípky

- Hledání v sekvencích
  - pod 40% identity bývá funkce zachována málo – jsou vyjímky (CYP)
- Fold matching
  - porovnávání struktury proti databázi (CATH, SCOP) pomocí strukturního alignmentu (DALI, FATCAT)
- 3D motivy residuí
  - podobně jako v PDBe, (TESS, PDBSiteScan)
- Aktivní místa
  - geometrické podobnosti (SURFNET)
  - fyzikální vlastnosti (SURF’S UP!, SiteEngine)
  - ale stejný substrát může mít mnoho míst – ATP

---

## Hledání funkce – střípky II

- Fylogenetická analýza
  - hledání konzervovaných residuí multiple alignmentem a zobrazení konzervovanosti na struktuře (ConSurf)
- DNA binding
  - Helix-turn-helix motiv (HTHquery)
- Ligandy
  - porovnávání pozic se známými pozicemi v krystalech v PDB (MSDsite)
- Anotace tunelů

---

## CAFA

- **CAFA (`biofunctionprediction.org`):** Critical Assessment of Functional Annotation — blind community benchmark for Gene Ontology (`MF`, `BP`, `CC`) prediction.

- Critical Assessment of Function Annotation
  - large-scale assessment of computational methods dedicated to predicting protein function.
  - http://biofunctionprediction.org/

- 10

- P. Radivojac et al A large-scale evaluation of computational protein function prediction. Nat Methods, 10(3):221–227, 2013.

---

## Vizualizace

---

## What can we learn from protein 3D structures? What do proteins look like


<div class="cols">
<div>

- 12

- ATOM 1 N MET A 1 19.415 28.560 43.298 1.00 50.33 N
- ATOM 2 CA MET A 1 20.036 29.828 42.830 1.00 47.49 C
- ATOM 3 C MET A 1 21.551 29.642 42.966 1.00 40.36 C
- ATOM 4 O MET A 1 21.998 29.181 44.036 1.00 43.37 O
- ATOM 5 CB MET A 1 19.505 30.996 43.644 1.00 77.24 C
- ATOM 6 CG MET A 1 18.366 31.675 42.918 1.00 108.94 C
- ATOM 7 SD MET A 1 16.769 31.145 43.663 1.00 120.55 S
- ATOM 8 CE MET A 1 15.645 31.562 42.293 1.00 115.83 C
- ATOM 9 N LEU A 2 22.257 30.011 41.908 1.00 32.58 N
- ATOM 10 CA LEU A 2 23.714 29.804 41.911 1.00 30.87 C
- ATOM 11 C LEU A 2 24.415 30.889 42.708 1.00 26.34 C
- . . .

</div>
<div>

![](img/06_properties_challenges/s14_img07.webp)

</div>
</div>

---

## Visualization of proteins Most people are visual learners


- 13

![](img/06_properties_challenges/sensory_channels_bradford.png)
<span class="cite">Own chart citing Bradford 2004 (CC BY 4.0)</span>

- Bradford W.C., 2004: Reaching the visual learner: teaching property through art. The Law Teacher, 11.

---

## Visualization of proteins – physical models – history


- 14

- Era of physical models


- 1958
- J.C. Kendrew
- Myoglobin
- wire model

- 1959
- M.F. Perutz
- hemoglobin
- Wire model

- 1958
- F. Sanger, insulin
- Balls and spoke

- 1997
- T. Herman, Protopedia
- Byron's Bender

- 1970
- Byron Rubin
- Byron's Bender

- 2001
- B. Rubin
- Molecular scupture

- 2000
- T. Herman, ATPase
- 3D printing

- 2005
- P. and A. Goldsmith
- Glass and laser

- 2024
- 3D printing is very popular

- 1950

- 1960

- 1970

- 1980

- 1990

- 2000

- 2010

- 2020

![](img/06_properties_challenges/hemoglobin_1hho_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1HHO hemoglobin, CC BY 4.0)</span>

![](img/06_properties_challenges/myoglobin_1mbn_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1MBN myoglobin, CC BY 4.0)</span>

![](img/06_properties_challenges/kendrew_myoglobin_model_ccby.jpg)
<span class="cite">Wikimedia Commons: File:KendrewMyoglobin.jpg (MRC LMB, CC BY 2.5)</span>

- **Wire models (Kendrew / Nicholson / Byron's Bender):** brass rods bent at accurate bond angles bridged physical crystallography and early computer graphics.

- **Tactile educational models:** pipe cleaners and flexible tubing remain effective classroom aids for backbone topology and active-site geometry.

![](img/06_properties_challenges/kinase_ribbon_1atp_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1ATP ribbon representation, CC BY 4.0)</span>

- **3D-printed molecular models (PLA/SLA):** tangible quaternary assemblies let students inspect binding clefts and interfaces directly.

![](img/06_properties_challenges/atomic_resolution_1crn_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1CRN, CC BY 4.0)</span>

- **Workshop tactile models:** combining 3D prints with flexible loops helps teach conformational transitions.

---

## Visualization of proteins – computer viewers – history


- 15


- 1960

- 1970

- 1980

- 1990

- 2000

- 2010

- 2020

- 1964
- C. Levinthal,
- oscilloscope, rotating "wireframe"

- **1965–1966 Oscilloscope graphics (C. Levinthal, MIT):** first interactive monochrome wireframe protein manipulation on vector CRT displays.

- 1992
- D & J Richardson, MAGE and PERKIN

- 1982
- Sillicon Graphics computers

![](img/06_properties_challenges/heme_protein_1mbn_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1MBN, CC BY 4.0)</span>

- 2000
- VMD
- > 60000

- 2002 Pymol
- > 3000

- 1980
- TAMS: Teaching Aids for Macromolecular Structure

![](img/06_properties_challenges/antibody_1igt_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1IGT intact IgG2a, CC BY 4.0)</span>

- **1970s–1980s CPK & shaded spheres:** smooth depth-cued atomic surfaces revealed steric complementarity and pockets.

- 1993
- RasMol
- > 3000

- 1996 MolMol
- > 8000

- **ORTEP thermal-ellipsoid drawings:** anisotropic displacement ellipsoids visualized atomic thermal motion directly from crystal refinements.

- 1965
- C. K. Johnson,
- ORTEP, stereoscopic drawings crystal structures

- **VMD (`ks.uiuc.edu`):** GPU-accelerated trajectory & volumetric visualization for MD simulations (`VDW`, `NewCartoon`, `QuickSurf`).

- **MolScript / Richardson ribbons:** standardized α-helix spirals and β-strand arrows simplified complex folds into readable schematics.

![](img/06_properties_challenges/pymol_ligand_pocket_1atp_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1ATP kinase + ATP, CC BY 4.0)</span>

![](img/06_properties_challenges/s17_img26.png)

- 2004
- Chimera
- > 45000

![](img/06_properties_challenges/protease_surface_1hhp_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1HHP HIV-1 protease, CC BY 4.0)</span>

---

## Visualization of proteins – web application – history

![](img/06_properties_challenges/gfp_chromophore_1ema_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1EMA GFP, CC BY 4.0)</span>


- 1996: Chime, free plugin for web browsers, developed by MDL
  - Very popular, > 1000 websites and tutorials
  - Problem with support of browsers, lack of development by MDL
- 2006: Jmol
  - Herraez A. (2006). Biomolecules in the computer: Jmol to the rescue. Biochemistry and Molecular Biology Education, 34(4), 255-261.
  - Chime was replaced by Jmol
- 2013 – 2017: End of Java support by web browsers
  - 2013 major web browsers began to phase out support for Java
  - 2017 Java applets were deprecated by Java 9 in 2017
- 2013: JSmol, Jmol rewritten to Javascript, does not require Java
  - Hanson R.M., Prilusky J., Renjian Z., Nakane T., Sussman J.L. (2013). JSmol and the next‐generation web‐based representation of 3D molecular structure as applied to proteopedia. Israel Journal of Chemistry, 53(3‐4), 207-216.
  - OK in web browsers, but slow
- 2015: NGL, molecular viewer adopting capabilities of modern web browsers (e.g. WebGL)
  - Rose A.S., Hildebrand P.W. (2015). NGL Viewer: a web application for molecular visualization. Nucleic acids research, 43(W1), W576-W579.
  - better, but still not sufficient, suported and integrated by RSCB PDB

- 16

![](img/06_properties_challenges/jmol_era_1c4r_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1C4R, CC BY 4.0)</span>

![](img/06_properties_challenges/s18_img30.webp)
<span class="cite">Wikimedia Commons / Jmol documentation (CC BY-SA / LGPL)</span>

![](img/06_properties_challenges/rotary_atpase_6o7t_pdbe.png)
<span class="cite">EMBL-EBI PDBe (6O7T rotary ATPase, CC BY 4.0)</span>

---

## Visualization of proteins New challenge: Biomolecular systems became huge

- 17

![](img/06_properties_challenges/s19_img32.webp)

---

## Visualization of proteins New challenge: Biomolecular systems became huge

- 18


![](img/06_properties_challenges/s20_img33.webp)

---

## Visualization of proteins – web application


- Internal web viewer

![](img/06_properties_challenges/s21_img34.png)

![](img/06_properties_challenges/s21_img35.webp)

![](img/06_properties_challenges/s21_img36.webp)

- 19

- Sehnal D., Deshpande M., Svobodová R., Mir S., Berka K., Midlik A., ... Velankar S., Koča J., 2017. LiteMol suite: interactive web-based visualization of large-scale macromolecular structure data. Nature methods, 14(12), 1121.

- 19

![](img/06_properties_challenges/s21_img37.png)

- Fast, shows electron density, visualizes annotation
- Very popular, integrated in PDBe, EMDB, UniProt, PDB-Dev, Pfam

- David Sehnal


---

## Visualization of proteins – web application


![](img/06_properties_challenges/s22_img39.webp)

![](img/06_properties_challenges/s22_img40.png)

- +

- NGL

![](img/06_properties_challenges/s22_img41.webp)

![](img/06_properties_challenges/s22_img42.webp)

- Sehnal D., Bittrich S., Deshpande M., Svobodová R., Berka K., Bazgier V., Velankar S., Burley S.K., Koča J., Rose A.S., 2021. Mol* Viewer: modern web app for 3D visualization and analysis of large biomolecular structures. Nucleic Acids Research, 49(W1), W431-W437.

- 20

- Main molecular viewer in wwPDB, > 1 000 000 users / year, Integrated in > 10 web tools and databases, e.g.: PDBe-KB, PDB-Dev, EMDataResource, PED, MobiDB, HARP, …
- Fast as LiteMol, rich functionality, new features – molecular orbitals, dynamics, …

- **Cover feature:** Sehnal D. et al., Mol* Viewer, *Nucleic Acids Res.* 49(W1):W431–W437 (2021), CC BY 4.0.

- David Sehnal


---

## Visualization of proteins – 2D diagrams 2D diagram sometimes tells more than 3D


- 21

- Ung K.L., Winkler M., Schulz L., Kolb M., Janacek D.P., Dedic E., ..., Pedersen, B. P. (2022). Structures and mechanism of the plant PIN-FORMED auxin transporter. Nature, 609(7927), 605-610.

![](img/06_properties_challenges/pin8_dimer_7y9t_pdbe.png)
<span class="cite">EMBL-EBI PDBe (7Y9T PIN8 dimer, CC BY 4.0)</span>

![](img/06_properties_challenges/pin_transmembrane_topology.svg)
<span class="cite">Own schematic after Ung et al., Nature 2022 (CC BY 4.0)</span>

---

## Visualization of proteins – 2D diagrams – history

![](img/06_properties_challenges/s24_img47.webp)
<span class="cite">EMBL-EBI PDBsum web service (CC BY 4.0)</span>

- 22

- 1990: HERA
  - Hutchinson E.G., Thornton J.M. (1990). HERA - a program to draw schematic diagrams of protein secondary structures. Proteins: Structure, Function, and Bioinformatics, 8(3), 203-212.
  - Main solution till 2020
- 1996: PROMOTIF
  - Hutchinson E.G., Thornton J.M. (1996). PROMOTIF - a program to identify and analyze structural motifs in proteins. Protein Science, 5(2), 212-220.
  - Supports HERA in motif identification
- 2011: Pro-origami
  - Stivala A., Wybrow M., Wirth A., Whisstock J.C., Stuckey P.J. (2011). Automatic generation of protein structure cartoons with Pro-origami. Bioinformatics, 27(23), 3315-3316.

![](img/06_properties_challenges/protein_topology_2d.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

---

## Visualization of proteins – 2D diagrams – new challenge Visualization of protein families

- 23

![](img/06_properties_challenges/s25_img49.png)

- Similar protein structures form protein families
- CATH database – 6 631 families


![](img/06_properties_challenges/s25_img50.webp)

---

## Visualization of proteins – 2D diagrams – weak points

- 24

![](img/06_properties_challenges/s26_img51.webp)
<span class="cite">EMBL-EBI PDBsum / HERA (CC BY 4.0)</span>

![](img/06_properties_challenges/s26_img52.webp)
<span class="cite">EMBL-EBI PDBsum / HERA (CC BY 4.0)</span>

- 1TQN

- 1OG2

- RMSD: 2.295 Å

- HERA

![](img/06_properties_challenges/s26_img53.png)

- 24

![](img/06_properties_challenges/s26_img54.webp)

![](img/06_properties_challenges/s26_img55.webp)
<span class="cite">EMBL-EBI PDBsum / HERA (CC BY 4.0)</span>

- HERA

- 1ORW

---

## Visualization of proteins – 2D diagrams

![](img/06_properties_challenges/s27_img56.webp)

- 2021: 2DProts - family-wide protein secondary structure diagrams
- Publications:
  - Hutařová Vařeková I., Hutař J., Midlik A., Horský V., Hladká E., Svobodová R., Berka K. (2021). 2DProts: database of family-wide protein secondary structure diagrams. Bioinformatics, 37(23), 4599-4601.
  - Sillitoe I., …, Svobodová R., et al. (2021). CATH: increased structural coverage of functional space. Nucleic acids research, 49(D1), D266-D273.
- Main topology viewer in CATH
  - > 200,000 users / year

- 25

![](img/06_properties_challenges/s27_img57.webp)


- **Cover feature:** Hutařová Vařeková I., Hutař J., Berka K. et al., 2DProts, *Nucleic Acids Res.* 49(D1):D385–D392 (2021), CC BY 4.0.


![](img/06_properties_challenges/s27_img59.webp)

![](img/06_properties_challenges/s27_img60.webp)


- Ivana Hutařová

- Adam Midlik

---

## Predicted protein 3D structures: Challenges and opportunities 2D Visualization


![](img/06_properties_challenges/s28_img63.webp)

![](img/06_properties_challenges/s28_img64.webp)

- PDB protein families
- about 100 - 1000 members
- CATH

- 26

- AlphaFoldDB protein families
- About 100 000 – 1 000 000 members
- TED CATH (The encyclopedia of domains)

![](img/06_properties_challenges/s28_img65.webp)

- Lau A.M., Bordin N., Kandathil S.M., Sillitoe I., Waman V.P., Wells J., ... , Jones D.T. (2024). Exploring structural diversity across the protein universe with The Encyclopedia of Domains. Science, 386(6721), eadq4946. (Published 1.11.2024)

- 5858 members in CATH

- Adolase class I
- 3.20.20.70

- 370 000 members in TED

---

- 27

- What can we learn from protein 3D structures? Tunnels, pores, pockets, cavities: Locations of key biochemical processes

---

## What can we learn from protein 3D structures? Tunnels, pores, pockets, cavities: Locations of key biochemical processes

- 28

![](img/06_properties_challenges/s30_img66.webp)

![](img/06_properties_challenges/s30_img67.webp)

![](img/06_properties_challenges/s30_img68.webp)

![](img/06_properties_challenges/s30_img69.webp)

---

## Tunnels, pores, pockets, cavities: Overview of methods

- 1990-2015:
- Grid-based methods: CAVER 1.0, DxTuber, Pocket, Ligsite, Chunnel, Hollow, 3V, Propores, PocketPicker
- Probe-sphere filling methods (mainly for pockets): Pass, Surfnet, Phecom, Pocasa
- Methods utilizing Voronoi diagrams and Delaunay triangulation: MOLE 1.4, MOLE 2.0, MolAxis, CASTp, CAVER 2.0
- Slice and optimization methods (mainly for pores): HOLE, PoreWalker


---

## Hledání aktivního místa

---

## Aktivní místo

- tvar a velikost
  - velké (protein-protein, ev. protein-DNA)
    - PPI-PRED
  - malé (záhyby, ligandy)
    - na povrchu, ev. hluboko a spojené kanály
    - SURFNET, PocketFinder, Q-SiteFinder
- fyz chem vlastnosti
  - hydrofobic patches
  - nabité povrchy
- konzervace residuí – evolution trace method
    - ConSurf
- kombinace metod – meta searches

---

## Hledání kapes

<div class="cols">
<div>

- SAS a SES
  - solvent accessible surface
  - solvent excluded surface
- hledání kapes
  - Pocket-Finder
    - na základě geometrie receptoru na řezu na 7 lininích v mřížce
      - uzavřené body – kavity
      - částečně uzavřené – kapsy (pockets)
      - popisuje je jen, když je počet bodů vedle sebe > threshold
  - QSiteFinder
    - na gridu
    - místa s výhodnými interakčními energiemi k probe představující generický ligand (methan)

</div>
<div>

![](img/06_properties_challenges/molecular_surface_sas_ses.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---

## P2Rank - PrankWeb

- Each point represents its local chemical neighborhood – - predicted ligandability score (0 = green to 1 = red) - clustered to form predicted binding sites

- Nucleic Acids Res, Volume 50, Issue W1, 5 July 2022, Pages W593–W597, https://doi.org/10.1093/nar/gkac389


![](img/06_properties_challenges/s35_img71.png)

![](img/06_properties_challenges/s35_img72.webp)

- https://prankweb.cz/
- https://github.com/cusbg/p2rank-framework

<!--
Visualization of ligand binding sites predicted by P2Rank for structure 1FBL. Protein is covered in a layer of points lying on the Solvent Accessible Surface of the protein. Each point represents its local chemical neighborhood and is colored according to its predicted ligandability score (from 0 = green to 1 = red). Points with high ligandablity score are clustered to form predicted binding sites (marked by coloring adjacent protein surface). In this case, the largest predicted pocket (shown in the close-up) is indeed a correctly predicted true binding site that binds a known ligand (magenta). Visualization is based on a PyMOL script produced by P2Rank
-->

---

- ABCD 1

- Two compounds score −9.5 and −8.0 in the same docking run. What do you conclude?


- A

- The first binds about ten times more strongly.


- B

- Almost nothing — the difference is far below the error of scoring functions.


- C

- The first is active, the second is not.


- D

- The difference matters because the score is in kcal/mol.

---

- ANSWER 1 · B


- Almost nothing — the difference is far below the error of scoring functions.

- Typical scoring error is of the order of a few kcal/mol, which is exactly the size of this difference.

- What the other three answers mean


- A

- Docking scores are not calibrated free energies; that conversion does not hold.


- C

- Activity is measured; a score is a heuristic for triage, not a decision.


- D

- A unit named kcal/mol does not turn a score into a binding free energy.

- Sources: Warren et al., J Med Chem 2006 (docking benchmark).

---

- APPLET

- Scoring functions and complex quality


- 1 · Ask before you touch anything

- Ask which term of the scoring function they expect to dominate in the pocket. Then ask whether adding a long disordered tail — untouched interface — should change ipTM.


- 2 · Then move the slider

- · Drag the ligand, watch the term bars, then run the 200-start search
- · Change the weights and search again: the minimum can move
- · On the complex tab, move the disorder slider and compare ipTM with ipSAE
- · Step through the DockQ presets from 1.00 down to 0.13

- Applet page: tab "Interakce a dokování / Hodnocení komplexů" · offline copy: ZS2026-Claude/04-applets/STBI-applets.html

---

## Hledání cesty do aktivního místa

---

## Tunnels and pores – beginning


- 2006: CAVER
  - Petřek M., Otyepka M., Banáš P., Košinová P., Koča J., Damborský J. (2006). CAVER: a new tool to explore routes from protein clefts, pockets and cavities. BMC bioinformatics, 7, 1-9.
- 2007: MOLE
  - Petřek M., Košinová P., Koča J., Otyepka M. (2007). MOLE: a Voronoi diagram-based explorer of molecular channels, pores, and tunnels. Structure, 15(11), 1357-1363.
- 2008: MolAxis
  - Yaffe E., Fishelovitch D., Wolfson H.J., Halperin D., Nussinov R. (2008). MolAxis: efficient and accurate identification of channels in macromolecules. Proteins: Structure, Function, and Bioinformatics, 73(1), 72-86.
  - Yaffe E., Fishelovitch D., Wolfson H.J., Halperin D., Nussinov R. (2008). MolAxis: a server for identification of channels in macromolecules. Nucleic Acids Research, W210-W215.

- 35


![](img/06_properties_challenges/s40_img76.webp)

- Jaroslav Koča

- Michal Otyepka

- Jiří Damborský

- Martin Petřek

---

## Hledání tunelů

- Caver

- http://loschmidt.sci.muni.cz/caver/index.php
- Petrek, M. et al - CAVER: a new tool to explore routes from protein clefts, pockets and cavities, BMC Bioinformatics 2006, 7:316
- Beneš, P. et al. - CAVER 2.1 software, 2010.

- **CAVER (`loschmidt.sci.muni.cz/caver/`):** geometry-based Voronoi tunnel calculation tool across crystal structures and MD ensembles (Chovancová et al., *PLOS Comput Biol* 2012).

![](img/06_properties_challenges/s41_img78.png)
<span class="cite">Petřek et al., BMC Bioinformatics 7:316 (2006), CC BY 2.0</span>

- Dijkstrův algoritmus
- na vyhledání optimální cesty
- na gridu
- nověji na Voronoi mesh

![](img/06_properties_challenges/dijkstra_voronoi_tunnel.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

---

## Tunnels and pores – next

- 2012, 2013: MOLE
  - Berka K., Hanák O., Sehnal D., Banáš P., Navratilová V., Jaiswal D., Ionescu C.-M., Svobodová R., Koča J., Otyepka M. (2012). MOLE online 2.0: Interactive web-based analysis of biomacromolecular channels. Nucleic acids research, 40(W1), W222-W227.
  - Sehnal D., Svobodová R., Berka K., Pravda L., Navrátilová V., Banáš P., ... , Koča, J. (2013). MOLE 2.0: advanced approach for analysis of biomacromolecular channels. Journal of cheminformatics, 5, 1-13.
- 2012: CAVER 3.0
  - Chovancová E., Pavelka A., Beneš, P., Strnad O., Brezovský J., Kozliková B., ... ,Damborský J. (2012). CAVER 3.0: a tool for the analysis of transport pathways in dynamic protein structures. PLOS Computational Biology, 8(10): e1002708.
- MolAxis – no new paper

- 37


![](img/06_properties_challenges/s42_img82.webp)


- Martin Petřek

- David Sehnal

- Karel Berka


- Lukáš Pravda

---

## Hledání tunelů

- MOLE

![](img/06_properties_challenges/s43_img84.webp)

- http://mole.chemi.muni.cz/online/current/
- http://mole.upol.cz
- Petrek M., Kosinova P., Koca J., Otyepka M.: MOLE: A Voronoi Diagram-Based Explorer of Molecular Channels, Pores, and Tunnels. Structure (2007) 15, 1357-1363.

- Atoms maps => Voronoi diagram

![](img/06_properties_challenges/s43_img85.webp)

![](img/06_properties_challenges/dijkstra_voronoi_tunnel.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

---

## Porous Pathways in Proteins

- Channels/Tunnels
  - Connect active site with exterior

![](img/06_properties_challenges/s44_img87.webp)

- Pores
  - Running through the structure

![](img/06_properties_challenges/s44_img88.webp)

![](img/06_properties_challenges/s44_img89.webp)

  - Paloncýová M, Navrátilová V, Berka K, Laio A, Otyepka M: Role of Enzyme Flexibility in Ligand Access and Egress to Active Site – Bias-Exchange Metadynamics Study of 1,3,7-Trimethyluric Acid in Cytochrome P450 3A4 J. Chem. Theory Comput., 12(4), 2101–2109, 2016. - Pravda L, Berka K, Svobodová Vařeková R, Sehnal D, Banáš P, Laskowski RA, Koča J, Otyepka M: Anatomy of enzyme channels. BMC Bioinf., 15(1), 379, 2014.

- Pathways have important function of gate-keeping

<!--
Importance of other research outputs, apart from publications & data
-->

---

## Tunnels and pores – third wave

- 2018: MOLEonline, ChannelsDB
  - Pravda L., Sehnal D., Toušek D., Navrátilová V., Bazgier V., Berka K., Svobodová R., Koča J., Otyepka M. (2018). MOLEonline: a web-bas ed tool for analyzing channels, tunnels and pores (2018 update). Nucleic acids research, 46(W1), W368-W373..
  - Pravda L., Sehnal D., Svobodová R., Navrátilová V., Toušek D., Berka K., ... , Koča J. (2018). ChannelsDB: database of biomacromolecular tunnels and pores. Nucleic Acids Research, 46(D1), D399-D405.
- 2018, 2019: CAVER
  - Šťourač J., Vávra O., Kokkonen P., Filipovič J., Pinto G., Brezovský J., ... , Bednář D. (2019). Caver Web 1.0: identification of tunnels and channels in proteins and analysis of ligand transport. Nucleic acids research, 47(W1), W414-W422.
  - Jurčík A., Bednář D., Byška J., Marques S.M., Furmanová K., Daniel L., ..., Kozlíková B. (2018). CAVER Analyst 2.0: analysis and visualization of channels and tunnels in protein structures and molecular dynamics trajectories. Bioinformatics, 34(20), 3586-3588.

- 40

- **Cover feature:** Pravda L., Sehnal D., Svobodová Vařeková R., Berka K. et al., ChannelsDB, *Nucleic Acids Res.* 46(D1):D399–D405 (2018), CC BY 4.0.

![](img/06_properties_challenges/s45_img91.webp)

- Cytochrome P450, channels from active site:
- Blue channel: involved in product release
- Red channels: involved in substrate access

---

## OLEonline https://mole.upol.cz

- Detection and analysis of channels, tunnels and pores

![](img/06_properties_challenges/s46_img92.webp)

- Pravda L, et al Nucl. Acids Res, 2018, doi:10.1093/nar/gky309

![](img/06_properties_challenges/s46_img93.webp)

![](img/06_properties_challenges/s46_img94.webp)

![](img/06_properties_challenges/s46_img95.png)

<!--
Importance of other research outputs, apart from publications & data
-->

---

## Application: Drugs with Cytochromes P450

- Drugs – mostly aromates
  - Deeper in the membrane
  - Higher lipids afinity
- Metabolites
  - Easier membrane escape

![](img/06_properties_challenges/s47_img96.webp)

- Paloncýová M, Berka K, Otyepka M: J. Phys. Chem. B 2013, 117, 2403–10.
- Berka K, Paloncyova M, Anzenbacher P, Otyepka* M: J. Phys. Chem. B, 2013, 117(39), 11556-11564. Berka K, Hendrychová T, Anzenbacher P, Otyepka M: J. Phys. Chem. A 2011, 115, 11248–11255.

- Drugs
  - Access tunnel
- Metabolites
  - Eggress tunnel

![](img/06_properties_challenges/s47_img97.webp)

<!--
Importance of other research outputs, apart from publications & data
-->

---

- ABCD 2

- You dock into a rigid receptor. What is the most serious systematic error of that approximation?


- A

- Solvent effects are lost.


- B

- The site really adapts on binding, so a ligand that would fit a rearranged pocket is rejected.


- C

- A rigid receptor gives uniformly lower scores.


- D

- Electrostatics cannot be computed.

---

- ANSWER 2 · B


- The site really adapts on binding, so a ligand that would fit a rearranged pocket is rejected.

- Hence ensemble docking, or relaxation of the pose after docking.

- What the other three answers mean


- A

- Desolvation is approximated separately — a different problem.


- C

- The effect is selective, not a uniform shift.


- D

- It is computed regardless of receptor flexibility.

- Sources: Amaro et al., J Comput Aided Mol Des 2008 (relaxed complex / ensemble docking).

---

## Tunnels and pores – aftermatch

- 2023: ChannelsDB update
  - Špačková A., Vávra O, Bazgier V., Raček T., Bazgier V., Sehnal D., Damborský J, Svobodová R., Berka K. (2023). ChannelsDB 2.0: a comprehensive database of protein tunnels and pores in AlphaFold era. Nucleic acids research, 52(D1), D413-D418.
- 2025: MOLEonline update
  - New workflow
  - New visuals
  - FAIR channel data
  - Prepared for NAR Web server issue

- 43

![](img/06_properties_challenges/s50_img98.webp)


- Tomáš Raček

---

## Predicted protein 3D structures: Challenges and opportunities ChannelsDB 2.0: tunnels and pores in AlphaFold era


  - Špačková A., Vávra O, Bazgier V., Raček T., Bazgier V., Sehnal D., Damborský J, Svobodová R., Berka K. (2023). ChannelsDB 2.0: a comprehensive database of protein tunnels and pores in AlphaFold era. Nucleic acids research, 52(D1), D413-D418.

- 44

![](img/06_properties_challenges/s51_img100.webp)

![](img/06_properties_challenges/s51_img101.webp)

---

## Tunnels and pores – what they can show us? Shape and properties of a channel / channels in an individual protein


- 45

- Complex I is the first enzyme in the respiratory chain. It couples the transfer of two electrons from NADH to quinone and the translocation of four protons across the membrane. The quinone interacts in the cavity. The cavity (calculated in MOLE) is shown as a grey surface.
- In the open state, the solvent has access through the indicated W site. Quinone enters via the indicated entry site (Q) and binds in the median-depth (Qm) site.
- In the closed state, all key loops are ordered and therefore the cavity is enclosed. Quinone is bound in the deep (Qd) site, and short-chain DQ can also bind in the Qs site.

![](img/06_properties_challenges/complex_i_7ak5_pdbe.png)
<span class="cite">EMBL-EBI PDBe (7AK5 Complex I, CC BY 4.0)</span>

- **Closed Q-cavity state (`Complex I`):** quinone-binding tunnel constricts between NuoCD and NuoB subunits.

- **Open Q-cavity state (`Complex I`):** conformational rearrangement opens access for ubiquinone (`Q`) reduction.

- Kravchuk V., Petrova O., Kampjut D., Wojciechowska-Bason A., Breese Z., Sazanov L. (2022). A universal coupling mechanism of respiratory complex I. Nature, 609(7928), 808-814.

- Respiratory complex I


- CLOSED
- STATE

- OPEN
- STATE

---

## Tunnels and pores – what they can show us? Channels in a class of proteins


- 46

![](img/06_properties_challenges/s53_img105.webp)

- Anatomy of enzyme channels:
- 4,306 enzymes analysed
- annotated in the Catalytic Site Atlas
- Results:
- Over 64% of enzymes contain two or more long channels (> 15 Å)
- Median channel length is 28 Å
- The highest percentage (77.8%) of proteins with channels are in oxidoreductases
- The aromatic and ring amino acids (His, Tyr, Trp, Arg), occur over 1.25 times more frequently in the channel walls than in the whole enzyme.
- Amino acid composition of channel walls differs from active site

- Pravda L., Berka K., Svobodová R., Sehnal D., Banáš P., Laskowski R.A., ... , Otyepka, M. (2014). Anatomy of enzyme channels. BMC bioinformatics, 15, 1-8.


- Lukáš Pravda

---

- 47

- What can we learn from protein 3D structures? Properties, computed from the 3D structure

---

## What can we learn from protein 3D structures? Properties, computed from the 3D structure

<div class="cols">
<div>

- 48


- ATOM 1 N MET A 1 36.251 3.235 17.113 -0.529 1.550
- ATOM 2 CA MET A 1 36.498 3.800 15.756 -0.072 1.700
- ATOM 3 C MET A 1 37.058 2.708 14.842 0.652 1.700
- ATOM 4 O MET A 1 38.255 2.568 14.687 -0.604 1.520
- ATOM 5 CB MET A 1 37.505 4.948 15.858 -0.396 1.700
- ATOM 6 CG MET A 1 37.568 5.696 14.525 -0.465 1.700
- ATOM 7 SD MET A 1 36.028 6.614 14.274 0.147 1.800
- . . .

</div>
<div>

![](img/06_properties_challenges/s55_img107.webp)

</div>
</div>

---

## Properties, computed from the 3D structure: Examples

- 49


  - Backbone flexibility (DynaMine)
  - Flexibility prediction (WEBnm)
  - Energetic local frustration (FrustratometeR)
  - Energetic consequences of mutations (FoldX, SKEMPI)
  - Mutation probability (Missense3D)
  - Partial atomic charges (ACC2)
  - Solvent accessibility (POPS)

---

## Properties, computed from the 3D structure: Partial atomic charges


- 50

- Real numbers describing distribution of electron density among atoms.


![](img/06_properties_challenges/s57_img108.webp)

![](img/06_properties_challenges/s57_img109.webp)


---

## Partial atomic charges: Application and computation

- 51


- Application fields:
- Organic chemistry
- Physical chemistry
- Chemoinformatics
- Computational chemistry
- Bioinformatics
- Nanoscience

- Applications:
- Descriptors
- QSAR/QSPR modeling
- Virtual screening
- Docking
- Electrostatic interactions
- Molecular dynamics

![](img/06_properties_challenges/s58_img111.webp)


- Computation:
- We cannot measure them!
- Many different charge calculation approaches:
  - Quantum mechanical
  - Empirical


---

## Partial atomic charges: Overview of methods Methods integrated to ACC2 are green

- 52

![](img/06_properties_challenges/s59_img112.webp)

---

## Partial atomic charges: Atomic Charge Calculator II (ACC II)


- 53

- Includes 20 empirical charge calculation methods
- Inputs: SDF, MOL2, PDB, mmcif
- or archive with these files
- Outputs: plain text, MOL2, PQR
- Visualization: LiteMol plugin
- Web page: https://acc2.ncbr.muni.cz
- Command line application available

![](img/06_properties_challenges/s60_img113.webp)

- Raček T., Schindler O., Toušek D., Horský V., Berka K., Koča J., Svobodová R., 2020. Atomic Charge Calculator II: web-based tool for the calculation of partial atomic charges. Nucleic acids research, 48(W1), W591-W596.

- 53

- Tomáš Raček


- Ondřej Schindler

---

## Partial atomic charges: Apoptotic protein Bax


- 54


![](img/06_properties_challenges/s61_img116.webp)

![](img/06_properties_challenges/s61_img117.webp)


- A

- B


- Inactive BAX (PDB ID ), C domain is marked by a green oval
- Activated BAX (PDB ID ), activator is marked by a purple oval, C domain is marked by a green oval. C domain is depolarized – most of the C domain helix is neutral – has white or close to white colour.

- Ionescu C.M., Svobodová R., Prehn J.H., Huber H.J., Koča J. (2012). Charge profile analysis reveals that activation of pro-apoptotic regulators Bax and Bak relies on charge transfer mediated allosteric regulation. PLoS computational biology, 8(6), e1002565.

---

## Predicted protein 3D structures: Challenges and opportunities Partial atomic charges: P-glycoprotein

- 55


![](img/06_properties_challenges/s62_img118.webp)

![](img/06_properties_challenges/s62_img119.webp)

![](img/06_properties_challenges/s62_img120.webp)

- Trans-membrane part


---

## Predicted protein 3D structures: Challenges and opportunities αCharges: Partial atomic charges for AlphaFold structures

- 56

- Computes charges for AlphaFold2 structures from AlphaFoldDB
- Method: SQE+qp, parameterized for (B3LYP/6-31G*/NPA)
- Inputs: UniProt ID of AlphaFoldDB molecules
- Outputs: plain text, mmCIF, PQR
- Visualization: Mol*
- Web page: https://alphacharges.ncbr.muni.cz/

![](img/06_properties_challenges/s63_img121.png)

![](img/06_properties_challenges/s63_img122.png)

- Ondřej Schindler

- **Cover feature:** Schindler O., Raček T., Maršavelski A., Koča J., Berka K., Svobodová R., alphaCharges, *Nucleic Acids Res.* 51(W1):W40–W46 (2023), CC BY 4.0.


- Schindler O., Berka K., Cantara A., Křenek A., Tichý D., Raček T., Svobodová R, 2023. αCharges: Partial atomic charges for AlphaFold structures in high quality. Nucleic acids research, 51(W1), W11–W16.

- 56


- Tomáš Raček

---

## 3D motivy

- hledání strukturních podobností

---

- 3D Motifs

- Sekvenční motiv je popis relativně konzervovaného lokálního sekvenčního rysu, který lze korelovat s funkcí
- analogicky
- Strukturní motiv je popis relativně konzervovaného strukturního rysu, který lze korelovat s funkcí

---

- Příklad:

- Aspartátové proteázy
  - Třída enzymů které štěpí polypeptidickou (hlavní řetězec) vazbu
  - Sekvenční analýza ukazuje, že tyto enzymy sdílí společný sekvenční rys - Asp,Thr,Gly aminokyseliny v aktivním místě
  - Kromě tohoto sekvenčního znaku sdílejí tyto proteázy množství fyzikálně chemických vlastností, které jim umožňují plnit stejnou funkci (záporný náboj v aktivním místě, uspořádání aktivního místa, apod.)

---

- 3D MOTIFS definice

- V 1D případě provedeme alignment sekvencí a vytvoříme pravděpodobnostní model pro danou aminokyselinu v daném místě
- Analogicky lze totéž provést pro strukturu. Určíme, jaká aminokyselina se vyskytuje v daném strukturním kontextu
  - Aminokyseliny nemusí být nejvhodnější úroveň popisu (sekundární struktura může být lepší, je konzervovanější)

---

- Možné deskriptory

- Typ atomu (C,N,O,H,S...)
- Typ funkční skupiny (OH,CH3,NH,C=O..)
- Typ aminokyseliny (Val,Tyr,Gly..)
  - nabitá, polární, nepolární, aromatická...
- Typ sekundární struktury nebo obecně geometrického parametru
- Fyzikální parametry (mobilita, elektronegativita, náboj, hydrofobicita)

<!--
1.Definice zajímavého nebo důležitého místa
2.Definice objektu, který nemá vlastnosti místa
3.Definice kritických vlastností spojených s atomy
4.Sestrojení 3D sítě, která obsahuje jako hodnoty
   tyto vlastnosti
5.Definice objemové jednotky, a použití deskriptorů
	- vlastnost 
	- objem
	- distribuce hodnot v místě motivu
	- distribuce hodnot v místě bez motivu
6. Metoda pro určení hranic mezi motivem a místem
    které neodpovídá požadovaným vlastnostem
-->

---

- Sada struktur má více negativního náboje v
- místě kolem pozice x1,y1,z1, ale méně kladného
- náboje v okolí x2,y2,z2
- nebo
- Sada struktur má výrazný nedostatek hydrofobních
- aminokyselin v této oblasti (x3,y3,z3) ale je bohatá
- na polární aminokyseliny, významně Ser v oblasti
- x4,y4,z4

- Příklad 3D motivů

---

![](img/06_properties_challenges/s70_img126.webp)

- PatternQuery Find atom patterns in molecular databases

- https://webchem.ncbr.muni.cz/Platform/PatternQuery/Index

---

## Predicted protein 3D structures: Challenges and opportunities Finding of similar proteins

<div class="cols">
<div>

- 64


- 64

- Input protein

- Similar proteins

</div>
<div>

![](img/06_properties_challenges/s71_img127.webp)

</div>
</div>

---

## Predicted protein 3D structures: Challenges and opportunities AlphaFind: discover structure similarity across the proteome


- Finds similar proteins through whole AlphaFoldDB
- Based on machine learning models
- Very fast
- Input: UniProt ID or PDB ID
- Web page: https://alphafind.fi.muni.cz

- Procházka D., Slanináková T. Olha J., Rošinec A., Grešová K., Jánošová M., Čillík J, Porubská J, Svobodová R, Dohnal V, Antol M. (2024). AlphaFind: discover structure similarity across the proteome in AlphaFold DB. Nucleic Acids Research, gkae397.

![](img/06_properties_challenges/s72_img128.webp)

- 65


- Matej Antol

- Jana Porubská

- Adrián Rošinec

---

## Analýza mutací

---

## Mutace

- Inserce
- Delece
- Substituce
- synologous
  - missense

---

## Hledání mutability

<div class="cols">
<div>

- Hotspot Wizard
  - hledání aktivních míst pro případné enzymové inženýrství
  - metaserver

- http://loschmidt.chemi.muni.cz/hotspotwizard

</div>
<div>

![](img/06_properties_challenges/hotspot_wizard_pipeline.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---

## PredictSNP

![](img/06_properties_challenges/s76_img133.webp)

![](img/06_properties_challenges/s76_img134.webp)

- https://loschmidt.chemi.muni.cz/predictsnp1/

![](img/06_properties_challenges/s76_img135.webp)
<span class="cite">PredictSNP / Bendl et al., PLOS Comput. Biol. 10(1):e1003440 (2014), CC BY 4.0</span>

![](img/06_properties_challenges/s76_img136.png)

- Bendl J, et al. (2014) PredictSNP: Robust and Accurate Consensus Classifier for Prediction of Disease-Related Mutations. PLOS Computational Biology 10(1): e1003440. https://doi.org/10.1371/journal.pcbi.1003440

![](img/06_properties_challenges/s76_img137.webp)
<span class="cite">Bendl et al., PLOS Comput. Biol. 10(1):e1003440 (2014), CC BY 4.0</span>

---

## MutAmore

- MutAmore visualizes the predicted structural changes of single amino-acid substitutions on a protein sequence as a protein mutation movie (PMM).

![](img/06_properties_challenges/s77_img138.webp)
<span class="cite">kWeissenow/MutAmore GitHub repository (MIT License)</span>

![](img/06_properties_challenges/s77_img139.webp)
<span class="cite">kWeissenow/MutAmore GitHub repository (MIT License)</span>

- https://github.com/kWeissenow/MutAmore

- https://www.youtube.com/watch?v=1XgiFXg-Xrs&list=PL0QUUE_zWBuJ6Y5NWtDoY93FUweUUGVuf

- Konstantin Weissenow, Burkhard Rost: Rendering protein mutation movies with MutAmore bioRxiv 2023.09.15.557870; doi: https://doi.org/10.1101/2023.09.15.557870

---

## AlphaMissense


- Jun Cheng et al. Accurate proteome-wide missense variant effect prediction with AlphaMissense.Science381,eadg7492(2023).DOI:10.1126/science.adg7492

![](img/06_properties_challenges/s78_img140.webp)

![](img/06_properties_challenges/alphamissense_pipeline.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

![](img/06_properties_challenges/alphamissense_clinvar_auroc.png)
<span class="cite">Replotted summary values from Cheng et al., Science 2023 (CC BY 4.0)</span>

---

## AlphaMissense

- P61247
- RS3A_HUMAN
- Small ribosomal subunit protein eS1
- Part of the small subunit (SSU) processome
- P35659
- DEK_HUMAN
- Protein DEK
- involved in chromatin organization.
- P40126
- TYRP2_HUMAN
- L-dopachrome tautomerase
- Plays a role in melanin biosynthesis

![](img/06_properties_challenges/s79_img143.webp)

- Accurate proteome-wide missense variant effect prediction with AlphaMissense, Volume: 381, Issue: 6664, DOI: (10.1126/science.adg7492)

- **Protein-level structural mapping:** AlphaMissense predicts pathogenic hotspots concentrated in conserved cores and catalytic/binding pockets (`github.com/google-deepmind/alphamissense`).

- https://github.com/MPI-Dortmund/pymissense

![](img/06_properties_challenges/s79_img145.webp)
<span class="cite">MPI-Dortmund/pymissense (MPL-2.0 License) and public AlphaMissense data</span>

![](img/06_properties_challenges/s79_img146.webp)
<span class="cite">MPI-Dortmund/pymissense (MPL-2.0 License) and public AlphaMissense data</span>

![](img/06_properties_challenges/s79_img147.webp)
<span class="cite">MPI-Dortmund/pymissense (MPL-2.0 License) and public AlphaMissense data</span>

---

## Analýza pohybů

---

## Časová škála biochemických pochodů


![](img/06_properties_challenges/biomolecular_timescales.png)
<span class="cite">Own timescale diagram (CC BY 4.0)</span>

![](img/06_properties_challenges/nmr_dynamics_timescales.png)
<span class="cite">Own timescale diagram (CC BY 4.0)</span>

![](img/06_properties_challenges/biomolecular_timescales.png)
<span class="cite">Own timescale diagram (CC BY 4.0)</span>

---

## Analýza pohybů

<div class="cols">
<div>

- MolMovDB
  - Flexibility and Geometric Analysis
- PMG
  - Protein Movie Generator

</div>
<div>

![](img/06_properties_challenges/adenylate_kinase_open_4ake_pdbe.png)
<span class="cite">EMBL-EBI PDBe (4AKE open conformation, CC BY 4.0)</span>

![](img/06_properties_challenges/s82_img152.webp)

</div>
</div>

---

## Intrinsically Disordered Proteins

- DisprotCentral MobiDB PED3: Protein Ensemble Database
- ELM


![](img/06_properties_challenges/s83_img153.png)

![](img/06_properties_challenges/s83_img154.webp)

---

## Disorder

- neviditelný – nejsou k němu strukturní data
- odhady – teplotní B-faktor v Xray, NMR ensemble, DISOPRED
- intristically disordered proteins – nepotřebují strukturu k tomu, aby fungovali
- často regulační funkce
  - molecular recognition (promiskuitní)
  - molecular assembly (virální kapsidy)
  - protein modification
  - entropic chain activities (pružiny, entropické hodinky)

<!--
nabitější, ale hydrophobic patches

clocks which provide a timing mechanism (5)
arising from random searches such as that observed for the
ball-and-chain model for closure of voltage-gated ion channel
-->

---

## Disprot

- Database of disorder in proteins
- Amino acid composition of DisProt disordered regions.
- sorted by the Kyte-Doolittle hydrophobicity scale.
- enrichment is calculated and normalized over the TrEMBL database frequencies (2021_03).

![](img/06_properties_challenges/s85_img155.webp)
<span class="cite">Quaglia et al., Nucleic Acids Res. 50(D1):D480-D487 (2022), doi:10.1093/nar/gkab1082, CC BY 4.0</span>

- Nucleic Acids Res, Volume 50, Issue D1, 7 January 2022, Pages D480–D487, https://doi.org/10.1093/nar/gkab1082
- Nucleic Acids Res, Volume 45, Issue D1, January 2017, Pages D219–D227, https://doi.org/10.1093/nar/gkw1056

![](img/06_properties_challenges/s85_img156.webp)
<span class="cite">DisProt / Quaglia et al., Nucleic Acids Res. (2022), doi:10.1093/nar/gkab1082, CC BY 4.0</span>

![](img/06_properties_challenges/s85_img157.png)

<!--
Figure 1. DisProt sample entry, human p53 protein (DP00086). Several experiments have been carried out to characterize the human p53 protein. DisProt reports literature evidence for IDRs. In particular, 11 different IDR evidences (Region Evidences) have been collected from nine different papers by two different curators. Most of these are related to the N-terminus and come from different types of experiments (Disorder Region Details). Disorder regions and the number of DisProt evidences, separated into confident and ambiguous annotations, can be compared with structural information from the Pfam and MobiDB databases in the Disorder Overview. DisProt also provides function annotation of IDRs by reporting molecular function, transition and partner terms (Functional Annotation). A literature reference is provided for each annotated IDR, linked to the relevant PubMed entry.
-->

---

## Membránové proteiny

---

## Membránové proteiny

<div class="cols">
<div>

- Buněčná membrána
  - lipidická dvojvrstva + proteiny
- Buněčná stěna
  - rigidní vrstva vně buněčné membrány chránící buňku
- Vnější membrána
  - další membrána – mitochondrie, chloroplasty, Gram-negativní bakterie
- Membrane core
  - hydrofobní část membrány
- Membrane interface
  - polární oblasti u povrchu membrány
- Rovina x Osa membrány

- Membránové proteiny
- Topologie
  - počet TM sekundárních struktur
  - lokalizace N-terminálního konce (IN x OUT)
  - re-entrant loops (neprojdou skrz membránu)
- Positive inside rule
  - Arg a Lys jsou až 4x častější v cytosolu oproti periplasmě
- Lily-pad effect
  - interakce s jádrem membrány – častější aromatické residua – Tyr, Trp

</div>
<div>

![](img/06_properties_challenges/s87_img158.png)
<span class="cite">Wikimedia Commons File:Membrane_proteins.png by Eunice Laurent (CC BY-SA 4.0)</span>

</div>
</div>

---

## Molecular Transport on Membranes

- Majority of drugs has target on membrane
- Permeation
  - Passive transport
  - Protein-assisted passive transport
  - Active Transport
- Accumulation
  - Metabolism
  - Activity
  - Toxicity

<!--
Importance of other research outputs, apart from publications & data
-->

---

## Membránové proteiny

- málo proteinů v PDB skutečně v membráně (300 v MPDB.org) (doména EM), většinou solubilizované (10000 v PDB)
- extrémně zajímavé jako receptory pro léčiva (GPCRs)
- predikce membránových částí ze sekvence (TMpred)
- predikce struktury málokdy (Swiss-Model-7TM)

---

## Zanoření v membránách

- OPM server
- protein = rigid body
- optimalizace v anisotropickém
- implicitním modelu membrány

![](img/06_properties_challenges/s90_img159.webp)
<span class="cite">Official OPM server (opm.phar.umich.edu) visualization / Lomize et al. NAR Open Access</span>

![](img/06_properties_challenges/s90_img160.webp)
<span class="cite">Official OPM server documentation (opm.phar.umich.edu)</span>

- fotosystém II

- http://opm.phar.umich.edu

![](img/06_properties_challenges/s90_img161.webp)
<span class="cite">Official OPM server documentation (opm.phar.umich.edu)</span>

---

## TmAlphaFold

- ASAH_HUMAN (Q9NR71)
  - sliced into domains based on the Predicted Alignment Error matrix;
  - 2 domains, and flexible linker
  - TMDET detected the membrane plane in the helical domain
  - => TM helix, not compatible with membrane
- PTH2R_HUMAN (P49190)
  - signal peptide and low reliability regions masked out
  - TMDET detects the membrane plane in the structure
  - => TM domain, masked out highlighted
- TM14C_HUMAN (Q9P0S9)
  - sliced by Predicted Alignment Error matrix
  - 4 helical fragments
  - TMDET detected 3 membrane helices
  - extra TM segment is highlighted.
  - Exp. (2los_A): one TM segment is erroneously predicted to lie parallelly to the membrane plane.

![](img/06_properties_challenges/s91_img162.webp)
<span class="cite">Dobson et al., Nucleic Acids Res. 51(D1):D517-D522 (2023), doi:10.1093/nar/gkac928, CC BY 4.0</span>

- Nucleic Acids Res, gkac928, https://doi.org/10.1093/nar/gkac928

![](img/06_properties_challenges/s91_img163.png)

<!--
Figure 1. (A) ASAH_HUMAN (Q9NR71) Left to right: The structure was sliced into potential domains based on the Predicted Alignment Error matrix; The structure fell apart into three fragments: 2 domains (purple and cyan) and a flexible linker (green); TMDET detected the membrane plane in the helical domain (purple); The final result shows the TM helix (yellow), however, the other globular fragment is not compatible with the membrane plane (red). (B) PTH2R_HUMAN (P49190) Left to right: signal peptide (red) and low reliability regions (grey) are detected; These regions might penetrate the membrane, therefore they are masked out; TMDET detects the membrane plane in the structure; The final result shows the TM domain (yellow), while masked out segments embedded in the membrane are highlighted (red). (C) TM14C_HUMAN (Q9P0S9) Left to right: The structure was sliced into potential domains based on the Predicted Alignment Error matrix; The structure fell apart into four helical fragments (blue, orange, purple and green); TMDET detected membrane helices in three fragments; The membrane plane cannot be positioned in a way that all three helices are included. Green and blue fragments are in the membrane plane (yellow), the extra TM segment is highlighted (blue). Notably, in comparison with the experimental structure (2los_A), the orientation of the N-terminal TM helix is wrong, one TM segment is erroneously predicted to lie parallelly to the membrane plane.
-->

---

## PPI

- Protein-protein interakce

---

## Hledání protein-protein interakcí

- bouřlivě se rozvíjející oblast
  - hledání léčiv blokujících interakce
- založená hlavně na evolučních analýzách sekvencí a porovnávání dat ze známých komplexů a dalších experimentů
- na pomezí systémové biologie

![](img/06_properties_challenges/s93_img164.png)
<span class="cite">Official STRING database (string-db.org) network output (CC BY 4.0)</span>

- STRING DB – interakce mezi proteiny
- http://string-db.org

---

- GROUP WORK AT THE BOARD

- Whose scoring function wins?

- Each group gets one weighting of the scoring function, finds the best pose it can, and writes the score and the pose on the board. Then we compare.


- 1

- van der Waals only


- 2

- vdW + hydrogen bonds


- 3

- All terms, default weights


- 4

- Electrostatics doubled

- Four different "best poses" for one molecule and one pocket — that is the whole lesson about scoring functions.

---

## AF-Multimer


- Richard Evans, et al. Protein complex prediction with AlphaFold-Multimer
- bioRxiv 2021.10.04.463034; doi: https://doi.org/10.1101/2021.10.04.463034

![](img/06_properties_challenges/multimer_target_6l3x_pdbe.png)
<span class="cite">EMBL-EBI PDBe (6L3X complex reference, CC BY 4.0)</span>

---

- ABCD 3

- A predicted complex gives ipTM = 0.34 but ipSAE = 0.81. What is the most likely explanation?


- A

- One of the two calculations is wrong.


- B

- The interface is well predicted, but ipTM is diluted by disordered regions that have nothing to do with it.


- C

- The complex does not form; both scores are low.


- D

- The stoichiometry of the model is wrong.

---

- ANSWER 3 · B


- The interface is well predicted, but ipTM is diluted by disordered regions that have nothing to do with it.

- ipSAE averages only over residue pairs below a PAE cutoff, so disordered tails never enter the score.

- What the other three answers mean


- A

- Both are computed correctly from the same PAE matrix; they differ in what they average over.


- C

- 0.81 is not low — and do not compare ipSAE against thresholds you learned for ipTM.


- D

- Wrong stoichiometry shows up differently; this is the signature of long disordered segments.

- Sources: Dunbrack lab, ipSAE (bioRxiv 2025); Basu & Wallner, PLOS ONE 2016 (DockQ).

---

## AlphaPulldown

- a Python package that streamlines protein-protein interaction screens and high-throughput modelling of higher-order oligomers using AlphaFold-Multimer.

![](img/06_properties_challenges/s98_img166.png)
<span class="cite">Yu et al., Bioinformatics 39(1):btac749 (2023), CC BY 4.0 (and MIT GitHub repo)</span>

- https://www.embl-hamburg.de/AlphaPulldown

- Yu,D. et al. (2022) AlphaPulldown – a Python package for protein-protein interaction screens using AlphaFold-Multimer. Bioinformatics, Volume 39, Issue 1, January 2023, btac749

---

## Nukleové kyseliny

- aneb na co se v mezičase nedostalo

---

## RNA/DNA

- RNA world
  - hypotéza prvotního RNA světa
- Rfam 10.0
  - collection of RNA families
    - multiple sequence alignments, consensus secondary structures and covariance models (CMs)

- http://www.imb-jena.de/RNA.html

![](img/06_properties_challenges/s100_img167.webp)
<span class="cite">Wikimedia Commons File:RNA_chemical_structure.png by Narayanese (Public Domain)</span>


![](img/06_properties_challenges/rna_hairpin_1zih_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1ZIH RNA hairpin, CC BY 4.0)</span>

- RNA hairpin

- DNA šroubovice

![](img/06_properties_challenges/s100_img169.png)
<span class="cite">Wikimedia Commons File:DNA_Structure+Key+Labelled.pn_NoBB.png by Zephyris (CC BY-SA 3.0)</span>

---

## RNA struktura

- Terminologie

---

## dotplot


![](img/06_properties_challenges/rna_basepair_dotplot.png)
<span class="cite">Own synthetic RNA dotplot (CC BY 4.0)</span>

---

## Způsoby RNA predikce

- Naivní (stemloop)
- Zuker algoritmus
- s pseudoknoty
- s suboptimálními řešeními

- http://rna.tbi.univie.ac.at/cgi-bin/RNAfold.cgi
- http://mfold.rna.albany.edu/?q=mfold/RNA-Folding-Form

---

## Naivní (STEMLOOP)

- 1. Calculates score over a window
- 2. Finds stems over a threshold score
- 3. Minimum/maximum loopsize
- 4. Sort by position or score
- + Shows all stems not just lowest energy
  - Energetics are very crude
  - No bulges or bubbles
  - Complex optimization problem

```text
STEMLOOP search (window = 18 nt, min stem = 5 bp, loop = 4-8 nt)
  5'-GGGCUUAAGCCC-3' -> stem=4 bp (loop=4) -> dG = -6.8 kcal/mol
```

![](img/06_properties_challenges/rna_stemloop_dotplot.png)
<span class="cite">Own synthetic RNA dotplot (CC BY 4.0)</span>

---

## RNA energetika

- RNA je dynamická, hodně struktur s podobnou energií
- citlivé na podmínky (sůl, teplota, proteiny)
- pseudoknots
- biologická struktura nemusí být ta nejnižší, ale musí být jedna z hlavních
- hodně napoví fylogenetická analýza
- ΔGstack je energie párování a stakování ve stemech, vše ostatní je pro loopy
- Jen ΔGstack stabilizuje sekundární strukturu, ostatní ji destabilizují

![](img/06_properties_challenges/rna_folding_landscape.png)
<span class="cite">Own RNA folding energy landscape (CC BY 4.0)</span>

- ΔG = ΔGstack + ΔGbulge + ΔGhairpin +ΔGinternal+ ΔGmultibranch

---

## RNA energetika

- stacking
  - (kcal/mol)
- Tetraloops
  - Exceptionally common 4 base long loops
  - >60% of loops in rRNA are
  - AUUU
  - CUUG
  - GAAA GAGA GCAA GCGA GGAA GUGA GUAA
  - UACG UCCG UUCG UUUA
  - Clearly more stable but exact energy unknown
  - Zuker gives -2 kcal/mol

| Adjacent Base-Pair Step (Turner NN) | ΔG°₃₇ (kcal/mol) | Meaning |
| --- | ---: | --- |
| `5'-GC-3' / 3'-CG-5'` | −3.42 | Strongest stacked `G-C` step |
| `5'-CG-3' / 3'-GC-5'` | −2.36 | Alternating purine–pyrimidine `C-G` step |
| `5'-AU-3' / 3'-UA-5'` | −1.10 | Moderate `A-U` helix propagation |
| Hairpin loop initiation (4 nt) | +5.6 | Entropic cost compensated by stem & `GNRA` tetraloop |

---

## Zuker algoritmus

- Calculation proceeds from center towards edges
- Includes stacking, bulge,internal, and hairpin loop terms
- Start from center because the center line is location of hairpin loops

---

- nearest neighbor energy rule:
- free energies are assigned to loops rather than to base pairs.
- These have also been called loop dependent energy rules.
- A secondary structure, S on an RNA sequence,R=r1,r2,r3,...rn ,
- is a set of base pairs.
- A base pair between nucleotides ri and rj (i<j) is denoted by i.j.
- A few constraints are imposed.
  - Two base pairs, i.j and i'.j' are either identical, or else i≠i’, and j ≠j’. Thus base
  - triples are deliberately excluded from the definition of secondary structure.
  - Sharp U-turns are prohibited. A U-turn, called a hairpin loop, must contain
  - at least 3 bases.
  - Pseudoknots are prohibited. That is, if i.j and i’,j’∈ S , then, assuming i < i',
  - either i < i' < j' < j or i < j < i' < j'.

- mfold

- http://mfold.rna.albany.edu/?q=mfold/RNA-Folding-Form

---

<div class="cols">
<div>

- EXAMPLE 1
- The energy dot plot is an integral part of the folding prediction.
- Consider the folding of a short RNA sequence:
- AAGGGGUUGG UCGCCUCGAC UAAGCGGCUU GGAAUUCC

- The energy dot plot for the
- ``Example 1'' sequence.
- Surrounding annotation, which would
- not be legible at this scale,
- has been removed. The yellow dots
- indicate base pairs in foldings
- within 0.3 kcal/mole of the optimal
- folding free energy of -9.8 kcal/mole

</div>
<div>

![](img/06_properties_challenges/rna_energy_dotplot.png)
<span class="cite">Own synthetic RNA dotplot (CC BY 4.0)</span>

</div>
</div>

---

<div class="cols">
<div>

- The 2 predicted foldings for the ``Example 1'' sequence.
- The optimal folding with DG = -9.8kcal/mole.
- (b) The suboptimal fold (DG = -9.5kcal/mole) found
- after refolding with `W'=0.

</div>
<div>

![](img/06_properties_challenges/rna_mfe_vs_suboptimal.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---

## mfold

- RNA secondary structure with suboptimal folding
- Display results as mountains, domes, circles, squiggles Zuker’s web site (includes server)
- http://bioinfo.math.rpi.edu/~zukerm/rna/
- Calculate energies for specified structure (efn server)
- ssDNA structure prediction

---

## Eterna

- predikce stabilní 2D struktury RNA

- **Eterna (`eternagame.org`):** crowdsourced RNA folding design benchmark feeding experimental SHAPE-MaP data back into secondary-structure prediction.

---

- EXIT TICKET

- A model of your complex gives DockQ 0.55 and ipSAE 0.4. Which number would you care about if you had no reference structure — and what would you conclude?

- One of them cannot even be computed in that situation.

- Before the lab: run one complex prediction (AlphaFold3 server, Boltz or ColabFold) and keep the PAE file.
