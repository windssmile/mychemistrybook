# Review — 7.2 Integrated Rate Laws and Half-Life

- **Source:** `content/chapters/07-kinetics-equilibrium/07-02-integrated-rate-half-life.md` (841 lines)
- **Blueprint target:** zero-, first-, second-order linear forms and half-lives; identify order from concentration–time data.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Correct, including the stoichiometric-factor warning (k = a·k_v). |
| Calculations | 5 | All examples and exercises verified. |
| Structure | 5 | Derivations, plots table, half-life table, model-selection advice. |
| Content depth | 4 | No real dataset; radioactive decay (the classic first-order example) not used. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| Example 1 (zero order) | 0.300 mol L⁻¹; t_end = 25.0 min | Correct |
| Example 2 (first order) | 0.800 e^(−0.693) ≈ 0.400 | Correct |
| Example 3 (second order) | 1/[A] = 25.0 → 0.0400 mol L⁻¹ | Correct |
| Instant check 2 | 0.693/0.0347 ≈ 20.0 min | Correct |
| Ex. 5 | 0.300 mol L⁻¹; t½ = 10.0 min | Correct |
| Ex. 6 | 6.00 min; ¼ remaining | Correct |
| Ex. 7 | 0.100 mol L⁻¹ | Correct |
| Ex. 8 | ln 4 / 40.0 = 0.0347 min⁻¹ | Correct |

Half-life expressions [A]₀/(2k), ln2/k, 1/(k[A]₀) and their concentration dependences are correct; the warning that the 1/[A] form does not apply to k[A][B] with unequal initial concentrations is correct.

No errors found.

## 2. Structural issues

- §1 (fixing the rate convention and the factor a) is a rigour point that most textbooks skip; very good.
- §8 (model selection by residuals, not only R²) is excellent data-analysis training.
- No figures: the three linear plots and a half-life staircase for first order are standard visuals.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **No real kinetic dataset.** The unit teaches residual analysis and multi-plot comparison, but provides no table of (t, [A]) data for students to analyse. A real dataset (e.g., N₂O₅ decomposition in CCl₄ at 45 °C; H₂O₂ catalytic decomposition; or 2NO₂ → 2NO + O₂ second order) with exercises "plot all three forms and decide" would make §8 actionable.
- **Radioactive decay** is the canonical first-order process (¹⁴C dating, ¹³¹I in medicine, ²³⁸U/²⁰⁶Pb). The book mentions radioactivity only in Chapters 12, 15 and 17; a short example here (activity A = λN, t½ = ln2/λ) would give a memorable, chemistry-relevant application and support those later chapters.
- Optional advanced: the A + B second-order integrated law with unequal concentrations, since §4.1 explicitly excludes it.

## 4. Other observations

- The note on logarithms of dimensional quantities (§3.1, Ex. 11) is rigorous.
- Exercise 12 (negative concentration from zero-order extrapolation) is a good model-boundary item.

## 5. Action items (priority order)

1. Add a real (t, concentration) dataset with a three-plot analysis exercise.
2. Add a radioactive-decay first-order example.
3. Add figures for the three linear forms and first-order half-lives.
4. Optionally add the unequal-concentration A + B integrated law as "提高".
