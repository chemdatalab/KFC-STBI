# -*- coding: utf-8 -*-
"""Zero-dependency DockQ calculator (Fnat, iRMSD, LRMSD, DockQ) using NumPy + stdlib.
Supports PDB and mmCIF inputs for two-chain complexes (e.g. AF3 .cif vs PDB .pdb).

Usage:
    python dockq_simple.py <model.cif|pdb> <native.pdb|cif> [chain_receptor] [chain_ligand]
Default chains: A B
"""

import os
import sys
import numpy as np

AA3TO1 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C",
    "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I",
    "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P",
    "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
    "MSE": "M", "PTR": "Y", "TPO": "T", "SEP": "S",
}


def parse_structure(path):
    """Return {chain_id: {resseq: {'resname': str, 'atoms': {atom_name: np.array([x,y,z])}}}}."""
    chains = {}
    ext = os.path.splitext(path)[1].lower()
    if ext in (".cif", ".mmcif"):
        headers = []
        in_atom_loop = False
        col_idx = {}
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for raw in f:
                ln = raw.strip()
                if ln == "loop_":
                    headers = []
                    in_atom_loop = False
                    continue
                if ln.startswith("_atom_site."):
                    headers.append(ln.split(".")[1])
                    in_atom_loop = True
                    continue
                if in_atom_loop:
                    if not ln or ln.startswith("#") or ln.startswith("_") or ln == "loop_":
                        if headers and (ln.startswith("#") or ln.startswith("_")):
                            in_atom_loop = False
                        continue
                    if not col_idx:
                        col_idx = {h: i for i, h in enumerate(headers)}
                    parts = ln.split()
                    if len(parts) < len(headers):
                        continue
                    rec = parts[col_idx.get("group_PDB", 0)]
                    if rec != "ATOM":
                        continue
                    alt = parts[col_idx.get("label_alt_id", -1)] if "label_alt_id" in col_idx else "."
                    if alt not in (".", "?", "A"):
                        continue
                    elem = parts[col_idx["type_symbol"]] if "type_symbol" in col_idx else ""
                    if elem == "H":
                        continue
                    ch = parts[col_idx.get("auth_asym_id", col_idx["label_asym_id"])]
                    resseq_s = parts[col_idx.get("auth_seq_id", col_idx["label_seq_id"])]
                    if resseq_s in (".", "?"):
                        continue
                    resseq = int(resseq_s)
                    resname = parts[col_idx.get("auth_comp_id", col_idx["label_comp_id"])]
                    atom = parts[col_idx["label_atom_id"]].strip('"')
                    xyz = np.array([
                        float(parts[col_idx["Cartn_x"]]),
                        float(parts[col_idx["Cartn_y"]]),
                        float(parts[col_idx["Cartn_z"]]),
                    ], dtype=float)
                    chains.setdefault(ch, {}).setdefault(resseq, {"resname": resname, "atoms": {}})[
                        "atoms"
                    ][atom] = xyz
    else:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for ln in f:
                if not ln.startswith("ATOM  "):
                    continue
                alt = ln[16]
                if alt not in (" ", "A"):
                    continue
                elem = ln[76:78].strip()
                atom = ln[12:16].strip()
                if elem == "H" or atom.startswith("H"):
                    continue
                ch = ln[21]
                resseq = int(ln[22:26])
                resname = ln[17:20].strip()
                xyz = np.array([float(ln[30:38]), float(ln[38:46]), float(ln[46:54])], dtype=float)
                chains.setdefault(ch, {}).setdefault(resseq, {"resname": resname, "atoms": {}})[
                    "atoms"
                ][atom] = xyz
    return chains


def align_residues(ch_ref, ch_mod):
    """Needleman-Wunsch alignment of two residue dicts on 1-letter sequence."""
    r_keys = [k for k in sorted(ch_ref) if "CA" in ch_ref[k]["atoms"]]
    m_keys = [k for k in sorted(ch_mod) if "CA" in ch_mod[k]["atoms"]]
    r_seq = [AA3TO1.get(ch_ref[k]["resname"], "X") for k in r_keys]
    m_seq = [AA3TO1.get(ch_mod[k]["resname"], "X") for k in m_keys]
    n, m = len(r_seq), len(m_seq)
    dp = np.zeros((n + 1, m + 1), dtype=int)
    for i in range(1, n + 1):
        dp[i, 0] = -2 * i
    for j in range(1, m + 1):
        dp[0, j] = -2 * j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            sc = 3 if r_seq[i - 1] == m_seq[j - 1] else -2
            dp[i, j] = max(dp[i - 1, j - 1] + sc, dp[i - 1, j] - 2, dp[i, j - 1] - 2)
    pairs = []
    i, j = n, m
    while i > 0 and j > 0:
        sc = 3 if r_seq[i - 1] == m_seq[j - 1] else -2
        if dp[i, j] == dp[i - 1, j - 1] + sc:
            if r_seq[i - 1] == m_seq[j - 1]:
                pairs.append((ch_ref[r_keys[i - 1]], ch_mod[m_keys[j - 1]]))
            i -= 1
            j -= 1
        elif dp[i, j] == dp[i - 1, j] - 2:
            i -= 1
        else:
            j -= 1
    pairs.reverse()
    return pairs


