# Round 2 — Chapter 18: Integration and Learning Paths

## Round-1 items

| Item | Status |
|---|---|
| 18.2 and 18.3 had no numeric case | Fixed. 18.2: Eyring sensitivity and K(T) vs k(T). 18.3: two complete examples |
| 18.4 data task | Fixed: calibration, residuals, an outlier task, uncertainty propagation |
| 18.1 evidence tasks | Added: RuO₄ / XeO₄ electron count; an unknown d⁵ M(III) |
| 18.3 split | Not split. It grew by 60 lines and has no "第二次学习" marker |
| Ch. 18 review: interface and conclusion sections removed | Done (numbering gaps, see below) |

## New content checked

| Location | Calculation | Result |
|---|---|---|
| 18.1 | √35 = 5.92 μ_B for d⁵ high spin; ε ≈ 2 × 10⁴ suggests an allowed (CT) band | ✓ |
| 18.2 | exp[5700/(8.314 × 298)] = 9.98 | ✓ |
| 18.2 | exp[(50000/8.314)(1/300 − 1/310)] = 1.91 | ✓ |
| 18.3 | α_Y(pH 5) = 3.54 × 10⁻⁷, K′ = 1.58 × 10⁴, x = 2.22 × 10⁻⁴ M (77.8 % bound) | ✓ |
| 18.3 | α_Y(pH 10) = 0.3546, K′ = 1.584 × 10¹⁰, x = 2.512 × 10⁻⁷ M (99.975 %) | ✓ |
| 18.3 | AgCl–NH₃: f_N(pH 9) = 0.3599, s = 0.001915 M; f_N(pH 11) = 0.9825, s = 0.004902 M; [Ag⁺] = 9.40 × 10⁻⁸, 3.67 × 10⁻⁸ M | ✓ |
| 18.4 | Fit: b = 2.559/28 = 0.091393, a = 0.016107; all 7 residuals | ✓ |
| 18.4 | Transfer fit: b = 1.109/10 = 0.1109 (all points), 0.876/8.75 = 0.100114 (c = 3 excluded); a = 0.0018 | ✓ |
| 18.4 | u_r = √(0.010² + 0.020² + 0.005²) = 0.0229; u(c) = 1.15 × 10⁻⁶ M | ✓ |

These are now the strongest worked examples in the book. The EDTA example correctly avoids the small-x approximation at pH 5 and explains why. The AgCl–NH₃ example includes protonation and ligand consumption, which answers the GPT point that 1 M total NH₃ is not 1 M free NH₃.

## New issues

1. **Ch. 18 review — section numbers skip (P2).** §15 → §17 → §19 after the two deleted sections. Renumber.
2. **18.3 — length (P2).** 18.3 was on the round-1 split list. It now has 682 lines, with two more full examples and no study break. Add a "第二次学习" marker before "完整算例一", or move the two examples into an "18.3 综合算例" sub-page linked from the unit.
