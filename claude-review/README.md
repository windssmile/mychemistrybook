# Claude Review of *mychemistrybook* — Index and Book-Level Summary

This folder contains a section-by-section review of the main text in `content/chapters/` (Chapters 0–18, 96 core units, 19 chapter reviews) and of the front matter.

- **Audience:** maintainers and other agents. The reviews are in English. Chinese appears only in quotations of the source text.
- **Layout:** one file per unit (`NN-MM-<slug>.md`, same slug as the source file), plus one `chapter-overview.md` per chapter. The overview covers the chapter `index.md` and `chapter-review.md`. `00-front-matter.md` covers `content/index.md` and `content/course-guide.md`.
- **Unit-review template:** a verdict table (factual accuracy, calculations, structure, content depth; scale 1–5), then sections for factual errors and calculation checks, structural issues, content depth, and prioritised action items.
- **Method:** each unit was read in full and its chemistry checked. Every equation was checked for atom and charge balance, and every numeric answer was recomputed, by hand or with Python. Automated scans covered LaTeX brace balance, duplicate IUPAC Gold Book IDs, leftover author notes and topic coverage (by grep).

---

## 1. Overall verdict

The book is **chemically very reliable and conceptually unusually careful**, but it is **light on data, figures and worked numbers**, and many units are far longer than planned.

- **Factual and calculation errors are rare and small.** About 15 issues were found in roughly 12,000 lines of chemistry; they are listed in §3. None of them changes a main conclusion.
- The **pedagogical stance is a real strength**:
  - it separates thermodynamics, extent, rate and mechanism;
  - it separates analytical concentration, free concentration and activity;
  - it separates oxidation state, formal charge and real charge;
  - it treats models with discipline (no d-orbital hybridisation for hypervalence, 3c–4e bonding, LMCT vs d–d);
  - it uses evidence levels.
  Several units (15.4, 18.3, 18.4) exceed typical first-year level in rigour.
- The **main weaknesses are book-wide**, not unit-specific. They are listed in §4.

## 2. Chapter ratings

| Ch. | Topic | Accuracy | Calculations | Structure | Depth | Review folder |
|---|---|---|---|---|---|---|
| 0 | Orientation | 5 | n/a | 4 | 4 | `00-orientation/` |
| 1 | Chemical language, stoichiometry | 5 | 4.5 | 4.5 | 3.5 | `01-chemical-language/` |
| 2 | Atomic structure | 5 | 5 | 4 | 3.5 | `02-atomic-structure/` |
| 3 | Periodic law | 5 | n/a | 4.5 | 2.5–3 | `03-periodic-law/` |
| 4 | Chemical bonding | 5 | 5 | 4.5 | 3.5–4 | `04-chemical-bonding/` |
| 5 | Intermolecular forces, solids | 4.5 | 4.5 | 4 | 3.5 | `05-intermolecular-solids/` |
| 6 | Thermochemistry, thermodynamics | 5 | 5 | 4 | 4–4.5 | `06-thermochemistry-thermodynamics/` |
| 7 | Kinetics, equilibrium | 5 | 4.5 | 5 | 3.5–4 | `07-kinetics-equilibrium/` |
| 8 | Acid–base | 5 | 5 | 4.5 | 3.5 | `08-acid-base/` |
| 9 | Precipitation | 4.5 | 5 | 4 | 3 | `09-precipitation-equilibrium/` |
| 10 | Redox, electrochemistry | 5 | 5 | 4 | 3 | `10-redox-electrochemistry/` |
| 11 | Coordination chemistry | 5 | 5 | 3.5 | 3.5 | `11-coordination-chemistry/` |
| 12 | Hydrogen, s-block | 5 | 5 | 4 | 3.5 | `12-hydrogen-s-block/` |
| 13 | Boron and carbon groups | 5 | 5 | 4 | 3.5 | `13-boron-carbon-groups/` |
| 14 | Nitrogen and oxygen groups | 5 | 5 | 3.5 | 3.5 | `14-nitrogen-oxygen-groups/` |
| 15 | Halogens, noble gases | 4.5 | 5 | 4 | 3 | `15-halogens-noble-gases/` |
| 16 | Transition elements | 5 | 5 | 3.5 | 3 | `16-transition-elements/` |
| 17 | f-block, modern inorganic | 5 | n/a | 4 | 2.5 | `17-f-block-modern-inorganic/` |
| 18 | Integration, learning paths | 5 | n/a | 4 | 3 | `18-integration-learning-paths/` |

