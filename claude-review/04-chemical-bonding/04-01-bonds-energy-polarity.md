# Review — 4.1 Chemical Bonds, Bond Energy and Bond Polarity

- **Source:** `content/chapters/04-chemical-bonding/04-01-bonds-energy-polarity.md` (730 lines)
- **Blueprint target:** potential energy curve, bond length, bond energy, electronegativity difference, bond-type continuum.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | No errors; precise treatment of D_e vs D₀, BDE vs mean bond enthalpy. |
| Calculations | n/a | No numerical calculations — even the bond-enthalpy exercise has no numbers. |
| Structure | 4 | Logical; the ASCII potential-energy "figure" is hard to read. |
| Content depth | 3 | Conceptually excellent; quantitatively empty (no bond energies, lengths or χ values). |

## 1. Factual errors and calculation checks

Verified correct:

- Potential-energy curve with r_e at the minimum; F = −dU/dr; zero-point vibration; D₀ < D_e.
- Bond breaking endothermic; overall exothermicity from new bond formation; ignition supplies activation energy (Instant check 2).
- Mean bond enthalpy estimate Δ_rH ≈ ΣD(broken) − ΣD(formed); stated as an approximation and not applicable to ionic lattices.
- H₂ + Cl₂ → 2HCl estimate expression (Exercise 3). Correct.
- Fajans-type polarisation trends; NaCl vs AlCl₃ (Al₂Cl₆ dimer); LiI more covalent than LiF. Correct.
- The 1.7 ΔEN threshold is correctly called a textbook convention, not a natural constant.

No errors found.

## 2. Structural issues

- The ASCII potential-energy curve (§1.1) is confusing: the right-hand branch rises from the minimum but never visibly approaches the U = 0 asymptote, and the label "相距很远：U → 0" floats above the axis on the left side. This is the single most important figure of the unit; replace it with a real plot (e.g., a Morse curve for H₂ with r_e = 74 pm, D_e ≈ 458 kJ mol⁻¹, D₀ = 432 kJ mol⁻¹, zero-point level marked).
- §5.1 table (partial charge / formal charge / oxidation state / ionic charge) is the third variant of a "kinds of charge" table in the book (after 3.1 and 3.4). Consolidate.
- The learning path (energy → length/strength → ionic/covalent → ΔEN → polarisation → decision procedure) is sound.

## 3. Content depth and coverage

- Blueprint coverage complete conceptually.
- **No numbers anywhere.** Missing standard anchors:
  - H₂: r_e = 74 pm, D₀ ≈ 432 kJ mol⁻¹ (or BDE 436 kJ mol⁻¹ at 298 K);
  - C–C / C=C / C≡C lengths (154 / 134 / 120 pm) and energies (≈ 348 / 614 / 839 kJ mol⁻¹) to illustrate §3;
  - Pauling χ for H, C, N, O, F, Cl, Na (needed for §5 and Exercise 5);
  - A worked numerical mean-bond-enthalpy estimate (e.g., H₂ + Cl₂ → 2HCl: 436 + 243 − 2×432 ≈ −185 kJ mol⁻¹, vs Δ_fH-based −184.6). Comparing the estimate with the exact value would demonstrate the "approximation" point the text makes only verbally.
- **Pauling's electronegativity definition from bond energies** would naturally fit here (Δ = D(A–B) − ½[D(A–A)+D(B–B)]) and would give χ a concrete origin.
- **Percent ionic character from dipole moments** may appear in 4.5; if not, add it here or there.

## 4. Other observations

- Misconception list (7 items) is targeted and correct.
- The statement "离子固体的稳定性是完整热化学循环的结果" and Exercise 7 correctly set up Born–Haber (6.3).
- Gold Book references are appropriate; the "访问日期 2026-07-23" is recorded.

## 5. Action items (priority order)

1. Replace the ASCII curve with a proper potential-energy figure carrying real H₂ values.
2. Add a numerical bond-enthalpy example and compare it with the formation-enthalpy result.
3. Add a small data table (bond lengths/energies; Pauling χ).
4. Show Pauling's bond-energy definition of electronegativity.
5. Consolidate the "kinds of charge" tables.