def kabsch_transform(P, Q):
    """Return R, t such that P_aligned = P @ R + t minimizes RMSD to Q."""
    p_mean = P.mean(axis=0)
    q_mean = Q.mean(axis=0)
    Pc = P - p_mean
    Qc = Q - q_mean
    H = Pc.T @ Qc
    U, _, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1.0, 1.0, d])
    R = (Vt.T @ D @ U.T).T
    t = q_mean - p_mean @ R
    return R, t


def contacts(res_A, res_B, cutoff):
    cset = set()
    coords_A = [np.array(list(r["atoms"].values())) for r in res_A]
    coords_B = [np.array(list(r["atoms"].values())) for r in res_B]
    for i, ca in enumerate(coords_A):
        for j, cb in enumerate(coords_B):
            d2 = np.sum((ca[:, None, :] - cb[None, :, :]) ** 2, axis=-1)
            if d2.min() <= cutoff * cutoff:
                cset.add((i, j))
    return cset


def bb_pair_coords(pairs):
    p_coords, q_coords = [], []
    for r_ref, r_mod in pairs:
        for at in ("N", "CA", "C", "O"):
            if at in r_ref["atoms"] and at in r_mod["atoms"]:
                q_coords.append(r_ref["atoms"][at])
                p_coords.append(r_mod["atoms"][at])
    return np.array(p_coords), np.array(q_coords)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    mod_path, ref_path = sys.argv[1], sys.argv[2]
    ch_rec = sys.argv[3] if len(sys.argv) > 3 else "A"
    ch_lig = sys.argv[4] if len(sys.argv) > 4 else "B"

    mod = parse_structure(mod_path)
    ref = parse_structure(ref_path)

    pairs_rec = align_residues(ref[ch_rec], mod[ch_rec])
    pairs_lig = align_residues(ref[ch_lig], mod[ch_lig])

    ref_rec = [p[0] for p in pairs_rec]
    mod_rec = [p[1] for p in pairs_rec]
    ref_lig = [p[0] for p in pairs_lig]
    mod_lig = [p[1] for p in pairs_lig]

    nat_5 = contacts(ref_rec, ref_lig, 5.0)
    mod_5 = contacts(mod_rec, mod_lig, 5.0)
    fnat = len(nat_5 & mod_5) / len(nat_5)

    nat_10 = contacts(ref_rec, ref_lig, 10.0)
    iface_rec = sorted({i for i, _ in nat_10})
    iface_lig = sorted({j for _, j in nat_10})
    iface_pairs = [pairs_rec[i] for i in iface_rec] + [pairs_lig[j] for j in iface_lig]
    P_i, Q_i = bb_pair_coords(iface_pairs)
    R_i, t_i = kabsch_transform(P_i, Q_i)
    irmsd = float(np.sqrt(np.mean(np.sum(((P_i @ R_i + t_i) - Q_i) ** 2, axis=1))))

    P_rec, Q_rec = bb_pair_coords(pairs_rec)
    R_rec, t_rec = kabsch_transform(P_rec, Q_rec)
    P_lig, Q_lig = bb_pair_coords(pairs_lig)
    lrmsd = float(np.sqrt(np.mean(np.sum(((P_lig @ R_rec + t_rec) - Q_lig) ** 2, axis=1))))

    dockq = (fnat + 1.0 / (1.0 + (irmsd / 1.5) ** 2) + 1.0 / (1.0 + (lrmsd / 8.5) ** 2)) / 3.0

    print(f"Matched residues: chain {ch_rec}={len(pairs_rec)}, chain {ch_lig}={len(pairs_lig)}")
    print(f"Native contacts (<=5 A): {len(nat_5)} | Recovered: {len(nat_5 & mod_5)}")
    print(f"Fnat  = {fnat:.3f}")
    print(f"iRMSD = {irmsd:.3f} A")
    print(f"LRMSD = {lrmsd:.3f} A")
    print(f"DockQ = {dockq:.3f}")


if __name__ == "__main__":
    main()
