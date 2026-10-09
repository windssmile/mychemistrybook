# Review — 5.5 Ionic Crystal Stability and Lattice Energy

- **Source:** `content/chapters/05-intermolecular-solids/05-05-lattice-stability-energy.md` (651 lines)
- **Blueprint target:** qualitative model of lattice energy from charge, radius and structure; Born–Haber deferred to 6.3.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Sign conventions, Madelung concept and Born–Landé equation correct. |
| Calculations | n/a | The Born–Landé equation is given but never evaluated. |
| Structure | 4.5 | Excellent "write the process first" approach to sign conventions. |
| Content depth | 3 | No Madelung constants, no numerical lattice energies, no Kapustinskii equation. |

## 1. Factual errors and calculation checks

Verified correct:

- Formation (negative) vs dissociation (positive) conventions; ΔH_diss = −ΔH_form.
- Coulomb potential V = z₁z₂e²/(4πε₀r).
- U_Coul = −N_A M|z₊z₋|e²/(4πε₀r₀); Madelung constant ≠ coordination number.
- Born repulsion B/rⁿ; equilibrium dU/dr = 0; Born–Landé U = −N_A M|z₊z₋|e²/(4πε₀r₀)·(1 − 1/n). Correct.
- Lattice energy (ΔU) vs lattice enthalpy (ΔH) differ by Δ(pV), which is not negligible because gaseous ions are involved. Correct and rarely stated.
- Hard-but-brittle explanation (like-charge contact after slip). Correct.

No errors found.

## 2. Structural issues

- Clean flow: definition → pair potential → why a pair is insufficient → Madelung → repulsion → Born–Landé → trends → properties → ΔU vs ΔH → limits → interface to 6.3.
- Section 8 (property links with caveats) is good but long relative to the quantitative core that is missing.
- Exercise template again uses 「本课练习 / 练习答案」 with single-layer answers (same as 5.4).

## 3. Content depth and coverage

The blueprint asks for a qualitative model, but the unit already presents the Born–Landé equation; not using it numerically is a missed opportunity, and the result is a unit without a single number.

- **Madelung constants table** is missing: NaCl 1.748, CsCl 1.763, zinc blende 1.638, wurtzite 1.641, fluorite 2.519, rutile ≈ 2.41. The table would directly support §4.1 ("M is not CN": compare CsCl 8-coordinate 1.763 with NaCl 6-coordinate 1.748 — tiny difference) and Exercise 7.
- **Worked Born–Landé example** (NaCl: M = 1.748, r₀ = 282 pm, n ≈ 8 → U ≈ −755 kJ mol⁻¹, vs Born–Haber ≈ −787 kJ mol⁻¹). This shows both the power of the model and its ~ 4 % deviation, which §10 discusses only verbally.
- **Kapustinskii equation** is the standard tool when the structure is unknown; fits §12's "comparison workflow".
- **Experimental lattice enthalpies** for a trend table (LiF 1037, NaF 923, NaCl 787, KCl 717, MgO ≈ 3800, CaO ≈ 3400 kJ mol⁻¹). These make the charge and radius effects in §7 visible and quantify "MgO ≈ 4–5× NaCl".
- **Covalency evidence**: the classic AgCl/AgI discrepancy between Born–Landé and Born–Haber values is the best evidence for §10 (polarisation), and it is also needed later for 9.x (silver halide solubility) and 16.5.

## 4. Other observations

- Diagnostic Q4 and Exercise 6 (±780 kJ mol⁻¹ from two textbooks) train the right habit of checking definitions.
- References include an IUCr Ewald summation paper — appropriate for the convergence remark in §3.

## 5. Action items (priority order)

1. Add a Madelung-constant table.
2. Add a worked Born–Landé calculation for NaCl and compare with the Born–Haber value.
3. Add a table of experimental lattice enthalpies and use it in the trend exercises.
4. Add the Kapustinskii equation (advanced box).
5. Add the AgX example as quantitative evidence of covalency.
