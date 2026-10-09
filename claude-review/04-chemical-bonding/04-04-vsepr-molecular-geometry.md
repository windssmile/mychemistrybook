# Review — 4.4 VSEPR and Molecular Geometry

- **Source:** `content/chapters/04-chemical-bonding/04-04-vsepr-molecular-geometry.md` (675 lines)
- **Blueprint target:** electron domains, lone pairs, common geometries, bond-angle trends.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | All geometries and angle trends correct. |
| Calculations | n/a | Angle values quoted correctly (CH₄ 109.5°, NH₃ 107°, H₂O 104.5°). |
| Structure | 5 | Two-step method (electron-domain vs molecular geometry) is clean. |
| Content depth | 4 | Covers 2–6 domains; misses the classic VSEPR failures (heavier hydrides) and 7-domain species. |

## 1. Factual errors and calculation checks

Verified correct:

- AX_mE_n classification for CO₂, BF₃, CH₄, NH₃, H₂O, SO₂, HCN, PCl₅, SF₄, ClF₃, XeF₂, SF₆, BrF₅, XeF₄.
- Lone pairs equatorial in trigonal bipyramid (fewer 90° contacts); lone pairs trans in octahedral AX₄E₂.
- LP–LP > LP–BP > BP–BP qualitative ordering; explicitly not a quantitative rule.
- Multiple bonds count as one domain; resonance does not change geometry (NO₃⁻ planar).
- Explicit warning that geometry does not prove hybridisation. Correct and important.

No errors found.

## 2. Structural issues

- The eight-step workflow (§8) and "能做/不能做" list (§9) are well designed.
- **No 3D figures.** For a geometry unit this is the largest weakness. Even static images of the five parent geometries and of the AX₄E (seesaw), AX₃E₂ (T-shape), AX₅E (square pyramid) cases would help greatly. An embedded interactive viewer (e.g., 3Dmol.js from an allowed CDN) would be ideal for a web textbook.
- Tables are used effectively; consistent naming of shapes.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Missing: classic VSEPR limitations with data.** The unit lists limitations in the abstract but gives no counter-example. The standard one: H₂S (92°), PH₃ (93.5°), AsH₃, H₂Se — angles near 90° that simple LP repulsion does not predict well; often explained by reduced s–p mixing in heavier elements. This links directly to 3.4 (second-period specialness) and 4.6 (hybridisation as a model). Also: some gas-phase alkaline-earth dihalides (e.g., BaF₂, CaF₂ monomers) are bent although VSEPR predicts linear.
- **Missing: ligand electronegativity effect with data** (NH₃ 107° vs NF₃ 102°; H₂O 104.5° vs OF₂ 103°). §7 mentions the effect qualitatively. One data pair would make the point concrete (and connects to Bent's rule in 4.6).
- **Ions are under-represented.** Most examples are neutral. Add ClO₃⁻ / ClO₄⁻ / SO₃²⁻ / I₃⁻ / ICl₄⁻ / NO₂⁻ — these are heavily used in Chapters 14–15.
- Optional advanced: 7 domains (IF₇ pentagonal bipyramid; XeF₆ fluxional/distorted) as a boundary note.

## 4. Other observations

- Exercise 6 (HCN mis-counting the triple bond) and Exercise 7 (AB₂ formula cannot decide shape) are good diagnostic items.
- The Gillespie–Nyholm 1957 citation is correct.

## 5. Action items (priority order)

1. Add 3D geometry figures (static or interactive).
2. Add a "where VSEPR fails" box with H₂S/PH₃ angle data and bent alkaline-earth dihalides.
3. Add NH₃/NF₃ angle data for the ligand-electronegativity effect.
4. Add more oxoanion and polyhalide ion examples.
