# Review — 2.5 Orbital Shapes, Nodes and Radial Distribution

- **Source:** `content/chapters/02-atomic-structure/02-05-orbital-shapes-nodes-radial-distribution.md` (505 lines)
- **Blueprint target:** angular shapes, radial distribution, nodes, first link to penetration.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | All shape and node statements correct. |
| Calculations | 5 | Node tables verified. |
| Structure | 4 | Logical; but a unit about **shapes and plots** with zero figures. |
| Content depth | 3 | Conceptually rich, but no quantitative radial-distribution result (e.g., r_max = a₀). |

## 1. Factual errors and calculation checks

Verified correct:

- ψ = R_nl(r) Y_l^m(θ,φ); angular nodes = l; radial nodes = n − l − 1; total = n − 1.
- Example 1 table (1s…4d) and Exercise 2 table (3s, 3p, 3d, 4s, 4f, 5d) — all entries correct.
- Exercise 3: 2 angular + 2 radial → l = 2, n = 5 → 5d. Correct.
- d-orbital descriptions: d_xy/d_xz/d_yz lobes between axes; d_{x²−y²} on axes; d_{z²} two lobes + torus; d_{z²} has two conical angular nodes. Correct.
- P(r) = r²|R|² vs 4πr²|ψ|² — the normalisation-convention remark is correct.
- 1s point density maximal at r = 0 but P(0) = 0 — correct and well explained.
- Penetration order s > p > d > f within a shell; hydrogen 2s/2p degenerate in the non-relativistic model. Correct.

No errors found.

## 2. Structural issues

- The unit describes plots in words only: boundary surfaces of s/p/d, R(r) curves, P(r) curves with inner and outer peaks. **This unit cannot be learned properly without figures.** The book contains no images at all (see chapter overview). At minimum this page needs: (a) s/p/d boundary surfaces with phase colours, (b) R(r) and P(r) for 1s, 2s, 2p, 3s, 3p, 3d.
- §4 and §5 overlap slightly (both teach how to read radial plots); they could be merged.
- Template is otherwise complete (diagnostic, instant checks, exercises, answers).

## 3. Content depth and coverage

- Blueprint coverage complete in concept.
- **Missing quantitative anchor: most probable radius of H 1s = a₀ = 52.9 pm.** This is the classical first-year result that reconnects the quantum picture to the Bohr radius (and should be referenced back to 2.2 if a₀ is introduced there). It also shows that "most probable distance" (§ learning goal 9) is a computable quantity.
- **Mean radius vs most probable radius** are named in learning goal 9 but never defined or computed. Either drop the goal or add ⟨r⟩₁ₛ = 1.5 a₀ vs r_max = a₀ as an example.
- Consider explicit R(r) expressions for 1s and 2s (showing the (2 − r/a₀) factor that creates the radial node at r = 2a₀). This turns "radial node" into something a student can verify.

## 4. Other observations

- Misconception list is excellent (especially #7 on point density vs radial probability).
- The penetration definition via cumulative probability P(r < r₀) is rigorous and better than most textbooks.
- LibreTexts links are acceptable as secondary sources.

## 5. Action items (priority order)

1. Add orbital-shape and radial-plot figures (highest priority in the chapter).
2. Add the 1s r_max = a₀ result; define and compare ⟨r⟩ and r_max.
3. Show R₁ₛ and R₂ₛ explicitly; locate the 2s node at 2a₀.
4. Merge §4 and §5.
