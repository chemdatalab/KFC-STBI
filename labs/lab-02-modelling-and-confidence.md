# Lab 2 · Modelling a Structure, and Knowing What the Model Is Worth

*Homology modelling, AlphaFold and a language model on one sequence — then the confidence measures that decide what may be claimed.*

| Time | Prerequisites | Submit |
| --- | --- | --- |
| 2 × 90 min | Browser, PyMOL | Report (2 pages) + 3 figures |

---

## A · Build the models

1. Take your assigned protein and prepare its sequence in FASTA. Note the length and any tags or disordered termini.
2. Build a homology model in [SWISS-MODEL](https://swissmodel.expasy.org/). Record the template, its sequence identity, coverage, and the GMQE / QMEANDisCo scores.
3. Get the [AlphaFold DB](https://alphafold.ebi.ac.uk/) model for the same UniProt accession (or run ColabFold if it is absent). Save the PAE file as well.
4. Run ESMFold ([ESM Atlas](https://esmatlas.com/)) on the same sequence. It uses no MSA — note how long it takes compared with the others.

---

## B · Compare them against each other and against experiment

Example PyMOL workflow (adapt filenames and PDB IDs to your target protein):

```python
fetch 1ake 4ake, async=0
remove solvent
remove not polymer
create closed, 1ake and chain A
create open, 4ake and chain A
delete 1ake 4ake
load AF-model.pdb, af          # model downloaded from AlphaFold DB
align af, closed               # sequence-based, with outlier rejection
align af, closed, cycles=0     # no rejection — report both numbers
super af, open                 # structure-based
spectrum b, red_yellow_green, af and name CA, 50, 100   # pLDDT sits in the B-factor column
show cartoon
orient af
```

5. Superpose every model onto the experimental structure and report RMSD together with the residue set you fitted on. Do it once with `align` and once with `align, cycles=0`.
6. Compute TM-score for the same pairs ([TM-align](https://zhanggroup.org/TM-align/) or [US-align](https://zhanggroup.org/US-align/)). Where do RMSD and TM-score tell different stories?
7. Colour the AlphaFold model by pLDDT and mark every stretch below 70. What is in that place in the experimental structure?
8. Read the PAE map. Which relative positions in the model are supported, and which are not?

*Key distinction:* **pLDDT** is local confidence; **PAE** is confidence in relative position. A model can be excellent at one and worthless at the other — say which one your claim depends on.

---

## C · What the model may be used for

9. Write three statements about your protein that follow from the model, and three that must not be drawn from it.
10. Decide whether you would use this model as a docking target, and justify the decision with numbers, not adjectives.

---

## What you submit

- Table of models: method, template or MSA depth, run time, RMSD (with the fitted set), TM-score, mean pLDDT.
- Three figures: superposition, model coloured by pLDDT, PAE map with the blocks marked.
- Six statements from part C, each with one sentence of justification.

## Assessment

| Criterion | Weight |
| --- | --- |
| Models built correctly and parameters recorded | 20 % |
| Superposition and RMSD reported with the residue set | 25 % |
| pLDDT and PAE interpreted without confusing them | 30 % |
| Statements the model cannot support | 25 % |
