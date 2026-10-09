# Review — 8.4 Polyprotic Acids, Salt Hydrolysis and Speciation

- **Source:** `content/chapters/08-acid-base/08-04-polyprotic-salt-hydrolysis-speciation.md` (1029 lines; 150–200 min)
- **Blueprint target:** stepwise polyprotic equilibria, amphiprotic species, salt hydrolysis; main species and pH of basic polyprotic/salt solutions.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Correct formulas and conditions. |
| Calculations | 4.5 | All values correct; one exercise stops before giving the required exact answer. |
| Structure | 4 | Logical; an explicit forward promise from 8.2 (H₂SO₄) is not fulfilled here. |
| Content depth | 3 | Only H₃PO₄ is a named polyprotic acid; carbonate, sulfide and sulfuric-acid systems are absent from the chapter; no distribution diagram. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| §4 H₃PO₄ 0.100 M | x ≈ 2.34×10⁻²; pH ≈ 1.63 | Correct (x = 0.02333) |
| §6 H₂PO₄⁻ | pH ≈ 4.68 | Correct |
| §10 distribution (pK_a 4.00, pH 5.00) | 0.909 / 0.091; 0.100 / 0.0100 M | Correct |
| §12 NaA (K_a 1.80×10⁻⁵, 0.100 M) | [OH⁻] 7.46×10⁻⁶; pH 8.873 | [OH⁻] = 7.454×10⁻⁶ → pH **8.872** (last-digit rounding) |
| §13 NH₄Cl 0.0500 M | pH 5.278 | Correct |
| Ex. 4, 6, 7, 8 | 5.0×10⁻¹⁰; 9.350; 5.00; 0.0909/0.909 | Correct |

### Incomplete answer

| Location | Issue | Fix |
|---|---|---|
| Exercise 5 answer | Computes the small-x pH (2.00), finds x/C = 10 %, says the quadratic "should" be solved — but never solves it. | Add the exact result: x = (−10⁻³ + √(10⁻⁶ + 4×10⁻⁴))/2 = 9.51×10⁻³ M, pH = 2.02. |

## 2. Structural issues

- **Broken forward reference.** 8.2 §9 says the second dissociation of H₂SO₄ 「将在8.4处理」. 8.4 contains no sulfuric-acid treatment (grep finds no SO₄/HSO₄ in 8.4–8.6). Either add a short H₂SO₄ example here (0.0100 M H₂SO₄ with K_a2 ≈ 1.0×10⁻², pH ≈ 1.84) or change the reference in 8.2.
- **No distribution diagram.** §7–§9 derive α fractions carefully, but the α-vs-pH plot — the single most useful figure for this topic — is absent.
- Good structure otherwise; the complete conservation framework (§17) and the 12-step procedure (§18) are strong.

## 3. Content depth and coverage

- Blueprint coverage complete in principle, but the inorganic chemistry is thin:
  - **Carbonate system (H₂CO₃/HCO₃⁻/CO₃²⁻)** — the most important polyprotic system in inorganic, environmental and biological chemistry (pK_a1 ≈ 6.35, pK_a2 ≈ 10.33). It is not treated anywhere in Chapter 8. Na₂CO₃ (basic) and NaHCO₃ (amphiprotic, pH ≈ 8.3) solution pH are classic exercises.
  - **H₂S** (pK_a1 ≈ 7.0, pK_a2 ≈ 13–19 debated) — needed in Chapter 9 for sulfide precipitation control by pH.
  - **H₂SO₄** — see above.
- **Aqua-acid data.** §15 is qualitative. Add pK_a values ([Fe(H₂O)₆]³⁺ ≈ 2.2, [Al(H₂O)₆]³⁺ ≈ 5.0, [Cu(H₂O)₆]²⁺ ≈ 7.5, [Mg(H₂O)₆]²⁺ ≈ 11.4, [Na(H₂O)ₙ]⁺ ≈ 14) and one worked pH (e.g., 0.10 M FeCl₃ ≈ pH 1.6).
- **Amphiprotic pH formula derivation.** The ½(pK_a1 + pK_a2) result is stated with conditions but not derived. A short derivation (or advanced box) would suit the theory track.

## 4. Other observations

- Exercise 11 (AlCl₃ is not a "strong acid–strong base salt" in effect) is a good inorganic item.

## 5. Action items (priority order)

1. Add the carbonate system (and a Na₂CO₃ / NaHCO₃ pH example).
2. Fulfil or remove the H₂SO₄ forward reference from 8.2.
3. Add α-vs-pH distribution diagrams (monoprotic and diprotic).
4. Complete Exercise 5's exact answer (pH 2.02).
5. Add aqua-acid pK_a data and a FeCl₃ pH example; add H₂S constants for Chapter 9.
