---
marp: true
theme: upol-16x9
lang: en
paginate: true
math: katex
---

<!-- _class: lead -->

# 03 · Structure Storage & Structural Databases

KFC/STBI Structural bioinformatics

03 structure storage
and structural DBs - PDB
Karel Berka

---

## Jak ukládat struktury

- formáty – PDB (mmCIF)
  - xyz souřadnice
  - tagy
  - atomové typy
- databáze – www.pdb.org

---

- FILE FORMATS

- mmCIF is the archive format; PDB format is legacy


- 1

- PDBx/mmCIF has been mandatory for crystallographic depositions since 2019

- Everything deposited today is mmCIF first; the PDB-format file is a derived convenience.


- 2

- Large structures have no PDB-format file at all

- Beyond 62 chains or 99 999 atoms the legacy format simply cannot hold the entry.


- 3

- The 80-column PDB format is frozen

- It is not being extended — new annotation only ever appears in mmCIF categories.


- 4

- Consequence for your scripts

- A parser that reads only .pdb will silently miss the largest and most interesting entries.

- This is the slide to remember when a student says "I downloaded the pdb file".

---

## PDB formát: vzor

- HEADER LYASE(OXO-ACID) 01-OCT-91 12CA 12CA 2
- COMPND CARBONIC ANHYDRASE /II (CARBONATE DEHYDRATASE) (/HCA II) 12CA 3
- COMPND 2 (E.C.4.2.1.1) MUTANT WITH VAL 121 REPLACED BY ALA (/V121A) 12CA 4
- SOURCE HUMAN (HOMO SAPIENS) RECOMBINANT PROTEIN 12CA 5
- AUTHOR S.K.NAIR,D.W.CHRISTIANSON 12CA 6
- REVDAT 1 15-OCT-92 12CA 0 12CA 7
- JRNL AUTH S.K.NAIR,T.L.CALDERONE,D.W.CHRISTIANSON,C.A.FIERKE 12CA 8
- JRNL TITL ALTERING THE MOUTH OF A HYDROPHOBIC POCKET. 12CA 9
- JRNL TITL 2 STRUCTURE AND KINETICS OF HUMAN CARBONIC ANHYDRASE 12CA 10
- JRNL TITL 3 /II$ MUTANTS AT RESIDUE VAL-121 12CA 11
- JRNL REF J.BIOL.CHEM. V. 266 17320 1991 12CA 12
- JRNL REFN ASTM JBCHA3 US ISSN 0021-9258 071 12CA 13
- REMARK 1 12CA 14
- REMARK 2 12CA 15
- REMARK 2 RESOLUTION. 2.4 ANGSTROMS. 12CA 16
- REMARK 3 12CA 17
- REMARK 3 REFINEMENT. 12CA 18
- REMARK 3 PROGRAM PROLSQ 12CA 19
- REMARK 3 AUTHORS HENDRICKSON,KONNERT 12CA 20
- REMARK 3 R VALUE 0.170 12CA 21
- REMARK 3 RMSD BOND DISTANCES 0.011 ANGSTROMS 12CA 22
- REMARK 3 RMSD BOND ANGLES 1.3 DEGREES 12CA 23
- REMARK 4 12CA 24
- REMARK 4 N-TERMINAL RESIDUES SER 2, HIS 3, HIS 4 AND C-TERMINAL 12CA 25
- REMARK 4 RESIDUE LYS 260 WERE NOT LOCATED IN THE DENSITY MAPS AND, 12CA 26
- REMARK 4 THEREFORE, NO COORDINATES ARE INCLUDED FOR THESE RESIDUES. 12CA 27
- ………

---

## PDB (cont.)

- SHEET 3 S10 PHE 66 PHE 70 -1 O ASN 67 N LEU 60 12CA 68
- SHEET 4 S10 TYR 88 TRP 97 -1 O PHE 93 N VAL 68 12CA 69
- SHEET 5 S10 ALA 116 ASN 124 -1 O HIS 119 N HIS 94 12CA 70
- SHEET 6 S10 LEU 141 VAL 150 -1 O LEU 144 N LEU 120 12CA 71
- SHEET 7 S10 VAL 207 LEU 212 1 O ILE 210 N GLY 145 12CA 72
- SHEET 8 S10 TYR 191 GLY 196 -1 O TRP 192 N VAL 211 12CA 73
- SHEET 9 S10 LYS 257 ALA 258 -1 O LYS 257 N THR 193 12CA 74
- SHEET 10 S10 LYS 39 TYR 40 1 O LYS 39 N ALA 258 12CA 75
- TURN 1 T1 GLN 28 VAL 31 TYPE VIB (CIS-PRO 30) 12CA 76
- TURN 2 T2 GLY 81 LEU 84 TYPE II(PRIME) (GLY 82) 12CA 77
- TURN 3 T3 ALA 134 GLN 137 TYPE I (GLN 136) 12CA 78
- TURN 4 T4 GLN 137 GLY 140 TYPE I (ASP 139) 12CA 79
- TURN 5 T5 THR 200 LEU 203 TYPE VIA (CIS-PRO 202) 12CA 80
- TURN 6 T6 GLY 233 GLU 236 TYPE II (GLY 235) 12CA 81
- CRYST1 42.700 41.700 73.000 90.00 104.60 90.00 P 21 2 12CA 82
- ORIGX1 1.000000 0.000000 0.000000 0.00000 12CA 83
- ORIGX2 0.000000 1.000000 0.000000 0.00000 12CA 84
- ORIGX3 0.000000 0.000000 1.000000 0.00000 12CA 85
- SCALE1 0.023419 0.000000 0.006100 0.00000 12CA 86
- SCALE2 0.000000 0.023981 0.000000 0.00000 12CA 87
- SCALE3 0.000000 0.000000 0.014156 0.00000 12CA 88
- ATOM 1 N TRP 5 8.519 -0.751 10.738 1.00 13.37 12CA 89
- ATOM 2 CA TRP 5 7.743 -1.668 11.585 1.00 13.42 12CA 90
- ATOM 3 C TRP 5 6.786 -2.502 10.667 1.00 13.47 12CA 91
- ATOM 4 O TRP 5 6.422 -2.085 9.607 1.00 13.57 12CA 92
- ATOM 5 CB TRP 5 6.997 -0.917 12.645 1.00 13.34 12CA 93
- ATOM 6 CG TRP 5 5.784 -0.209 12.221 1.00 13.40 12CA 94
- ATOM 7 CD1 TRP 5 5.681 1.084 11.797 1.00 13.29 12CA 95
- ATOM 8 CD2 TRP 5 4.417 -0.667 12.221 1.00 13.34 12CA 96
- ATOM 9 NE1 TRP 5 4.388 1.418 11.515 1.00 13.30 12CA 97
- ATOM 10 CE2 TRP 5 3.588 0.375 11.797 1.00 13.35 12CA 98
- ATOM 11 CE3 TRP 5 3.837 -1.877 12.645 1.00 13.39 12CA 99
- ATOM 12 CZ2 TRP 5 2.216 0.208 11.656 1.00 13.39 12CA 100
- ATOM 13 CZ3 TRP 5 2.465 -2.043 12.504 1.00 13.33 12CA 101
- ATOM 14 CH2 TRP 5 1.654 -1.001 12.009 1.00 13.34 12CA 102
- …….

