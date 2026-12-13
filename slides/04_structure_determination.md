---
marp: true
theme: upol-16x9
lang: en
paginate: true
math: katex
---
<!-- _class: lead -->

# 04 · How Structures Are Determined

KFC/STBI Structural Bioinformatics

04_how to get structures
experimentally
Karel Berka

---
## How to get Structure of Macromolecules

<div class="cols-wide">
<div>

- RTG
  - xyz coordinates
  - inner electron shells
  - crystalization, atomic resolution,
  - interpretation of intermolecular interactions
- EM
  - electron shell
  - low resolution
  - large complexes
- NMR
  - torsion angles and distances
  - dynamical information available
  - MD model
    - MS — distances, molecular weights, solvent accessibility
    - Others — FRET (distances)

</div>
<div>

![h:340](img/04_structure_determination/bdna_1bna_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1BNA, CC BY 4.0)</span>

</div>
</div>

<style scoped>section { font-size: 19px; line-height: 1.28; }</style>

---
## X-ray crystallography

<div class="cols">
<div>

- cloning
- protein
- expression
- protein
- purification
- crystallisation

</div>
<div>

- RTG diffraction
- structure elucidation
- phase problem
- map of
- electron
- density

</div>
</div>

---
## X-ray crystallography

- 1. protein crystals
- 2. diffraction experiment
- 3. map of electron density
- 4. model fit

![h:210](img/04_structure_determination/lysozyme_crystals_commons.jpg) ![h:210](img/04_structure_determination/xray_diffraction_simulated.png) ![h:210](img/04_structure_determination/electron_density_resolution_series.png)

<span class="cite">Wikimedia Commons: File:Lysozyme_crystals.jpg (CC0) · Own simulated crystal diffraction pattern (CC BY 4.0) · Own synthetic electron density map series (CC BY 4.0)</span>

---
## Why X-Ray?

- Elmag radiation interacts with objects of similar size with their wavelength (λ)
  - visible light: λ = 350-700 nm and this is limit of optical microscopy
  - RTG: CuKα: λ = 1,54 Å.
- Synchrotron: λ = 0,5 Å – 2,5 Å.
- atom-atom distances: C-C = 1,54 Å,
- C=C = 1,23 Å
- 1 Å (Ångström) = 0.1 nm C-N = 1,45 Å
- 1 Å = 10-10 m N-(H)…..O = 2,8 Å

---
## Why Crystals?

<div class="cols">
<div>

- X-ray diffraction on electrons (Bragg’s law)
- One molecule=> small signal
- To increase signal-to-noise ration -> multiplication of signal => crystals of molecules in identical orientation

</div>
<div>

