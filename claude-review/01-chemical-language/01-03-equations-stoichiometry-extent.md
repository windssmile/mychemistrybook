# Review — 1.3 Equations, Reaction Stoichiometry and Extent of Reaction

- **Source:** `content/chapters/01-chemical-language/01-03-equations-stoichiometry-extent.md` (1054 lines)
- **Blueprint target:** balancing, mole ratios, intuitive extent of reaction, introduction to net ionic equations.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | No chemical errors. |
| Calculations | 5 | All worked examples and answers verified. |
| Structure | 4 | One self-contradicting paragraph in §3. |
| Content depth | 4 | Good. The extent-of-reaction section is above typical first-year level, which is a strength. |

## 1. Factual errors and calculation checks

### Verified correct

- 4Al + 3O₂ → 2Al₂O₃; Fe₂O₃ + 3CO → 2Fe + 3CO₂; 2C₂H₆ + 7O₂ → 4CO₂ + 6H₂O; 2KClO₃ → 2KCl + 3O₂; 2Al + 6HCl → 2AlCl₃ + 3H₂.
- Example 3: 25.0 g CaCO₃ / 100.1 = 0.2498 mol → ×44.01 = 10.99 g → 11.0 g CO₂.
- Instant check 5: 4.86 g Mg → 8.06 g MgO.
- Exercise 4: 5.40 g Al → 26.7 g AlCl₃.
- Example 4 and Exercise 5 (extent ξ): all amounts correct and non-negative.
- Exercise 2 mass ratio 56.02 : 32.00 : 88.02; sums balance (88.02 = 56.02 + 32.00).
- Exercise 7: 4.00 g H₂ → 36.0 g H₂O.

### Logical error in the text

| Location | Quote | Issue | Fix |
|---|---|---|---|
| §3, after the AgCl example | 「再看错误写法：\(\ce{Fe^3+ + e- -> Fe^2+}\) 这其实是正确配平的电子转移表示」 | The paragraph announces a "wrong form" and then says it is correct. The reader cannot tell what the error was meant to be. | Either present a genuinely wrong form first (e.g., `Fe^3+ -> Fe^2+` without e⁻, charge +3 vs +2), then the corrected one; or rename the lead-in to 「再看一个含电子的式子」. |

## 2. Structural issues

- Sequence (meaning of equation → balancing → charge → coefficients as mole ratios → mass stoichiometry → extent → ionic equations → checklist) is logical.
- §7 net ionic equations overlap with 1.6. The text says 1.6 will extend it, which is fine, but make sure 1.6 does not repeat the same AgNO₃/NaCl example (see 1.6 review).
- The equation-reading section (§1) and §9 Misconception 3 ("balanced ≠ will happen") are good conceptual guards.

## 3. Content depth and coverage

- Blueprint coverage complete.
- The extent-of-reaction treatment (ν_i sign convention, Δn_i = ν_iΔξ, dependence on how the equation is scaled) is rigorous and prepares Chapters 6–7 well.
- **Missing:** a systematic method for harder balancing (algebraic/matrix method or "fractional coefficient then clear" method). Observation-only balancing works for the examples given but fails for many inorganic equations met later (e.g., combustion of FeS₂, or reactions with many species). A short algebraic method box (provable, general) would suit a university text.
- **Missing:** combustion analysis (C/H from CO₂/H₂O masses) — a classical stoichiometry application that links 1.2 empirical formulas to 1.3 equations.
- Optional: mention that equations can include thermochemical data (ΔH) later in Chapter 6, to motivate the "equation as accounting tool" idea.

## 4. Other observations

- The arrow conventions (`->` vs `<=>`) are defined clearly and early. Good.
- Exercise 6 answer note about H⁺ hydration is appropriate.
- Gold Book IDs for "chemical reaction equation" (C01034), "stoichiometry" (S06026), "stoichiometric number" (S06025), "extent of reaction" (E02283) look plausible; verify if a link checker is available.

## 5. Action items (priority order)

1. Fix the contradictory "错误写法" paragraph in §3.
2. Add an algebraic balancing method (box or advanced section).
3. Add a combustion-analysis example or exercise.
