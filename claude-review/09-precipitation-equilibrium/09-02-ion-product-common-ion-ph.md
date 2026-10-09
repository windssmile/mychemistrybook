# Review — 9.2 Ion Product, Common-Ion and pH Effects

- **Source:** `content/chapters/09-precipitation-equilibrium/09-02-ion-product-common-ion-ph.md` (515 lines)
- **Blueprint target:** Q_sp, common-ion effect, acid–base coupling; precipitation conditions and solubility at given common-ion concentration or pH.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 4.5 | Chemistry correct; one wrong reference link. |
| Calculations | 5 | All examples and exercises verified. |
| Structure | 4 | Clear; exercise answers condensed into two blocks (less layered than earlier chapters). |
| Content depth | 3.5 | Mostly generic MX examples; the classic real pH-control cases (sulfide separation, hydroxide pH table) are missing. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| Example 1 (AgCl mixing) | Q = 5.00×10⁻⁹ > K_sp | Correct |
| Example 2 (common ion 0.0100 M) | s ≈ 1.0×10⁻⁸ M | Correct |
| Example 3 (pH 4, K_a 10⁻⁶) | α = 0.009901; s = 1.00×10⁻⁴ M | Correct |
| Example 4 (M(OH)₂, K_sp 10⁻¹¹, 10⁻³ M) | pH_crit 10.00 | Correct |
| Ex. 2–4, 7–9 | Q = 2.0×10⁻⁹ > K; 1.0×10⁻⁸ M; 1.0×10⁻⁸ M; α = 0.500; 2.0×10⁻⁵ M; [M³⁺][OH⁻]³ = K_sp | All correct |

### Wrong reference link

| Location | Problem | Fix |
|---|---|---|
| §15 sources | 「IUPAC Gold Book：reaction quotient」 links to `terms/view/R05156`. The same ID is used in 7.1 for **"rate of reaction"**. A scan of all Gold Book links in the book finds this as the only ID cited with two different term names. R05156 cannot be both; the reaction-quotient link is almost certainly wrong. | Replace with the correct Gold Book entry for "reaction quotient" (verify the ID manually). |

## 2. Structural issues

- The Q_sp/K_sp table with the "no solid present → only 'unsaturated', not 'dissolves'" nuance is precise.
- Separating common-ion effect from ionic-strength (salt) effect (§5) is correct and important.
- Exercise answers are compressed into two collapsed blocks with one-line answers; no hint layer. This is a step down from Chapters 1–8.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Real systems missing.** Example 1 uses AgCl (good); the others are generic. Classic inorganic applications that belong here:
  - **Metal-hydroxide precipitation pH table** (Fe³⁺ ≈ pH 2–3, Al³⁺ ≈ 4, Cu²⁺ ≈ 5–6, Zn²⁺ ≈ 6–7, Mg²⁺ ≈ 9–10 for 0.01 M) — the basis of classical separations; Example 4 is the generic version.
  - **Sulfide precipitation controlled by pH** (H₂S saturated at 0.10 M; [S²⁻] ∝ 1/[H⁺]²; CuS precipitates in acid, ZnS/FeS only in neutral/basic) — the textbook application of §6–§7, and it requires the H₂S constants missing from 8.4.
  - **CaCO₃ dissolution in acid** (Exercise 10 is qualitative) — a numerical version would tie in the missing carbonate system.
- **Salt effect** is mentioned without any number; one illustrative value (e.g., AgCl solubility in 0.01 M KNO₃ vs pure water) would show the magnitude relative to the common-ion effect.

## 4. Other observations

- The warning that "start of precipitation ≠ quantitative precipitation" is valuable and leads naturally to 9.3.

## 5. Action items (priority order)

1. Fix the R05156 "reaction quotient" link.
2. Add a metal-hydroxide precipitation-pH table and a sulfide-separation example.
3. Restore layered hints in the exercise answers.
4. Quantify the salt effect with one example.
