# Review — 1.4 Limiting Reagent, Purity and Yield

- **Source:** `content/chapters/01-chemical-language/01-04-limiting-purity-yield.md` (982 lines)
- **Blueprint target:** limiting/excess reagent, purity, theoretical and actual yield, multi-step stoichiometry.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | No chemical errors. One terminology slip. |
| Calculations | 5 | Every example and exercise recomputed; all correct. |
| Structure | 5 | Very clean: limiting reagent → from masses → purity → yield → combined. |
| Content depth | 4 | Complete for core. Multi-step (sequential) yield is missing. |

## 1. Factual errors and calculation checks

### Verified correct

| Item | Result |
|---|---|
| Example 1 (N₂ 2.00 / H₂ 3.00 mol) | H₂ limiting, ξ_max 1.00, NH₃ 2.00, N₂ left 1.00 mol |
| Example 2 (12.0 g Mg, 10.0 g O₂) | Mg limiting, ξ_max 0.247, MgO 19.9 g, O₂ left 2.10 g; mass balance closes |
| Example 3 (25.0 g, 84.0 % CaCO₃) | 21.0 g → 0.210 mol → 9.23 g CO₂ |
| Example 4 (16.0 g Fe₂O₃) | theory 11.19 g Fe, yield 84.9 % |
| Example 5 (20.0 g, 90 % CaCO₃ + 0.300 mol HCl) | HCl limiting (0.150 < 0.180), CO₂ theory 6.60 g, actual 5.28 g |
| Exercises 1–7 | 0.400 mol AlCl₃; 0.100 mol Al left; O₂ limiting → 45.0 g H₂O; 12.6 g CaO; 84.0 %; 22.2 g sample; 108 % |

### Terminology slip

| Location | Quote | Issue | Fix |
|---|---|---|---|
| §6 heading | 「理论产率不等于反应完成度的全部信息」 | "理论产率" is not a defined term in this unit. The section discusses the **percentage yield** (百分产率). "Theoretical yield" (理论产量) is a quantity, not a ratio. | Rename to 「百分产率不等于反应完成度的全部信息」. |

## 2. Structural issues

- No significant structural problems. The ξ_max = min(n_i/|ν_i|) formulation links nicely to 1.3.
- The misconception list (§7) is specific and maps to the worked examples. Good.
- Diagnostic and instant checks are well targeted.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Missing: overall yield of a multi-step synthesis** (overall yield = product of step yields). This is a natural extension and a frequent exam item; it also reinforces that yields multiply while purities apply to inputs.
- **Missing: three-reactant limiting reagent case.** The min() formula is general, but all examples have two reactants. One three-reactant exercise would show the generality.
- Optional: "percentage excess" of a reagent (common in industrial and lab contexts), and atom economy as a contrast to yield (a short box would connect to green chemistry, which appears in later chapters).
- §6 mentions conversion and selectivity but defers them. A one-line definition of each would help, since students will meet these terms in Chapter 7 and industrial examples (Haber, Ostwald) in Chapter 14.

## 4. Other observations

- §4.2 (yield > 100 %) and Exercise 7 are excellent practical-chemistry content.
- Gold Book "chemical yield" (C01041) and "stoichiometric" (S06021) IDs look plausible; verify if possible.

## 5. Action items (priority order)

1. Rename the §6 heading (理论产率 → 百分产率).
2. Add a multi-step overall-yield example or exercise.
3. Add a three-reactant limiting-reagent exercise.
4. Optionally define conversion / selectivity / atom economy in one line each.
