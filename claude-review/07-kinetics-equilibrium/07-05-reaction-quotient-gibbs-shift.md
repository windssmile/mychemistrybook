# Review — 7.5 Reaction Quotient, Gibbs Energy and Equilibrium Shifts

- **Source:** `content/chapters/07-kinetics-equilibrium/07-05-reaction-quotient-gibbs-shift.md` (877 lines)
- **Blueprint target:** Q, ΔG = ΔG° + RT ln Q, ΔG° = −RT ln K, Le Châtelier without rote rules.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Derivations correct; inert-gas and pressure cases handled rigorously. |
| Calculations | 5 | All numerical results verified. |
| Structure | 5 | The three-step perturbation method (§6) is excellent. |
| Content depth | 4 | Integrated van 't Hoff equation and an industrial optimisation example (Haber–Bosch) are missing. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| Example 1 | Q = 2.00 < K = 4.00 → forward | Correct |
| Example 2 (K = 10⁵) | Δ_rG° ≈ −28.5 kJ mol⁻¹ | Correct |
| Example 3 (ΔG° = −10.0, Q = 100) | ΔG ≈ +1.41 kJ mol⁻¹ | Correct |
| Ex. 5 (K = 10⁻⁴) | +22.8 kJ mol⁻¹ | Correct |
| Ex. 6 (ΔG° = +5.00, Q = 0.0100) | −6.41 kJ mol⁻¹ | Correct |
| Ex. 7 (2SO₂ + O₂, compression) | Δn_g = −1; Q' = Q/λ | Correct |

Derivations ΔG = Σν_iμ_i → ΔG° + RT ln Q → RT ln(Q/K); compression Q' = λ^{Δn_g}Q; constant-V vs constant-p inert-gas addition; van 't Hoff d ln K/dT = ΔH°/RT²; catalysts do not change Q or K. All correct.

No errors found.

## 2. Structural issues

- The "old equilibrium → instantaneous perturbation → relaxation" method (§6) replaces Le Châtelier slogans with a derivable procedure — a real pedagogical strength.
- §12 positions Le Châtelier correctly as a qualitative summary.
- No figure: a plot of Δ_rG vs ln Q (straight line crossing zero at ln K), or G vs extent, would visualise §5.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Integrated van 't Hoff equation missing.** Only the differential form appears. ln(K₂/K₁) = −(Δ_rH°/R)(1/T₂ − 1/T₁) with one worked example (e.g., K for NH₃ synthesis at 298 K vs 700 K, or N₂O₄ ⇌ 2NO₂ colour change on heating) is a standard first-year calculation and connects to 6.6's T* discussion.
- **Haber–Bosch as an integrated case study.** The unit uses NH₃ synthesis for pressure effects but never discusses the classic compromise: low T favours K but slows kinetics; high pressure favours products; Fe catalyst speeds approach to equilibrium. This is the archetypal example that unites 7.3 (catalysis) and 7.5 (shifts) and is highly relevant to Chapter 14 (nitrogen).
- **Coloured equilibrium demonstrations** (N₂O₄/NO₂; [Co(H₂O)₆]²⁺/[CoCl₄]²⁻ with temperature or Cl⁻) would make Le Châtelier visible and link to Chapter 11.

## 4. Other observations

- Exercise 10 (adding CaCO₃ does not change p(CO₂)) and Exercise 12 (catalysts do not shift equilibrium) target common misconceptions well.
- §13 correctly limits the "dilution" heuristic for real ionic solutions.

## 5. Action items (priority order)

1. Add the integrated van 't Hoff equation with a numerical example.
2. Add a Haber–Bosch case study combining K, rate and catalyst.
3. Add a coloured-equilibrium example (N₂O₄/NO₂ or cobalt chloride).
4. Add a ΔG–ln Q figure.
