# Review — 5.3 Lattice, Unit Cell and Close Packing

- **Source:** `content/chapters/05-intermolecular-solids/05-03-lattice-unit-cell-close-packing.md` (946 lines)
- **Blueprint target:** lattice, unit cell, coordination number, simple cubic and close packing; particle count, CN and density.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 4 | One terminology inaccuracy about the HCP "conventional cell". |
| Calculations | 4 | One rounding error (Exercise 7 density). All derivations correct. |
| Structure | 5 | Excellent: lattice + motif = structure, sharing rules, SC/BCC/FCC derivations, HCP/CCP, voids, density, diffraction. |
| Content depth | 4 | Strong core. Crystal systems / Bravais lattices are never introduced, although later units use the term. |

## 1. Factual errors and calculation checks

### Calculation error

| Location | Book value | Correct value | Note |
|---|---|---|---|
| Exercise 7 (BCC, M = 55.8, a = 287 pm) | ρ ≈ 7.85 g cm⁻³ | **7.84 g cm⁻³** | a³ = 2.3640×10⁻²³ cm³; 1.8532×10⁻²² / 2.3640×10⁻²³ = 7.839. The book divides by the rounded volume 2.36×10⁻²³. Carry one guard digit in intermediate results. |

### Terminology inaccuracy

| Location | Quote | Issue | Fix |
|---|---|---|---|
| §8.4 | 「常用HCP常规六方胞含6个球；其原胞结构基元含2个球」 | In crystallographic convention the HCP **conventional (= primitive) hexagonal cell** (a = b, γ = 120°) contains **2 atoms**. The 6-atom hexagonal prism is a three-cell aggregate often drawn in textbooks, not the conventional cell. The book's own source (IUCr dictionary) uses the 2-atom cell. | 「HCP的六方晶胞（a=b，γ=120°）含2个原子；教材常画的六棱柱由3个晶胞组成，含6个原子。」 |

### Verified correct

- Sharing fractions 1/8, 1/4, 1/2, 1; Exercise 2 Z = 7.
- SC/BCC/FCC: Z = 1/2/4; CN = 6/8/12; a = 2r, √3a = 4r, √2a = 4r; packing 0.524/0.680/0.740.
- HCP ideal c/a = √(8/3) ≈ 1.633; HCP vs CCP layer sequences.
- Voids: 2N tetrahedral, N octahedral; Exercise 6 ratios.
- Example 1 FCC density 6.64 g cm⁻³. Correct.
- Bragg equation nλ = 2d sin θ. Correct.
- Exercise 10 (ρ and M alone cannot determine the lattice) — correct reasoning.

## 2. Structural issues

- The strongest unit in Chapter 5 for structure and precision. The lattice/motif/cell distinction (§1–§2) is more rigorous than most first-year texts.
- **Figures are essential and missing**: SC/BCC/FCC cells, ABAB vs ABCABC stacking, tetrahedral/octahedral voids. Descriptions alone are very hard to follow for a beginner.
- §11 (CN vs Z vs stoichiometry vs lattice points) is a valuable disambiguation.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Crystal systems and Bravais lattices are never introduced.** §2 gives the six cell parameters and §5.4 / the chapter review use the phrase 「BCC Bravais晶格」, but the 7 crystal systems and 14 Bravais lattices are not presented anywhere in the book (grep confirms). A table with the seven systems and their parameter constraints would be enough for first year.
- **Real-metal examples** are absent: Example 1 uses a generic "FCC metal" (M = 64.0 — close to Cu but with a = 400 pm instead of 361 pm). Using real data (Cu: FCC, a = 361.5 pm, ρ = 8.96; Fe: BCC, a = 286.7 pm, ρ = 7.87; Mg/Zn: HCP) gives students a check against reality and shows that the硬球 model works.
- **Atomic radius from cell parameter** (reverse calculation, e.g., r(Cu) = √2a/4 = 128 pm) is a common exam item and links 5.3 to 3.2 (metallic radii).
- Bragg's law appears but no numerical example; one would be useful (e.g., d from θ for Cu Kα).

## 4. Other observations

- The warnings about hard-sphere limits (§7.1) and about voids not being empty boxes (§9.3) are good.
- Note: the HCP sentence error would propagate to any exercise asking for "Z of HCP"; check the chapter review for consistency.

## 5. Action items (priority order)

1. Fix the HCP cell statement (2 atoms per hexagonal unit cell).
2. Correct Exercise 7 to 7.84 g cm⁻³.
3. Add unit-cell, stacking and void figures.
4. Add a crystal-system / Bravais-lattice table.
5. Use real metals (Cu, Fe, Mg) in examples; add a radius-from-a calculation and a Bragg numerical example.
