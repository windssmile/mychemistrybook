# Review — 7.3 Temperature, Mechanism and Catalysis

- **Source:** `content/chapters/07-kinetics-equilibrium/07-03-temperature-mechanism-catalysis.md` (768 lines)
- **Blueprint target:** Arrhenius equation, activation energy, elementary steps, rate-determining idea, catalytic energy diagrams; complex mechanism derivations excluded.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Correct; good separation of E_a, ΔH, ΔG, ΔG‡. |
| Calculations | 4.5 | One rounding slip (Example 1). |
| Structure | 4.5 | Clear mechanism-testing workflow. |
| Content depth | 3.5 | No Maxwell–Boltzmann picture, no energy-profile figure, no pre-equilibrium example, catalysis examples not named. |

## 1. Factual errors and calculation checks

### Rounding slip

| Location | Book value | Correct value |
|---|---|---|
| Example 1 (k ×5 from 300 to 330 K) | E_a ≈ 44.1 kJ mol⁻¹ | 8.314 × ln 5 / (1/300 − 1/330) = 44 157 J mol⁻¹ → **44.2 kJ mol⁻¹** |

### Verified correct

- Arrhenius form and linearisation; slope −E_a/R (warning about 1000/T axes).
- Ex. 2: 6000 K × R = 49.9 kJ mol⁻¹. Ex. 5: 55.3 kJ mol⁻¹. Correct.
- NO₂ + CO mechanism (slow 2NO₂ → NO₃ + NO; fast NO₃ + CO): sums to NO₂ + CO → NO + CO₂; predicted v = k[NO₂]², consistent with the low-temperature experimental law. Correct.
- E_a,f − E_a,r ≈ ΔH for a single-step profile; catalysts lower forward and reverse barriers; K unchanged. Correct.
- Misconception 2 (temperature changes K, catalysts do not). Correct.

## 2. Structural issues

- The 10-step mechanism-evaluation workflow (§15) and the phrase "compatible ≠ proven" are excellent.
- **No reaction-energy-profile figure** (uncatalysed vs catalysed; single vs two-step with intermediate). The unit refers to energy diagrams repeatedly but shows none — this is the central visual of the unit and of the blueprint item "催化能量图".

## 3. Content depth and coverage

- Blueprint coverage is complete in words; quantitative/visual support is thin.
- **Maxwell–Boltzmann distribution / fraction above E_a.** §3 says temperature "changes the energy distribution" but never shows the distribution or the factor e^(−E_a/RT). A figure (two temperatures, shaded area above E_a) and one calculation (fraction at 300 vs 310 K) would give the "why" for Arrhenius behaviour. Links back to the missing kinetic-molecular theory in 1.5.
- **Pre-equilibrium example.** §11 lists pre-equilibrium as a caution without an example. The classic 2NO + O₂ → 2NO₂ via a fast NO/N₂O₂ equilibrium (rate = k[NO]²[O₂], negative apparent E_a) is directly relevant (it is mentioned in 7.1 §8) and would close the loop "matching stoichiometric exponents ≠ termolecular step".
- **Named inorganic catalysts.** §13 is generic. Industrial inorganic catalysis examples (Fe in Haber–Bosch, V₂O₅ in the contact process, Pt–Rh in the Ostwald process, MnO₂ for H₂O₂ decomposition, enzyme catalase) would connect to Chapters 14 and 16 and are standard content.
- Optional "提高": Eyring equation k = (k_BT/h)e^(−ΔG‡/RT), since ΔG‡ is already introduced.

## 4. Other observations

- Exercise 12 (stirring increases rate → mass-transfer control, not lower E_a) is an excellent applied item.
- Instant checks and diagnostics are well chosen.

## 5. Action items (priority order)

1. Add reaction-energy-profile figures (with/without catalyst; with intermediate).
2. Add a Maxwell–Boltzmann distribution figure and the fraction-above-E_a calculation.
3. Add the 2NO + O₂ pre-equilibrium example.
4. Name real inorganic catalysts in §13.
5. Correct Example 1 to 44.2 kJ mol⁻¹.