The trend is clear: depth falls in the descriptive chapters (12–17) and in the capstone (18), where data and worked numbers matter most.

## 3. Consolidated errata (fix first)

| # | Location | Problem | Fix |
|---|---|---|---|
| 1 | 1.1 diagnostic Q4 | Asks what "2, 4 and 2−" mean in SO₄²⁻; there is no separate "2". | Rewrite question and answer. |
| 2 | 1.2 Example 3 | M((NH₄)₂SO₄) = 132.164 | 132.144 (with the book's atomic masses). |
| 3 | 1.3 §3 | Paragraph labelled "错误写法" (wrong form) then says the equation is correct. | Give a genuinely wrong form or delete. |
| 4 | 1.4 §6 heading | "理论产率" (theoretical yield, used as if it were a rate) | "百分产率" (percentage yield). |
| 5 | 1.5 | 25.0 °C written as 298.15 K | 298.2 K, or state the exact-offset convention. |
| 6 | Ch. 1 review | Remaining CaCO₃ 2.99 g | 3.00 g (rounding of an intermediate). |
| 7 | 4.2 §4.1 | ASCII single-bond CO₂ shows four lone pairs on each O | Draw three lone pairs. |
| 8 | 5.3 Ex. 7 | BCC Fe density 7.85 g cm⁻³ | 7.84 g cm⁻³. |
| 9 | 5.3 | "HCP conventional cell contains 6 atoms" | The primitive/conventional HCP cell has 2 atoms; 6 refers to the hexagonal prism. |
| 10 | Ch. 5 review | Ag density 10.5 | 10.6 g cm⁻³. |
| 11 | 6.5 (×3), 6.6 (×1) | `w_{\mathrm{non\text{-}PV,...}` missing `}` | These are the only unbalanced LaTeX formulas in the book. |
| 12 | 7.3 Example 1 | E_a = 44.1 kJ mol⁻¹ | 44.2 kJ mol⁻¹. |
| 13 | 8.4 Ex. 5 | Says the quadratic is needed, then does not solve it | pH = 2.02. (8.3/8.4 also have last-digit pH rounding.) |
| 14 | 9.2 sources | Gold Book "reaction quotient" linked to R05156, the ID of "rate of reaction" | Correct the ID. |
| 15 | 15.4 §9 | XeF₂ + F⁻ ⇌ XeF₃⁻ presented as an example | Not an established species; use [XeF₅]⁻ or [XeF]⁺[SbF₆]⁻. |
| 16 | 2.2 | Rydberg constant R∞ used without reduced-mass note | Add a note (minor). |

**Editorial leftovers:**

- Author to-do or maintainer notes in student pages: 8.6 §17, 9.4 §17, 10.6 §18, 14.6 §24, 15.4 §24 and 16.6 §25.
- "Look-back" and "review-conclusion" sections in most chapter reviews.
- Stale status notes in some chapter indexes, for example the Chapter 8 and 9 indexes still say that the Chapter 11 review is pending.
- The formula-rendering test section on the home page.
- Unit tables say "初稿完成" (first draft done) while the chapter front matter says `cross-reviewed`.

## 4. Book-level issues

### 4.1 No figures

The repository contains no images. All structures (Lewis, VSEPR, crystal lattices, P₄, S₈, silicates, XeF_n), all diagrams (MO, crystal-field, reaction-coordinate, Latimer/Frost, phase, speciation) and all plots are text or ASCII. For a chemistry textbook this is the single largest gap. The course guide even tells students to "redraw the key figures".

### 4.2 Almost no data tables

Most chapters assert trends without numbers. For example, there is no table of electronegativity (χ), ionisation energy, K_sp, E°, Δo, Madelung constants or pK_a. In the descriptive chapters (12–17) there are almost no bond lengths, bond enthalpies, E° values or operating conditions. Several central arguments are designed for numbers but stay qualitative:

- F₂ vs Cl₂ oxidising power (15.1);
- MnO₄⁻ electron equivalents (16.3);
- AgCl vs AgI in NH₃ (15.2/16.5);
- the Co(III)/Co(II) ligand shift (16.4);
- the O₂ⁿ bond-order series (14.5).

### 4.3 Few worked numbers, especially later

Chapters 1–8 have good numeric examples. From Chapter 9 onward, worked calculations become rare, and Chapters 13–18 have almost none. The capstone units 18.2 and 18.3 do not solve a single numeric case. Generic placeholders (A, B, M, L, MX) replace real systems in many examples.

### 4.4 Coverage gaps

These topics were confirmed absent or minimal by grep:

| Area | Missing |
|---|---|
| Physical/general | colligative properties and molality; photoelectric effect; phase diagrams; integrated van 't Hoff equation; K_p/K_c relation; degree of dissociation α; uncertainty propagation |
| Solid state | Bravais lattices; rutile and perovskite structures |
| Acid–base/solution | Pauling oxoacid rules; carbonate, H₂S and H₂SO₄ treated only qualitatively and not in Ch. 8 (8.2 promises H₂SO₄ in 8.4, but 8.4 does not deliver it); qualitative solubility rules; EDTA numeric calculations |
| Redox | Ellingham diagram; Pourbaix diagram; real Latimer/Frost diagrams (Cl, Mn, N, V are natural candidates) |
| Coordination | inert/labile complexes and the trans effect; Irving–Williams series; 18-electron rule beyond one example |
| Descriptive | Solvay / Hou Debang soda process; H₂ production; borax; BN/borazine; alum; Boudouard equilibrium; hydrazine, hydroxylamine, azide; aqua regia; brown-ring test; ClO₂; iodate/periodate; Pb₃O₄; iron and steel making; Mond process |
| d/f block | no 4d/5d chemistry (Mo, W, Pt group, Au); lanthanide-contraction consequences only stated; actinides without nuclear context |
| Qualitative analysis | CrO₅, Fe(SCN)²⁺, Prussian blue, Ni(dmg)₂, Fehling, Hg₂Cl₂ + NH₃, Nessler. Each would also illustrate a model the book already teaches. |

### 4.5 Length and structure

- The study-time estimates of the 115 files sum to **≈ 290–380 h**. The course guide promises 160–200 h of core study.
- Many units claim 180–360 min, against the 75–100 min blueprint.
- Several units should be split: 12.4, 13.5, 14.3, 14.6, 16.3 and 18.3.
- **Answer layering** (hint → key steps → full answer) works well in early chapters but becomes flat single-layer answer lists from Chapter 9 onward.

### 4.6 Duplication

- The "kinds of charge" table appears in 3.1, 3.4, 4.1 and 10.1.
- AgCl + NH₃ is worked in 15.2, 16.5, 18.3 and the Chapter 18 review.
- Chapter 16 repeats much of Chapter 11 (colour, magnetism, CFSE).
- AlCl₃ and PCl₅ material in 15.2 repeats 13.3 and 14.4.
- 3c–4e bonding is explained in both 15.3 and 15.4.
- There are four general "workflows" (16.1, 16.6, 18.1 and 18.2) with different step counts.

## 5. Recommended priorities

1. **Fix the errata in §3** and remove the editorial leftovers. This is low effort.
2. **Add figures.** Start with structures (Ch. 4, 5, 13–16), MO/crystal-field diagrams (Ch. 4, 11), and Frost/speciation/phase plots (Ch. 6, 8, 10).
3. **Add one data table per descriptive unit,** plus book-level appendices: χ, IE, radii, E°, pK_a, K_sp, β, Δ_fH°/S°.
4. **Add worked numeric examples to Chapters 9–18,** especially:
   - EDTA conditional constants;
   - AgX/NH₃ solubility with protonation;
   - Cu⁺ and Hg₂²⁺ disproportionation K values;
   - V/Mn potential ladders with Frost diagrams;
   - a selective sulfide or hydroxide precipitation;
   - Haber–Bosch K(T) vs k(T).
5. **Close the coverage gaps in §4.4** that are standard in Chinese first-year curricula: the Hou Debang process, aqua regia, qualitative tests, Pauling rules, phase diagrams and colligative properties.
6. **Rebalance the length.** Split overloaded units, cut duplication, restore layered answers and reconcile the study-time budget with the course guide.

## 6. File index

- `00-front-matter.md`: home page and course guide.
- `00-orientation/` … `18-integration-learning-paths/`: one review per unit plus `chapter-overview.md` in each folder (116 review files in total, including this folder's front-matter review).
