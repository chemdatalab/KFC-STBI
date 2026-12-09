# Lab 3 (60 min) · Complexes: Prediction, ipSAE and DockQ

*Predict a protein–protein interface, test what disordered tails do to ipTM vs. ipSAE, and score against the crystal structure.*

*(Note: Small-molecule ligand docking is covered in KFC/DD; in KFC/STBI practicals we focus on biomolecular complexes.)*

| Time | Prerequisites | Submit |
| --- | --- | --- |
| 60 min (after 30 min lecture) | AF3 Server / Boltz / ColabFold, PyMOL, Python (with `numpy`), `1BRS_complex_sequences.fasta` | Short protocol (1–2 pages) |

---

## 0 · Start complex predictions first (0–8 min)

1. **Submit in pairs** using [`1BRS_complex_sequences.fasta`](complexes-data/1BRS_complex_sequences.fasta):
   - Partner 1 runs native `1BRS` (`1BRS_A` + `1BRS_D`) on AlphaFold3 Server, Boltz, or ColabFold.
   - Partner 2 runs `1BRS_A` + `1BRS_D_IDR70` (barstar carrying a 70-aa disordered tail).
   - Keep both the `.cif` (or `.pdb`) model and the PAE `.json` output.

---

## A · Reference complex 1BRS in PyMOL (8–23 min, while jobs run)

2. **Prepare chains A and D:** Load `1BRS` (barnase–barstar), remove solvent, and extract chains A and D. Why are there six chains in the asymmetric unit, and why do we pick A + D?
3. **Quantify the interface:** Compute the buried surface area (BSA) and list the interface residues within 4.5 Å. How many of them are charged (Arg, Lys, Asp, Glu)?

```python
fetch 1brs, async=0
remove solvent
create barnase, 1brs and chain A and polymer
create barstar, 1brs and chain D and polymer
create complex, 1brs and (chain A or chain D) and polymer
delete 1brs
set dot_solvent, 1
set dot_density, 3
print("BSA =", cmd.get_area("barnase") + cmd.get_area("barstar") - cmd.get_area("complex"))
select iface_A, byres (barnase within 4.5 of barstar)
select iface_D, byres (barstar within 4.5 of barnase)
iterate iface_A and name CA, print("barnase", resi, resn)
```

---

## B · Score without a reference: ipTM vs. ipSAE (23–45 min)

4. **Concept check in [`STBI-applets.html`](../applets/STBI-applets.html):** Open the **Hodnocení komplexů** tab and move the disorder slider to observe why `ipTM` collapses while `ipSAE` stays stable.
5. **Run [`ipsae.py`](complexes-data/ipsae.py) on your pair's models:** Download both predictions (or use the pre-computed benchmark dataset below if a server queues). Run `ipsae.py` (Dunbrack Lab) with PAE cutoffs 10 Å and 15 Å; record `ipTM`, `ipSAE`, `pDockQ`, and `LIS` for both native and IDR70 runs.

*Why report the PAE cutoff?* `ipSAE` averages only over inter-chain pairs below the PAE cutoff, so disordered tails do not dilute the interface score. Always report `ipSAE` together with its cutoff (e.g. `ipSAE@10Å` vs. `ipSAE@15Å`).

---

## C · Score against 1BRS: DockQ & superposition (45–60 min)

6. **Decompose DockQ:** Run DockQ of your predicted complex against [`1brs_AD_ref.pdb`](complexes-data/1brs_AD_ref.pdb) (using full `DockQ` or [`dockq_simple.py`](complexes-data/dockq_simple.py)) and report total `DockQ` alongside all three components: `Fnat`, `iRMSD`, and `LRMSD`.
7. **Visual check in PyMOL:** Superpose your predicted model onto `1BRS` through barnase (chain A) alone. Look at where barstar ends up — does the shift agree with `LRMSD`?
8. **Closing reflection (5 min):** If you had no reference crystal structure, which metric would you trust most for this interface, and what single experiment would you do next to validate it?

