# Review — 9.3 Fractional Precipitation, Dissolution and Conversion

- **Source:** `content/chapters/09-precipitation-equilibrium/09-03-fractional-precipitation-conversion.md` (567 lines)
- **Blueprint target:** conditions for fractional precipitation, conversion of precipitates, limits of quantitative separation.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Correct; good separation of "first to precipitate" vs "quantitatively separated". |
| Calculations | 5 | All values verified. |
| Structure | 4.5 | Clear two-chain structure (fractional precipitation; conversion). |
| Content depth | 3 | Entirely generic (A, B, X, Y); the classic real examples (Mohr titration, halide separation, BaSO₄ → BaCO₃, AgCl → AgI) are missing. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| §2 thresholds | 1.0×10⁻⁸ vs 1.0×10⁻⁴ M | Correct |
| §3 remaining A | 1.0×10⁻⁶ M; 0.010 % | Correct |
| §4 general criterion f_A = (K_A/K_B)([B]/[A]₀) | — | Correct derivation |
| §9 conversion | K_conv = 10⁻⁸/10⁻¹² = 10⁴ | Correct |
| Ex. 1–3, 5, 7–9 | 10⁻⁸ / 10⁻⁵ M; 10⁻⁵ M; 0.10 %; 2.0×10⁻⁵ M; 10⁴; Q < K; 10⁻⁴ | All correct |

No errors found.

## 2. Structural issues

- The general separation criterion (§4) and the insistence on predefined recovery/contamination limits are excellent analytical-chemistry practice.
- §11 (coprecipitation, occlusion, post-precipitation) is well placed.
- Exercise answers again condensed into two blocks without a hint layer.
- No figure (e.g., log[ion] vs log[X⁻] diagram showing both precipitation thresholds).

## 3. Content depth and coverage

- Blueprint coverage complete conceptually.
- **No real chemical system appears anywhere in the unit.** For an inorganic textbook the following are standard and should be worked:
  - **Mohr titration** (Cl⁻ with Ag⁺, CrO₄²⁻ indicator: AgCl precipitates first, Ag₂CrO₄ red marks the end point) — the textbook example of fractional precipitation across different stoichiometry types (1:1 vs 2:1), exactly what §5 discusses abstractly.
  - **I⁻ / Cl⁻ separation with Ag⁺** (K_sp AgI 8.5×10⁻¹⁷ vs AgCl 1.8×10⁻¹⁰).
  - **Precipitate conversion:** AgCl(s) + I⁻ → AgI(s) + Cl⁻ (visible colour change, K ≈ 2×10⁶); BaSO₄(s) + CO₃²⁻ → BaCO₃(s) + SO₄²⁻ (K < 1 yet driven by high carbonate concentration — the classic case where Q/K, not K alone, decides; directly illustrates §9's Q statement); CaSO₄ scale conversion to CaCO₃.
- **Two-phase coexistence point.** At the point where both solids coexist, [A⁺]/[B⁺] = K_A/K_B — a compact result worth stating.

## 4. Other observations

- Misconception 7 (writing the conversion constant upside-down) is a real common error; good to list.

## 5. Action items (priority order)

1. Add the Mohr titration as a worked example of mixed-stoichiometry fractional precipitation.
2. Add AgCl → AgI and BaSO₄ → BaCO₃ conversions with real K values (the latter to show Q-driven conversion with K < 1).
3. Restore layered exercise answers; add a threshold diagram.