---

- ABCD 1

- Residue numbering in your PDB file does not match UniProt. What do you do?


- A

- Treat it as a deposition error and renumber by hand.


- B

- Use the SIFTS mapping


- C

- Align the sequences yourself and shift the numbers.


- D

- Ignore it — the offset is usually constant.

---

- ANSWER 1 · B


- Use the SIFTS mapping that PDBe maintains and serves through its API.

- SIFTS is a residue-level mapping between PDB, UniProt, Pfam, InterPro and others, updated with every release.

- What the other three answers mean


- A

- It is not an error: crystallographic numbering follows the construct, not the canonical sequence.


- C

- Works as a stopgap, but it is a manual step that SIFTS does more carefully, including tags and mutations.


- D

- It is not: insertions, missing segments and expression tags change it along the chain.

- Sources: Velankar et al., Nucleic Acids Res 2013 (SIFTS); PDBe REST API /mappings/uniprot/.

---

## mmCIF

- Výrazně popisnější krystalografický slovníkový formát – podobný XML, používá kategorie:
- atom group
  - Categories that describe the properties of atoms.
- audit group
  - Categories that describe dictionary maintenance and identiﬁcation.
- cell group
  - Categories that describe the unit cell.
- chemical group
  - Categories that describe chemical propertiesand nomenclature.
- chem comp group
  - Categories that describe components of chemical structure.
- chem link group
  - Categories that describe links between components of chemical structure.
- citation group
  - Categories that provide bibliographic references.
- computing group
  - Categories that describe the computational details of the experiment.
- compliance group
  - Categories that are included in this dictionary speciﬁcally to comply with previous dictionaries.
- database group
  - Categories that hold references to entries in databases that contain related information.
- diffrn group
  - Categories that describe details of the diffraction experiment.
- entity group
  - Categories that describe chemical entities.
- entry group
  - Categories that pertain to the entire data block.
- exptl group
  - Categories that hold details of the experimental conditions.
- geom group
  - Categories that hold details of molecular and crystal geometry.
- iucr group
  - Categories that are used for manuscript submission and internal processing by the Intl Union of Crystallography.
- pdb group
  - Categories that pertain to the ﬁle-format or data-processing codes used by the Protein Data Bank.

- International Tables for Crystallography Volume G: Definition and exchange of crystallographic data First online edition (2006)
- ISBN: 978-1-4020-3138-0
- doi: 10.1107/97809553602060000107
- http://it.iucr.org/Ga/contents/

---

## 21th Century – “Century of life science data”


![](img/03_databases/s11_img01.webp)
<span class="cite">EMBL-EBI category icon style (CC BY 4.0) combined with lecturer database labels</span>

![](img/03_databases/s11_img02.webp)
<span class="cite">EMBL-EBI small-molecule category icon style (CC BY 4.0) combined with lecturer database labels</span>

![](img/03_databases/s11_img03.webp)
<span class="cite">EMBL-EBI protein structure category icon style (CC BY 4.0) combined with lecturer label</span>

---

- htttp://www.rcsb.org/pdb/

- Databáze – není jich málo…

---

## Protein DataBank (PDB)

<div class="cols">
<div>

- Hlavní a klíčová databáze pro řešení molekulárně biologických otázek
- Protein Databank
  - PDB od roku 1972 Brookhaven National Laboratory (BNL)
  - Jedinečné mezinárodní úložiště makromolekulárních strukturních dat
  - dnes pod Research Collaboratory
  - for Structural Bioinformatics (RCSB)
  - http://www.rcsb.org/

</div>
<div>

![](img/03_databases/protein_dna_2wty_pdbe.png)
<span class="cite">EMBL-EBI PDBe (2WTY, CC BY 4.0)</span>

</div>
</div>

---

![](img/03_databases/s14_img05.webp)
<span class="cite">Official wwPDB partner consortium graphic (wwpdb.org / RCSB / PDBe)</span>

---

## PDB statistics říjen 2011

- Struktury 76814
  - X-ray 67125
  - NMR 9108
  - EM 380
  - Proteiny 71148
  - NA 2312
  - Protein/NA 3331
