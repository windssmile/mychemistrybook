# Review — Chapter 6 Overview (guide page + chapter review)

- **Sources:** `index.md` (109 lines), `chapter-review.md` (876 lines)

## Chapter guide (`index.md`)

- The "本章不负责" list is explicit and correctly forward-links Q/K, kinetics and electrochemistry to Chapters 7 and 10.
- Status text says the chapter review is 「已完成并章内复核」, while units say 「初稿完成」 — harmonise status labels.

## Chapter review (`chapter-review.md`)

### Calculations verified

| Item | Book value | Check |
|---|---|---|
| Integrated example 1 (bomb, Δn_g = −1) | ΔH ≈ −1252.5 kJ mol⁻¹ | Correct |
| SO₂ oxidation | Δ_rG° ≈ −141.8 kJ mol⁻¹; T* ≈ 1053 K | Correct |
| Neutralisation calorimetry | q = 2.66 kJ; Δ_rH ≈ −53.2 kJ mol⁻¹ | Correct |
| Exercises 10–16 | −450 J; 8.37×10³ J; −95.0; −45; 11.5 J K⁻¹; −35.3 kJ mol⁻¹, 533 K; three B steps | All correct |

### Structure

- Example 2 (acid–base neutralisation, −53.2 kJ mol⁻¹) is the only place in the chapter where a real-looking reaction is analysed by calorimetry; it should appear in 6.2 as well (see 6.2 review).
- Long page (876 lines). Acceptable for a chapter review, but the recap sections could be compressed.

## Chapter-level assessment

| Dimension | Rating (1–5) |
|---|---|
| Factual accuracy | 5 |
| Calculations | 5 (all numbers verified) |
| Structure | 4 (four broken LaTeX formulas in 6.5/6.6) |
| Content depth | 4–4.5 |

### Cross-unit findings

1. **This is the strongest chapter so far for quantitative work.** Every unit has verified numerical examples, conditions are stated carefully (q_p = ΔH conditions, standard state ≠ 298 K, Δ_rG vs Δ_rG°, T* depends on p(CO₂)), and Kirchhoff corrections are included.
2. **Rendering bugs:** four display formulas with an unclosed subscript brace (`w_{\mathrm{non\text{-}PV,...}` in 6.5 ×3 and 6.6 ×1). An automated brace scan of the entire `content/` tree found no other unbalanced math.
3. **Missing standard topics:** reversible work (6.1), Ellingham diagram (6.6), Trouton's rule (6.4), phase diagrams (book-wide gap noted in 5.2).
4. **Examples are often generic** ("某反应", "样品 M = 60.0"); replacing several with named inorganic reactions (neutralisation, benzoic-acid calibration, Fe₂O₃ reduction, CaCO₃ decomposition with real T) would strengthen the chemistry content without changing the structure.
5. **Unit lengths** (120–190 min each) all exceed the 75–100 min blueprint target. Consider marking statistical-entropy and third-law sections as "提高".
