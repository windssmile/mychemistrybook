# Review — 10.6 Latimer Diagrams, Frost Diagrams and Disproportionation

- **Source:** `content/chapters/10-redox-electrochemistry/10-06-latimer-frost-disproportionation.md` (571 lines)
- **Blueprint target:** Latimer and Frost diagrams, disproportionation and comproportionation.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Correct weighting rule, disproportionation criterion and Frost interpretation. |
| Calculations | 5 | All values and stoichiometries verified. |
| Structure | 4 | Clear; leftover internal note at the end; no diagram figures. |
| Content depth | 2.5 | **Not a single real element is shown.** The unit's whole purpose in an inorganic book is to read real Latimer/Frost diagrams (Cu, Mn, Cl, O, N, Fe). |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| §3 weighted potential | (1×0.50 + 2×0.20)/3 = 0.300 V | Correct |
| §5 disproportionation stoichiometry (+2 → +5 and 0) | 5B → 2A + 3C | Correct (3e⁻ lost ×2 = 2e⁻ gained ×3) |
| §6 | E_disprop = +0.60 V | Correct |
| §8 Frost points | (0,0), (1,0.80), (2,1.00); B above line | Correct |
| Ex. 1–5, 8–9 | 0.50 V; 0.400 V; +0.40 V; −0.40 V; 5B → 3A + 2C; 0.500 V; 0.70 V | All correct |

No errors found.

## 2. Structural issues

- **Leftover internal note.** §18 ends with 「下一步完成本章知识地图、综合练习和章节测验，并回看第9章的沉淀耦合是否准确承接……」 — the third occurrence of this editorial to-do pattern (also 8.6, 9.4; and 14.6 has a similar line). Remove.
- **No Latimer or Frost diagram is drawn.** Diagrams are written as one-line `\ce{A ->[E] B ->[E] C}` chains with letters. A Frost diagram is by definition a plot; the unit describes its geometry (points above/below lines, slopes) without showing any plot.

## 3. Content depth and coverage

- Blueprint coverage complete mathematically, but the chemistry is absent. Standard real examples that the unit should contain:
  - **Copper:** Cu²⁺ →(+0.15) Cu⁺ →(+0.52) Cu; Cu⁺ disproportionates in water (E_disprop = +0.37 V, K ≈ 10⁶) — the canonical example, needed in 16.5.
  - **Manganese (acid):** MnO₄⁻ / MnO₄²⁻ / MnO₂ / Mn³⁺ / Mn²⁺ / Mn — shows MnO₄²⁻ and Mn³⁺ disproportionation and Mn²⁺ as the Frost minimum; needed in 16.3.
  - **Chlorine (acid vs base):** HClO, ClO₂⁻, ClO₃⁻, ClO₄⁻ — shows pH dependence of Cl₂ disproportionation (stable in acid, disproportionates in base), supporting 15.1/15.3 and §12's pH claim.
  - **Oxygen:** O₂ / H₂O₂ / H₂O — H₂O₂ disproportionation (used in 14.5).
  - **Iron:** Fe³⁺/Fe²⁺/Fe — Fe²⁺ does not disproportionate; Fe + Fe³⁺ comproportionation.
- **Pourbaix (E–pH) diagrams** are not covered anywhere in the book (grep the content for "Pourbaix" if needed); §12 describes the pH dependence that a Pourbaix diagram visualises. A simple Fe or water Pourbaix diagram would be a natural "提高" ending to Chapter 10 and very useful for Chapter 16 and corrosion (10.5).

## 4. Other observations

- The careful note that Frost-diagram conventions differ between textbooks (§7) is good.

## 5. Action items (priority order)

1. Add real Latimer diagrams (Cu, Mn, Cl in acid and base, O) and analyse them.
2. Draw at least one real Frost diagram (Mn or N).
3. Remove the leftover author note in §18.
4. Add a simple Pourbaix diagram (water and Fe) as an advanced section.
