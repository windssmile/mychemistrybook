# Review — 1.6 Solutions, Concentration and Aqueous Reactions

- **Source:** `content/chapters/01-chemical-language/01-06-solutions-concentration-aqueous-reactions.md` (1123 lines)
- **Blueprint target:** concentration, dilution, mixing, solution preparation, electrolytes, net ionic equations; no equilibrium calculations.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | No errors. |
| Calculations | 5 | All examples and exercises verified. |
| Structure | 4 | Good flow. Some overlap with 1.3 §7 (net ionic equations). |
| Content depth | 3 | Core is solid, but molality, mole fraction, density-based conversion and colligative properties are absent from the whole book. |

## 1. Factual errors and calculation checks

### Verified correct

| Item | Result |
|---|---|
| Example 1 | 0.0750 mol / 0.2500 L = 0.300 mol L⁻¹ |
| Example 2 (Na₂CO₃) | 0.02500 mol × 105.99 = 2.650 g |
| Example 3 (dilution) | 0.200 mol L⁻¹ |
| Example 4 (mixing) | 0.0350 mol / 0.2500 L = 0.140 mol L⁻¹ |
| Example 5 (AgNO₃ + NaCl) | Cl⁻ limiting; [Ag⁺] 0.0875, [Na⁺] 0.0375, [NO₃⁻] 0.125 mol L⁻¹; charge balance closes |
| Exercises 1–8 | 12.0 %; 0.400 mol L⁻¹; 2.53 g KNO₃; 20.0 mL; 0.180 mol L⁻¹; 0.360/0.120 mol L⁻¹; CaCO₃ net equation; 0.0154 mol L⁻¹ Ba²⁺ |

Chemistry statements checked: CO₃²⁻ + 2H⁺ → CO₂ + H₂O (balanced, charge 0 = 0); "add acid to water" safety rule; strong/weak vs concentrated/dilute distinction; "strong electrolyte ≠ highly soluble". All correct.

## 2. Structural issues

- §8 repeats the molecular → complete ionic → net ionic procedure already taught in 1.3 §7. The BaCl₂/Na₂SO₄ example is used in **both** 1.3 (Instant check 7) and 1.6 (§8.1). Use a different example in 1.6 (e.g., a gas-forming or a weak-electrolyte case), or reduce 1.3 §7 to a preview and keep the full treatment here.
- §6 (analytical vs species concentration) is a strong conceptual piece and is correctly placed before electrolytes.
- The safety box (§3.2) is appropriate and not excessive.

## 3. Content depth and coverage

Blueprint items are covered. However, several standard first-year solution topics are missing — and a grep of the whole book confirms they appear nowhere else:

1. **Molality (质量摩尔浓度, mol kg⁻¹) and mole fraction in solutions.** Molality is mentioned only once in 9.1 as an item "not covered". It is needed for any colligative property and for standard-state discussions in Chapter 6.
2. **Conversion between mass fraction and amount concentration via density.** §2.1 says the conversion "needs density" but there is no worked example. The classic item (98 % H₂SO₄, ρ = 1.84 g mL⁻¹ → 18.4 mol L⁻¹) is very common in Chinese first-year courses and lab work.
3. **Colligative properties of dilute solutions (稀溶液的依数性)** — vapour-pressure lowering, boiling-point elevation, freezing-point depression, osmotic pressure, and the van 't Hoff factor. Most Chinese 无机化学 textbooks (e.g., 大连理工/天津大学/北师大 editions) treat these in the first chapter. The curriculum baseline (`docs/curriculum-baseline.md`) does not list them at all, and 0.1 Example 3 (salt melts ice) promises "a fuller quantitative treatment" that never comes. This is a **book-level coverage gap**; decide deliberately whether to add an "提高" unit or state the exclusion in the course guide.
4. **Solution stoichiometry for titration-type problems** (volume of titrant needed to react with a given sample). Example 5 handles precipitation, but a simple acid–base titration stoichiometry item here would prepare for 8.6.
5. Colloids (胶体) are also absent from the book; this is lower priority but worth one sentence in the boundary list.

## 4. Other observations

- The notation section (§6.1: c_B vs [B]) is clear and consistent with later chapters.
- §7.3 calls the ideal ion concentrations "计量" values. Good labelling; it prevents later confusion with activity.

## 5. Action items (priority order)

1. Add molality and mole fraction definitions with one conversion example.
2. Add a density-based w ↔ c conversion example (concentrated acid).
3. Decide on colligative properties: add an advanced/extension unit, or document the exclusion in `course-guide.md` and remove the promise in 0.1 Example 3.
4. Replace the duplicated BaCl₂/Na₂SO₄ example in either 1.3 or 1.6.
5. Add one titration-stoichiometry exercise.
