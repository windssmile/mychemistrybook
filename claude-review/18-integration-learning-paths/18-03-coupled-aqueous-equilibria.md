# Review — 18.3 Coupled Aqueous Equilibria

- **Source:** `content/chapters/18-integration-learning-paths/18-03-coupled-aqueous-equilibria.md` (622 lines; 280–360 min)

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Analytical vs free vs activity, mass/charge balance, master-variable method, α fractions (the α_{L²⁻} expression is correct), side-reaction coefficients, conditional constants with the definition caveat, Q_sp logic, "onset ≠ complete" precipitation, AgCl/NH₃ and CuI cycles, pH as a triple control, the phase-assemblage algorithm all correct. |
| Calculations | 5 | All symbolic relations verified. No numerical example is given. |
| Structure | 4.5 | The strongest methodological unit of the book. It reads like a short analytical-chemistry chapter. |
| Content depth | 3 | The title promises coupled-equilibrium *solving*, but not one system is solved numerically. Every case stops at "must be calculated from constants". |

## 1. Factual errors

None found.

## 2. Structural issues

- Very long (280–360 min) without a worked number. The time would be better spent on two fully solved problems.
- §9 (AgCl + NH₃) and §11 (Cu²⁺ + I⁻) are the fourth and third appearances of these examples (15.2, 16.5, chapter reviews). Replace at least one with a new system.

## 3. Content depth

The unit needs **fully worked, numerical case studies**. Suggested set, each with given constants, a solution path, an approximation check (the 5 % rule from §14) and a final number:

1. **Metal–EDTA conditional constant.** Ca²⁺ or Zn²⁺ with EDTA at pH 10 vs pH 5: compute α_{Y⁴⁻}, K′ and the free [M] for a titration end point. This is the canonical application of §5–§7 and also fills the book's gap in EDTA calculations (11.3 introduces EDTA qualitatively).
2. **AgCl solubility in NH₃ with protonation.** Use K_sp, β₂ and pK_a(NH₄⁺), for 0.10 M total NH₃ at pH 9 vs pH 11. This shows §9's "acidification re-precipitates" quantitatively.
3. **Zn(OH)₂ solubility vs pH**, including [Zn(OH)₄]²⁻. This gives the U-shaped log s–pH curve promised in §12.
4. **Selective sulfide precipitation** (from 14.6) or **Fe³⁺/Cu²⁺ separation by pH**: onset vs 99.9 % complete (§8).

Even one of these, with a log-concentration diagram, would turn the unit from a methods checklist into a demonstration. §15 (robust numerical solving) could include a short pseudocode or a reference to a free speciation tool (e.g., PHREEQC or Visual MINTEQ). That would make the algorithm concrete.

## 4. Action items

1. Add at least two fully worked numerical coupled-equilibrium problems, with an EDTA one first.
2. Add a log s–pH or log C–pH diagram.
3. Replace repeated AgCl/CuI examples with new systems.
