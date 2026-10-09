# Review — 7.6 Equilibrium Composition and Multiple-Equilibrium Strategy

- **Source:** `content/chapters/07-kinetics-equilibrium/07-06-equilibrium-composition-multiple.md` (976 lines; 150–195 min)
- **Blueprint target:** ICE tables, material balance, approximations, combining multiple equilibrium constants.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Correct. |
| Calculations | 5 | All roots and compositions verified. |
| Structure | 4.5 | Excellent solution workflow and root-screening rules; very long unit. |
| Content depth | 3.5 | Every example is an abstract A/B/C system; no real gas-phase equilibrium; "degree of dissociation" absent. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| §3 (A ⇌ B, K = 4.00) | 0.200 / 0.800 | Correct |
| §4 (A ⇌ 2B, K = 0.500) | x = 0.297; 0.703 / 0.593 | Correct (x = (−0.5 + √8.25)/8 = 0.2965) |
| §6 small-x (K = 1.00×10⁻⁵, 0.100 M) | 1.00×10⁻³ approx.; exact 9.95×10⁻⁴; 1.00 % | Correct |
| §7 (initial products, K = 2.00) | x = 0.133; 0.333 / 0.667 | Correct |
| §11 coupled A ⇌ B ⇌ C | [A] = 0.0769, [B] = 0.769, [C] = 0.154 | Correct (A = 1/13) |
| Ex. 5–8 | 0.200/0.600; [B] = 0.400, K = 0.533; x ≈ 1.00×10⁻³ (0.400 %); K = 1.00 | All correct |

No errors found.

## 2. Structural issues

- The workflow (§16) and the root-screening conditions (§5) are rigorous and reusable for Chapters 8–11.
- §12 ("do not compute coupled equilibria one by one and lock them") and §15 (auditing numerical solutions) are valuable and rarely taught.
- Long unit (150–195 min). §14–§15 could be marked "提高".

## 3. Content depth and coverage

- Blueprint coverage complete.
- **All examples are abstract (A, B, C).** Not one real chemical equilibrium is solved in the unit. Suggested real cases, each standard in first-year inorganic courses:
  - H₂(g) + I₂(g) ⇌ 2HI(g), K ≈ 54 at 698 K (ICE with initial amounts in a fixed volume);
  - N₂O₄ ⇌ 2NO₂ at 25 °C (K ≈ 0.15) — also illustrates the constant-total-pressure case of §8;
  - PCl₅ ⇌ PCl₃ + Cl₂ (degree of dissociation);
  - CaCO₃ decomposition in a closed vessel (§9) with numbers to show when a solid phase is exhausted.
- **Degree of dissociation (解离度/转化率 α)** is a staple variable in Chinese textbooks and exams (K_p expressed in α and total pressure). It is not introduced anywhere in Chapter 7 (it may appear for weak acids in 8.3). A gas-phase α example would fill this gap and directly use §8.
- The constant-total-pressure guidance (§8) is stated but not worked; a worked N₂O₄ example would make it usable.

## 4. Other observations

- The remark that a positive numerical solution with non-zero charge balance is not physical (Ex. 12) is an excellent audit habit.

## 5. Action items (priority order)

1. Replace at least two abstract examples with real equilibria (HI, N₂O₄, PCl₅) using real K values.
2. Introduce degree of dissociation α with a gas-phase worked example at constant total pressure.
3. Add a numerical CaCO₃ closed-vessel example (phase exhaustion check).
4. Mark §14–§15 as "提高" to shorten the core.
