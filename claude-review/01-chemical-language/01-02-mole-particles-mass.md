# Review — 1.2 The Mole: Linking Particles and Macroscopic Measurement

- **Source:** `content/chapters/01-chemical-language/01-02-mole-particles-mass.md` (972 lines)
- **Blueprint target:** amount of substance, Avogadro constant, molar mass, composition analysis.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | SI-2019 definitions are stated correctly. |
| Calculations | 4 | One arithmetic slip in a molar mass (final answer unaffected). |
| Structure | 5 | Clean conversion chain, good checks after each example. |
| Content depth | 4 | Solid core. Missing isotope-weighted atomic mass and molecular-formula-from-molar-mass practice. |

## 1. Factual errors and calculation checks

### Errors

| Location | Quote | Issue | Fix |
|---|---|---|---|
| Example 3, molar mass of (NH₄)₂SO₄ | `M = 2(14.01)+8(1.008)+32.06+4(16.00) = 132.164` | The sum is **132.144** g mol⁻¹ (28.02 + 8.064 + 32.06 + 64.00). | Replace with 132.14. Mass fraction 28.02/132.144 = 0.2120 — the stated final value stays correct. |

Severity: low (final result unchanged), but this is a worked example; learners who recompute will be confused.

### Verified correct

- N_A = 6.022 140 76 × 10²³ mol⁻¹, exact by definition (SI 2019). Correct.
- 1.20×10²³ Al atoms → 0.199 mol; 0.250 mol CO₂ → 1.51×10²³; 9.00 g H₂O → 3.01×10²³ molecules; 5.85 g NaCl → 0.100 mol.
- Mass of one Fe atom 9.274×10⁻²³ g; one CO₂ molecule 7.31×10⁻²³ g.
- Fe₂O₃ from 69.9 % Fe (ratio 1 : 1.503); back-calculation 0.699.
- Ca₃(PO₄)₂: 310.18 g mol⁻¹; w(Ca) = 0.3876.
- MgO from 60.3 % Mg; back-calculation 0.6031.
- Exercise 7: 18.0 g water → 1.81×10²⁴ atoms total.

### Minor precision note

- §4.2: M(H₂O) = 2(1.008) + 16.00 = 18.016 g mol⁻¹. The addition rule for significant figures gives 18.02 (limited by 16.00). The text later warns about consistent precision, so state 18.02 here to model the rule.

## 2. Structural issues

- Very good structure: definition → N ↔ n → entity counting → molar mass → full chain → mass fraction → empirical formula.
- Each example has "已知 / 模型 / 计算 / 检查 / 化学意义". This is the best-executed template in the chapter.
- §7.1 (decimal ratio heuristics 1.33 → ×3, 1.25 → ×4) is practical. Good.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Gap 1 — isotopes and average atomic mass.** §4.1 says relative atomic mass reflects natural isotopic composition, and the Fe example mentions isotopes, but there is no worked example (e.g., Cl from ³⁵Cl/³⁷Cl abundances). This is a standard first-year item and supports later mass-spectrometry reasoning.
- **Gap 2 — molecular formula from empirical formula + molar mass.** §7.2 states the idea (P₄O₁₀ vs P₂O₅; CH₂O multiples) but there is no worked example or exercise. Add one.
- **Gap 3 — hydrate water content** (e.g., find x in CuSO₄·xH₂O from mass loss). This links naturally to the 1.1 hydrate section and is common in inorganic labs.
- Optional: number density or molar volume of a solid (ties to Chapter 5 densities).

## 4. Other observations

- Clear warnings about "mol of what entity". Excellent.
- §2.1 correctly distinguishes exactness of N_A from experimental uncertainty.
- Reference links: BIPM mole page and IUPAC Gold Book "mole" (M03980), "Avogadro constant" (A00543) look correct. The "molar mass" Gold Book ID `12214` should be checked by a human (Gold Book IDs are normally letter+digits, e.g., M03722).

## 5. Action items (priority order)

1. Fix 132.164 → 132.144 in Example 3.
2. Add a worked example for molecular formula from empirical formula + molar mass.
3. Add an isotope-averaging example.
4. Optionally add a hydrate (CuSO₄·xH₂O) exercise.
5. Verify the Gold Book molar mass link.
