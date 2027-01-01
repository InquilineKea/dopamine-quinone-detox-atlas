# Dopamine Quinone Detoxification Atlas — Quinone Catchers

**[Reaction-path archive: 22 additional IRC sets](https://inquilinekea.github.io/dopamine-quinone-detox-atlas/irc-archive/).** 1,550 archived geometries; rotatable 3D trajectories, evidence classes and Marcus four-point readiness.

**Intercepting reactive dopamine metabolites without NQO1: a quantum-chemistry interim report**

**Preliminary, AI-assisted work; not peer reviewed.** Every calculation, script
and line of prose here was produced by the Devin coding agent on 2026-12-25 and
2026-12-26; apart from this disclosure, every commit that carries content is the agent's. The human
contribution was the question and the scope. Nothing has been independently
checked, and as section 4 records, two of the six experimental comparisons were
not reproduced.

**Status: interim and incomplete.** Everything here was computed on one cloud VM (8 CPU cores, 31 GB RAM, one NVIDIA T4). Numbers are in kcal/mol at 298 K and a 1 M standard state unless stated. Every table can be regenerated from the files in this repository. The interactive lab notebook is served at [https://inquilinekea.github.io/dopamine-quinone-detox-atlas/](https://inquilinekea.github.io/dopamine-quinone-detox-atlas/) (source: `notebook/da-detox-notebook.html`).

**Later follow-up (December 30; separately authored AI-assisted planning, no new calculations):** [Elementary reaction paths and DFT reuse](https://inquilinekea.github.io/dopamine-quinone-detox-atlas/transition-state-reuse-plan.html). Includes missing-path inventory, a workload sensitivity calculator, and validation/reuse criteria; not part of the original Devin hackathon results.

**New actual fixed-coordinate crosscheck (December 31):** [Vitrify gas vs archived aqueous paths and NAC/NACET endpoints](https://inquilinekea.github.io/dopamine-quinone-detox-atlas/vitrify-crosscheck/). Reports seven geometry series and eight component energies, including adverse sign disagreements, exact coordinates and provenance; not a new kinetic or saddle study.

## Prioritized next campaigns — December 30, 2026 (follow-up plan)

This dated follow-up is an AI-assisted research plan, not original hackathon results and not a claim of novelty. Review the newest archived artifacts before running anything. No new calculations were submitted. [Standalone interactive TS reuse and validation plan](https://inquilinekea.github.io/dopamine-quinone-detox-atlas/transition-state-reuse-plan.html) · [Extended computation roadmap](https://thealexkchen.github.io/dopamine-quinone-computation-roadmap.html#elementary-ts-priorities) · [Cross-project audit](https://github.com/InquilineKea/dopamine-quinone-detox-atlas/blob/main/CROSS_PROJECT.md).

### Campaign 0 — finish and reuse what exists

- Preserve the three validated cyclization/C5/C2 methanethiolate saddles, the two methylamine paths (reverse IRC incomplete; endpoint minimizations available), and the independent CGA H-transfer saddle. Reuse matched geometries, Hessian modes, atom mappings and electronic-state data; avoid counting the same TS refined by multiple methods as new.
- Complete the full Hessian, intended imaginary mode and endpoint verification for ascorbate → dopamine semiquinone. Only search afresh if the candidate fails. Reconcile the CGA lower/higher SCF solutions on the same geometries. Neither is allocated a fresh search by default.
- Recover partial/capped jobs and newest archived results first. A finished workflow or favorable endpoint is not proof of a reaction rate.

### Campaign 1 — actual cysteine regioselectivity and product conversion (first priority)

The earlier C2 methanethiolate contact barrier is lower than C5 (4.0 vs 5.8 kcal/mol at the higher hybrid level), yet the experimentally reported product distribution favors C5. This is one of the project's failed experimental comparisons. The [Jameson et al. 2004 primary kinetics study](https://pubmed.ncbi.nlm.nih.gov/14985818/) identifies a reversible cysteine–dopaminoquinone complex followed by conversion to product; the reported decomposition rates for cysteine and mercaptoacetate were 1830 ± 50 and 69.3 ± 0.02 s⁻¹ respectively in that assay. The authors propose an effect of cysteine's positively charged amino group. This is a stronger anchor than simply modeling another thiolate.

- Candidate searches: actual cysteine C5 and C2, conditional C6 if it has a resolvable barrier (2–3), plus the subsequent product-forming conversion (1–2). Verify actual atom mapping, species, encounter/reference conventions and exact product.
- A monotone C6 scan is not a barrier or a reason to force a saddle. Test a shared reaction model where justified and reconcile measured products/kinetics separately.

### Campaign 2 — complete the radical repair comparison

- Ascorbate → dopamine semiquinone: existing partial-Hessian stationary point, 3.3 versus 8.8 kcal/mol electronic barrier on existing geometries; full Hessian and endpoint verification required before reusing it as a reference.
- Caffeate → dopamine semiquinone: endpoints exist; unsuccessful saddle search, no reported barrier. Allocate one new reference-state search only after confirming distinct endpoints and electronic-state control.
- Ascorbate → cyclic aminochrome semiquinone: separate acceptor, mapped preliminary scans but not a completed DFT saddle in the inspected artifacts. One conditional search after the preceding validation.
- CGA → dopamine semiquinone: electronic states, not just solvent. Resolve on matched archive geometries; do not duplicate searches without diagnostic reason.

### Campaign 3 — capture versus fate for NAC, NACET and authentic glutathionyl aminochrome

- NAC carboxylate vs NACET neutral ester: matched endpoint energetics for aminochrome C4 trapping and reoxidation are already recorded. They are not kinetic rankings. Two conditional reference paths for the capture comparison; product-fate step allocated only if a source-validated endpoint is established.
- Independent falsification: [GSTM2 primary study](https://pubmed.ncbi.nlm.nih.gov/9038184/) identifies 4-S-glutathionyl-5,6-dihydroxyindoline and reports resistance to oxygen, superoxide and peroxide under its test conditions. Existing computed favorable oxidation does not establish reaction kinetics. Confirm authentic product identity, complete matched four-state cycle and compare redox-state-specific kinetics. Outer-sphere electron transfer may need reorganization/coupling analysis and measurements rather than a conventional adiabatic TS.
- Persulfide → cyclic SQ: only proceed after distinct mapped donor-H/acceptor-H basins are verified (one conditional search).
- One exact adduct maturation or termination branch (1–2) and hydrated closure/proton relay alternative (1–2) only if they resolve remaining ranking/validation ambiguity.

### Workload and decision gates

**First tranche: 4–6 fresh reference-state TS search candidates** (cysteine capture 2–3 + post-addition conversion 1–2 + caffeate 1), after existing ascorbate validation. **Broader conditional list: 10–14** (first tranche + cyclic SQ ascorbate 1 + NAC/NACET 2 + persulfide 1 + adduct maturation 1–2 + hydrated closure/relay 1–2). These are estimates of candidate searches, not confirmed elementary mechanisms, run counts, credits, or completed simulations. The count excludes repeat methods, alternative microstate/solvent motifs, verification and independent refinements; reduce it when reused paths, barriers absent at the relevant level, or new evidence make a search unnecessary. Not every oxidation requires TS search.

For each accepted route retain exact reactant, product, TS guess/refined structure, relevant imaginary mode, complete endpoint evidence, charge/multiplicity, state-specific density guesses, solvation and standard-state convention, method, basis, grid, and cost. Use literature kinetics where measured. No blanket repeated calculations and no paid submissions without approval. Read the [standalone plan](https://inquilinekea.github.io/dopamine-quinone-detox-atlas/transition-state-reuse-plan.html) for the workload model and reuse criteria.

Abbreviations: DA dopamine, DAQ dopamine o-quinone, DASQ dopamine semiquinone, AC aminochrome, ACSQ aminochrome semiquinone, LAC leukoaminochrome, DHI 5,6-dihydroxyindole, GSH glutathione, NAC N-acetylcysteine, DHLA dihydrolipoic acid, MeS⁻/MeSH methanethiolate/methanethiol (protein-cysteine model), MeNH₂ methylamine (protein-lysine model).

## 1. What was asked and what was done

The question: which small molecules can intercept reactive dopamine metabolites (quinones, semiquinones, the aldehyde DOPAL) independently of the enzyme NQO1, by which mechanism, and do the products create new problems (reoxidation, redox cycling, glutathione consumption)?

| Item | Count |
|---|---|
| Species built and verified (charge, multiplicity, connectivity after optimisation) | 112 of 116 |
| CPU DFT single points (PBE0-D3BJ and ωB97X-D3BJ, def2-TZVPD gas; SMD water at def2-SVPD) | 448, none unconverged |
| Reactions with composite aqueous free energies | 99 of 99 |
| GPU DFT optimisation + analytic-Hessian jobs (PBE0-D3BJ/def2-SVPD, SMD water) | 77 |
| Transition states with exactly one imaginary mode and distinct minima on both sides | 3 (cyclisation, thiolate at C5, thiolate at C2) |
| AIMNet2-NSE benchmark reactions | 79 |

## 2. Methods

- **Structures:** RDKit conformers, GFN2-xTB/ALPB(water) optimisation (xTB 6.7.1), connectivity re-checked after optimisation.
- **Composite reaction free energies:** gas-phase DFT energy (PBE0-D3BJ or ωB97X-D3BJ, def2-TZVPD, PySCF 2.15.1) + SMD(water) solvation free energy (PBE0-D3BJ/def2-SVPD) + GFN2-xTB RRHO thermal term + 1 atm → 1 M correction. Reactions that release or consume a proton use an aqueous proton free energy of −265.9 kcal/mol and are then shifted to pH 7.4.
- **GPU level:** GPU4PySCF 1.9.3, PBE0-D3BJ/def2-SVPD in SMD water, geomeTRIC optimisation, analytic Hessian, quasi-RRHO free energies. Radicals are unrestricted.
- **Transition states:** located from GFN2-xTB relaxed scans, refined at the GPU level, confirmed by one imaginary mode, then displaced ±0.3 Å along that mode and minimised both ways. Added 2026-12-27: DFT path following (IRC) from the cyclisation, C5- and C2-thiolate and both methylamine saddle points (section 3a).
- **Cross-level check:** single points on the same GPU geometries with PBE0-D3BJ/def2-TZVPD, ωB97X-D3BJ/def2-SVPD and ωB97X-D3BJ/def2-TZVPD, all in SMD water.
- **ORCA was not run here** (no licensed download was available). Added 2026-12-28: the ORCA 6.1.1 results of three related repositories were compared with matched GPU4PySCF/PySCF calculations on the ORCA geometries; see [CROSS_PROJECT.md](CROSS_PROJECT.md) and section 3b.

## 3. Barriers: working level versus larger basis and a range-separated hybrid

ΔG‡ from the pre-reactive complex (or from the reactant conformer for cyclisation), same geometries and thermal terms at every level.

| Step | PBE0/SVPD (working) | PBE0/TZVPD | ωB97X-D/SVPD | ωB97X-D/TZVPD | Imaginary mode |
|---|---|---|---|---|---|
| DAQ cyclisation (free amine, N→C6) | 9.8 | 11.2 | 14.5 | 15.9 | 263i cm⁻¹ |
| MeS⁻ addition at C5 of DAQ | 4.2 | 3.7 | 6.2 | 5.8 | 228i cm⁻¹ |
| MeS⁻ addition at C2 of DAQ | 1.7 | 1.8 | 3.8 | 4.0 | 181i cm⁻¹ |
| MeS⁻ at C5, relative to separated ions (1 M) | −13.3 | −10.5 | −5.2 | −2.3 | |
| MeS⁻ at C2, relative to separated ions (1 M) | −15.6 | −12.0 | −6.9 | −3.1 | |

- The working level underestimates barriers: by about 6 for cyclisation and about 2 for thiolate addition, relative to ωB97X-D3BJ/def2-TZVPD.
- Relative to separated quinone cation + thiolate anion there is no free-energy barrier at any level, but that reference depends on the ion-pair binding energy, which changes by about 9–12 kcal/mol across the four levels. It should be read as "at or near diffusion control", not as a number. The same under-solvation of small anions that spoils the thiol pKa (section 12) makes every "quinone + thiolate" energy relative to separated ions too negative, including the −17 adduct energies in section 4.
- **C6 thiolate addition:** the saddle search converged to a minimum (no imaginary mode). A constrained S–C6 scan from 3.5 to 1.9 Å in 0.2 Å steps falls monotonically by 16.3 kcal/mol (electronic energy, working level). No C6 barrier exists at this level and none is quoted.
- GFN2-xTB barriers were not reliable: 3.5 for cyclisation, and it predicted C5 thiolate addition to be uphill (+5.9) where DFT gives −6.5.

## 3a. Path following and amine addition (added 2026-12-27)

IRC at PBE0-D3BJ/def2-SVPD/SMD from each saddle point; energies relative to the saddle, kcal/mol.

| Saddle point | Reactant end | Product end |
|---|---|---|
| Cyclisation (N–C6) | 3.67 Å, −8.0 | 1.50 Å, −18.1 |
| MeS⁻ at C5 (S–C) | 2.98 Å, −4.1 | 1.86 Å, −10.8 |
| MeS⁻ at C2 (S–C) | 2.79 Å, −1.1 | 1.87 Å, −7.2 |

The cyclisation paths stopped at the 80-step cap with residual forces near zero.

Methylamine (neutral, lysine side-chain model) + dopamine quinone. Both saddle points have one imaginary mode on the forming N–C bond (381i at C5, 139i cm⁻¹ at C6). ΔG‡ from each site's own contact complex, same geometries at every level:

| Site | PBE0/SVPD | PBE0/TZVPD | ωB97X-D/SVPD | ωB97X-D/TZVPD | ΔG complex → adduct (ωB97X-D/TZVPD) |
|---|---|---|---|---|---|
| C5 | 11.5 | 12.0 | 14.6 | 15.1 | −1.5 |
| C6 | 4.7 | 5.8 | 9.1 | 10.2 | +0.4 |

- The amine barrier (10–15) is well above the thiolate barrier (4–6), in line with the experimental order lysine ≪ cysteine, and the zwitterionic amine adduct is about thermoneutral.
- The reverse-direction IRC runs for both amine saddle points were cut off by a machine restart and finished by plain minimisation from the last path point; all four endpoints are minima.
- The lysine deprotonation cost at pH 7.4 is not included.

## 3b. H-atom transfer to the dopamine semiquinone and cross-engine checks (added 2026-12-28)

Full tables, sources and caveats are in [CROSS_PROJECT.md](CROSS_PROJECT.md). Electronic barriers from the reactant complex, kcal/mol.

| System | Result |
|---|---|
| Chlorogenate donor, ORCA geometries, ωB97M-V/def2-SVP gas | ORCA 14.81, GPU4PySCF 14.79; same ⟨S²⟩ (0.781 / 0.795) and spin distribution |
| Same, SMD water | ORCA 15.05, GPU4PySCF 15.02 (lowest SCF solution; 21.15 from the default starting density) |
| Catechol pair, ωB97M-V/def2-TZVP | ORCA 14.33, PySCF 14.35 |
| Catechol pair vs DLPNO-CCSD(T) 14.88 (ORCA) | ωB97X-D3BJ 14.85 (lowest SCF solution; 24.3 from the default starting density), PBE0-D3BJ 11.11 |
| Stacked-phenol pair vs DLPNO-CCSD(T) 20.14 (ORCA) | ωB97X-D3BJ 16.78, ωB97M-V 16.39, PBE0-D3BJ 10.61 |
| Ascorbate donor, PBE0-D3BJ/def2-SVPD/SMD geometries | PBE0 3.3 (ΔE −7.0); ωB97X-D3BJ/def2-SVPD 8.8 (ΔE −8.6); ⟨S²⟩ 0.757–0.781 |
| Caffeate donor | no barrier: saddle search failed (ΔE −6.6 between optimised complexes) |
| Chlorogenate donor, own geometries | not possible: gradient exceeds GPU memory |

- The ascorbate saddle rests on a partial finite-difference Hessian (transferring H and its two oxygens: one negative eigenvalue, 795i cm⁻¹). A full Hessian exceeds GPU memory, so a second imaginary mode is not excluded, and there is no thermal correction or path following. The def2-TZVPD single points also exceeded GPU memory.
- PBE0 spreads the spin over both fragments at H-transfer saddle points and gives barriers 4–10 below the correlated references; PBE0 H-transfer barriers are lower bounds only.
- Range-separated single points on H-transfer saddle points can converge to a higher, spin-delocalised SCF solution; several starting densities are required.

## 4. Comparison with experiment

The experimental values below were taken from reviews and abstracts found by web search. **The primary papers behind the two 1976 numbers have still not been read** — Tse, McCreery & Adams, *J. Med. Chem.* 1976, **19**, 37–40 ([doi:10.1021/jm00223a008](https://doi.org/10.1021/jm00223a008)) is paywalled and is not in PubMed Central — so those citations remain second-hand.

What has since been checked, 29 December 2026:

- **The cyclisation anchor holds.** Umek et al., *Front. Mol. Neurosci.* 2018, **11**, 467 ([doi:10.3389/fnmol.2018.00467](https://doi.org/10.3389/fnmol.2018.00467), open access) quote the same 1976 measurement to three figures: k = 0.147 s⁻¹, half-life 4.7 s, and an activation barrier of 18.5 kcal/mol at pH 7.4. Eyring on 0.147 s⁻¹ gives 18.59 kcal/mol at 298 K, so the 0.15 and 18.6 used here are the same number, and that pair is consistent only near 25 °C, not 37 °C.
- **Two cautions the anchor carries that this repo did not.** The 1976 experiments were run with magnesium ions present, which Umek et al. say may shift the kinetics; and their own calculated barrier is 21.0 kcal/mol, 2.5 above experiment, which they put down to error in the computed ion hydration free energy rather than to the measurement. That is the same class of error flagged here for the continuum pKa.
- **The assumed amine pKa has a measured value, and it matches.** The pKa of 9.6 used below and in `scripts/network.py` was labelled assumed. The amine pKa of dopamine *ortho*-quinone was measured at 9.58 by Young & Babbitt, *J. Org. Chem.* 1983, **48**, 562–566 ([doi:10.1021/jo00152a029](https://doi.org/10.1021/jo00152a029)), as cited by Umek et al. No value was changed: 9.6 and 9.58 differ by about 5% in the free-amine fraction, well inside the other uncertainties here.
- **The relative rates were quoted correctly.** Ito, Sugumaran & Wakamatsu, *Int. J. Mol. Sci.* 2020, **21**, 6080 ([doi:10.3390/ijms21176080](https://doi.org/10.3390/ijms21176080), open access) states that at pH 7.4 cysteine and glutathione react faster than the intramolecular cyclisation by 2100 and 1400 times, that lysine has a relative rate of 0.47, and that glutathione addition proceeds a little faster than ascorbate reduction. The 2000× figure behind the cysteine rate constant is that review's own summary of Jameson et al. 2004 at 50 µM cysteine.
- **A closer reference for the cyclisation step exists.** Jameson et al. 2004 compare thiol addition against ring cyclisation using El-Ayaan, Herlinger, Jameson & Linert, *J. Chem. Soc., Dalton Trans.* 1997, 2813–2818 ([doi:10.1039/a701054k](https://doi.org/10.1039/a701054k)), not Tse 1976. That abstract gives iron(III) complexation constants but no cyclisation rate, so reading the paper itself is the next step for a first-hand number.

**No calculated or experimental number in this section was changed.** The checks above added sources and cautions only.

| Experimental observation | Source as quoted | Calculation | Verdict |
|---|---|---|---|
| DAQ cyclises at about 0.15 s⁻¹ at pH 7.4 (apparent ΔG‡ 18.6) | Tse, McCreery, Adams, J. Med. Chem. 1976, 19, 37; via Zucca et al. 2017, and quoted as 0.147 s⁻¹ / 18.5 kcal/mol by Umek et al. 2018 | ωB97X-D3BJ/def2-TZVPD gives 15.9 for the free amine; subtracting the amine deprotonation cost at pH 7.4 from experiment gives 15.6 **if** the amine pKa is 9.6 (measured at 9.58 by Young & Babbitt 1983; the continuum value here is 11.0 and is known to be biased) | Agrees, and the pKa it rests on is a measurement rather than an assumption; the working level (9.8) still does not |
| Cysteine and GSH react 2100× and 1400× faster than cyclisation | Tse 1976, as quoted by Ito, Sugumaran, Wakamatsu 2020 | Thiolate addition has a 4–6 barrier from the complex and none above separated reactants | Trend reproduced |
| Cysteine forms a reversible complex (K ≈ 1.1×10⁻³) that decays at 1830 s⁻¹ (ΔG‡ ≈ 13) | Jameson et al., Org. Biomol. Chem. 2004 | C–S bond formation from the complex costs only 4–6 | Suggests the measured step is not C–S bond formation (proton transfer or rearrangement); not computed |
| Lysine reacts 0.47× as fast as cyclisation | Tse 1976, as above | Amine Michael adduct (zwitterion) is uphill by +3.6 (C5) to +5.5 (C6); thiolate adduct is −17. Final amine product is −23.6 from free base | Consistent in direction; no amine barrier was computed |
| Cysteinyl-dopamine isomers 5-S : 2-S : 6-S ≈ 83 : 16 : 1 | Ito et al. reviews | Direct thiolate adducts are isoenergetic (C5 −16.8, C2 −17.0, C6 −16.9); the C2 barrier is about 2 below C5; C6 has no barrier. Final thioethers favour C5 (MeSH: −23.6 vs −21.1 and −22.1; NAC: −31.0 vs −24.3 and −24.8). Thiyl-radical adducts: C2 −13.9, C5 −11.8, C6 −7.9 | **Not reproduced kinetically.** Only product stability favours C5; the radical route correctly disfavours C6 but still prefers C2 |
| 5-S-cysteinyl-dopamine is more easily oxidised than dopamine | Shen and Dryhurst, Bioorg. Chem. 1995 | Adduct + DAQ → adduct quinone + DA is uphill: +3.7 (methyl), +4.4 (NAC), +5.1 (GSH) | **Not reproduced.** Sign is wrong by a few kcal/mol; see limitations |

## 5. Reaction free energies at pH 7.4 (mean of the two functionals)

**Covalent trapping of quinones**

| Reaction | ΔG |
|---|---|
| DAQ + NAC → 5-S / 2-S / 6-S adduct | −31.0 / −24.3 / −24.8 |
| DAQ + GSH → 5-S-glutathionyl-DA | −25.1 |
| DAQ + MeSH → 5-S / 2-S / 6-S | −23.6 / −21.1 / −22.1 |
| DAQ + MeNH₂ (free base) → 6-amino adduct | −23.6 |
| AC + MeSH → 4-S / 7-S adduct | −6.2 / −6.0 |
| AC + cysteine → 4-S adduct | −4.0 |
| AC + DHLA → 4-S adduct | +0.3 |
| DOPAL quinone + MeS⁻ → C5 / C6 Michael adduct | −16.4 / −17.4 |

Aminochrome is a far weaker electrophile towards thiols than dopamine quinone.

**Reduction and radical interception**

| Reaction | ΔG |
|---|---|
| DAQ + ascorbate → DASQ + ascorbyl radical | −0.6 |
| DASQ + ascorbate → DA + ascorbyl radical | −9.1 |
| DAQ + DHLA → DA + lipoate (2e⁻/2H⁺) | −29.6 |
| AC + DHLA → LAC + lipoate | −9.4 |
| DASQ + caffeate / chlorogenate | −1.9 / −0.1 |
| DASQ + urate / resveratrol | +1.6 / +1.6 |
| DASQ + ergothioneine / melatonin / phenol (control) | +6.1 / +8.4 / +8.0 |
| DASQ + DHLA / MeSH / cysteine / NAC / GSH (thiyl radical formed) | +9.3 / +9.5 / +10.3 / +11.2 / +12.1 |
| ACSQ + ascorbate | +5.1 |
| ACSQ + any other candidate | +12 to +26 |
| 2 DASQ → DA + DAQ (disproportionation) | −8.5 |

Thiols trap the quinone but cannot reduce the semiquinone by H-atom transfer; ascorbate and the catechol acids can. No candidate reduces the aminochrome semiquinone downhill by H-atom transfer.

**Aldehyde (DOPAL) trapping**

| Reaction | ΔG |
|---|---|
| DOPAL + cysteine → thiazolidine + H₂O (zwitterion; anion diastereomers) | −7.8; −13.3 / −15.1 |
| DOPAL + cysteine → hemithioacetal | −1.7 |
| DOPAL + carnosine (amine) → Schiff base / enamine / carbinolamine | −11.3 / −5.3 / −5.4 |
| DOPAL + MeNH₂ → Schiff base / enamine (lysine model) | −4.4 / −2.4 |
| DOPAL + serine → oxazolidine (negative control) | +0.9 |
| DOPAL + H₂O → gem-diol | +0.3 |

Pyridoxamine and aminoguanidine adducts with DOPAL were built as species but their condensation reactions are not in the completed set.

## 6. Counter-screen: reoxidation and redox cycling

| Reaction | ΔG | Reading |
|---|---|---|
| 6-amino-DA adduct + DAQ → adduct quinone + DA | −15.1 | Lysine-type adducts are readily reoxidised: redox-cycling flag |
| 4-S-thioether of leukoaminochrome + DAQ → 4-S-aminochrome + DA | −17.4 | Aminochrome thiol adducts are reoxidised by DAQ |
| same, oxidant aminochrome | +2.8 | not by aminochrome itself |
| Leukoaminochrome + DAQ → aminochrome + DA | −20.2 | Cyclisation product is immediately oxidised (known chemistry) |
| DHI + DAQ → indolequinone + DA | −1.8 | near thermoneutral |
| DOPAL + DAQ → DOPAL quinone + DA | +0.1 | thermoneutral exchange |
| Caffeate / chlorogenate + DAQ → their quinones + DA | +1.8 / +3.3 | protectant quinones form reversibly: they become electrophiles themselves |
| 5-S-thioether adducts (methyl / NAC / GSH) + DAQ | +3.7 / +4.4 / +5.1 | computed uphill; experiment says the opposite |
| DASQ + O₂ → DAQ + HO₂• | +13.3 | |
| ACSQ + O₂ → AC + HO₂• | +7.4 | aminochrome semiquinone is the easier O₂ reducer |
| Caffeate / chlorogenate semiquinone + O₂ | +17.0 / +16.7 | |
| Ascorbyl radical + O₂ → dehydroascorbate + superoxide | +21.7 | |
| DA + O₂ → DAQ + H₂O₂ (net) | +8.1 | |

GPU-level values (DFT geometries and frequencies) for part of this set are in section 9; they move the 5-S-thioether and caffeate exchanges to within 1 kcal/mol of zero.

## 7. Open-shell diagnostics

All 26 radical species converged at both functionals. ⟨S²⟩ for doublets (ideal 0.750):

| Group | PBE0 | ωB97X-D |
|---|---|---|
| Thiyl radicals (MeS, NAC, Cys, GSH, DHLA), HO₂, superoxide | 0.755–0.758 | 0.754–0.757 |
| Ascorbyl, urate radical | 0.758–0.759 | 0.761–0.763 |
| DA and aminochrome semiquinones | 0.764–0.784 | 0.775–0.799 |
| Caffeate, chlorogenate, phenoxyl radicals | 0.786–0.802 | 0.814–0.827 |
| Thiyl-radical adducts of DAQ | 0.783–0.800 | 0.785–0.814 |
| Resveratrol radical (worst case) | 0.822 | 0.873 |
| O₂ triplet (ideal 2.000) | 2.010 | 2.009 |

Spin sits where expected: 71–86 % on sulfur in thiyl radicals, on the two ring oxygens and ortho/para carbons in semiquinones (largest single atom 0.33 on O in DASQ). Spin-density maps for each radical are in the notebook. The two functionals agree on the spin distribution for every species. No H-atom-transfer or PCET **barrier** was computed; only reaction free energies are reported, and only from hybrid functionals.

## 8. Concentration- and pH-dependent network model

`scripts/network.py`. Rate constants for DAQ + cysteine, GSH, lysine and cyclisation are anchored to the experimental values in section 4; thiolate and free-amine fractions follow Henderson–Hasselbalch. **Assumed inputs:** amine pKa 9.6; ascorbate rate constant set slightly below GSH from a review statement; NAC and protein cysteine given cysteine's intrinsic thiolate rate; pools of ascorbate 1 mM, cysteine 50 µM, protein Cys 100 µM, protein Lys 5 mM.

Fraction of DAQ consumed by each channel:

| pH | GSH | → GSH adduct | → reduced by ascorbate | → free Cys | → protein Cys | → protein Lys |
|---|---|---|---|---|---|---|
| 5.6 | 2 mM | 3.9 % | 95.7 % | 0.16 % | 0.20 % | <0.01 % |
| 7.4 | 0 | 0 | 82.6 % | 7.4 % | 9.8 % | 0.17 % |
| 7.4 | 0.1 mM | 9.0 % | 75.2 % | 6.8 % | 8.9 % | 0.15 % |
| 7.4 | 2 mM | 66.5 % | 27.7 % | 2.5 % | 3.3 % | 0.06 % |
| 7.4 | 5 mM | 83.2 % | 13.9 % | 1.3 % | 1.6 % | 0.03 % |
| 8.0 | 2 mM | 83.8 % | 9.8 % | 2.6 % | 3.8 % | 0.08 % |

- Cyclisation to aminochrome is negligible (<0.01 %) whenever millimolar ascorbate or GSH is present; it only matters when both are depleted.
- With no other scavenger, holding protein adduction below 1 % of the DAQ flux at pH 7.4 needs about 10 mM GSH, 7 mM cysteine, 12 mM ascorbate or 94 mM NAC. NAC is a poor direct quinone trap at pH 7.4 because of its high thiol pKa.
- GSH trapping consumes one GSH per quinone irreversibly; ascorbate reduction regenerates dopamine and is the only one of these channels that does not create a covalent product.
- Semiquinone fate (upper-bound rates from computed ΔG and an assumed 10⁷ M⁻¹s⁻¹ ceiling): ascorbate at 1 mM dominates by about two orders of magnitude over urate (0.3 mM) and the catechol acids (10 µM); thiols and O₂ are negligible.

## 9. GPU-level results

77 species and stationary points were optimised with analytic Hessians on the T4 (PBE0-D3BJ/def2-SVPD, SMD water); all minima used below have no imaginary mode. The table compares fully-DFT free energies at this single level with the composite two-functional mean of section 5 and 6, for every reaction whose species are all done. Proton-releasing reactions are left out (section 12).

| Reaction | GPU level (PBE0/SVPD, DFT frequencies) | Composite (two-functional mean, xTB thermal) |
|---|---|---|
| DAQ + MeSH → 5-S-Me-DA (protein Cys model) | -30.5 | -23.6 |
| DAQ + MeSH → 2-S-Me-DA | -29.1 | -21.1 |
| DAQ + MeSH → 6-S-Me-DA | -30.7 | -22.1 |
| DAQ + MeNH2 → 6-NHMe-DA (protein Lys model, free base) | -32.7 | -23.6 |
| AC + MeSH → 4-S-Me-dihydroxyindoline | -10.4 | -6.2 |
| DAQ + AscH- → DASQ(H) + Asc.- (net H-atom transfer) | -4.1 | -0.6 |
| DASQ(H) + AscH- → DA + Asc.- | -9.4 | -9.1 |
| 2 DASQ(H) → DA + DAQ | -5.3 | -8.5 |
| DASQ(H) + caffeate → DA + caffeate semiquinone | -2.4 | -1.9 |
| DASQ(H) + NAC → DA + NAC thiyl | 5.9 | 11.2 |
| DAQ (free amine) → leukoaminochrome | -31.6 | -26.6 |
| leukoaminochrome + DAQ → aminochrome + DA (redox exchange) | -22.6 | -20.2 |
| caffeate + DAQ → caffeate quinone + DA | -0.5 | 1.8 |
| DASQ(H) + urate → DA + urate radical | 3.0 | 1.6 |
| DASQ(H) + MeSH → DA + MeS. (protein Cys model) | 5.6 | 9.5 |
| ACSQ(H) + AscH- → LAC + Asc.- | 5.0 | 5.1 |
| ACSQ(H) + caffeate → LAC + caffeate semiquinone | 12.0 | 12.3 |
| ACSQ(H) + NAC → LAC + NAC thiyl | 20.3 | 25.4 |
| ACSQ(H) + urate → LAC + urate radical | 17.3 | 15.8 |
| ACSQ(H) + DA → LAC + DASQ(H) (radical exchange) | 14.4 | 14.2 |
| DASQ(H) + O2 → DAQ + HO2. | 17.2 | 13.3 |
| ACSQ(H) + O2 → AC + HO2. | 9.0 | 7.4 |
| caffeate semiquinone + O2 → caffeate quinone + HO2. | 19.1 | 17.0 |
| Asc.- + O2 → DHA + O2.- (electron transfer) | 21.6 | 21.6 |
| DA + O2 → DASQ(H) + HO2. (autoxidation initiation) | 22.5 | 21.9 |
| 5-S-Me-DA + DAQ → 5-S-Me-DAQ + DA | 0.7 | 3.7 |
| 6-NHMe-DA + DAQ → 6-NHMe-DAQ + DA | -15.8 | -15.1 |
| 4-S-Me-dihydroxyindoline + DAQ → 4-S-Me-aminochrome + DA | -20.7 | -17.4 |
| 4-S-Me-dihydroxyindoline + AC → 4-S-Me-aminochrome + LAC | 1.9 | 2.8 |
| DAQ + MeS. → C5 thiyl-radical adduct | -17.9 | -11.8 |
| DAQ + MeS. → C6 thiyl-radical adduct | -13.8 | -7.9 |
| DAQ + MeS. → C2 thiyl-radical adduct | -19.1 | -13.9 |

- The two columns differ in three ways at once (one functional vs the mean of two, def2-SVPD vs def2-TZVPD, DFT vs xTB geometries and thermal terms), so differences of 3–8 kcal/mol are a measure of total method uncertainty, not a correction. Section 3 shows that PBE0/def2-SVPD overbinds relative to ωB97X-D/def2-TZVPD.
- Thermal corrections (G − E) from GFN2-xTB differ from DFT by a mean of 4.1 and up to 7.6 kcal/mol per species (41 species compared).
- Conclusions that hold at both levels: amine and aminochrome-thioether adducts are strongly reoxidised by DAQ (−15 to −21); thiols do not reduce the semiquinone (+6 to +11 for DASQ, +20 to +25 for ACSQ); no candidate reduces the aminochrome semiquinone; semiquinone + O₂ is uphill.
- Conclusions that are level-dependent: reoxidation of the 5-S-thioether by DAQ (+0.7 here, +3.7 composite) and of caffeate (−0.5 vs +1.8) is within error of zero, so these exchanges should be treated as reversible. That narrows, but does not remove, the disagreement with experiment on adduct oxidisability.
- 79 further species (large conjugates: glutathione, chlorogenic acid, NAC adducts, carnosine products) were queued for this level and not run; they are listed in `calc/gpu_queue_deferred.txt`.

## 10. AIMNet2-NSE benchmark

79 gas-phase reaction energies on identical geometries, reference ωB97X-D3BJ/def2-TZVPD:

| Comparison | n | MAE | RMSE | Max |
|---|---|---|---|---|
| AIMNet2-NSE, all | 79 | 2.2 | 2.8 | 7.8 |
| AIMNet2-NSE, closed-shell reactions | 44 | 1.8 | 2.1 | 4.7 |
| AIMNet2-NSE, radical reactions | 35 | 2.7 | 3.5 | 7.8 |
| PBE0-D3BJ vs ωB97X-D3BJ, for scale | 79 | 2.7 | 3.2 | 6.7 |

Usable for conformer and path pre-screening; the worst case is thiyl-radical formation from DHLA, so radical rankings still need DFT. Geometries and forces were not benchmarked, and it was not used to generate any number in this report.

## 11. Failures and negative results (all kept in the repository)

- Four species failed to build: zwitterionic pyridoxamine (proton transfers in every conformer), two methanethiolate adducts of aminochrome, and a water trimer.
- CPU DFT transition-state search was too slow (40–76 s per gradient, no step taken) and was replaced by the GPU workflow.
- Three concurrent GPU jobs ran out of memory when Hessian peaks overlapped; Hessians are now serialised.
- Methanethiol optimisation stalled on SMD gradient noise and needed a looser gradient criterion.
- The first methylammonium Hessian was numerically corrupt (10212i cm⁻¹); redone.
- xTB saddle searches for amine addition at C5 and for DOPAL-quinone C5 gave unusable saddles; amine at C6 had two imaginary modes.
- C6 thiolate: no saddle (section 3).
- The session was suspended three times, killing all jobs; queues were restarted each time and no finished result was lost.

## 12. Limitations

- **Proton-coupled numbers are unreliable.** Deprotonation free energies at pH 0, composite level vs the value implied by the experimental pKa: methanethiol 31.3 vs 14.1 (+17), NAC thiol 26.1 vs 13.0 (+13), cysteine thiol 21.0 vs 11.3 (+10), HO₂• 12.1 vs 6.5 (+6). With three explicit waters methanethiol improves to 19.0 (+5). Small anions are badly under-solvated by the continuum model, so any reaction that creates or destroys an anion by proton transfer carries an error of 5–17 kcal/mol. Reactions written between species of unchanged charge (most of sections 5 and 6) do not contain this term. An earlier progress note quoted this error as about 7; that compared a pH 7.4 number with a pH 0 number and was wrong.
- **Functional spread** between PBE0 and ωB97X-D is typically 2–5 kcal/mol on reaction free energies and up to 6 on barriers.
- **Thermal terms** in the composite table come from GFN2-xTB and differ from DFT by up to 5.8 kcal/mol for individual species.
- Two disagreements with experiment (5-S selectivity, adduct oxidisability) are unresolved. Both involve small energy differences (2–5 kcal/mol) within the error of the method, and proton-transfer or radical-chain steps that were not modelled.
- Methanethiolate and methylamine are minimal models of cysteine and lysine side chains; no protein environment is included.
- H-atom-transfer barriers: one system only (ascorbate), electronic energy, partial Hessian; caffeate and chlorogenate failed (section 3b). The only wavefunction-theory references are the two DLPNO-CCSD(T) pairs from the related ORCA repository.
- Literature values were not checked against primary sources.
- The network model's ascorbate rate constant, amine pKa and protein pool sizes are assumptions; its outputs are illustrative, not predictions.

## 13. Resources

| Resource | Use |
|---|---|
| CPU DFT single points | 448 jobs, 88 core-hours |
| GPU (one T4, two concurrent streams) | 36 GPU-job-hours of optimisation + Hessian |
| Disk | 1.2 GB of calculation output |

Typical GPU cost: 20–75 min per 20–30-atom species for optimisation plus analytic Hessian. The T4 is roughly on par with the 8 CPU cores for these diffuse-basis jobs; two concurrent streams gave about 1.2× the throughput of one, and three ran out of memory.

## 14. Repository layout

| Path | Content |
|---|---|
| `scripts/` | Structure building, CPU and GPU DFT drivers, queue workers, analysis, validation, network model, notebook builder |
| `structures/` | Per-species metadata, xTB geometries and conformer outputs |
| `calc/` | All calculation outputs: single-point JSON and logs, GPU optimisations, Hessian summaries, scans, transition states (SCF checkpoints and Hessian arrays are not in git) |
| `results/` | `reaction_energies.csv`, `validation.json`, `network.json`, `aimnet_bench.json` |
| `calibration/` | Four matched reactions with geometries, settings and ORCA input templates |
| `notebook/` | Notebook source, data and compiled HTML |
| `logs/` | Scheduler and GPU worker logs |
| `calc/gpu_queue_deferred.txt` | 79 GPU optimisation jobs that were queued but not run |


### Actual cysteine C5/C2 capture (Vitrify + DFT)

[Interactive comparison and exact input/results bundle](https://inquilinekea.github.io/dopamine-quinone-detox-atlas/cysteine-regioselectivity/). Gas-phase matched-coordinate calculations, one-imaginary-mode candidate saddles, sparse IRC, and six DFT reference points. Not a solution kinetics result.


### NAC/NACET capture: DAQ versus aminochrome

[Actual NAC thiolate DAQ C5/C2 and AC NAC/NACET pathway results](https://inquilinekea.github.io/dopamine-quinone-detox-atlas/nac-nacet-capture/), including experimental pH-dependent product distribution, matched ionic microstates, and explicit unsuccessful/mismatched candidate outcomes.
