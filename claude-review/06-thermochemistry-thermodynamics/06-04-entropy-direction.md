# Review — 6.4 Entropy and the Direction of Change

- **Source:** `content/chapters/06-thermochemistry-thermodynamics/06-04-entropy-direction.md` (897 lines)
- **Blueprint target:** microscopic intuition, entropy change, phase change, second law; predict signs and compute basic standard reaction entropies.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Rigorous (q_rev, free expansion, Gibbs-paradox remark, third-law vs Δ_fH zero). |
| Calculations | 5 | All examples and exercises verified. |
| Structure | 4.5 | Logical; very long (135–180 min). |
| Content depth | 4.5 | Strong; lacks one fully numerical ΔS_univ example combining system and surroundings. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| Heat flow 500 J, 400 → 300 K | 0.417 J K⁻¹ | Correct |
| Water fusion | 6010/273.15 = 22.0 J mol⁻¹ K⁻¹ | Correct |
| NH₃ synthesis Δ_rS° | 2(192.8) − [191.6 + 3(130.7)] = −198.1 | Correct |
| Ex. 3 | 0.800 J K⁻¹ | Correct |
| Ex. 4 | 60.0 ln 1.5 = 24.3 J K⁻¹ | Correct |
| Ex. 5 | 34.3 J mol⁻¹ K⁻¹ | Correct |
| Ex. 6 | R ln 2 = 5.76 J K⁻¹ | Correct |
| Ex. 8 | 2R ln 2 = 11.5 J K⁻¹ | Correct |

Conceptual statements verified: S = k ln W and additivity; entropy is not "disorder" in a strict sense; ΔS_univ ≥ 0; dS = δq_rev/T; free expansion q = 0 but ΔS > 0; ΔS = C ln(T₂/T₁) with Kelvin; mixing entropy and the identical-gas case; third-law entropies vs zero-of-formation-enthalpy convention; ΔS_surr = −ΔH_sys/T. All correct.

No errors found.

## 2. Structural issues

- The conceptual sequence is excellent, and the free-expansion section is a strong "adiabatic ≠ isentropic" counter-example.
- The unit is long (23 sections, 135–180 min). The statistical part (§3–§4) and third-law part (§14) could be marked "提高" to keep the core within the target time.
- No figure. A plot of S°(T) for a substance with fusion and vaporisation steps (third-law integration) and a sketch of microstate counting would help.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Missing: one fully numerical ΔS_univ example.** Exercise 10 (crystallisation can be spontaneous) is purely qualitative. The classic example — freezing of supercooled water at −10 °C (ΔS_sys ≈ −22 J K⁻¹ mol⁻¹; ΔS_surr ≈ +6010/263 ≈ +22.8 J K⁻¹ mol⁻¹; ΔS_univ > 0), contrasted with +10 °C where the sign reverses — demonstrates §5.1 and §16 with numbers and prepares 6.5–6.6 (transition temperature).
- **Exercise 11 has no data.** Provide S° values (SO₂ 248.2, O₂ 205.2, SO₃ 256.8 J mol⁻¹ K⁻¹ → Δ_rS° ≈ −188 J mol⁻¹ K⁻¹) so that students compute a result; SO₂ oxidation is reused in 7.x (contact process).
- **Trouton's rule** (Δ_vapS ≈ 85–88 J mol⁻¹ K⁻¹; water ≈ 109 due to H-bonding) fits §9 perfectly and links back to 5.1/5.2.
- **Standard molar entropy trends with data** (e.g., He 126, Ne 146, Ar 155; H₂O(l) 70 vs H₂O(g) 189 J mol⁻¹ K⁻¹; diamond 2.4 vs graphite 5.7) would anchor §13's qualitative rules.

## 4. Other observations

- Misconception list (10 items) is accurate and comprehensive.
- The "can't use ln of Celsius ratio" warning (§8.1) is a useful practical note.

## 5. Action items (priority order)

1. Add a numerical supercooled-water ΔS_univ example (−10 °C vs +10 °C).
2. Provide S° data for Exercise 11 and compute the result.
3. Add Trouton's rule and a small S° data table.
4. Mark §3–§4 and §14 as "提高" or split the unit; add an S(T) figure.
