# Round 2 — Chapter 6: Thermochemistry and Thermodynamics

## Round-1 items

| Item | Status |
|---|---|
| 6.5 (×3), 6.6 (×1) missing `}` | Fixed. A brace scan of all `\( \)` and `\[ \]` blocks in the book is now clean |
| 6.3 heading "worked example" | Fixed: "例题" |
| Ch. 6 review "本章复核结论" | Removed |
| Reversible vs one-step work, ΔU → ΔH, staged heating, supercooled freezing, SO₂ oxidation entropy, fuel-cell work, coupling example | Added |

## New content checked

| Location | Calculation | Result |
|---|---|---|
| 6.1 | One-step: p_ext = nRT/V₂ = 124.7 kPa, w = −1.25 kJ; reversible w = −RT ln 2 = −1.73 kJ | ✓ |
| 6.2 | ΔH = −885.3 + (−2)(8.314 × 10⁻³)(298) = −890.3 kJ mol⁻¹ | ✓ |
| 6.2 Q9 | 0.378 + 6.01 + 7.524 + 40.7 + 0.360 = 54.972 ≈ 55.0 kJ | ✓ |
| 6.4 | ΔS_sys = −6010/273.15 = −22.0; ΔS_surr = 6010/263.15 = 22.8; total +0.84 J K⁻¹ | ✓ (with the stated ΔC_p = 0 assumption) |
| 6.4 | 2(256.8) − 2(248.2) − 205.2 = −188.0 J K⁻¹ mol⁻¹ | ✓ (NIST S° values) |
| 6.5 | E° = 237.1 kJ / (2F) = 1.229 V | ✓ |
| 6.6 | −20.0 + RT ln 64 (1000 K) = +14.6 kJ mol⁻¹ | ✓ |

## New issues

1. **6.6 L512 — link target (P3).** "热力学稳定与反应惰性的分工见11.3". The coupling box is about Fe₂O₃ + CO in a furnace. 11.3 §14 discusses thermodynamic stability vs kinetic inertness of complexes. The link is valid but distant. 6.6 §10 ("稳定、亚稳与动力学持久") is the next section of the same page. Link there instead.
2. **6.3 L505 — MgO note without data (P3).** The box mentions a possible MgO cycle and the endothermic second electron gain, and then says the section does not need it. Either give the MgO cycle as a short exercise with sourced data, or delete the two sentences. As written, it is a reviewer response, not teaching text.