- zajímavosti, nejvíc struktur:
  - organism-Thermus thermophilus (4751)
  - gene source Homo Sapiens (20127)
  - R 1.5-2.0 A (26000)
  - Software – CNS (25276)
  - EC – 3.2.1.17 Lysozyme (1150)
  - Residues - 100-300 (30000)
  - Journal J.Mol.Biol. (9247)

![](img/03_databases/s15_img06.webp)
<span class="cite">Official RCSB PDB statistics plot (rcsb.org/stats, CC0/CC BY 4.0)</span>

- http://www.pdb.org/pdb/statistics/

![](img/03_databases/s15_img07.webp)
<span class="cite">Official RCSB PDB / wwPDB 2016 milestone news graphic</span>

- 1st Nov 2016

---

- THE ARCHIVE TODAY · 2

- What the archive is made of

- All released entries, cumulative — the stock, not the flow.

- 246 363 entries by the end of 2025, four fifths X-ray — the stock is X-ray, the flow is cryo-EM.

- Sources: RCSB PDB growth statistics (all released structures, 3DEM, NMR), retrieved 7 October 2026.

<!--
The X-ray band is derived as all released entries minus 3DEM and NMR, so it also carries neutron, multiple-method and integrative entries. Cross-check: it gives 200 389 X-ray entries at the end of 2025, against 204 327 reported by RCSB for 21 May 2026 — the two agree to within five months of growth.
-->

---

- THE ARCHIVE TODAY

- Where the growth actually comes from

- Structures released per year, by method — the archive is X-ray built, but it no longer grows that way.


- 204 327

- X-ray diffraction


- 34 316

- 3D electron microscopy


- 14 761

- NMR

- X-ray has been flat near 10 000 entries a year for a decade; cryo-EM went from 119 to 7 233.

- Sources: RCSB PDB growth statistics and wwPDB structures released per year, 7 October 2026; method totals 21 May 2026.

<!--
The X-ray series is derived: all released entries in that year minus 3DEM and NMR. It therefore also contains the few neutron, multiple-method and integrative entries (under 800 in the whole archive), which is invisible at this scale. If you want the exact series, the RCSB growth page for X-ray offers a CSV download.
-->

---

## Growth of PDB

![](img/03_databases/s18_img08.webp)

---

## Hlavní složky RCSB PDB website

