# Review — 2.4 Wavefunctions, Orbitals and Quantum Numbers

- **Source:** `content/chapters/02-atomic-structure/02-04-wavefunctions-orbitals-quantum-numbers.md` (600 lines)
- **Blueprint target:** wavefunction, probability density, boundary surfaces, four quantum numbers; no solution of the Schrödinger equation.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Precise and modern (orbital = one-electron wavefunction; p_x ≠ m_l = +1). |
| Calculations | 5 | Counting results (n², 2n²) and all allowed/forbidden judgements correct. |
| Structure | 5 | Clear hierarchy shell → subshell → orbital → spin-orbital. |
| Content depth | 4 | Strong conceptually; no explicit example wavefunction. |

## 1. Factual errors and calculation checks

Verified correct:

- Quantum-number rules: n ≥ 1; 0 ≤ l ≤ n−1; −l ≤ m_l ≤ +l; m_s = ±1/2.
- L = √(l(l+1)) ħ; L_z = m_l ħ.
- Σ(2l+1) = n²; spin-orbital count 2n².
- Examples 1–3 and Instant check 4: (3,2,−1,+½) allowed; (2,2,0,−½) forbidden (l); (4,1,2,+½) forbidden (m_l); (3,−1,0,+½) forbidden; (4,3,−3,0) forbidden (m_s).
- Exercise 2 answers: allowed / forbidden judgements all correct. Exercise 4: 5s…5g, 25 orbitals, 50 states.
- The warning that p_x, p_y, p_z are linear combinations of m_l = ±1 (and p_z ↔ m_l = 0) is correct; the text does not over-claim.
- "Hydrogen orbitals are exact non-relativistic one-electron solutions; many-electron orbitals are approximations" — correct and well phrased.

No errors found.

## 2. Structural issues

- Logical order is good: role of the Schrödinger equation → ψ and |ψ|² → what an orbital is → boundary surfaces → quantum numbers → counting → validation.
- §4 (reading boundary surfaces: dot density vs iso-surface vs cumulative-probability surface) is excellent; it is unusual in textbooks and useful.
- Missing figures: boundary-surface pictures are central to this unit, yet the page has none. See chapter overview — the whole book has no figures.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Suggestion — one concrete wavefunction.** Showing ψ₁ₛ = (πa₀³)^(−1/2) e^(−r/a₀) (and perhaps ψ₂ₛ) would make "ψ is a function of position" concrete and prepares 2.5 (radial distribution, maximum at a₀). It does not require solving the equation.
- **Suggestion — the "degeneracy" term.** §5.1 says hydrogen energies depend only on n, and Misconception 9 mentions "特殊简并", but "简并 (degeneracy)" is never defined. It is used later in Chapter 11 (crystal-field splitting of degenerate d orbitals). Define it here.
- **Spin evidence.** m_s is introduced by assertion. A one-line reference to the Stern–Gerlach experiment would align with the book's evidence-first approach.
- Optional "advanced" note: j, m_j for heavy atoms is mentioned in the sources section; fine as is.

## 4. Other observations

- Very careful language around phase colours (not charge), boundary surfaces (not walls) and spin (not classical rotation).
- Exercise 7 (many-electron orbitals as approximations) is a strong conceptual check.

## 5. Action items (priority order)

1. Add orbital boundary-surface figures (or link to an interactive viewer).
2. Define "degeneracy (简并)".
3. Show the explicit 1s wavefunction.
4. Mention Stern–Gerlach as evidence for spin.
