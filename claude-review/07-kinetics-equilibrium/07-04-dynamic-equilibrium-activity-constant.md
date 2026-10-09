# Review — 7.4 Dynamic Equilibrium, Activity and the Equilibrium Constant

- **Source:** `content/chapters/07-kinetics-equilibrium/07-04-dynamic-equilibrium-activity-constant.md` (890 lines)
- **Blueprint target:** mass-action expression, standard equilibrium constant, activity concept, concentration/pressure approximations.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Rigorous activity-based definition; correct handling of pure condensed phases and solvent. |
| Calculations | 5 | K manipulations verified. |
| Structure | 5 | Clear progression from dynamic picture to activities to K algebra. |
| Content depth | 3.5 | No numerical K evaluation in this unit; K_p/K_c relation absent; activity coefficients never quantified. |

## 1. Factual errors and calculation checks

Verified correct:

- K = Π a_i^{ν_i} with signed stoichiometric numbers; μ = μ° + RT ln a.
- a ≈ p/p° (ideal gas); a = γc/c° (solution); pure solids/liquids a = 1 only when in their standard state; solid solutions and mixed solvents excluded. Correct and careful.
- CaCO₃ ⇌ CaO + CO₂: K ≈ p(CO₂)/p°. NH₄HS: K ≈ (p_NH₃/p°)(p_H₂S/p°). Correct.
- Reverse → 1/K; multiply by n → Kⁿ; add → product. Instant check 1: (1/4.0)² = 0.0625; Ex. 7: 0.111 and 81; Ex. 8: 1.0×10². Correct.
- K = k_f/k_r only for an elementary reversible step. Correct.

No errors found.

## 2. Structural issues

- Excellent conceptual unit. The "solids are not omitted because they don't react" message (§7) and the restriction to pure standard-state phases (§8) are better than most textbooks.
- No figure: concentration-vs-time approach to equilibrium from both sides (pure A start vs pure B start converging) is the classic illustration of "dynamic equilibrium" and of Ex. 11's evidence argument.

## 3. Content depth and coverage

- Blueprint coverage complete conceptually.
- **No numerical K from equilibrium data.** The unit contains no example where K is computed from measured equilibrium pressures or concentrations (e.g., N₂O₄ ⇌ 2NO₂ at 25 °C, or H₂ + I₂ ⇌ 2HI at 698 K). Even if 7.6 does ICE problems, a direct "compute K from equilibrium data" example belongs here.
- **K_p, K_c and K° relationship is missing.** Chinese first-year courses and many problem sets use K_p = K_c(RT)^{Δn} (and the dimensionless K° form). The unit introduces K_c only as a "traditional simplification". A short box relating K°, K_p and K_c (with the c°, p° factors) would let students read other textbooks and older data.
- **Activity coefficients are never quantified.** §4.1 and Ex. 10 discuss non-ideality qualitatively. An "提高" box with ionic strength I = ½Σc_iz_i² and the Debye–Hückel limiting law (log γ± = −0.509|z₊z₋|√I at 25 °C) would give a number for "how far from 1" — useful in Chapters 8–9 (salt effect on solubility).

## 4. Other observations

- Exercise 11 (constant composition ≠ proof of equilibrium; approach from both sides, isotope exchange) is an excellent evidence-based item.
- §15 (K = position, k = speed) is a clean summary.

## 5. Action items (priority order)

1. Add a worked example computing K from equilibrium data.
2. Add a K°/K_p/K_c relationship box.
3. Add an advanced box on ionic strength and Debye–Hückel.
4. Add an approach-to-equilibrium-from-both-sides figure.