![](img/03_databases/rcsb_modern_workflow.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>


- Peter W. Rose, Wolfgang F. Bluhm, et al. The RCSB Protein Data Bank: site functionality and bioinformatics use cases Nature Interaction Database doi:10.1038/pid.2011.1

---

- INSTEAD OF A GUIDED TOUR

- Five things to read on any entry page


- 1

- Method, resolution, R/R-free

- Decides what the structure can be used for — before anything else.


- 2

- Assembly

- What the biological unit is, and how it differs from the asymmetric unit.


- 3

- Ligands and their CCD codes

- Which are biological and which came from the crystallisation drop.


- 4

- The validation report

- Percentiles against the whole archive and against similar resolution.


- 5

- Links out

- UniProt via SIFTS, PDBe-KB for the protein, EMDB for the map — PDBe shows all three.

- Shown on PDBe; RCSB has the same five, arranged differently. The rest you click through after the break.

---

## Quality of data in PDB – why validate?

---


---

## Quality of data in PDB

- Validation of ligands

![](img/03_databases/s23_img10.webp)

---

## not all ligands are equally wrong


![](img/03_databases/s24_img11.webp)

---

- Další strukturní databáze

- MSD: The Macromolecular Structure Database
  - A relational database representation of clean Protein Data Bank (PDB)
- 3DSeq: 3D sequence alignment server
  - Annotation of the alignments between sequence database and the PDB
- FSSP:
  - Based on exhaustive all-against-all 3D structure comparison of protein structures currently in the Protein Data Bank (PDB)
- DALI:
  - Fold Classification based on Structure-Structure Assignments
- 3Dee:
  - Database of protein domain definitions wherein the domains have been clustered on sequence and structural similarity
- NDB: Nucleic Acid Structure Database
  - database of NA structures

---

- **Textbook Chapter (Part I):** Coordinate systems, structural databases (PDB, UniProt, CATH/SCOP), and 3D validation — *Koča, Berka et al., Structural Bioinformatics Tools for Drug Design (SpringerBriefs)*.

- **Textbook Chapter (Part II):** Channel/pocket analysis (MOLE/ChannelsDB), comparison, and practical database exercises — *Koča, Berka et al., SpringerBriefs*.

- **Reference:** Koča J., Svobodová Vařeková R., Pravda L., Berka K., Sehnal D., Geidl S., Otyepka M.: *Structural Bioinformatics Tools for Drug Design*, SpringerBriefs in Biochemistry and Molecular Biology.

---

- THE LANDSCAPE IN 2026

- One archive, several neighbours, one hub


- wwPDB

- The archive itself: PDBe, RCSB PDB and PDBj serve the same entries.


- EMDB

- Cryo-EM maps — the density, not the model built into it.


- PDBe-KB

- One protein, not one experiment — all its structures together.


- AlphaFold DB

- Predicted models with pLDDT and PAE, whole proteomes at a time.


- ESM Atlas

- Language-model predictions; ModelArchive models now also in PDBe-KB.


- 3D-Beacons

- One UniProt query, experimental and predicted models from all of them.

- 3D-Beacons federates PDBe, AlphaFold DB, SWISS-MODEL, PED, SASBDB, Genome3D and PDBe-KB — it is the practical answer to "where do I even look".

- Sources: PDBe 3D-Beacons Network announcement; PDBe-KB news on ModelArchive complexes (EMBL-EBI).

---

- THE EUROPEAN INTERFACE

- PDBe and PDBe-KB — two different units of data


- PDBe · the entry

- Same archive as RCSB and PDBj, different tools around it.


- Mol* viewer

- Shows UniProt numbering — residue numbers you can match to a sequence.


- SIFTS

- Residue-level mapping to UniProt, Pfam and InterPro, kept current.


- PDBe REST API

- Every panel on the page is also an endpoint: summary, ligands, validation.


- PDBe-KB · the protein

- All structures of one protein together: coverage, ligand sites, annotations.


- Superposed structures

- Conformational states grouped, with AlphaFold models loadable beside them.

- Rule of thumb: an entry question goes to PDBe, a protein question goes to PDBe-KB. That distinction is what the lab exercise tests.

- Sources: PDBe documentation; SIFTS (Velankar et al., NAR 2013); PDBe-KB consortium (NAR 2022).

---

## PDBe-KB

---

## PDBe-KB

- Focused on individual proteins
  - UniprotID is key
- Gathers data across individual PDBID and individual resources (e.g. ChannelsDB)

---

- ABCD 3

- Why pull data through the API rather than by clicking, when the result is the same?


- A

- The API data are more accurate.


- B

- Because the query can be repeated, documented and run over hundreds of entries.


- C

- Because web pages do not show everything.


- D

- Because the API has no rate limits.

---

- ANSWER 3 · B


- Because the query can be repeated, documented and run over hundreds of entries.

- Reproducibility first, speed second: every table in the results then has a script that produced it.

- What the other three answers mean


- A

- Same archive, same data.


- C

- They show almost everything — the problem is that the selection is manual and unrepeatable.


- D

- It does; being polite to the server is part of the job.

- Sources: PDBe REST API documentation, www.ebi.ac.uk/pdbe/api/doc/.

---

- APPLET

- Where do I go for this?


- 1 · Ask before you touch anything

- Read out three situations from the routing applet and let the class vote with fingers (six options, so cards will not do). The interesting ones are where the class splits between PDBe and PDBe-KB.


- 2 · Then move the slider

- · Run five or six situation cards, then open the API explorer
- · Show the real response for 1AKE: summary and ligand_monomers
- · Point out the ligand is a three-letter CCD code, not a name
- · Leave the remaining four endpoints as the lab task

- Applet page: tab "Databáze a PDBe" · offline copy: ZS2026-Claude/04-applets/STBI-applets.html

---

- https://www.alphafold.ebi.ac.uk/

- 34

![](img/03_databases/s34_img15.png)
<span class="cite">Official AlphaFold DB / EMBL-EBI website screenshot (CC BY 4.0)</span>

![](img/03_databases/s34_img16.png)

---

- 35

![](img/03_databases/s35_img17.png)
<span class="cite">Official AlphaFold DB / EMBL-EBI web screenshot (CC BY 4.0)</span>

- Complete structures of 20 model organisms

![](img/03_databases/s35_img18.png)

---

- 36

![](img/03_databases/s36_img19.png)
<span class="cite">Official AlphaFold DB / EMBL-EBI web screenshot (CC BY 4.0)</span>

![](img/03_databases/s36_img20.png)

---

- 37

![](img/03_databases/s37_img21.png)
<span class="cite">Official AlphaFold DB / EMBL-EBI web plot (CC BY 4.0)</span>

- Alphafold tells you where is it right!

![](img/03_databases/s37_img22.png)

---

- 38

![](img/03_databases/human_proteome_plddt_plot.png)
<span class="cite">Replotted from Tunyasuvunakool et al., Nature 2021 (CC BY 4.0)</span>

- How good are the predictions of human proteins?

- pLDDT - per-residue estimate of its confidence on a scale from 0 - 100
- model’s predicted score on the lDDT-Cα metric (local superposition-free score for comparing protein structures and models using distance difference tests).

![](img/03_databases/s38_img24.png)

---

## Děkuji za pozornost

---

- GROUP WORK AT THE BOARD

- Four groups, four questions from the database exercise

- Each group answers one question from the exercise on the board, and has to say which resource it used and why that one.


- 1

- 2HI4 — what does PDBe add over RCSB?


- 2

- Zeatin — how many structures contain it?


- 3

- 1stm — what is the quaternary structure?


- 4

- EMDB — which virus structure has the best resolution?

- Same questions as in the computer exercise — at the board they have to justify the route, not just the answer.

---

- SECOND 45 MINUTES

- Now try it — everyone on their own screen


- 1

- Routing cards together, 10 min

- Six situations on screen; vote first, then I click. Pointing, not typing.


- 2

- Query 1 — 2HI4 in RCSB and in PDBe, 8 min

- Name one thing each interface gives you that the other does not.


- 3

- Query 2 — CYP3A4 in PDBe-KB, 8 min

- How many structures, what do they cover, which ligands are real?


- 4

- Query 3 — the same protein in AlphaFold DB, 8 min

- What is in the model that is not in the crystal — and the other way round?


- 5

- Compare routes, 8 min

- Two pairs show how they got there. The route is the answer.

- This is a warm-up, not the lab: nothing is submitted today. The full exercise, including the API part, is next week.

---

- EXIT TICKET

- Which resource answers: "show me every binding site of cytochrome P450 3A4 across all its structures"?

- That is question 6 of next week's lab — bring your answer and the route you took to it.

- Before the lab: install Python with the requests package (or say so now and we will pair you up), and open 2HI4 once in both RCSB and PDBe.

---

- NEXT WEEK · COMPUTER LAB

- Lab 1 · Structural databases, from clicking to scripting

- Two sessions in the computer room. Everything you need you have seen today — the lab is where you use it on real entries.


- A

- One entry, two interfaces

- 2HI4 in RCSB vs PDBe · zeatin · neighbours of 3T4T · assembly of 1stm · EMDB


- B

- One protein, many structures

- CYP3A4 in PDBe-KB · the same protein in AlphaFold DB and ESM Atlas · CATH vs SCOP


- C

- The same answers without clicking

- PDBe REST API on 1AKE · then your own script over a whole protein


- Bring: a browser, and Python with the requests package for part C.

- Submit: a two-page answer sheet and the script · weights 30 / 25 / 30 / 15.

- Assignment: ZS2026-Claude/02-lab-assignments/STBI-LAB1-databases-and-API.docx

---

## Structural Diversity - Constantly Increasing!

![](img/03_databases/s44_img25.webp)
<span class="cite">RCSB PDB-101 'Molecular Machinery: A Tour of the Protein Data Bank' poster (CC BY 4.0)</span>

- Interferon

- Copyright OpenHelix. No use or reproduction without express written consent

- 44

- Glucagon

![](img/03_databases/s44_img26.webp)
<span class="cite">RCSB PDB-101 'Molecular Machinery: A Tour of the Protein Data Bank' poster (CC BY 4.0)</span>

- Insulin

- Many Enzymes

![](img/03_databases/s44_img27.webp)
<span class="cite">RCSB PDB-101 'Molecular Machinery: A Tour of the Protein Data Bank' poster (CC BY 4.0)</span>

- Channels

![](img/03_databases/s44_img28.webp)
<span class="cite">RCSB PDB-101 'Molecular Machinery: A Tour of the Protein Data Bank' poster (CC BY 4.0)</span>

- http://www.rcsb.org/pdb/static.do?p=education_discussion/educational_resources/index.html

- “Molecular Machinery: A Tour of the Protein Data Bank”

- Complexes

<!--
Shown here is part of the “Molecular Machinery: A Tour of the Protein Data Bank” poster that you can find in the Educational Resources section of RCSB PDB. It so nicely highlights PDB’s tremendous structural diversity. Although it is called the Protein Data Bank, the PDB holds structures of many macromolecules, including nucleic acids. This screenshot shows some representative structures of glucagon, interferon and insulin, but PDB also contains structures of many enzymes, channels and complexes. Some of these macromolecules are very complicated, but you are provided with all the details you need to understand them.

These structures have been obtained through a number of experimental techniques, including X-ray crystallography, Nuclear Magnetic Resonance (or NMR), and electron microscopy. These methods yield three-dimensional information to give us detailed pictures. In this tutorial, we shall focus on how to access protein structures that have been resolved using X-ray crystallography or NMR, but remember there are others-like those solved with electron microscopy-which you can explore on your own.
-->

---

## An Example of a Structure Summary Page

![](img/03_databases/rcsb_2ara_summary_2026.webp)
<span class="cite">RCSB PDB structure summary 2ARA (rcsb.org, CC0)</span>

- Copyright OpenHelix. No use or reproduction without express written consent

- 45


![](img/03_databases/arabinose_binding_2ara_pdbe.png)
<span class="cite">EMBL-EBI PDBe (2ARA, CC BY 4.0)</span>


- β-strands


- α-helices

- Biological Assembly – 2 asymmetric units

- sugar-binding
- domains


- loops

- Explore
- next


<!--
Here is an example of a structure summary page – and we will later go through this with you step by step, beginning with how to get to this result from the homepage, through how to download the structure. 

The protein described in this entry page looks like this. Here we are looking at the biological assembly which is composed of two asymmetric units in this protein, but that will not always be the case. We will teach you more about the differences between the biological assemblies and asymmetric units soon. Note that you can see all of the so-called “secondary structure” elements found in this protein, such as alpha helices forming the dimerization domain, beta strands, and loops. For the sake of this tutorial, we shall not go into the functions of the proteins we look at, but in case you are curious, this is a bacterial protein called AraC which is involved in transcription regulation. The beta barrel-shape of this structure binds to an L-ARABINOSE sugar which allows the protein to bind to DNA and work properly. We’ll see the sugar bound to this protein later on when we look at PDB entry 2arc. These are the types of molecular details RCSB PDB can help you to uncover about your molecule of choice. And the goal of this tutorial is to teach you the most efficient way to find the information you want in RCSB PDB. 

Let’s go back to the lefthand menu and continue to explore a couple more of the important background links you find here. First we will select the News & Publications link.
-->

---

## Základní vyhledávání

<div class="cols">
<div>

- Peter W. Rose, Wolfgang F. Bluhm, et al. The RCSB Protein Data Bank: site functionality and bioinformatics use cases Nature Interaction Database doi:10.1038/pid.2011.1

- top navigation bar
- PDB ID (e.g., 4HHB)
- full-text search
- Výběr z
  - “Author”
  - “Makromolecule”
  - “Sequence”
  - “Ligand”

</div>
<div>

![](img/03_databases/rcsb_homepage_search_2026.webp)
<span class="cite">RCSB PDB homepage & search bar (rcsb.org, CC0)</span>

</div>
</div>

---

## Results Browser

<div class="cols">
<div>

- Nahoře:
  - unreleased entries,
  - citations, ligands
  - web pages.
- Rafinace vyhledávání
  - výběry dle typů
  - faceted browsing
  - advanced search
- Pracovní menu
  - file downloads,
  - tabular reports
  - sort
- List PDB IDs
  - (e.g., 2X51),
  - structure titles
  - thumbnail images

- Peter W. Rose, Wolfgang F. Bluhm, et al. The RCSB Protein Data Bank: site functionality and bioinformatics use cases Nature Interaction Database doi:10.1038/pid.2011.1

</div>
<div>

![](img/03_databases/rcsb_search_results_2026.webp)
<span class="cite">RCSB PDB query & results interface (rcsb.org, CC0)</span>

</div>
</div>

---

## Refine search

- Faceted refinement filters on `rcsb.org`: Experimental Method, Resolution, Polymer Entity Type, Source Organism, Release Date.

- zpřesnění výběrových kritérií

- Peter W. Rose, Wolfgang F. Bluhm, et al. The RCSB Protein Data Bank: site functionality and bioinformatics use cases Nature Interaction Database doi:10.1038/pid.2011.1

---

## Structure Summary

<div class="cols">
<div>

- Tabs – další odkazy na:
  - Sequence (+ secondary-structure annotations);
  - Annotations (external data from SCOP, CATH, GO, Pfam, Structural Biology Knowledgebase);
  - Seq. Similarity (sequence clusters);
  - 3D Similarity (entries with similar 3D structures);
  - Literature (primary citation and related articles);
  - Biol. & Chem. (biological and chemical details);
  - Methods (experimental details on the structure determination method);
  - Geometry (bond lengths and angles, Ramachandran plot);
  - Links (hyperlinks to external resources with data related to the specific PDB entry).

</div>
<div>

![](img/03_databases/rcsb_2cpk_summary_2026.webp)
<span class="cite">RCSB PDB structure summary 2CPK (rcsb.org, CC0)</span>

</div>
</div>

---

## Advanced search

<div class="cols">
<div>

- Vyhledávání dle:
  - text search
  - structure type
  - sequence motifs
  - ligand
  - biologická data
  - (EC, TC, GO)
  - experimentální metoda
  - publikace
- Result count
- Kombinování kritérií

</div>
<div>

![](img/03_databases/rcsb_advanced_search_2026.webp)
<span class="cite">RCSB PDB Advanced Search builder (rcsb.org, CC0)</span>

</div>
</div>

---

## Report

- Tabulka s výsledky

- **Display Files / Download / Data API:** export structure coordinates (`mmCIF`, `PDB`, `BinaryCIF`), experimental data, and tabular CSV reports directly from the entry bar.

- **Tabular & API Reports:** reproducible JSON/GraphQL queries replace manual tabular exports (`data.rcsb.org` / `ebi.ac.uk/pdbe/api`).

- Peter W. Rose, Wolfgang F. Bluhm, et al. The RCSB Protein Data Bank: site functionality and bioinformatics use cases Nature Interaction Database doi:10.1038/pid.2011.1

---

## myPDB


- Peter W. Rose, Wolfgang F. Bluhm, et al. The RCSB Protein Data Bank: site functionality and bioinformatics use cases Nature Interaction Database doi:10.1038/pid.2011.1

- **Saved Queries & History:** reproducible query URLs and REST/GraphQL JSON definitions can be versioned and re-executed anytime.

---

## Basic Entry Information & Access to More

![](img/03_databases/rcsb_2wty_summary_2026.webp)
<span class="cite">RCSB PDB structure summary 2WTY (rcsb.org, CC0)</span>

- Copyright OpenHelix. No use or reproduction without express written consent

- 53


- Authors, Release Date,
- Classification, Experiment, Compound & Citation

- Click ID, structure, or title to access structure summary page


- **Polymer & Nucleic Acid Entities (`2WTY`):** Transcription factor MafB homodimer bound to double-stranded DNA (Macromolecules & Small Molecules sections on `rcsb.org/structure/2WTY`).


- Display full polymer or ligand details for this entry or all results


![](img/03_databases/mafb_dna_2wty_pdbe.png)
<span class="cite">EMBL-EBI PDBe (2WTY, CC BY 4.0)</span>

- Mouse over thumbnail

<!--
The query results browser provides Authors, Release Date, Classification, Experiment, Compound and Citation information for each entry. If you click on an author name, a list opens with of all PDB structures they have submitted. This is followed by the Release Date. A wider functional classification follows, in this case transcription, and then the Experiment. Here we see that this experiment was X-ray diffraction, and the resolution achieved was 2.9 Angstroms. The lower the Angstroms, the better and more detailed the structure. Structures with higher resolution values are considered to be “low resolution”, meaning less precise.

Next is a summary of compounds found in this entry. The options next to the compounds let you display full polymer or ligand details for this entry, or for all of your results. Here I have opened the polymer details. There are three polymers in this structure. The annotation in this section will vary--as you might expect--depending on the availability of pertinent information, so it is worth paying close attention to. You may see EC numbers if the structure is an enzyme, whether or not a mutation is present (as we do here for polymer one), if a catalytic domain is contained within the polymer, and many more important structural details. If a citation is available it will be listed in the following section.

Below the PDB ID is a thumbnail image of this structure. If you mouse over it you can see it enlarged. 

If you wish to view this result in more detail, you can click on the PDB ID, structure or title to access the structure summary page of the entry you are interested in. Structure summary pages will be the focus of the next section.
-->

---

## Structure Summary Page

![](img/03_databases/rcsb_2arc_summary_2026.webp)
<span class="cite">RCSB PDB structure summary 2ARC (rcsb.org, CC0)</span>

- Copyright OpenHelix. No use or reproduction without express written consent

- 54

- Primary Citation

- One for every structure
- Organized similarly
- It provides access to a wealth of data
- Customizable with a widget framework
- Re-arranged sections in red
- Use Reset Layout to return to default

- Molecular Description

- Source

- Ligand Component

- Experiment Details

- Deposition Summary

- Images & Viewing Options

- Menus

- Related Entries


- 2arc

- Enter 2arc

- External Data
- (orange)

- MyPDB

- **Key Summary Sections:** Biological Assembly vs. Asymmetric Unit, Experimental Data Snapshot, and wwPDB Validation Percentile Sliders (`Rfree`, `Clashscore`, `Ramachandran`, `Sidechain`, `RSRZ`).

- Primary Citation

- Molecular Description

- Source

- Ligand Component

- Experiment Details

- Deposition Summary

- Images & Viewing Options

- Report tabs
- Title & ID

- Menus

- Related Entries

- External Data
- (orange)

- MyPDB

- Reset Layout

<!--
For this section we will use the E. coli AraC page for our example of a typical page.  Perform a quick search for 2ARC and view the summary page shown.

Each of the structures in the PDB has a structure summary page organized like this one. This, if you like, is the homepage of this structure, with a wealth of data available within it. We will go over each section in the upcoming slides, but first let me provide a brief overview of the organization. Starting at the top there are report tabs taking you to detailed reports on a variety of subjects, followed by the title and ID. To the right are options for downloading and more. Then you find citation information, molecular descriptions, images and different interactive viewing options, source data, MyPDB, related PDB entries, a deposition summary, a ligand chemical component section (if the structure you are viewing contains a ligand), experimental details, and  data from external sources (denoted by orange), such as ligand and domain annotations, and Structural Biology Knowledgebase data. 

To the left you will always have access to the RCSB PDB navigation menus that we have previously examined. Not only are these left navigation menus, customizable as we have seen previously, but the structure summary page is as well.  Individual sections on the structure summary page can be hidden or re-arranged by either selecting the hide buttons or dragging on the arrows you find in the blue navigation areas. Here is an example. The sections I re-arranged are shown in red. It is certainly easy to imagine how valuable this can be – simply put the information you need the most in the position you find to be the most convenient. 

Cookies are used to store your preferences and they will remain for any structure summary page you select, until you click on “Reset Layout” at the bottom of the page.
-->

---

## Sequence Report

<div class="cols">
<div>

- Copyright OpenHelix. No use or reproduction without express written consent

- 55


- Results
- Tabs


- Graphic of secondary structures
- Choose domain assignments or annotations from dropdown menu
- Specify how you want to view graphic


- **1D Feature Tracks:** `SCOP`, `CATH`, `Pfam`, `InterPro`, `DSSP`, and UniProt residue mapping via SIFTS.

- **Interactive 3D Viewer:** Mol* (`molstar.org`) replaces legacy Jmol applets for fast WebGL inspection directly inside RCSB PDB and PDBe.

- Select more
- annotations

- Set viewing preferences

- References below

</div>
<div>

![](img/03_databases/rcsb_2arc_sequence_2026.webp)
<span class="cite">RCSB PDB Sequence / 1D–3D alignment view 2ARC (rcsb.org, CC0)</span>

</div>
</div>

<!--
Here are the tabs that are across the top of the structure summary page that allow you to access more specific results. We have been previously examining the summary, but now are looking at the first of the detailed report tabs, the Sequence and Structure Details section. This section does a lot more than simply give you the sequence of the protein.  It has a beautiful graphic showing you where the secondary structures are with respect to the sequence, and you can also utilize this “More annotations” menu to choose domain assignments or secondary structure annotations.

At the bottom of the page there is a preferences section that allows you to specify how you would like to view the graphic in terms of three dimensional and page parameters. Once you have made your selections you simply click on “Submit” and the sequence will be shown according to your preferences. You will also find references in the lower section that is not shown in this cropped screenshot.
-->

---

## Annotations Report

<div class="cols">
<div>

- Copyright OpenHelix. No use or reproduction without express written consent

- 56


- Database links

- CATH

- SCOP

- PFAM


- Customize

- SBKB


- **Browse Annotations:** navigate directly from an entry to `CATH`, `SCOP2`, `EC`, and `GO` functional/structural trees on `rcsb.org`.

</div>
<div>

![](img/03_databases/rcsb_2arc_annotations_2026.webp)
<span class="cite">RCSB PDB Annotations tab 2ARC (rcsb.org, CC0)</span>

</div>
</div>


<!--
The next tab takes you to the Annotations section. The sections present the SCOP, CATH and PFAM classifications, and Structural Biology Knowledgebase data for the AraC structure, similarly to what we saw on the structure summary page in the external resources section. 

After the titles there are links to all of the databases. The top of this page also provides the same options we have seen before to display, download and share this page. All of the report pages offer these options in the same upper right hand corner.

The data on this page are highlighted in orange to indicate that these are data from other sources, as we have also seen previously. The links in blue can be used to conduct an RCSB PDB search using those keywords, and take you to a query results page containing the structures that correspond to that keyword phrase. In effect, this gives you the structural homologs of this protein. Here is what you would see if you clicked on the jelly rolls topology link in the CATH classification section. There are many structures for you to explore.

This is another page that can be customized using the arrows or Hide buttons. Not all data pages have this feature, but if they are present, then you can customize that particular page.
-->

---

## Sequence Similarity Report

- **Sequence Clusters:** group homologous PDB chains at 30%–100% sequence identity to detect redundancy and conformational states.


- **Representative Selection:** filter redundant crystal structures by resolution and validation quality within each cluster.

- Copyright OpenHelix. No use or reproduction without express written consent

- 57


- **Handling PDB Redundancy:** cluster chains before statistical or ML benchmarking so over-represented proteins do not bias results.


<!--
Next is the Sequence Similarity page, which provides clusters (or groups) of structures at different levels of sequence similarity. This page allows you easy access to related structures by simply browsing through the clusters at different similarity thresholds.

The clusters are based on a weekly BLAST analysis of all proteins with more than 20 amino acids in the PDB. Many PDB entries contain several chains, so the sequence similarity is defined on a chain-by-chain basis, with the results returned for the entire structure. Detailed documentation is available here. This shows some of the current statistics on redundancy you find when following the documentation link. There is also much more information here if you need it. Below you find the sequence clusters, including the similarity cutoffs, ranks, the number of chains in the cluster and the cluster number. Here is an example of the details for the 95% similarity cluster. Much more information is available that you can pursue in many directions.
-->

---

- **Macromolecules & Ligands (`2ARC`):** inspects stoichiometry (`Homo 2-mer - A2`), polymer length, UniProt links, and bound small-molecule ligands (`ARA`).


- **Gene & Functional Cross-References:** direct links from PDB entities to `UniProtKB`, `NCBI Gene`, and `Gene Ontology (GO)`.

- Copyright OpenHelix. No use or reproduction without express written consent

- 58

- Biology & Chemistry Report


- Help

- Help

- *Note on organism names:* Scientific binomial names (*Escherichia coli*, *Homo sapiens*, *Saccharomyces cerevisiae*) standardize taxonomy search across wwPDB.

- Help

- Mouse over for details


<!--
The Biology and Chemistry tab provides information about protein and nucleic acid chains, and ligands in a structure. 

Here in the lower section of this page, under the Gene Details section, is the name of the organism from which this protein is found, and other molecular biology experimental details. You can always get help with the terminology used by mousing over many of the terms to read a definition. And of course you see the question marks indicating that help is only a click away.
-->

---

## Methods Report

<div class="cols">
<div>

- Copyright OpenHelix. No use or reproduction without express written consent

- 59


- Precise experimental details
- Organized similarly
- Mouse over to read definitions
- Sections depend on methodology

- *Space group notation (Hermann–Mauguin):* specifies crystal lattice centering and symmetry elements (e.g., `P 21 21 21` = primitive orthorhombic with three 2₁ screw axes).

</div>
<div>

![](img/03_databases/rcsb_2arc_experiment_2026.webp)
<span class="cite">RCSB PDB Experiment tab 2ARC (rcsb.org, CC0)</span>

</div>
</div>


<!--
In the Materials and Methods section are details of the experiments that were conducted. Here I have only shown the top part of this webpage as an example, but it is organized similarly to the other results page we have just seen. And you also have similar options-for example you can mouse over terms to see detailed definitions. 

The top section reviews the crystallization conditions and methods, information about the crystal, and diffraction details. Further down on this page you can find sections of refinement, and software and computing. Of course what you find on this page will depend on what structure you are looking at. Structures solved by NMR will have information pertaining to that type of experiment.
-->

---

## Educational Resources

![](img/03_databases/rcsb_home_banner_2026.webp)
<span class="cite">RCSB PDB homepage (rcsb.org, CC0)</span>

- www.pdb.org

- Copyright OpenHelix. No use or reproduction without express written consent

- 60


- Click on
- Molecule of the Month

![](img/03_databases/rcsb_pdb101_portal_2026.webp)
<span class="cite">RCSB PDB-101 Guide to Understanding PDB Data (CC BY 4.0)</span>


- **Learning Resources (`pdb101.rcsb.org`):** guides to coordinates, validation reports, resolution, and assembly concepts (CC BY 4.0).


<!--
Let’s now return to the homepage to take a quick look at educational resources available from the RCSB PDB. 

The “Understanding PDB Data” link will take you to an extensive page of information topics, as you can see here. The table of contents shows the subjects covered. It is a beautifully illustrated and clearly written document that provides information helpful to both beginners and advanced researchers. 

Selecting the Educational Resources link brings you to a large page highlighting a variety of resources including a Kiosk Viewer that displays animations of PDB structures, Posters, tutorials, details about molecular animation, classroom activities and lessons, upcoming events and more.

Next we will take a look at the Molecule of the Month feature by clicking here.
-->

---

## Molecule of the Month

<div class="cols">
<div>

- Copyright OpenHelix. No use or reproduction without express written consent

- 61


- View by Title, Date or Category

- Click on

- **Protein Synthesis & Machinery:** ribosomes, tRNA synthetases, and chaperones illustrated by David S. Goodsell (`pdb101.rcsb.org/motm`, CC BY 4.0).

- **Transcription & Regulation:** transcription factors, RNA polymerases, and chromatin complexes (`pdb101.rcsb.org/motm`, CC BY 4.0).


- **Example MotM Feature:** *Oct and Sox Transcription Factors* (`pdb101.rcsb.org/motm/123`, CC BY 4.0) linking structure to stem-cell pluripotency.

</div>
<div>

![](img/03_databases/rcsb_motm_categories_2026.webp)
<span class="cite">RCSB PDB-101 Molecule of the Month (CC BY 4.0)</span>

</div>
</div>

<!--
The Molecule of the Month resource uses text, images and interactive Jmol displays to teach users about many different types of structures and their biological significance. 

Molecules are grouped into the broad categories seen here. Alternatively, if you want to access a list view of the archive by titles, dates or categories, then click here. Clicking on any of the category icons on this page will bring up a list of subcategories to choose from. You can click to learn more about any of the molecules within these subcategories. In addition, moving your mouse over any molecule will provide more information about it.
-->

---

## A Protein Information Goldmine

![](img/03_databases/rcsb_2arc_exercise_summary_2026.webp)
<span class="cite">RCSB PDB structure summary 2ARC (rcsb.org, CC0)</span>

- Copyright OpenHelix. No use or reproduction without express written consent

- 62


- Structure Summary pages provide detailed results


![](img/03_databases/rcsb_2arc_exercise_seq_2026.webp)
<span class="cite">RCSB PDB Sequence view 2ARC (rcsb.org, CC0)</span>

![](img/03_databases/mtan_2arc_pdbe.png)
<span class="cite">EMBL-EBI PDBe (2ARC, CC BY 4.0)</span>


- Easy ways to visualize & manipulate structures

<!--
The structure summary page is the homepage for each structure in RCSB PDB. It contains an extensive amount of information, and also gives you access to many other detailed results pages. You find information on sequence details, methodology and many other features of the structure, as well. 

RCSB PDB also provides you with many tools to view and manipulate the structures you want to learn more about. You can examine the biological assemblies, as well as the asymmetric units, with many different viewers. Here’s an image of AraC. So, at the click of a mouse, you can access vast amounts of information about the structure you are interested in.

Thank you for taking the time to view this tutorial!
-->
