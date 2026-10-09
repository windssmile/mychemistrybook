# Review — 0.2 Self-Study System and Entry Diagnostic

- **Source:** `content/chapters/00-orientation/00-02-self-study-diagnostic.md` (765 lines, status `draft-v0.1`)
- **Blueprint target:** diagnose chemistry, maths, physics and study habits; produce a personal remediation list, pace and review plan.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | No errors in the diagnostic answers. |
| Calculations | 5 | All diagnostic and planning arithmetic verified. |
| Structure | 4 | Clear and practical. One ambiguous diagnostic item; some routing is vague. |
| Content depth | 4 | Strong on learning science; diagnostic is short and covers the basics only. |

## 1. Factual errors and calculation checks

All diagnostic answers were recomputed:

| Item | Book answer | Check |
|---|---|---|
| Q1 Al³⁺ + O²⁻ | Al₂O₃ | Correct. |
| Q2 Fe + O₂ → Fe₂O₃ | 4Fe + 3O₂ → 2Fe₂O₃ | Correct. |
| Q3 18.0 g H₂O | 1.00 mol | Correct. |
| Q5 0.200 M × 50.0 mL | 0.0100 mol | Correct. |
| Q8 x²/(0.10−x) = 1.0×10⁻⁵ | x²+1.0×10⁻⁵x−1.0×10⁻⁶=0, x ≈ 9.95×10⁻⁴ | Correct (√(4.0001×10⁻⁶) = 2.000025×10⁻³ → x = 9.950×10⁻⁴). |
| Q9 −log(1.0×10⁻³) | 3.00 | Correct; two decimals match two significant figures. |
| Q11 2.5×10⁻³ × 4.0×10² | 1.0 | Correct. |
| Q12 2.0 → 2.6 | 30 % | Correct. |
| Example 3 weekly plan | 4 h + 30 + 40 + 50 min = 6 h | Correct. |
| Exercise 5 answer | 3×75 + 40 + 45 + 30 + 20 = 360 min | Correct. |

Wording issues (not errors):

- Q15 answer: 「热是因温差跨越系统边界传递的能量，不是物体“含有”的物质」. The contrast should be "不是物体所含有的量（不是状态函数）". "物质" (substance) evokes the caloric theory, which is not the point; the point is that heat is a path quantity.
- Q18: 「说出“压强增大”至少需要明确的一个条件或过程变量」 is hard to parse. The answer shows the intent (state which variables are held constant). Suggest: 「“气体压强增大”这句话不完整。至少还要说明哪个变量（体积、温度、物质的量）发生了变化或保持不变？」

## 2. Structural issues

- The self-study cycle (§2), error taxonomy (§3), diagnostic (§4–5), remediation table (§6), scheduling (§7) and integrity/safety (§8) form a logical sequence. Good.
- The diagnostic routing in §5 is qualitative only ("困难"). There is no threshold (e.g., "two or more errors in Q3–Q5 → slow route"). Instant check 4 argues against total-score routing, which is fair, but a simple per-cluster rule would make the routing actionable for a self-learner.
- §5.1 routing says 「当前对应页面尚未发布时……」. All chapters are now published. Remove this stale caveat (also in §2.2: 「如果补给内容还未发布……」).
- The book promises "补给站" (maths/physics supply stations) in several places, but the repository has no such pages. The routing in §5.2–5.3 sends learners to "补一元方程" etc. without a target. Either add links to external resources or create the supply pages.

## 3. Content depth and coverage

- Learning-science content (retrieval practice, spacing, error analysis) is accurate and appropriately hedged ("时间间隔不是适用于所有人的精确公式").
- The diagnostic has 18 knowledge items. This is light for a course that later needs logarithms with pH, quadratic solving, exponentials (Arrhenius), and unit analysis. Consider adding: (a) ln vs log₁₀ conversion, (b) solving for an exponent (e.g., 2ⁿ = 8 or e^{-kt}), (c) reading a graph slope with units, (d) significant figures. These tools are heavily used in Chapters 6–10.
- No chemistry item tests ions/charges in polyatomic ions (e.g., SO₄²⁻, NO₃⁻) or a mole-ratio problem. Q1–Q6 are very easy for a university entrant; one moderately harder item would give better discrimination.

## 4. Other observations

- Instant check 4 and Exercise 4 use the generic pronoun 「他」 for an unspecified learner. Consider 「该学习者」 or 「其」 for neutral wording.
- Reference check: Roediger & Karpicke (2006) DOI and Cepeda et al. (2006) DOI are correct. The "Vosniadou et al. (2021), Self-regulatory instruction in chemistry education" entry with DOI `10.1039/C9RP00297A` should be verified by a human; the author/title/year combination could not be confirmed here.
- The closing disclaimer ("not a normed psychological test") is good practice.

## 5. Action items (priority order)

1. Remove the stale "page not yet published" caveats.
2. Resolve the missing "supply station" targets (links or pages).
3. Rewrite Q18 and fix the Q15 answer wording.
4. Add 3–4 diagnostic items on logarithms/exponentials, sig figs and polyatomic ions.
5. Add simple per-cluster routing thresholds.
6. Verify the Vosniadou et al. citation.
