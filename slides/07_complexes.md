---
marp: true
theme: upol-16x9
lang: en
paginate: true
math: katex
---

<!-- _class: lead -->

# 07 · Protein Complexes & Interaction Prediction

KFC/STBI · Structural Bioinformatics · ZS 2026  
GLP-1 analogues · HADDOCK → AF2-Multimer → AF3 / Boltz (`ipTM` vs. `ipSAE` & `DockQ`) · BindCraft  
Karel Berka · UP Olomouc · Interactive deck: [07_STBI_complexes_ZS2026.html](../applets/07_STBI_complexes_ZS2026.html)

---

## Biology runs on interfaces, not monomers

*1 · Why Complexes Matter — Small-molecule docking belongs to KFC-DD; STBI covers macromolecular complexes*

- **Key shift:** proteins act in assemblies — function, specificity and drug action live at the interface.

### Biophysics of protein–protein interfaces

- **Large & flat:** 1,200–2,000 Å² buried area (vs. 300–600 Å² small-molecule pockets).
- **Hotspots drive ΔG:** conserved Trp, Tyr, Arg & Asp/Glu pairs carry affinity.
- **Dynamic adaptation:** loops & side chains rearrange upon binding.
- **Why KFC-DD docking fails:** rigid grids cannot model huge interfaces or cofolding.

---

## Three drug frontiers built on complexes

*1 · Why Complexes Matter — Each frontier requires modelling two or more macromolecular partners together*

1. **Signalling & GPCR peptide drugs** — Incretin analogues (semaglutide, tirzepatide) bridge two receptor domains to trigger G-protein signalling.
2. **Antibodies, nanobodies & TCRs** — Flexible CDR loops recognize surface epitopes — zero paired MSA across host and pathogen.
3. **Molecular glues & PROTACs** — Small molecules induce *de novo* ternary interfaces (target–glue–E3 ligase) for targeted degradation.

---

## GLP-1 analogues: engineering a complex

*2 · Therapeutic Case Study — Zhang et al., Cell Rep 2021 (PDB `7KI0`: semaglutide); Sun et al., PNAS 2022 (PDB `7RGP`: tirzepatide)*

<div class="cols-wide">
<div>

Interactive 6-scene **MolViewSpec** 3D story (`6LN2`, `6X18`, `7KI0`, `7FIM`, `6XOX`): [Open interactive GLP-1 story](../applets/07_STBI_complexes_ZS2026.html)

- **Two-domain switch:** C-term anchors ECD; N-term enters 7TM core → TM6 opens for Gs → cAMP (PDB `7KI0`, `7RGP`).
- **Semaglutide (`7KI0`):** `Aib8` stops DPP-4 proteolysis; `C18` fatty acid tether at `Lys26` binds serum albumin ($t_{1/2} \approx 1\text{ week}$).
- **Tirzepatide (`7RGP`):** interface edits tune dual/triple agonism (GLP-1R + GIPR).

</div>
<div>

![h:410](img/07_complexes/glp1_receptor_switch.svg)

</div>
</div>

---

## HADDOCK: integrative modelling of complexes

*3 · Data-Driven Complex Docking — Dominguez et al., JACS 2003; Honorato et al., Nature Protocols 2024 (19:3219–3241)*

1. **`it0` (Rigid + AIRs):** Minimizes 6D poses using NMR, mutagenesis, or XL-MS restraints.
2. **`it1` (Semi-flexible):** Relaxes interface side chains, then backbone, in torsion space.
3. **`water` (Solvent polish):** Explicit-water MD, HADDOCK score, and cluster ranking.

- **Strengths:** uses real experimental restraints; supports antibodies, PTMs, DNA/RNA & glycans.
- **Limits:** needs starting structures; cannot fold IDRs or large domain shifts.

---

## From AF2-Multimer to all-atom AF3 / Boltz

*4 · Deep-Learning Cofolding — Evans et al., 2021; Abramson et al., Nature 2024; Wohlwend et al., 2024*

- **AF2-Multimer (2021)**
  - Sequences only: paired + unpaired MSAs.
  - Joint folding: Evoformer + IPA cofolding.
  - Outputs: `pLDDT`, `pTM`, `ipTM` & `PAE`.
