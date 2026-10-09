# Review — 6.5 Gibbs Energy and Spontaneity

- **Source:** `content/chapters/06-thermochemistry-thermodynamics/06-05-gibbs-spontaneity.md` (792 lines)
- **Blueprint target:** Gibbs energy, standard reaction Gibbs energy, meaning of "spontaneous".

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Derivation and boundaries (standard vs actual, spontaneous ≠ fast ≠ complete) correct. |
| Calculations | 5 | All numerical results verified. |
| Structure | 4 | Clear, but **three LaTeX formulas are broken** (unbalanced braces) and will not render. |
| Content depth | 4 | Good; the "maximum non-pV work" idea lacks a concrete (electrochemical) example. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| NH₃ synthesis at 298.15 K | −92.2 − 298.15(−0.1981) = −33.1 kJ mol⁻¹ | Correct (tabulated 2 × (−16.4) = −32.8) |
| Ice melting at 263 K | +0.224 kJ mol⁻¹ | Correct |
| CH₄ combustion Δ_rG° | −817.8 kJ mol⁻¹ | Correct |
| Ex. 2 | −9.24 kJ mol⁻¹ | Correct |
| Ex. 3 | −3.31 kJ mol⁻¹ | Correct |
| Ex. 12 | 20 kJ maximum non-pV work | Correct |

Derivation ΔG_sys = −TΔS_univ (constant T, p, pV work only) correct; the sign table for ΔH/ΔS; catalysts do not change ΔG; equilibrium means Δ_rG = 0 (not Δ_rG° = 0). All correct.

### Rendering bug (high priority)

| Location | Source | Problem |
|---|---|---|
| line ≈ 475 (§13) | `w_{\mathrm{non\text{-}PV,max,by}` | Subscript brace never closed (brace balance +1). MathJax will show an error instead of the formula. |
| line ≈ 483 (§13) | `w_{\mathrm{non\text{-}PV,rev,on}` | Same. |
| line ≈ 740 (Ex. 12 answer) | `w_{\mathrm{non\text{-}PV,max,by}` | Same. |

Fix: `w_{\mathrm{non\text{-}PV,max,by}}` (add one `}`). The same bug occurs once in 6.6 (see that review). An automated scan of every `\[...\]` and `\(...\)` block in `content/` found **only these four** unbalanced formulas in the whole book.

## 2. Structural issues

- The derivation-first approach and the "流程" list (§15) are excellent.
- §8 correctly forward-links to 7.5 for ΔG = ΔG° + RT ln Q, consistent with the blueprint's split.
- No figure: a G-vs-extent-of-reaction curve (minimum at equilibrium) would make §3.2 and §11 ("spontaneous ≠ complete") visual and is the standard picture for this idea.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Concrete example of −ΔG as maximum non-expansion work.** §13 states the result abstractly. A one-line link to electrochemistry (ΔG = −nFE, preview of 10.3) or to a fuel cell (H₂/O₂: −237 kJ mol⁻¹ ≈ 1.23 V) would make it tangible and prepare Chapter 10.
- **Thermodynamic vs kinetic stability terminology** (inert vs stable; labile vs unstable) could be introduced here or in 6.6, because Chapters 11 and 16 rely on it.
- The ΔH/ΔS four-case table could be illustrated with four real reactions (e.g., NH₃ synthesis −/−; CaCO₃ decomposition +/+; H₂O₂ decomposition −/+; a hypothetical +/− such as 3O₂ → 2O₃).

## 4. Other observations

- The careful distinction of w sign conventions ("by" vs "on") is good — once the LaTeX is fixed.
- Diagnostic Q4 (equilibrium is dynamic) correctly prepares Chapter 7.

## 5. Action items (priority order)

1. **Fix the three unbalanced-brace formulas** (add the missing `}`).
2. Add a G vs extent-of-reaction figure.
3. Give a concrete non-pV work example (fuel cell / ΔG = −nFE preview).
4. Illustrate the four ΔH/ΔS cases with real reactions.
