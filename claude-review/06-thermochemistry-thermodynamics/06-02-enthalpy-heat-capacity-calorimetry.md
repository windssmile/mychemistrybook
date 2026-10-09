# Review — 6.2 Enthalpy, Heat Capacity and Calorimetry

- **Source:** `content/chapters/06-thermochemistry-thermodynamics/06-02-enthalpy-heat-capacity-calorimetry.md` (886 lines)
- **Blueprint target:** enthalpy, constant-pressure heat, heat capacity, basic calorimetry.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Derivations and conditions correct. |
| Calculations | 5 | All examples and 12 exercises verified. |
| Structure | 4.5 | Clear; exercise answers single-layer. |
| Content depth | 4 | Good; examples are abstract (no named reaction), and temperature dependence of ΔH is deferred without a pointer. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| Coffee-cup example | q_soln 2174 J, q_cal 182 J, Δ_rH ≈ −236 kJ mol⁻¹ | Correct |
| Metal specific heat | q_w = 753 J; c = 0.411 J g⁻¹ K⁻¹ | Correct |
| Bomb example | 20.4 kJ; n = 0.0125 mol; Δ_cU = −1.63×10³ kJ mol⁻¹ | Correct |
| Ex. 3 | 1.57×10³ J | Correct |
| Ex. 4 | −1.0×10³ J | Correct |
| Ex. 6 | −94.1 kJ mol⁻¹ (1.881 kJ / 0.0200 mol = 94.05) | Correct (rounding to −94.0 or −94.1 both defensible) |
| Ex. 7 | −100.8 kJ mol⁻¹ | Correct |
| Ex. 8 | ΔU = −18.5 kJ | Correct |
| Ex. 12 | Δn_gRT = 4.96 kJ mol⁻¹; ΔH ≈ −95.0 kJ mol⁻¹ | Correct |

Conceptual statements verified: H = U + pV; q_p = ΔH (closed, constant p, pV work only); q_V = ΔU; ΔH = ΔU + Δn_gRT; C_V and C_p as partial derivatives; C_p,m − C_V,m = R for an ideal gas; calorimetry sign handling. All correct.

No errors found.

## 2. Structural issues

- The derivation-with-conditions approach (§2.1 "条件清单") is exemplary.
- §8 (calorimetry as an energy balance with an explicit minus sign) addresses the most common student error well.
- Exercise answers are single-layer; Exercises 6–8 and 12 would benefit from a hint layer.
- No figure of a coffee-cup calorimeter or bomb calorimeter, or a heating curve (ice → steam) for §7 / Exercise 9.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Use real reactions.** All calorimetry examples use an unnamed "0.0100 mol 反应" or "样品 M = 60.0". A real neutralisation (HCl + NaOH, Δ_rH ≈ −55.8 kJ mol⁻¹) and a real combustion (e.g., benzoic acid calibration, Δ_cU ≈ −3227 kJ mol⁻¹; or a sugar) would add chemical meaning and let students compare with literature values. Benzoic acid is also the standard bomb-calibration substance mentioned conceptually in §13.
- **Heating-curve numbers** for water (c_ice ≈ 2.09, c_water 4.184, c_steam ≈ 2.0 J g⁻¹ K⁻¹; Δ_fusH 6.01, Δ_vapH 40.7 kJ mol⁻¹) would let Exercise 9 be computed instead of only written symbolically.
- **Kirchhoff's law** (temperature dependence of Δ_rH via Δ_rC_p) follows naturally from §6–§7. Check whether 6.6 covers it; if not, add an advanced box here.
- **Bomb → enthalpy conversion** is stated (§12 last line) but not worked; one line using ΔH = ΔU + Δn_gRT for the bomb example would close the loop with §3.1.

## 4. Other observations

- The warning that "焓不是热含量" and Misconception 1 are well phrased.
- The calibration section (§13) and uncertainty list (§15) are appropriate for an applied-chemistry audience.

## 5. Action items (priority order)

1. Replace generic calorimetry examples with real reactions and literature comparison.
2. Complete the bomb example with the ΔU → ΔH conversion.
3. Provide numerical data for the heating curve (Exercise 9) and add a heating-curve figure.
4. Add (or cross-link) Kirchhoff's law.