![](img/04_structure_determination/crystal_lattice_hierarchy.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

![](img/04_structure_determination/protein_crystal_lysozyme_cc0.jpg)
<span class="cite">Wikimedia Commons: File:Lysozyme_crystals.jpg (CC0)</span>

</div>
</div>

---
## Crystallisation

<div class="cols-wide">
<div>

- Energetical diagram of crystallisation
- Airlie J McCoy, Protein Crystallography course
- http://www-structmed.cimr.cam.ac.uk/Course/Crystals/intro.html
- Experiment – hanging drop

</div>
<div>

![h:380](img/04_structure_determination/hanging_drop_crystallization.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Crystal lattice

<div class="cols">
<div>

- Crystal have translation symetry from definition.
  - if ρ(r) – electron density in crystal point r => translational vectors a, b, c :
  - ρ(r) = ρ(r + u · a + v · b + w · c)
  - u, v, w are integers.
- Each identical copy – basic cell.
- a, b, c – unit cell vectors.
- length of unit cell vectors is a = |a|, b = |b|, c = |c|.
- α, β, γ – angles between unit cell vectors
- Right-hand coordination system

</div>
<div>

![](img/04_structure_determination/crystallographic_unit_cell.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Symmetry Operations

<div class="cols">
<div>

- translation (unit cell repetition)
- E – identity (C1)
- i - inversion (point symmetry (S2)
- Cnm – rotational symmetry (rotation over axis 360°/n m-times)
- σ – mirror planes (S1)
- Snm – combination of rotation 360°/n m-times followed with reflection over mirror plane
- All of above combined with translation

- 9

</div>
<div>

![](img/04_structure_determination/crystallographic_symmetry_ops.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Assymetric unit and unit cell

- Assymetric unit = smallest unit from which we can obtain unit cell with operations of symmetry
- Unit cell = smallest unit which can be translated to whole crystal

- assymetric unit

- unit cell

---
## Typical Point Groups of Symmetry of Protein Crystals


<div class="cols">
<div>

- **Dihedral groups (`222`, `322`, `422`, `622`):** perpendicular 2-fold axes relate dimers/tetramers without mirror inversion.

- **Cubic chiral groups (`23`, `432`):** tetrahedral (12 copies) and octahedral (24 copies) hollow assemblies.

- **Icosahedral chiral group (`532`):** 60 identical subunits forming spherical viral capsids (`T=1`, `T=3`, `T=7`).

</div>
<div>

![](img/04_structure_determination/chiral_point_groups.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Crystal Contacts

- Protein crystals contain a lot of solvent
- Molecular contacts within crystal do not have usually (well not always) effect on protein structure
- Packing of glycolate oxidase (schematically)
- PDBID:1po5

![h:270](img/04_structure_determination/glycolate_oxidase_1po5_pdbe.png) ![h:270](img/04_structure_determination/s14_img16.webp)

<span class="cite">EMBL-EBI PDBe (1PO5 assembly, CC BY 4.0)</span>

---
## Diffraction Principle

<div class="cols-wide">
<div>

- Bragg’s law
- n.λ= 2d.sinθ
- (W. H. Bragg & W. L. Bragg, 1912)

$$
n\lambda = 2 d_{hkl} \sin\theta \quad \text{(constructive interference when path difference equals integer wavelengths)}
$$

- Diffracted radiation - sets of planes,
- parallel planes get boost in signal

</div>
<div>

![h:220](img/04_structure_determination/bragg_law_ewald_sphere.svg) ![h:220](img/04_structure_determination/protein_crystal_lysozyme_cc0.jpg)
<span class="cite">Own schematic (CC BY 4.0) · Wikimedia Commons: File:Lysozyme_crystals.jpg (CC0)</span>

</div>
</div>

---
## X-ray Diffraction

- Rosalind Franklin & Raymond Gosling
- Nature 171 (1953)

![h:250](img/04_structure_determination/xray_diffraction_experiment.svg) ![h:250](img/04_structure_determination/protein_bragg_diffraction.png) ![h:250](img/04_structure_determination/bdna_helical_diffraction_xpattern.png)

<span class="cite">Own schematic (CC BY 4.0) · Own simulated crystal diffraction pattern (CC BY 4.0) · Own simulated helical fiber X-pattern illustrating Photo 51 (CC BY 4.0)</span>

---
## Calculation of Electron Density Map

$$
\rho(x,y,z) = \frac{1}{V} \sum_{h,k,l} |F(h,k,l)| \, \exp\!\left[ i\,\alpha(h,k,l) - 2\pi i (hx + ky + lz) \right]
$$

- Goal: use amplitudes and phases of thousands of diffractions Fhkl to calculate electron density map ρ(x,y,z)

---
## Phase Problem

- Amplitudes and phases Fhkl are encoded in diffracted ray beams
- Amplitude |Fh,k,l| is square root of intensity of diffracted beam.
- Φhkl is phase of diffracted wave. It cannot be directly measured – Phase problem.

![](img/04_structure_determination/ewald_sphere_diffraction.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

- **Layer lines (`L = 0, 1, 2…`):** intersections of reciprocal lattice planes with the Ewald sphere determine crystal orientation and unit cell spacing.

---
## Phase Problem Explained with Cats

- Diffraction data with phase information
- Real diffraction data

![h:200](img/04_structure_determination/fft_real_space_object.png) ![h:200](img/04_structure_determination/fft_real_space_object.png)

![h:200](img/04_structure_determination/fft_magnitude_spectrum.png) ![h:200](img/04_structure_determination/fft_magnitude_spectrum.png)

<span class="cite">Own NumPy 2D FFT phase-problem demo (CC BY 4.0) · Own NumPy 2D FFT magnitude spectrum (CC BY 4.0)</span>

---
## Reconstruction of Object

- Fourier transform: **easy** (forward &amp; inverse when both amplitudes $|F|$ and phases $\alpha$ are known; losing phases makes inverse reconstruction **hard**)

![h:260](img/04_structure_determination/fft_real_space_object.png) ![h:260](img/04_structure_determination/fft_magnitude_spectrum.png)
<span class="cite">Own NumPy 2D FFT object &amp; diffraction magnitude spectrum (CC BY 4.0)</span>

---
## Phase Problem

- F1, Φ1 F2, Φ2
- F1, Φ2 F2, Φ1

![](img/04_structure_determination/kendrew_myoglobin_mrc.jpg)
<span class="cite">Wikimedia Commons: File:KendrewMyoglobin.jpg (MRC LMB, CC BY 2.5)</span>

- 19

- Max Perutz

- John C. Kendrew

---
## How to Solve Phase Problem

- Direct methods
  - Založeny na systematických souvislostech mezi určitými reflexemi.
  - Nutné mít data s vysokým rozlišením a relativně malý systém.
  - Velmi populární při řešení struktur malých molekul.
- Molecular replacement
  - Když existuje vyřešená struktura podobná té kterou chceme řešit,potom ji můžeme použít k odhadu fází.
  - Je stále více populární s tím jak roste počet vyřešených struktur.
- Methods using Heavy atoms
  - Do krystalu vneseme těžký atom, který silně rozptyluje (např. Hg, Fe, Pb, I,Se ..). Nebo nahradíme všechny Met v proteinu Se-Met.
  - Použijeme vícečetné isomorfní nahrazení (Multiple Isomorphous Replacement).MIR
  - Použijeme vícečetnou nebo jednoduchou anomální difrakci (Multiple nebo Single Anomolous Diffraction). MAD
- there is an app for that… SOLVE, SHELL-X, Phaser…

---
## First Electron Density Map

<div class="cols-wide">
<div>

- Phase and Amplitudes => Fourrier transformation => electron density map
- Fitting of model
  - Cα atoms using poly-Ala.
  - identification of secondary structural elements
  - use of sequential information
- Programs: CNS, O, COOT, ARPwARP
- **Electron density refinement:** model coordinates are fitted iteratively into $2F_o - F_c$ (total density) and inspected with difference $F_o - F_c$ peaks.

</div>
<div>

![h:195](img/04_structure_determination/edensity_contour_comparison.png) ![h:195](img/04_structure_determination/myoglobin_1mbn_pdbe.png)
<span class="cite">Own synthetic density contour comparison (CC BY 4.0) · EMBL-EBI PDBe (1MBN, CC BY 4.0)</span>

</div>
</div>

---
- ABCD 1

- A structure has 3.2 Å resolution. What follows for your work with it?


- A

- Individual atoms are resolved in the map; coordinates are accurate to tenths of an Å.


- B

- Backbone and overall fold are usually reliable; side-chain orientations are largely modelled.


- C

- The structure is poor and should not be used.


- D

- Hydrogen atoms are visible, so we know the hydrogen bonds.

---
- ANSWER 1 · B


- Backbone and overall fold are usually reliable; side-chain orientations are largely modelled.

- That is how such a structure is used: fold yes, binding-site detail only with great care.

- What the other three answers mean


- A

- Atoms separate only below about 1.2 Å. At 3.2 Å the backbone is fitted into the density as a whole.


- C

- Resolution is not a grade. For "what is the fold" or "where is the domain", 3.2 Å is plenty.


- D

- Hydrogens appear only in sub-ångström X-ray maps; elsewhere software adds them.

- Sources: wwPDB validation reports; Wlodawer et al., FEBS J 2008.

---
## Resolution (R)

<div class="cols-wide">
<div>

- in Å,
- Distance for distinguishing of two points. Details should be distinguishable at 0.7∙R.
- better R – easier model building!
- (more refflections – better signal-to-noise ratio)
- 3.5 Å map of photosystem II
- 2.3 Å map of photosynthetic reaction centre
- **At 1.5–2.0 Å resolution:** aromatic rings (`His`, `Trp`, `Tyr`) show holes in density and carboxylate oxygens resolve H-bond geometry clearly.
- 0.95 Å map of elastase

</div>
<div>

![h:175](img/04_structure_determination/photosystem_ii_3wu2_pdbe.png) ![h:175](img/04_structure_determination/heme_myoglobin_1mbn_pdbe.png) ![h:175](img/04_structure_determination/edensity_sidechain_resolution.png)
<span class="cite">EMBL-EBI PDBe (3WU2 Photosystem II, CC BY 4.0) · EMBL-EBI PDBe (1MBN ~2 Å myoglobin, CC BY 4.0) · Own synthetic electron density resolution comparison (CC BY 4.0)</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
## Low Resolution

- Mapy s nízkým rozlišením ukazují pouze obecné vlastnosti jako je např. tvar molekuly a umístění elementů sekundární struktury.

- R = 7 Å, tropomyosin.

![](img/04_structure_determination/tropomyosin_1c1g_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1C1G tropomyosin coiled-coil, CC BY 4.0)</span>

---
## Klasické rozlišení proteinů

- běžné rozlišení u proteinových struktur pod 2.5 Å
- Při tomto rozlišení je snadné sledovat průběh hlavního řetězce a řada postraních řetězců má také dobře definovanou hustotu. U proteinů je limit pro publikaci struktury rozlišení 3.0 Å.

- **Phasing → Experimental Map:** initial phases yield a raw $F_o$ / $2F_o - F_c$ density envelope before tracing the backbone.

- **Model Building & Refinement:** placing Cα trace and side chains reduces $R_{\text{work}}$ and $R_{\text{free}}$ while checking geometry.

- R = 2.6 Å

---
## Vysoké rozlišení

- Mapa elektronové hustoty s velmi vysokým rozlišením jasně ukazuje pozice jednotlivých atomů.

![](img/04_structure_determination/crambin_1crn_atomic_res_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1CRN atomic resolution, CC BY 4.0)</span>

- R = 1.2 Å
- H-vazby (fialová) mezi N a O atomy.

---
## Validace

<div class="cols">
<div>

- Rfree (Brünger, 1992)
  - test set (~5-10%) of reflekcí vynecháno z určování struktury
- Stereochemie
- Ramachandranův diagram
  - WHATIF
  - MOLPROBITY
- Bad contacts
  - stérické problémy ve struktuře

</div>
<div>

![](img/04_structure_determination/ramachandran_favored_plot.png)
<span class="cite">Own Ramachandran distribution plot (CC BY 4.0)</span>

</div>
</div>

---
## kontrola kvality

- Model quality is assessed with Knowledge-Based (KB) and Model-vs-Data (MvD) metrics
  - KB metrics compare structural features with the database of protein structures
  - MvD metrics compare models against experimental data
- Assessment requires annotation of well-defined regions the protein structure model
- Stereochemická – PROCHECK 3.5
  - 1. Ramachandran plot
  - 2. Ramachandran plots by residue type
  - 3. Chi1-Chi2 plots
  - 4. Main-chain parameters
  - 5. Side-chain parameters
  - 6. Residue properties
  - 7. Main-chain bond length distributions
  - 8. Main-chain bond angle distributions
  - 9. RMS distances from planarity
  - 10. Distorted geometry plots
- Rfree – cross-validace - 5-10 % dat vynecháno.

---
- ABCD 2

- Residues 45–58 are missing from the file although UniProt has them. What happened?


- A

- The authors forgot to include them.


- B

- That part is disordered — the density was not interpretable, so it could not be modelled.


- C

- Those residues were cleaved off and are physically absent from the crystal.


- D

- A download error.

---
- ANSWER 2 · B


- That part is disordered — the density was not interpretable, so it could not be modelled.

- A missing stretch is information: usually a flexible loop or a proteolytically sensitive segment.

- What the other three answers mean


- A

- Very rare; depositions are validated.


- C

- Possible, but you cannot tell the two apart without further data — which makes this the weaker answer.


- D

- No — numbering gaps are a standard part of the model.

- Sources: mmCIF category pdbx_unobs_or_zero_occ_residues; REMARK 465 in PDB format.

---
## ValidatorDB

<div class="cols-wide">
<div>

- Ligandy
- kontrola oproti DB
  - kompletnost
  - kontrola chirality
  - substituce
- Vařeková,R.S., Jaiswal,D., Sehnal,D., Ionescu,C.-M., Geidl,S., Pravda,L., Horský,V., Wimmerová,M. and Koča,J. (2014) MotiveValidator: interactive web-based validation of ligand and residue structure in biomolecular complexes. Nucleic Acids Research, 42(Web Server issue), W227–33.

</div>
<div>

![h:380](img/04_structure_determination/s34_img47.webp)

</div>
</div>

---
- ABCD 3

- The structure was measured at 100 K. How does that limit your conclusions about conformation?


- A

- It does not; cooling does not change the structure.


- B

- You see a conformation selected by freezing; alternatives populated at physiological temperature may be absent.


- C

- It means the structure is useless for docking.


- D

- It means the B-factors are zero.

---
- ANSWER 3 · B


- You see a conformation selected by freezing; alternatives populated at physiological temperature may be absent.

- Hence room-temperature crystallography and multi-conformer refinement.

- What the other three answers mean


- A

- Cryocooling selects and traps a subset of conformations; rotamer distributions differ measurably from room-temperature data.


- C

- It is usable — it is simply one conformation out of an ensemble.


- D

- Lower, certainly; zero, never.

- Sources: Fraser et al., PNAS 2011 (room-temperature crystallography).

---
- APPLET

- Which claim does the structure carry?


- 1 · Ask before you touch anything

- Project one card at a time. Students vote A (follows from the coordinates), B (supported hypothesis) or C (needs more data) — then you click.


- 2 · Then move the slider

- · Start with the two easy cards to calibrate the scale
- · Then the water card and the His protonation card
- · Stop on any card where the class splits — that is the lesson
- · Print the card list from the page for group work

- Applet page: tab "Co ze struktury vyčteš" · offline copy: ZS2026-Claude/04-applets/STBI-applets.html

---
## And now something completely different…

---
## NMR aneb Nukleární magnetická rezonance

---
## Nukleární magnetická rezonance NMR

<div class="cols">
<div>

- NMR spektroskopie využívá magnetických vlastností jader atomů.
- Absorpční(emisní) spektroskopie, podobně jako IČ nebo UV. Detekuje absorbci radiofrekvenčního záření jádry atomů v molekule.
- Radiofrekvenční energie (ΔE přechodů jaderného spinu):
- λ = 1011 až 3 x 107 nm
- ν = 106 až 1010 Hz
- Nastavením frekvence elektromagnetického záření (ν, nebo ω) na rezonanční podmínku dojde k indukci přechodů mezi hladinami jaderného spinu
- (tzn. můžeme měřit NMR spektrum!).

</div>
<div>

![](img/04_structure_determination/s40_img48.webp)

</div>
</div>

---
## NMR

<div class="cols-wide">
<div>

- Externí magnetické pole => energetický rozdíl mezi spinovými stavy jaderných magnetických momentů (m)
- Rozdíl v populaci stavů je dán rozdílem energií
- např. ΔE=3.8x10-5 kcal/mol pro 1H při 400 MHz (Bo=9.5T) Nα/Nβ= 1.000064
- Rozdíly populací velmi malé

$$
\frac{N_{\alpha}}{N_{\beta}} = e^{\Delta E / k_B T} \approx 1 + \frac{\gamma \hbar B_0}{k_B T} \quad (\text{tiny excess population } \sim 10^{-5}\text{ at } 300\text{ K})
$$

</div>
<div>

![h:380](img/04_structure_determination/nmr_zeeman_splitting.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Pravidla pro určení spinu izotopu

- Nukleon.č.(A) Proton.č.(Z) I Detekce
- liché sudé nebo liché 1/2, 3/2, 5/2 ano
- sudé sudé 0 ne
- sudé liché 1, 2, 3 ano
- Možný počet spinových stavů = 2I + 1:
- Jádro Spin.kvant.č. Počet stavů Mag.spin.č.
- 1H I = 1/2 2(1/2) + 1 = 2 m = ±1/2
- 14N I = 1 2(1) + 1 = 3 m = -1, 0, 1

---
## NMR-aktivní jádra v proteinech

<div class="cols">
<div>

- Přirozená:
- 1H, spin ½
- 31P, spin ½
- Obohacená díky bakteriální expresi:
- 2H, spin 1
- 13C, spin ½
- 15N, spin ½

</div>
<div>

![](img/04_structure_determination/phosphotyrosine_rdkit.png)
<span class="cite">Own depiction (RDKit)</span>

</div>
</div>

---
## Orientace mag.spinů

<div class="cols-wide">
<div>

- Bez externího magnetického pole
  - náhodné orientace
  - degenerace
- S magnetickým polem
  - Makroskopická magnetizace (Mz)
- **Thermal equilibrium in $B_0 > 0$:** spins align slightly in excess with the external magnetic field ($N_\alpha > N_\beta$), producing net longitudinal magnetization $M_z$.

</div>
<div>

![h:380](img/04_structure_determination/nmr_spins_zero_field.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Vliv magnetického pole

- Energie μ v poli Bo
- E = - μ·Bo
- pro jednu hladinu:
- Em= -m·Bo·γ·ħ
- Projekce je kvantována, takže E závisí na:
- 1) typ jádra (γ)
- 2) spinový stav (m)
- 3) síla magnetu (Bo)

- **Larmor precession:** individual magnetic moments precess around $B_0$ at frequency $\omega_0 = \gamma B_0$.

---
## Rezonance

- rezonanční podmínka: ΔE = hν = ħω = Boγħ

- ωo = Boγ

- ΔE = ħωo

---
## Excitace a podélná relaxace (Mz -> rovnováha)

- nárůst
- pokles
- **Thermal equilibrium in $B_0 > 0$:** spins align slightly in excess with the external magnetic field ($N_\alpha > N_\beta$), producing net longitudinal magnetization $M_z$.

![h:250](img/04_structure_determination/nmr_t1_recovery.png) ![h:250](img/04_structure_determination/nmr_t1_decay.png) ![h:250](img/04_structure_determination/nmr_spins_zero_field.svg)

<span class="cite">Own plot (CC BY 4.0) · Own schematic (CC BY 4.0)</span>

---
## Chemický posun

<div class="cols">
<div>

- Různá jádra mají různé rezonanční frekvence
- Magnetické pole, ve kterém se jádro nachází není rovno vnějšímu magnetickému poli.
  - Elektrony v okolí jádra (chemické okolí) stíní vnější pole – výsledné efektivní magnetické pole Beff je tvořeno vnějším polem B0 a polem lokálním Bloc.
- Beff = B0 – Bloc = B0(1-σ), kde σ je konstanta magnetického stínění

</div>
<div>

![](img/04_structure_determination/s48_img59.webp)

</div>
</div>

---
## NMR – řešení struktury makromolekul

<div class="cols">
<div>

- Pozorujeme protony (1H)
  - (! x-ray difrakce, kde elektronová hustota atomů s vyšším počtem elektronů (C, N, O)!)
- Protein je v roztoku.

</div>
<div>

![](img/04_structure_determination/ubiquitin_1d3z_nmr_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1D3Z NMR ubiquitin, CC BY 4.0)</span>

</div>
</div>

---
## NMR proteinů

- Přiřazení pozorovaných 1H rezonancí individuálním aminokyselinám.
- Protonové rezonance jsou často rozlišeny na základě rozdílů v chemickém posunu.
- Měříme intra-aminokyselinové a inter-AK proton-protonové vzdálenosti prostřednictvím dipolárních spřáhnutí.
- Měříme torzní úhly prostřednictvím J- spřáhnutí.
- Získané vzdálenosti a torzní úhly použijeme k určení sekundární a terciární struktury.

- **Unlabeled protein ($^1$H-only):** severe spectral overlap above ~10 kDa limits homonuclear 2D NMR.

---
## NMR interakce

- 1H mezi sebou, ale také se značenými 13C a 15N

- **Isotope labeling ($^{13}$C / $^{15}$N):** triple-resonance experiments (`HNCA`, `HNCACB`) resolve proteins up to ~35–50 kDa.

---
## Přenos magnetizace

- **Spin correlation networks:** scalar $J$-couplings correlate bonded $^1$H–$^{15}$N–$^{13}$C backbone nuclei along the chain.

- **Sequential assignment:** matching $C\alpha(i)$ and $C\alpha(i-1)$ strips walks step-by-step through the primary sequence.

- Mezi 1H, 13C a 15N může dojít k přenosu magnetizace, což můžeme použít k určení konektivity.
- Chemické posuny
- J-spřáhnutí (skrze vazby)
- Dipolární spřáhnutí (skrze prostor)

---
## Obecný 2D experiment

- FT

![h:320](img/04_structure_determination/s53_img65.webp) ![h:320](img/04_structure_determination/s53_img66.webp)

---
## COSY (Correlated Spectroscopy)

![h:320](img/04_structure_determination/s54_img67.webp) ![h:320](img/04_structure_determination/s54_img68.webp)

---
## NOESY (Nuclear Overhauser Enhancement Spectroscopy)

- Intenzita cross-píků odpovídá inter-jaderné vzdálenosti

![h:320](img/04_structure_determination/s55_img69.webp) ![h:320](img/04_structure_determination/s55_img70.webp)

---
## Určování struktury pomocí NMR


![](img/04_structure_determination/s56_img72.webp)

---
## Určení struktury pomocí NMR

<div class="cols">
<div>

- Přiřazení sekvence (určení vedlejších řetězců)
  - COSY
  - NOESY
  - 3D-NMR experimenty
- Sekundární struktura
  - chemické posuny (backbone)
  - dipolární spřáhnutí => prostor
  - J-spřáhnutí => torzní úhly
- Terciární struktura (do modelu)
  - NOE intenzity (neodpovídající COSY pro vedlejší řetězce)

</div>
<div>

![](img/04_structure_determination/s57_img73.webp)

</div>
</div>

---
## Získané parametry z NMR

<div class="cols">
<div>

- Raw
  - Time-domain: 1D,2D,3D,4D spektrum
- Processed (FT)
  - frekvency domain
- NMR parametry
  - peak list
  - chemical shifts
  - 1H-1H NOE
  - J-couplings
  - residual dipolar couplings
  - NMR relaxation rates
- Derived data
  - NMR peak assignments
  - % expected in observed data
  - covalent structure
  - bond hybridizations

</div>
<div>

- Derived data
  - secondary structure
  - interatomic distances
  - torsion angles
  - hydrogen bonds
  - order parameters
  - solvent exposure
  - 3D structure
  - binding constant
  - pH titration parameters
  - hydrogen exchange rates
  - termodynamics and kinetics of structural rearangements
  - disordered regions

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
## Kvalita struktury NMR

<div class="cols">
<div>

- Výsledkem NMR experimentu
- = Zisk celé sady struktur, které splňují podmínky
- Kvalita:
  - Stereochemie – Ramachandran
  - Ekvivalent Rfree – vynechá se část dat při určování struktury a pak se to přes ně kontroluje
  - není standardizováno!

</div>
<div>

![](img/04_structure_determination/zinc_finger_1znf_nmr_ensemble_pdbe.png)
<span class="cite">EMBL-EBI PDBe (1ZNF NMR ensemble, CC BY 4.0)</span>

</div>
</div>

---
## Cryo-EM

---
## Elektronový mikroskop – EM

- magnetické
- čočky

- rozlišení R = 0.61λ/nsin α
  - zelené světlo λ=400nm => R=150 nm
  - elektrony 200 kV~ λ=0.0025nm => R=0.02nm (teoretický limit)
  - R=1 nm (TEM), méně cryo-HRTEM

---
## TEM

- transmisní elektronový mikroskop
- do tloušťky 100 nm

![](img/04_structure_determination/cryoem_tem_pipeline.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

---
## SEM

- skenovací elektronový mikroskop
- krystalografie
  - odražené e.
  - sekundární e.
  - transmitované e.
  - Xray

- **Backscattered electrons (BSE, SEM):** elastic nuclear scattering gives atomic-number ($Z$) compositional contrast from the specimen surface.

- **Secondary electrons (SE, SEM):** low-energy inelastic surface electrons provide high-depth-of-field topographic imaging.

---
## Elektronová tomografie

- **Cryo-Electron Tomography (cryo-ET):** tilting a cryo-specimen across $\pm 60^\circ$ and back-projecting yields 3D cellular ultrastructure without averaging identical particles.

- programy: Chimera, Modeller, IMP

---
## Kryoelektronová tomografie 200kDa – 400 MDa

<div class="cols-wide">
<div>

- Protein/RNA or DNA
- complexes
- e.g.Ribosome, ~2 MDa
- Asymmetric monomeric
- proteins
- e.g.DNA-PKcs, 470 kDa
- Icosahedral viruses
- 60-fold symmetry
- e.g.Adenovirus, ~150 MDa
- Detergent solubilized membrane proteins
- e.g.Voltage-sensitive sodium channel
- ~300 kDa, Sato et al., Nature 2001
- e.g.Platelet integrin αIIbβ3
- ~230 kDa, Adair & Yeager, PNAS 2002

</div>
<div>

![h:165](img/04_structure_determination/ribosome_4v5d_pdbe.png) ![h:165](img/04_structure_determination/capsid_3j3q_pdbe.png)

![h:165](img/04_structure_determination/vatpase_6o7t_pdbe.png) ![h:165](img/04_structure_determination/betagal_5a1a_pdbe.png)
<span class="cite">EMBL-EBI PDBe (4V5D 70S ribosome, CC BY 4.0) · EMBL-EBI PDBe (3J3Q HIV-1 capsid, CC BY 4.0) · EMBL-EBI PDBe (6O7T V-ATPase, CC BY 4.0) · EMBL-EBI PDBe (5A1A beta-galactosidase, CC BY 4.0)</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
## Cryo EM


![](img/04_structure_determination/cryoem_single_particle_workflow.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

---
## How to… EM


- **2D Class Averaging → 3D Reconstruction:** noisy individual projections are aligned by orientation, averaged to boost SNR, and back-projected into a 3D map.

---
- **2017 Nobel Prize in Chemistry (Cryo-EM):** awarded to *Jacques Dubochet* (vitrification), *Joachim Frank* (single-particle image processing), and *Richard Henderson* (atomic cryo-EM resolution).

---
## EMDB

---
## EMDB

- V poslední době výrazné vylepšení rozlišení
- teoretické limity jsou v řádu Å

![h:320](img/04_structure_determination/s70_img86.webp) ![h:320](img/04_structure_determination/betagal_cryoem_5a1a_pdbe.png)

<span class="cite">EMBL-EBI EMDB resource (CC BY 4.0) · EMBL-EBI PDBe (5A1A / EMD-2984, CC BY 4.0)</span>

---
## Fluorescence

---
## Fluorescence

- Jablonskiho diagram

---
## Fluorescence

<div class="cols">
<div>

- Zvýšení polarity rozpouštědla většinou
- způsobuje červený posun fluorescence.

- Z Jablonskiho diagramu vyplývá, že energie emitovaného záření (fluorescence) je typicky nižší než energie absorbovaného záření. (G.G.Stokes,1852,U.of Cambridge)

</div>
<div>

![](img/04_structure_determination/jablonski_fret_diagram.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

</div>
</div>

---
## Fluorescence (Förster) Resonance Energy Transfer (FRET)

<div class="cols">
<div>

- Vzdálenosti - r
- Když se tyto dva fluorofory dostanou blízko k sobě, tak po excitaci dojde k FRET
- R0 je vzdálenost mezi D a A při které je přenos energie 50% (polovina energie se přenese z D na A).
- R0 je typicky mezi 20-90Å

</div>
<div>

![](img/04_structure_determination/s74_img89.webp)

</div>
</div>

---
## Typical values Ro

- Donor Acceptor Ro (Å)
- Fluorescein Tetramethylrhodamine 55
- IAEDANS Fluorescein 46
- EDANS Dabcyl 33
- Fluorescein Fluorescein 44
- BODIPY FL BODIPY FL 57
- Fluorescein QSY 7,QSY 9 dyes 61

---
## Protein structure prediction

---
<div class="cols-wide">
<div>

- Solving 3D structures is still difficult...
- The gap between numbers of experimental structures and sequences is increasing over time
- https://epochai.org/blog/biological-sequence-models-in-the-context-of-the-ai-directives
- PDB
- protein structures
- UniprotKB
- protein sequences
- MGNify metagenomics
- 9,605
- 13,786
- Berka, Nov 2024

</div>
<div>

![h:175](img/04_structure_determination/s77_img90.webp) ![h:175](img/04_structure_determination/s77_img91.webp) ![h:175](img/04_structure_determination/s77_img92.webp)
<span class="cite">Epoch AI chart (epochai.org), published under CC BY 4.0 with attribution to Epoch AI</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

<!--
Mgnify
Uniprot 
PDB
-->

---
## Sequence to predict 3D structure?

<div class="cols-wide">
<div>

- but how to predict structure from sequence?
- **Levinthal's Paradox (1969):** a 100-residue chain with 3 conformers per residue has $3^{100} \approx 5\times 10^{47}$ states — exhaustive random search cannot explain millisecond folding; folding follows funneled pathways.
- Ribonuclease A
- wikipedia
- Levinthal paradox (1969)
- 100 residues = 99 peptide bonds = 198 angles φ,ψ if each in 3 stable angles, => 3198 conformations.
- Sequential sampling of all the possible conformations, => longer than the age of the universe
- => folding pathways
- Anfinsen Nobel prize in Chemistry (1972)
- for describing the relationship between sequence and structure
- "The native conformation is determined by the totality of interatomic interactions and hence by the amino acid sequence, in a given environment.”
- C.B. Anfinsen
- C. Levinthal

</div>
<div>

![h:175](img/04_structure_determination/s78_img93.webp) ![h:175](img/04_structure_determination/s78_img95.webp) ![h:175](img/04_structure_determination/folding_energy_funnel_3d.png)
<span class="cite">Wikimedia Commons Ribonuclease A ribbon figure (cited 'wikipedia' on slide · Public Domain U.S. National Institutes of Health (NIH) 1969 portrait via Wikimedia Commons (File:Christian B. Anfinsen, NIH portrait, 1969.j…</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
<div class="cols-wide">
<div>

- Principles of prediction from sequence
- https://www.unil.ch/pmf/en/home/menuinst/technologies/homology-modeling.html
- **John Moult (Univ. of Maryland):** co-founder and chair of **CASP** (*Critical Assessment of Protein Structure Prediction*, since 1994).
- Template-based Covariance
- JOHN MOULT
- CO-FOUNDER AND CHAIR OF CASP, UNIVERSITY OF MARYLAND
- NEED for VALIDATION
- CASP - critical assessment of protein structure prediction
- since 1994 biannually
- compare with experimentally solved structures in PDB
- HELEN BERMAN PHILIP BOURNE
- former PDB directors
- **David Baker (Univ. of Washington / IPD):** creator of **Rosetta / RoseTTAFold** and pioneer of *de novo* computational protein design (2024 Nobel Prize in Chemistry).
- http://spdbv.vital-it.ch/modeling_tut.html

</div>
<div>

![h:165](img/04_structure_determination/msa_coevolution_contacts.svg) ![h:165](img/04_structure_determination/homology_modeling_steps.svg) ![h:165](img/04_structure_determination/s79_img99.webp)

![h:165](img/04_structure_determination/janet_thornton_plos.jpg) ![h:165](img/04_structure_determination/s79_img103.png)
<span class="cite">Own schematic (CC BY 4.0) · Wikimedia Commons: File:Plos_thornton.jpg (CC BY 3.0)</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
<div class="cols-wide">
<div>

- CASP14(2020) - AlphaFold2 wins
- https://predictioncenter.org/casp14/doc/presentations/2020_11_30_CASP14_Introduction_Moult.pdf
- GDT_TS = 96.5
- **Remaining failures (~GDT_TS 45–60):** flexible multi-domain linkers, sparse MSAs, and context-dependent oligomeric states.
- GDT_TS = 44.6

</div>
<div>

![h:175](img/04_structure_determination/casp1_14_progress.png) ![h:175](img/04_structure_determination/s80_img105.webp) ![h:175](img/04_structure_determination/casp14_target_benchmark_pdbe.png)
<span class="cite">Own schematic summary of CASP Prediction Center trends (CC BY 4.0) · EMBL-EBI PDBe (7N1X, CC BY 4.0)</span>

</div>
</div>

---
- https://www.alphafold.ebi.ac.uk/
- "This will be one of the most important datasets since the mapping of the Human Genome."
- Professor Ewan Birney
- EMBL Deputy Director General and EMBL-EBI Director

![h:270](img/04_structure_determination/s81_img108.webp) ![h:270](img/04_structure_determination/s81_img109.webp)

<span class="cite">Official EMBL-EBI AlphaFold Protein Structure Database interface (CC BY 4.0)</span>

---
- Quality metrics
- pLLDT – model confidence in that AA
- PAE – predicted confidence of contact

![h:250](img/04_structure_determination/s82_img110.webp) ![h:250](img/04_structure_determination/s82_img111.webp) ![h:250](img/04_structure_determination/s82_img112.webp)

<span class="cite">Official EMBL-EBI AlphaFold DB entry view (CC BY 4.0) · Official EMBL-EBI AlphaFold DB PAE visualization (CC BY 4.0)</span>

---
<div class="cols-wide">
<div>

- How good are the predictions of human proteins?
- pLDDT - per-residue estimate of its confidence on a scale from 0 - 100
- model’s predicted score on the lDDT-Cα metric (local superposition-free score for comparing protein structures and models using distance difference tests).
- pLDDT
- quality metrics
- measure of disorder
- Tunyasuvunakool, K., Adler, J., Wu, Z. et al. Highly accurate protein structure prediction for the human proteome. Nature 596, 590–596 (2021). https://doi.org/10.1038/s41586-021-03828-1
- 9,605
- 13,786

</div>
<div>

![h:195](img/04_structure_determination/s83_img113.webp) ![h:195](img/04_structure_determination/s83_img114.webp)
<span class="cite">Nature open-access article (DOI: 10.1038/s41586-021-03828-1) published under CC BY 4.0</span>

</div>
</div>

---
## WHERE to generate models?

---
## ColabFold

<div class="cols-wide">
<div>

- On Google Colab
- codes from Github
- Many methods
- https://colab.research.google.com/github/sokrypton/ColabFold/
- Mirdita, M. et al. ColabFold: making protein folding accessible to all. Nat Methods 19, 679–682 (2022).

</div>
<div>

![h:165](img/04_structure_determination/s85_img115.png) ![h:165](img/04_structure_determination/s85_img116.webp)

![h:165](img/04_structure_determination/s85_img117.webp) ![h:165](img/04_structure_determination/s85_img118.webp)
<span class="cite">Official ColabFold open-source project mascot/logo (github.com/sokrypton/ColabFold, MIT) · Open-source ColabFold GitHub repository file listing (MIT · Open-source ColabFold GitHub repository file listing (MIT)</span>

</div>
</div>

<style scoped>section { font-size: 18.5px; line-height: 1.28; }</style>

---
## AlphaFold 3 - alphafoldserver.com

<div class="cols-wide">
<div>

- Abramson, J., Adler, J., Dunger, J. et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature 630, 493–500 (2024). https://doi.org/10.1038/s41586-024-07487-w
- AF3 enables limited modelling of proteins, ligands (list of), nucleic acids, ions
- 20 jobs per day
- CYP3A4+CYPOR+ +cofactors+FFAs

</div>
<div>

![h:380](img/04_structure_determination/af_server_output_summary.svg)
<span class="cite">Own schematic of AF3 Server inputs & PAE/pLDDT auditing (CC BY 4.0)</span>

</div>
</div>

---
## Foldify

<div class="cols">
<div>

- On metacentrum

- 78

- https://foldify.cloud.e-infra.cz

</div>
<div>

![](img/04_structure_determination/s87_img120.webp)

</div>
</div>

---
## ChimeraX

<div class="cols">
<div>

- On your own computer (with GPU)
- AlphaFold
- ESMfold
- Boltz
  - Boltz-1, Boltz-2

</div>
<div>

- https://www.rbvi.ucsf.edu/chimerax/data/boltz-apr2025/boltz_help.html
- **Prediction in ChimeraX:** `Tools → Structure Prediction → AlphaFold` or `ESMFold` (runs via ColabFold / ESM Atlas API).
- **ChimeraX AlphaFold options:** fetch precomputed AlphaFold DB models or submit custom monomer/multimer predictions to Google Colab.
- **ChimeraX ESMFold options:** fast single-sequence language-model prediction without MSAs directly from a sequence or UniProt ID.
- Boltz Structure Prediction

</div>
</div>

---
## Galaxy implementation

![h:320](img/04_structure_determination/s89_img125.webp) ![h:320](img/04_structure_determination/s89_img126.webp)

<span class="cite">Open-source Galaxy Europe platform UI (usegalaxy.eu, MIT/AFL · Open-source Galaxy Europe platform public tool-usage statistics</span>

---
## Rowan - rowansci.com

- Co-folding
- Chai-1
- Boltz-1
- Boltz-2 (with affinities)

![h:210](img/04_structure_determination/cofold_workflow_audit.png) ![h:210](img/04_structure_determination/s90_img128.webp) ![h:210](img/04_structure_determination/pin8_dimer_7y9t_pdbe.png)

<span class="cite">Own schematic + RDKit depiction (CC BY 4.0) · EMBL-EBI PDBe (7Y9T PIN8 dimer, CC BY 4.0)</span>

---
## Boltz-2 predicted affinities


- PIN8_ARATH


- 82

| Ligand / Assay State (`PIN8_ARATH`) | Experimental Affinity | Boltz-2 Predicted Score | Check |
| --- | --- | --- | --- |
| Native auxin (`IAA`) / substrate | Active binder | High predicted interface score | Inspect H-bonds & pocket geometry |
| Decoy / non-binder control | Inactive | Separate affinity vs. physical pose | Always verify with PoseBusters / MD |

---
## Alphafoldology Hacks

---
## AlphaBridge: analysis of predicted macromolecular complexes

- interactive platform where users can upload AlphaFold3 prediction files,
- visualize the predicted 3D structures, and analyze contact interfaces through an integrated web viewer.
- https://alpha-bridge.eu/
- github.com/PDB-REDO/AlphaBridge

- 84

- **AlphaBridge (2024):** combines `PAE`, `pLDDT`, and contact probability matrices into reproducible interface confidence graphs (`github.com/PDB-REDO/AlphaBridge`).

- Álvarez-Salmoral D, et al. AlphaBridge: tools for the analysis of predicted macromolecular complexes. bioRxiv 2024.10.23.619601; doi: 10.1101/2024.10.23.619601

---
## Context matters – add ions if needed

- E.g. G-quadruplex
- Without K+ ions With K+ ions – higher confidence

![h:320](img/04_structure_determination/s94_img132.webp) ![h:320](img/04_structure_determination/s94_img133.webp)

---
- **Cofolding Membrane Context:** Adding explicit lipid molecules in AF3/Boltz shifts membrane-protein predictions (e.g., `CYP2E1`) compared with vacuum predictions — *K. Berka & F. J. Enguita*.

![h:320](img/04_structure_determination/s95_img135.webp) ![h:320](img/04_structure_determination/s95_img136.webp)

---
## AF3 + lipids


- 87

![](img/04_structure_determination/cofolding_context_limits.svg)
<span class="cite">Own schematic (CC BY 4.0)</span>

- Sergey Ovchinnikov - Boston Protein Design and Modeling Club - https://www.youtube.com/watch?v=qjFgthkKxcA

- **Lipids prevent domain collapse:** adding bilayer lipids during co-folding separates intracellular and extracellular domains realistically (Ovchinnikov lab observation).

---
## Linker inclusion for modelling of dimers -

- BioEmu
  - Emulate molecular dynamics structural ensembles
  - But only a single chain
- Linker (polyS) enables to model dimer

- 88

- **`PIN8_ARATH` conformational ensemble** — conformational transitions of the plant auxin transporter dimer generated using a poly-Ser linker *(video animation included in the original PPTX lecture deck; omitted in static HTML/PDF export)*.

- https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/BioEmu.ipynb


- Sarah Lewis et al. Scalable emulation of protein equilibrium ensembles with generative deep learning. Science 389, eadv9817(2025). DOI:10.1126/science.adv9817

---
## Multiple ligands co-folding

- Can point to what compound can bind – and hence rank pockets
- But beware the stereochemistry of ligands
- Binding site

![h:360](img/04_structure_determination/pin8_auxin_7y9t_pdbe.png)

<span class="cite">EMBL-EBI PDBe (7Y9T PIN8 auxin transporter, CC BY 4.0)</span>

---
## Beware of Ligand hallucinations!

- https://github.com/dehaenw/LiH/tree/main

- Dataset of „hard“ ligands, Wim Dehaen

![](img/04_structure_determination/s99_img141.webp)

---
## Wim Dehaen’s ligand halucinations example

<div class="cols-wide">
<div>

- **Boltz-2 pose check:** verify bond lengths, ring planarity, and stereocenters after diffusion co-folding.
- https://github.com/dehaenw/LiH/tree/main
- **Boltz-1 geometry pitfall (W. Dehaen benchmark):** diffusion co-folding can occasionally distort strained rings or stereochemistry without restraint checks.
- **Cross-method comparison:** compare Boltz-1, Boltz-2, Chai-1, and classical docking poses against experimental crystal structures.

</div>
<div>

![h:380](img/04_structure_determination/cofold_geometry_audit_chai.png)
<span class="cite">Own RDKit + checklist diagram (CC BY 4.0)</span>

</div>
</div>

---
## FoldIt

<div class="cols">
<div>

- 92

- Protein folding as a game
- http://fold.it/portal/

- **Foldit (`fold.it`):** interactive citizen-science protein folding and binder-design game developed at the Univ. of Washington.

</div>
<div>

![](img/04_structure_determination/s101_img147.webp)

![](img/04_structure_determination/s101_img148.webp)

</div>
</div>

---
## Which method is best?

- X-Ray(with good resolution) NMR Models
  - AlphaFold – if it's not too big – is often in AlphaFoldDB Modeller – ideal if it is a good template Swiss-Model - Homology modeling on the server Ab initio (Robetta)

---
## Which method is best?

- X-Ray(with good resolution) CryoEM (with large structures)
- NMR Models
  - AlphaFold (-ology clones)– if it's not too big – is often in AlphaFoldDB Modeller – ideal if it is a good template Swiss-Model - Homology modeling on the server Ab initio (Robetta)

---
## Take home message

- X-ray:
  - crystal (contacts), inner electrons – electron map
  - R do 2.5 A is ok for drug design, worse resolution -> electron envelope
  - size is not restricted, phase problem, static
- NMR
  - solution, doped proteins, atom nuclei – distances and torsional angles
  - correlation 2D, 3D-spectra, is ok for validation of homology models
  - size restriction, dynamical information possible
- EM
  - single molecules, inner electrones – electron envelopes (maps)
  - usually lacks atomic resolution (R > 5 A) – protein complexes
- Fluorescence (FRET), MS
  - distances only
  - need model
- control:
  - Ramachandran plot, Rfree (Xray, NMR), crystal contacts, steric contacts, annotation

---
## Nobelovské porovnání metod

| X-Ray | Others |
| --- | --- |
| 1901: Wilhelm C. Röntgen (Physics) – X-ray | 1943: Otto Stern (Physics) magnetic moment of the proton (NMR) |
| 1914: Max von Laue (Physics) diffraction of X-rays by crystals | 1944: Isidor I. Rabi (Physics) resonance method for recording the magnetic properties of atomic nuclei (NMR) |
| 1915: William H. Bragg and William L. Bragg (Physics) – Bragg’s equation | 1952: Felix Bloch, Edward M. Purcell (Physics) nuclear magnetic precision measurements (NMR) |
| 1964: Dorothy C. Hodgkin (Chemistry) structures of penicillin and vitamin B-12. | 1982: Aaron Klug (Chemistry) crystallographic electron microscopy (EM) |
| 1985: Herbert A. Hauptman and Jerome Karle (Chemistry) phase problem | 1986: Ernst Ruska, Gerd Binnig, Heinrich Rohrer (Physics) TEM, STM |
| 1954: Linus Pauling (Chemistry) – chemical bond, peptide bond, and the structures of the alpha helix and beta strand | 1991: Richard R. Ernst (Chemistry) high resolution nuclear magnetic resonance (NMR) spectroscopy |
| 1962 Francis H.C. Crick, James D. Watson, Maurice H.F. Wilkins (Physiology or Medicine) – DNA | 1994: Bertram N. Brockhouse and Clifford G. Shull (Physics) neutron scattering |
| 1962: Max F. Perutz and John C. Kendrew (Chemistry) globular proteins – myoglobin, hemoglobin | 2002: John B. Fenn, Koichi Tanaka (Chemistry) soft ionization mass spectrometry (MS) |
| 1988: Johann Deisenhofer, Robert Huber, and Hartmut Michel (Chemistry) photosynthetic reaction centre (1PRC). | 2002: Kurt Wüthrich (Chemistry) nuclear magnetic resonance (NMR) |
| 1996: Paul D. Boyer, John E. Walker, and Jens C. Skou (Chemistry) F1-ATPase (1bmf, 1cow) | 2003: Paul C. Lauterbur, Peter Mansfield (Physiology or Medicine) magnetic resonance imaging (MRI) |
| 2003: Peter Agre and Roderick MacKinnon (Chemistry) membrane channels (1bl8, 2f2b, 2evu) | 2013: Martin Karplus, Michael Levitt and Arieh Warshel (Chemistry) Multiscale modeling |
| 2006: Roger Kornberg (Chemistry) molecular basis of eukaryotic transcription (1i3q, 1i50, 1i6h) | 2017: Jack Dubochet, Joachim Frank, Richard Henderson (Chemistry) cryo-electron microscopy for macromolecules (CryoEM) |
| 2009 Venkatraman Ramakrishnan, Thomas A. Steitz, and Ada E. Yonath (Chemistry) ribosome (1ffk, 1fjg, 1fka, 1gix, 1giy) |  |
| 2012 Robert J. Lefkowitz, Brian K. Kobilka (Chemistry) GPCR (3sn6, 3uon, 4daj, 4dkl) |  |
| 2020 Emmanuelle Charpentier a Jennifer Doudna (Chemistry) CRISPR-Cas9 (4cmp, 4cmq) |  |

---
## PDB101 – Nobels


- 97

![](img/04_structure_determination/s106_img149.webp)
<span class="cite">Official RCSB PDB-101 educational resource, licensed under CC BY 4.0</span>

- https://pdb101.rcsb.org/learn/other-resources/structural-biology-and-nobel-prizes

---
## Nobel Prize in Chemistry 2012

<div class="cols">
<div>

- Brian K. Kobilka
- Robert J. Lefkowitz
- "for studies of G-protein-coupled receptors"

- **Robert J. Lefkowitz (Duke Univ.):** 2012 Nobel Prize in Chemistry for foundational studies of G-protein-coupled receptors (GPCRs).

- **Brian K. Kobilka (Stanford Univ.):** 2012 Nobel Prize in Chemistry for solving the crystal structure of the active $\beta_2$-adrenergic receptor–$G_s$ complex (`PDB: 3SN6`).

</div>
<div>

![](img/04_structure_determination/gpcr_gs_3sn6_pdbe.png)
<span class="cite">EMBL-EBI PDBe (3SN6 β₂AR–Gs complex, CC BY 4.0)</span>

</div>
</div>

---
## Validation methods – servers

| Program | Reference | Protein/NA | URL |
| --- | --- | --- | --- |
| ANOLEA | Melo and Feytmans, 1998 | Protein | www.fundp.ac.be/sciences/biologie/bms |
| PROCHECK,PROVE, WHAT IF | EU 3-D Validation Network, 1998 | Protein | ebi.ac.uk |
| DACA | Vriend and Sander, 1993 | Protein | cmbi1.cmbi.kun.nl:1100/WIWWWI/oldqua.html |
| ERRAT | Colovos and Yeates, 1993 | Protein | www.doe-mbi.ucla.edu/Services/ERRAT |
| MC-Annotate | Gendron, Lemieux, and Major, 2001 | RNA | www-lbit.iro.umontreal.ca/mcannotate |
| MOLEMAN2 | Kleywegt, 1997 | Protein (Caplha) | xray.bmc.uu.se/cgi-bin/gerard/ |
| Verify3D | Bowie, Luthy and Eisenberg, 1991 | Protein | www.doe-mbi.ucla.edu/Services/Verify 3D |

- R.A. Laskowski – Structural quality assurance

---
- GROUP WORK AT THE BOARD

- Audit four structures

- Each group opens one entry, reads the validation report and reports back: resolution, R/R-free, worst percentile, missing residues, and what the structure may be used for.


- 1

- 1AKE closed, with AP5A


- 2

- 4AKE open, apo


- 3

- 3PTB trypsin + benzamidine


- 4

- 1BRS barnase–barstar

- Then all four groups answer one question: which of these would you pick as a docking target, and why?

---
## Validation methods – programs

| Program | Reference | URL |
| --- | --- | --- |
| ADIT | PDB | pdb.rutgers.edu/software |
| ERRAT | Colovos and Yeates, 1993 | www.doe-mbi.ucla.edu/People/Yeates/Gallery/Errat.html |
| PROCHECK | Laskowski et al., 1993 | www.biochem.ucl.ac.uk/∼roman/procheck/procheck.html |
| PROVE | Pontius, Richelle, and Wodak, 1996 | www.ucmb.ulb.ac.be/SCMBB/PROVE |
| SQUID | Oldﬁeld, 1992 | www.yorvic.york.ac.uk/∼oldﬁeld/squidmain.html |
| WHATCHECK | Hooft et al., 1996 | www.cmbi.kun.nl/gv/whatcheck |
| WHAT IF | Vriend, 1990 | www.cmbi.kun.nl/whatif |

- R.A. Laskowski – Structural quality assurance

---
- EXIT TICKET

- Name one claim about your structure that would survive without any additional experiment, and one that would not.

- The second one is the more interesting half of the answer.

- Before the lab: download the validation report for one entry of your choice.
