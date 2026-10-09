# Review — 6.6 Temperature, Coupling and Thermodynamic Boundaries

- **Source:** `content/chapters/06-thermochemistry-thermodynamics/06-06-temperature-coupling-boundaries.md` (882 lines)
- **Blueprint target:** turnover temperature, reaction coupling, thermodynamic limits; Q-relation deferred to 7.5.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | All statements correct, with careful boundaries (T* depends on standard state and partial pressure). |
| Calculations | 5 | All numerical results verified. |
| Structure | 4 | Good checklist; **one broken LaTeX formula**. |
| Content depth | 4 | Kirchhoff corrections included (good); the metallurgical coupling example lacks the Ellingham diagram. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| NH₃ synthesis T* | 92.2/0.1981 ≈ 465 K | Correct |
| Instant check 1 | 72.0/0.120 = 600 K | Correct |
| CaCO₃ decomposition T* | 178.3/0.1605 ≈ 1111 K | Correct (literature ~1110 K at p(CO₂) = 1 bar) |
| Example 2 (Kirchhoff) | ΔH(500) = 54.0; ΔS(500) ≈ 0.110; ΔG(500) ≈ −1.13 kJ mol⁻¹ | Correct (54.04 − 55.17 = −1.13) |
| Ex. 2 | 500 K | Correct |
| Ex. 5 | +2.0 / −6.0 kJ mol⁻¹ | Correct |
| Ex. 6 | ΔH(400) = 21.0; ΔS(400) ≈ 0.0529 kJ mol⁻¹ K⁻¹ | Correct |
| Ex. 7 | two B steps → −5 kJ mol⁻¹ | Correct |

### Rendering bug

| Location | Source | Problem | Fix |
|---|---|---|---|
| §9, line ≈ 486 | `w_{\mathrm{non\text{-}PV,min,on}` | Unbalanced brace (subscript never closed); MathJax error. | `w_{\mathrm{non\text{-}PV,min,on}}` |

## 2. Structural issues

- The "single reliable thermodynamic judgement" checklist (§11) and the "what thermodynamics can / cannot answer" lists (§12–§13) are a strong chapter capstone.
- Example 2 shows that a small ΔC_p correction can flip the sign near T* — an excellent, non-trivial point.
- The exercise section uses a tiered layout (基础 / 应用 / 综合) — a good model that other units could adopt.

## 3. Content depth and coverage

- Blueprint coverage complete; Kirchhoff and entropy temperature corrections go beyond it (good for the theory track).
- **Ellingham diagram missing.** Example 3 (coupling MO reduction with R oxidation) is exactly the Ellingham-diagram argument, which is the standard inorganic tool for metallurgy (C/CO reduction of iron oxides, Al thermite, Mg/Ti production). Chapters 13 (Al), 16 (Fe, Ti) will need it. A simplified Ellingham plot (ΔG° per mol O₂ vs T for 2C + O₂ → 2CO, 2Fe + O₂ → 2FeO, 4/3Al + O₂ → 2/3Al₂O₃) would turn §7 into a quantitative tool. A grep finds no Ellingham content anywhere in the book.
- **A real coupled-reaction example with numbers** (e.g., Fe₂O₃ + 3CO, or TiO₂ + 2Cl₂ + 2C → TiCl₄ + 2CO in the Kroll process) would complement the abstract A/B example.
- §10 (thermodynamic vs kinetic stability) is good; a link to "inert vs labile" (Chapter 11) would help.

## 4. Other observations

- The insistence on reporting gas partial pressure with a "decomposition temperature" (§3) is a valuable correction to a common textbook simplification.
- Exercise 9 (coupling needs a physical connection) is conceptually excellent.

## 5. Action items (priority order)

1. **Fix the unbalanced-brace formula in §9.**
2. Add a simplified Ellingham diagram and use it for Example 3.
3. Add one real coupled metallurgical reaction with numbers.
4. Cross-link §10 to Chapter 11 "inert/labile".
