# Review — 8.5 Buffer Solutions

- **Source:** `content/chapters/08-acid-base/08-05-buffer-solutions.md` (991 lines)
- **Blueprint target:** derive Henderson–Hasselbalch from equilibrium; design buffers; pH after small acid/base additions; capacity trends.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Activity-form derivation and validity conditions correct. |
| Calculations | 5 | All examples and exercises verified. |
| Structure | 5 | "Stoichiometry first, then equilibrium" consistently applied. |
| Content depth | 3.5 | Buffer capacity is qualitative only; no named real buffer systems; no unbuffered comparison. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| §6 (0.150/0.100, pK_a 4.76) | 4.936 | Correct |
| §8 (2:1) | 5.061 | Correct |
| §9 partial neutralisation | pK_a − 0.176 | Correct |
| §10 / §11 (+0.00100 mol HCl / NaOH) | 4.673 / 4.847 | Correct |
| Ex. 5–9 | 4.977; 1.58; 5.00; 5.368; 4.584 | All correct |

Derivation of H–H from K_a (no small-x needed), the γ-ratio condition, and the "pK_a ± 1" origin are correct.

No errors found.

## 2. Structural issues

- Very clear; the two-layer "strong-reaction stoichiometry → weak-equilibrium adjustment" scheme (§12) is the right mental model.
- Missing figure: pH vs added base for a buffer and for pure water on the same axes — the most direct visual proof of "buffering".

## 3. Content depth and coverage

- Blueprint coverage complete.
- **No unbuffered comparison.** §10 says the pH drop is "small", but never shows the contrast: the same 0.00100 mol HCl in, e.g., 0.100 L of pure water gives pH 2.00 (from 7.00), versus 4.760 → 4.673 in the buffer. One sentence with numbers would make the concept unforgettable.
- **Buffer capacity is only qualitative.** For the theory track, add β = 2.303·C·K_a·[H⁺]/(K_a + [H⁺])² (plus water terms) and show that it is maximal at pH = pK_a. At least a numerical comparison of 0.010 M vs 1.00 M buffer response to the same addition (Exercise 10) would quantify "容量".
- **Real buffer systems are not named.** The data used correspond to acetate (pK_a 4.76) and phosphate (pK_a2 7.20). Name them, and add: NH₃/NH₄Cl (pH ≈ 9–10, used in complexometric titrations in Chapter 11), carbonate/bicarbonate (blood pH 7.4 — links to the missing carbonate system in 8.4), and borate.
- Optional: Tris/HEPES as examples of temperature-sensitive biological buffers, supporting §20's temperature warning.

## 4. Other observations

- §18 (when H–H fails) and §19 ("buffer ≠ safe/static") are good boundary sections.

## 5. Action items (priority order)

1. Add a buffered vs unbuffered numerical comparison and figure.
2. Name the acetate and phosphate systems; add NH₃/NH₄⁺ and HCO₃⁻/H₂CO₃ buffers.
3. Add a quantitative buffer-capacity expression or a numerical capacity comparison.