- **AF3 / Boltz (2024–25)**
  - All-atom diffusion: Pairformer + heavy atoms.
  - Universal input: peptides, ligands, DNA/RNA.
  - Open weights: Boltz-1/2 & Chai-1 run locally.

**Where cofolding fails:** unpaired MSAs (antibodies, viral), wrong stoichiometry, and hallucinated interfaces → *always audit PAE*.

---

## Scoring without a reference: ipTM vs. ipSAE

*5 · Quality Metrics (No Reference) — Dunbrack lab, bioRxiv 2025 (`ipSAE`); always report `ipSAE` with its PAE cutoff*

- **`ipTM` (interface predicted TM-score):** Averages over *all* inter-chain residue pairs. Disordered tails add high-PAE noise and pull `ipTM` down even when the interface is accurate.
- **`ipSAE` (Dunbrack 2025) + `pDockQ` / `LIS`:** Averages *only* over residue pairs with $\text{PAE} < \text{cutoff}$ (e.g. 10 Å or 15 Å). Ignores unrelated IDRs — **always state the cutoff!**
- Interactive check in [`STBI-applets.html`](../applets/STBI-applets.html) (*Hodnocení komplexů*): move the disorder slider to watch `ipTM` drop while `ipSAE` holds.

---

## Scoring against a crystal structure: DockQ

*5 · Quality Metrics (With Reference) — Basu & Wallner, PLOS ONE 2016; Mirabello & Wallner, Bioinformatics 2024 (`DockQ` v2)*

- **`Fnat`:** Fraction of native interface contacts recovered in the model.
- **`iRMSD`:** Backbone RMSD of interface residues (within 10 Å).
- **`LRMSD`:** Ligand shift after superposing the receptor chain only.

**CAPRI quality thresholds (`DockQ` $\in [0, 1]$):**  
`< 0.23` incorrect · `≥ 0.23` acceptable · `≥ 0.49` medium · `≥ 0.80` high  
*Always report `Fnat`, `iRMSD` & `LRMSD` separately — never `DockQ` alone.*

---

## BindCraft: one-shot design of protein binders

*6 · De Novo Interface Design — Pacesa et al., Nature 2025, 646(8084):483–492 (`doi:10.1038/s41586-025-09429-6`)*

1. **Target:** 3D target + chosen hotspots.
2. **AF2 backprop:** Hallucinate binder backbone + contacts.
3. **MPNN:** SolubleMPNN sequence design.
4. **QC filter:** AF2 + PyRosetta `ipTM` / $\Delta G$.

- 10–100% experimental hit rates testing only ~10–100 designs per target.
- Filters rely on AF2 interface confidence (`ipTM` / `PAE`) — *check them critically!*

---

## Which method for which complex problem?

*7 · Choosing the Right Tool — Predict with cofolding, constrain with HADDOCK, audit with PAE/ipSAE, design with BindCraft*

| Method | Best for | Watch out for |
| --- | --- | --- |
| `HADDOCK2.4` | Restraints (NMR/XL-MS), Ab–Ag, PTMs | Needs 3D models; no big fold shift |
| `AF2-Multimer` | Natural PPIs with paired MSAs | Fails on unpaired MSAs (Ab, viral) |
| `AF3 / Boltz` | Peptides (GLP-1), ligands, DNA/RNA | Hallucinations — check PAE/`ipSAE` |
| `BindCraft` | *De novo* nanomolar protein binders | Compute-heavy; verify in wet lab |

---

## Complexes Lab (60 min): 1BRS barnase–barstar

*8 · Practical Session — Guide: [`lab-03-complexes-ipsae-dockq.md`](../labs/lab-03-complexes-ipsae-dockq.md) · [`1BRS_complex_sequences.fasta`](../labs/complexes-data/1BRS_complex_sequences.fasta)*

- **0–8 min · Start predictions first:** Pairs submit native `1BRS` (`A + D`) & `+70 aa` IDR tail on AF3 / Boltz.
- **8–23 min · PyMOL reference `1BRS`:** Extract chains `A + D` (why?), compute BSA & charged interface.
- **23–45 min · Applet & `ipsae.py`:** Compare `ipTM` vs. `ipSAE` (`10 Å` & `15 Å` cutoffs), `pDockQ` & `LIS`.
- **45–60 min · `DockQ` & superposition:** Decompose `Fnat`, `iRMSD`, `LRMSD`; align on barnase alone.