---

## Pre-computed benchmark dataset & scripts (`complexes-data/`)

If a prediction server queues during class (or for offline practice), use the verified benchmark files in [`complexes-data/`](complexes-data/):

- [`1BRS_complex_sequences.fasta`](complexes-data/1BRS_complex_sequences.fasta) — input sequences (`1BRS_A`, `1BRS_D`, `1BRS_D_IDR70`)
- [`1brs_AD_ref.pdb`](complexes-data/1brs_AD_ref.pdb) — barnase–barstar reference (`1BRS` chains A + D)
- [`1ol5_AB_ref.pdb`](complexes-data/1ol5_AB_ref.pdb) — Aurora-A + TPX2 crystal reference (`1OL5` chains A + B)
- [`fold_aurka_0_tpx2_0_model_0.cif`](complexes-data/fold_aurka_0_tpx2_0_model_0.cif) and [`fold_aurka_0_tpx2_0_full_data_0.json`](complexes-data/fold_aurka_0_tpx2_0_full_data_0.json) — AlphaFold 3 Aurora-A + TPX2 prediction
- [`RAF1_KSR1_MEK1_9f755_unrelaxed_alphafold2_multimer_v3_model_1_seed_000.pdb`](complexes-data/RAF1_KSR1_MEK1_9f755_unrelaxed_alphafold2_multimer_v3_model_1_seed_000.pdb) and [`RAF1_KSR1_MEK1_9f755_scores_alphafold2_multimer_v3_model_1_seed_000.json.gz`](complexes-data/RAF1_KSR1_MEK1_9f755_scores_alphafold2_multimer_v3_model_1_seed_000.json.gz) — AlphaFold2-Multimer 3-chain complex with disordered regions (decompress `.json.gz` locally before running `ipsae.py`)
- [`ipsae.py`](complexes-data/ipsae.py) — Dunbrack Lab scoring script
- [`dockq_simple.py`](complexes-data/dockq_simple.py) — zero-dependency pure-NumPy DockQ calculator (`Fnat`, `iRMSD`, `LRMSD`, `DockQ`)

Example commands in `complexes-data/`:

```bash
python ipsae.py fold_aurka_0_tpx2_0_full_data_0.json fold_aurka_0_tpx2_0_model_0.cif 10 10
python ipsae.py fold_aurka_0_tpx2_0_full_data_0.json fold_aurka_0_tpx2_0_model_0.cif 15 15
python dockq_simple.py fold_aurka_0_tpx2_0_model_0.cif 1ol5_AB_ref.pdb A B
```

To decompress the AF2-Multimer scores archive before running `ipsae.py`:

```bash
gzip -dk RAF1_KSR1_MEK1_9f755_scores_alphafold2_multimer_v3_model_1_seed_000.json.gz
python ipsae.py RAF1_KSR1_MEK1_9f755_scores_alphafold2_multimer_v3_model_1_seed_000.json RAF1_KSR1_MEK1_9f755_unrelaxed_alphafold2_multimer_v3_model_1_seed_000.pdb 10 10
```

---

## What you submit (1–2 pages) & Assessment

- Summary table: BSA, charged interface residues, `ipTM`, `ipSAE` (10 Å & 15 Å), `DockQ`, `Fnat`, `iRMSD`, `LRMSD` (native vs. IDR70).
- One overlay figure (predicted model vs. `1BRS` superposed on barnase) showing the interface.
- One short paragraph: what you would claim in a paper without a crystal structure, with what hedge, and your next validation experiment.

| Criterion | Weight |
| --- | --- |
| Reference `1BRS` prepared, BSA & charged interface analysed | 20 % |
| `ipTM` vs. `ipSAE` compared (native & IDR70) with explicit PAE cutoffs | 30 % |
| `DockQ` decomposed into `Fnat`, `iRMSD`, `LRMSD` + PyMOL superposition | 25 % |
| Critical argument on what holds without a reference structure | 25 % |
