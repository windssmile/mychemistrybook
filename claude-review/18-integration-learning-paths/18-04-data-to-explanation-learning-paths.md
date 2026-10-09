# Review — 18.4 From Data to Explanation; Learning Paths

- **Source:** `content/chapters/18-integration-learning-paths/18-04-data-to-explanation-learning-paths.md` (629 lines; 280–360 min)

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Evidence chain, accuracy/precision/sensitivity/resolution/LOD, controls and replication, data-processing traceability, fit diagnostics beyond R², Beer–Lambert deviations, IR/Raman activity, EPR silence ≠ diamagnetism, XRD caveats (H atoms, disorder, peak broadening), Curie–Weiss and ferromagnetic impurities, rate law ≠ mechanism, isosbestic-point caveat, CV caveats, correlation vs causation, computational and ML reporting standards all correct. |
| Calculations | n/a | No numerical content. |
| Structure | 4 | Two different topics: research-methods literacy (§1–§16) and a learning-path guide (§17–§18). |
| Content depth | 3.5 | An unusually good research-methods section for an introductory text, but without a single data set to practise on. |

## 1. Factual errors

None found.

## 2. Structural issues

- §17–§18 (capability map, routes, 8-week plan) belong with the course guide (`course-guide.md`) or a short closing page, not inside a 280–360 min data-analysis unit.
- No figures. Example plots are essential for a unit about data: a curved Beer–Lambert plot, a residual plot with systematic structure, a broadened PXRD peak and a CV with iR distortion.

## 3. Content depth

- **No real data set.** Every exercise is verbal. Provide at least one small numeric data set with an answer key, for example:
  - a 6-point UV–vis calibration with one outlier, to practise §5, §6 and Exercise 13;
  - a Job's-plot or mole-ratio data set for a 1:1 complex, to practise §11;
  - μ_eff vs T data that deviate from Curie behaviour, to practise §9.
  Students could do these in a spreadsheet. This would also give the book a hands-on numerical component, which it largely lacks.
- **Uncertainty propagation** is mentioned (§3), but no worked example exists anywhere in the book (e.g., u(c) from u(A) and u(ε)). Add one. Significant-figure rules (Chapter 1) and uncertainty propagation should be linked.
- The guidance on ML data splitting (§15, Exercise 16) is current and correct. One named example of a public inorganic data set (e.g., Materials Project, ICSD) would make it concrete.

## 4. Action items

1. Add two or three small numeric data sets with worked answers.
2. Add an uncertainty-propagation example.
3. Move §17–§18 to the course guide or a closing page.
4. Add example figures (residuals, Beer–Lambert deviation, PXRD broadening).
