# Lab 1 · Structural Databases, from Clicking to Scripting

*Where the data live, which resource answers which question, and how to get the same answer twice.*

| Time | Prerequisites | Submit |
| --- | --- | --- |
| 2 × 90 min | Browser; Python with `requests` for part C | Answer sheet (max 2 pages) + commented script |

---

## A · One entry, two interfaces

1. Open PDB entry `2HI4` at both [RCSB PDB](https://www.rcsb.org/structure/2HI4) and [PDBe](https://www.ebi.ac.uk/pdbe/entry/pdb/2hi4). List three things each interface gives you that the other does not (sequence analysis, ligands, visualisation, interactions, validation).
2. Find out what is known about **zeatin**: how many structures contain it, and in what kind of proteins?
3. Which proteins are structurally most similar to `2HI4`, and to `3T4T`? State which search you used and on what it is based.
4. What is the quaternary structure of `1STM` — how many subunits, and how do you know it is not just the asymmetric unit?
5. Using [EMDB](https://www.ebi.ac.uk/emdb/), look at virus structures. Which virus structure currently has the best resolution? Record the date of your search.

*Note:* Questions 1–5 are the classic database exercise; keep your answers short, but always add the route you took, not just the result.

---

## B · One protein, many structures

6. In [PDBe-KB](https://www.ebi.ac.uk/pdbe/pdbe-kb/), find cytochrome P450 3A4. How many structures are known, and which parts of the sequence do they cover? How do their secondary structures differ?
7. Which ligands were CYP3A4 structures crystallised with? Sort them into cofactors, substrates, inhibitors, crystallisation additives, and ions.
8. Find the same protein in [AlphaFold DB](https://alphafold.ebi.ac.uk/). How does the model differ from the experimental structures — and what exactly is missing from it?
9. In [ESM Atlas](https://esmatlas.com/), try folding a "protein" spelled from your own name (replace `B→P, J→I, O→Q, U→V, X→A, Z→S`). What does the confidence tell you, and what does it not?
10. Using [CATH](https://www.cathdb.info/), find the superfamily of cytochrome P450, the Na/K pump, and the cytokinin receptor. For `1E4F` also describe the architecture — is it regular?
11. Compare the classification of cytochrome P450 2E1 in CATH and in [SCOP](https://www.ebi.ac.uk/pdbe/scop/). Where do they disagree, and why can they?

---

## C · The same answers without clicking

The PDBe REST API returns JSON for every entry. The key in the response is always lower-case and the value is a list, even when it holds a single item.

```python
import requests

BASE = "https://www.ebi.ac.uk/pdbe/api"


def entry(endpoint, pdb_id):
    r = requests.get(f"{BASE}/{endpoint}/{pdb_id}", timeout=20)
    r.raise_for_status()
    return r.json()[pdb_id.lower()]


for pdb_id in ["1ake", "4ake"]:
    exp = entry("pdb/entry/experiment", pdb_id)[0]
    print(pdb_id, exp["resolution"], exp["r_free"])
```

12. Run the script for `1AKE` and `4AKE` and report resolution, R, and R-free for both.
13. Using `/pdb/entry/ligand_monomers/`, find the ligand of `1AKE`. It is a three-letter CCD code, not a name — what is the compound?
14. Using `/mappings/uniprot/`, find the UniProt accession for `1AKE` and the residue ranges for chains A and B. Does the numbering in the file match UniProt?
15. Using `/validation/global-percentiles/entry/`, compare `1AKE` and `4AKE`. Which metric is worst for each, and what in the model is behind it?
16. Extend the script: for a protein of your choice, list every PDB entry mapped to its UniProt accession with method, resolution, and ligands, and sort them by suitability for docking.

*Reproducibility note:* Record the date of the download in your answer sheet. The archive changes — the `revision_date` field in the summary endpoint tells you when the entry last did.

---

## What you submit

- Answer sheet, max 2 pages: one short answer per question plus the resource you used.
- The script from part C, commented, with its output for at least two entries.
- One sentence per part on what would have to be repeated by hand if the archive changed.

## Assessment

| Criterion | Weight |
| --- | --- |
| Correct use of resources, and saying which one was used | 30 % |
| Distinguishing ligand types and assembly from asymmetric unit | 25 % |
| Working, readable script and correct field names | 30 % |
| Note on reproducibility and data version | 15 % |
