# Review — 1.5 Ideal Gas and Partial Pressure

- **Source:** `content/chapters/01-chemical-language/01-05-ideal-gas-partial-pressure.md` (994 lines)
- **Blueprint target:** ideal gas equation, gas density, partial pressure, gas stoichiometry; real gases only as a boundary note.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Constants, unit conversions and molar volumes are correct. |
| Calculations | 5 | All examples and exercises recomputed; all correct. |
| Structure | 5 | Very logical; all derived relations come from one equation. |
| Content depth | 3 | Correct but narrow: no kinetic-molecular picture, no effusion, no compressibility factor. |

## 1. Factual errors and calculation checks

### Verified correct

- 1 atm = 101.325 kPa; 1 bar = 10⁵ Pa; 1 kPa·L = 1 J; R = 8.314 462 618 J mol⁻¹ K⁻¹; 0.082057 L atm mol⁻¹ K⁻¹.
- V_m(273.15 K, 1 bar) = 22.71 L mol⁻¹; V_m(273.15 K, 1 atm) = 22.41; V_m(298.15 K, 1 bar) = 24.79. All correct.
- Example 1: 49.6 L. Example 2: 1.56 L. Example 3: M = 45.6 g mol⁻¹. Example 5: 75.0 / 25.0 kPa. Example 6: n(H₂) = 1.98×10⁻² mol.
- Water vapour pressure 3.17 kPa (25 °C) and 2.34 kPa (20 °C): consistent with standard tables.
- Exercises 1–6: 6.37 L; 100 kPa; 44.5 g mol⁻¹; 2.48 L; He/Ne/Ar = 100/50.0/50.0 kPa; 1.00×10⁻² mol. All correct.

### Minor significant-figure points

- Diagnostic Q1 and §1: 「25.0 °C = 298.15 K」. By the addition rule, 25.0 + 273.15 gives 298.2 K. The book later stresses consistent significant figures, so either write 298.2 K or state that the offset 273.15 is exact and you keep extra digits for intermediate steps.

## 2. Structural issues

- Excellent: the combined gas law, molar volume, density and Dalton's law are all derived from pV = nRT rather than given as separate laws. This is the right approach for a university text.
- §4 on "standard molar volume" (22.4 vs 22.71 vs 24.79 L mol⁻¹) is a valuable correction to a common high-school habit.
- No figure. A p–V isotherm plot, or a schematic of water-displacement collection, would help.

## 3. Content depth and coverage

The blueprint asks to "用粒子模型描述气体状态". The particle model appears only qualitatively (§2.2, §9). Gaps for a university first-year course:

1. **Kinetic-molecular theory.** No link between temperature and mean kinetic energy (E_k = 3/2 RT per mole), no root-mean-square speed u_rms = √(3RT/M). These are standard and support later topics (Arrhenius, Maxwell–Boltzmann distribution in 7.3).
2. **Graham's law of effusion / diffusion.** A classic application of M and a common exam item; also used historically for ²³⁵UF₆ separation (good inorganic link).
3. **Compressibility factor Z = pV_m/(RT).** One sentence and one sample curve would make the "real gas deviation" section quantitative without adding a full van der Waals treatment. Optionally show the van der Waals equation as an "advanced" box, since the blueprint allows a boundary hint.
4. **Gas-phase limiting reagent with volumes.** Example 4 assumes excess H₂. One example where volumes of two gases are given (e.g., 2.0 L H₂ + 2.0 L O₂) and the limiting gas must be found would connect 1.4 and 1.5.

## 4. Other observations

- The R-unit pairing rules (§2.1) and the misconception list are well done.
- Exercise 7 (which conditions are more ideal) has a careful answer with proper hedging.
- Note on SI: "R = N_A·k, both defining constants" is correct (SI 2019).

## 5. Action items (priority order)

1. Add a short kinetic-molecular theory section (KE–T relation, u_rms).
2. Add Graham's law with one example.
3. Add the compressibility factor Z (one paragraph, optionally a van der Waals advanced box).
4. Add a gas-phase limiting-reagent example.
5. Fix the 298.15 vs 298.2 K significant-figure presentation, or state the convention.
