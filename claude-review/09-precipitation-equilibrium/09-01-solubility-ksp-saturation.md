# Review — 9.1 Solubility, Solubility Product and Saturation

- **Source:** `content/chapters/09-precipitation-equilibrium/09-01-solubility-ksp-saturation.md` (825 lines)
- **Blueprint target:** K_sp, molar solubility, stoichiometry, solid activity; cases where K_sp values cannot be compared directly.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Correct; careful about solid-phase existence and activity. |
| Calculations | 5 | All K_sp–s conversions verified. |
| Structure | 4.5 | Clear general formula s = (K_sp/mᵐnⁿ)^{1/(m+n)}. |
| Content depth | 3 | No real K_sp data; real salts are named in the introduction but examples are anonymised; no solubility rules; no K_sp–ΔG° link. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| Example 1 (MX, 1.8×10⁻¹⁰) | 1.34×10⁻⁵ M | Correct |
| Example 2 (MX₂, 3.9×10⁻¹¹) | 2.14×10⁻⁴ M | Correct |
| MX₂ / M₂X₃ relations | 4s³; 108s⁵ | Correct |
| Example 3 (M(OH)₂, s = 2.00×10⁻⁴) | K_sp 3.20×10⁻¹¹ | Correct |
| Ex. 3–8 | 2.0×10⁻⁶; 2.00×10⁻⁴ / 4.00×10⁻⁴; 1.08×10⁻²³; 2.00×10⁻⁴, 4.00×10⁻⁸; 10⁻⁴ vs 10⁻⁵; 1.00×10⁻⁵ vs 1.36×10⁻⁴ | All correct |

No errors found.

## 2. Structural issues

- The stance that saturation is an equilibrium composition (not "visible solid at the bottom") and that a_solid = 1 does not mean "unlimited solid" is rigorous.
- **Inconsistency between framing and examples.** The introduction asks about AgCl and CaF₂ explicitly, but Examples 1–2 use "某MX型 / 某MX₂型" with K_sp = 1.8×10⁻¹⁰ and 3.9×10⁻¹¹ — the literature values of AgCl and CaF₂. Name them (with source and temperature); anonymising real data weakens chemical meaning.

## 3. Content depth and coverage

- Blueprint coverage complete mathematically.
- **No K_sp data table.** An inorganic precipitation chapter normally provides a sourced table (AgCl, AgBr, AgI, Ag₂CrO₄, BaSO₄, CaCO₃, CaF₂, Ca(OH)₂, Mg(OH)₂, Fe(OH)₃, PbI₂, CuS, ZnS, etc.). Every later unit (9.2–9.4) would benefit.
- **No qualitative solubility rules.** The book never gives the standard "nitrates/alkali salts soluble; most carbonates, phosphates, sulfides, hydroxides insoluble; Ag/Pb/Hg₂ halides insoluble; Ba/Sr/Pb sulfates insoluble" summary. 1.6 deferred it to Chapter 9, and Chapter 9 does not provide it. This is a practical gap for students writing net ionic equations.
- **K_sp from thermodynamic data.** ΔG°_sol = −RT ln K_sp (linking Chapter 7.5) with one example (e.g., AgCl from Δ_fG° values) would integrate the thermodynamics chapters and explain why K_sp depends on temperature.
- **Lattice vs hydration energy rationale** (why LiF is less soluble than LiI, why MgSO₄ is soluble but BaSO₄ is not) would connect 5.5 and 6.3 to solubility trends; currently no structural explanation of solubility appears.

## 4. Other observations

- Exercise 10 (no solid → no saturation equation) and Exercise 12 (supersaturation vs kinetics) are good conceptual checks.

## 5. Action items (priority order)

1. Add a sourced K_sp table and name the real salts in Examples 1–2.
2. Add qualitative solubility rules.
3. Add ΔG° = −RT ln K_sp with a worked example.
4. Add a short structural (lattice vs hydration) explanation of solubility trends.
