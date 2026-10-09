# Claude Review, Round 2 — Index and Book-Level Summary

- **Date:** 2026-10-09
- **Object:** the manuscript at commit `80aeb77` ("revise chemistry manuscript following review verdicts"), compared with its parent `18e2b5b`.
- **Inputs:** the round-1 review (`claude-review/`), the GPT verdicts (`gpt-review/`), the revision log (`docs/review-revision-log.md`) and the check script (`docs/check_revision.py`).
- **Scope:** all 115 changed student pages (94 core units, 19 chapter reviews, the home page and the course guide). The 19 chapter `index.md` files did not change; they were scanned for stale text.
- **Figures:** the owner has stated that figures cannot be updated now because of a model limit. This round does not treat missing figures as a finding. The one exception is §4.4: the CO₂ sketch in 4.2 is a three-line text block, not an image.
- **Audience and language:** maintainers and other agents. English, as in round 1. Chinese appears only in quotations.

## 1. Method

1. Read the full diff of every changed page (≈ 3,700 diff lines), chapter by chapter.
2. Recomputed every new number by hand or with Python: about 120 values. These include the EDTA α_Y table, AgCl–NH₃ with protonation and ligand consumption, the calibration fit and residuals, the uncertainty budget, and all new Nernst, van 't Hoff, Arrhenius and Eyring examples.
3. Checked new literature data against the cited source where the source was reachable (NIST, OpenStax appendices H, J and L, Shannon 1976, Cordero 2008, CCCBDB).
4. Ran `zensical build --clean` ("No issues found") and `python3 docs/check_revision.py` (32 numeric checks, 96 units, 137 pages, 38,445 local links: PASS).
5. Ran scans for LaTeX brace balance, section-number gaps, leftover editorial text, status vocabulary and coverage keywords.

## 2. Overall verdict

**The revision is good and safe to keep.** It fixed the round-1 errata, and it added a large amount of real data and worked numbers without adding chemistry errors.

- **No new factual or calculation errors were found.** All ≈ 120 recomputed values agree with the text to the reported precision.
- **The data gap (round-1 §4.2) is much smaller.** There are now sourced tables for Shannon radii, first ionisation energies, EA, Pauling χ, dipoles, Kw(T), Ka, Ksp, a main E° table, V and Mn potentials, Cr(III) Δo, Cu–NH₃ stepwise K, and Ln³⁺ radii.
- **The worked-number gap (round-1 §4.3) is closed for Chapters 9–18.** Every chapter now has at least one complete numeric example. 18.3 and 18.4 are now strong capstone units.
- **The GPT pushbacks on round 1 are mostly correct, and this round accepts them.** See §6.

The main remaining problems are **editorial, not chemical**. Many inserted boxes sit in the wrong place, or carry unrelated sentences, or contain reviewer-facing text. Some citations do not match the numbers. The chapter index pages were not touched. These are listed in §4 and are cheap to fix.

## 3. Status of the round-1 errata

| # | Location | Round-1 problem | Status | Note |
|---|---|---|---|---|
| 1 | 1.1 Q4 | "2, 4 and 2−" in SO₄²⁻ | Fixed | |
| 2 | 1.2 Ex. 3 | M = 132.164 | Fixed | 132.144 ≈ 132.14 |
| 3 | 1.3 §3 | "错误写法" then "correct" | Mostly fixed | "这其实是正确配平" (L259) still reads as a surprise; see Ch. 1 file |
| 4 | 1.4 §6 | 理论产率 | Fixed | |
| 5 | 1.5 | 298.15 K for 25.0 °C | Clarified (accepted) | New wording "标准温度298.15 K" is wrong; see Ch. 1 file |
| 6 | Ch. 1 review | 2.99 g | Fixed | |
| 7 | 4.2 §4.1 | CO₂ sketch, 4 lone pairs on O | **Not fixed** | A note now tells students the sketch is wrong. See §4.4 |
| 8 | 5.3 Ex. 7 | 7.85 | Fixed | |
| 9 | 5.3 HCP count | "conventional cell 6 atoms" | Fixed | Better than the round-1 wording |
| 10 | Ch. 5 review | Ag 10.5 | Fixed | |
| 11 | 6.5, 6.6 | Missing `}` ×4 | Fixed | Brace scan of the whole book is now clean |
| 12 | 7.3 | Eₐ 44.1 | Fixed | |
| 13 | 8.4 Ex. 5 | Quadratic not solved | Fixed | pH 2.02 |
| 14 | 9.2 | Gold Book R05156 | Fixed | Wrong link removed; internal link to 7.5 instead |
| 15 | 15.4 | XeF₃⁻ | Fixed | Now limited to the gas phase. The round-1 claim was too strong; see §6 |
| 16 | 2.2 | No reduced-mass note | Fixed | |

**Editorial leftovers from round 1:**

| Item | Status |
|---|---|
| Author to-do notes in 8.6, 9.4, 10.6, 14.6, 15.4, 16.6 | Removed. **Side effect:** section numbers now skip (§4.3) |
| "Review conclusion" sections in chapter reviews | Removed |
| "Look-back" sections | Kept, folded into "提高：学完第N章后再读" details blocks. Good solution |
| Formula-rendering test on home page | Removed |
| Stale status notes in chapter `index.md` | **Not fixed** (§4.5) |
| "初稿完成" vs `cross-reviewed` | Partly fixed. The course guide now explains the status words. The unit tables in 18 of 19 chapter indexes still say "初稿完成" |

## 4. New issues found in this round (ranked)

### 4.1 Reviewer text leaked into a student page (P1)

12.3 L360 and L375 tell students not to use "842 or 770 cm⁻¹". These numbers appear nowhere else in the book. They come from the round-1 review discussion. A student cannot understand these sentences. Delete both references to 842/770 and keep only the K₂O₂ 760 / KO₂ 1143 cm⁻¹ table with its source.

### 4.2 Citations that do not match the numbers (P1)

| Location | Problem | Fix |
|---|---|---|
| 9.1 L236–239 | The table cites OpenStax appendix J. OpenStax gives AgI 1.5×10⁻¹⁶, but the table has 8.3×10⁻¹⁷. (AgCl 1.8×10⁻¹⁰ vs OpenStax 1.6×10⁻¹⁰ is explained in the text; AgI is not.) | Cite a source that has 8.3×10⁻¹⁷ (CRC-type compilations give ≈ 8.5×10⁻¹⁷), or label AgI as a 题设 value. The same AgI value is used in 9.3, 15.2 and 16.5. |
| 16.2 L350 | The V(V)/V(IV), V(IV)/V(III) and V(III)/V(II) values cite OpenStax appendix L. That table has only V²⁺/V (−1.19 V). | Cite a source that lists these couples (for example Bard–Parsons–Jordan or the CRC table). The values themselves (+1.00, +0.34, −0.26 V) are standard. |
| 12.2 L231 | Hydration enthalpies cite an exam-preparation notes page (sathee.iitk.ac.in). | The values (−519/−406/−322 kJ mol⁻¹) are standard. Replace the citation with a primary or textbook source, for example Marcus 1991 or Housecroft & Sharpe. |
| 11.3 L319 | Cu–NH₃ stepwise constants cite a publisher excerpt PDF. The URL returned HTTP 403 in this review, so the values could not be checked. log β₄ = 12.40 is lower than the commonly quoted ≈ 13 (Bjerrum, 25 °C). The text says 30 °C, which may explain part of the difference. | Confirm the values against the primary source (Bjerrum 1941) and give the ionic medium. |

### 4.3 Section numbers skip after the to-do removal (P2)

The author notes were replaced by an unnumbered "## 章末复习入口". The numbers now skip in 7 files:

| File | Gap |
|---|---|
| 8.6 | §16 → §18 |
| 9.4 | §16 → §18 |
| 10.6 | §17 → §19 |
| 14.6 | §23 → §25 |
| 15.4 | §23 → §25 |
| 16.6 | §24 → §26 |
| Ch. 18 review | §15 → §17 → §19 |

Renumber the sections that follow, or number the new section.

### 4.4 The CO₂ "figure" in 4.2 is text, so fix it (P2)

The round-1 item 7 was skipped as a figure. But the sketch is a `text` code block of three lines. The page now has a note (L218–219) that tells students the sketch is wrong and to ignore one colon. This is worse than either the old state or the fix. Replace the block with the version below and delete the note:

```text
 ..       ..
:O – C – O:
 ..       ..
```

### 4.5 Chapter index pages were not revised (P2)

No `index.md` changed. They still contain writing-stage status text, for example:

- 8 index L74: "第11章完成后仍需复核配体质子化接口";
- 9 index L91: "第11章完成后仍需复核配位—沉淀竞争";
- 4 index L111: "第5章完成后将再次检查……";
- 18 of 19 chapter indexes: unit tables with the status "初稿完成".

The home page already has a good one-table status. Apply the same treatment to the 19 chapter indexes: one status line, no writing history.

### 4.6 Inserted boxes are placed before the concept they use (P2)

The revision appended most new boxes as a `###` block at the end of a nearby `##` section. In most units the place is correct. In these units the box comes **before** the section that defines its concept:

| Unit | Box | Uses | Concept defined in |
|---|---|---|---|
| 2.1 L134 | 光电效应与能量单位 | E = hν, eV per mole | §2 (L148) and §3 (L232) |
| 2.2 L108 | 能级常数的口径 | E_n = −13.6/n² | §2 (L118) |
| 3.3 L258 | 用电离能数据找突跃 | EA sign convention, Pauling χ | §5 (L279) and §8 (L402) |
| 12.3 L353 | 氢氧化物的同计量比较 | Mg(OH)₂, Ca(OH)₂ | §12 "第2族氢氧化物" (L382), but the box is in §11 "第1族" |
| 12.3 L364 | 有条件的O—O振动数据 | O₂²⁻/O₂⁻ | §8–10 (oxides), not §11 (hydroxides) |

Move each box to the end of the section where its concept is taught.

### 4.7 Boxes collect unrelated sentences (P3)

Some boxes end with a sentence that answers a different review item. The sentence has no link to the box topic:

- 1.1 L462: the "brass is a homogeneous mixture" sentence sits under an ion table. Move it to §2 (L92 already mentions brass).
- 13.4 L469: a CO dipole / "strongest bond" sentence sits in a carbonate speciation calculation. Move it to the CO section of 13.4 or delete it (4.5 and 4.8 already cover the CO dipole).
- 12.3 L360: see §4.1.

### 4.8 Caveat density and maintainer voice (P3)

The new boxes are correct, but many pack 3–6 caveats into one paragraph ("这是题设，不冒充实测……", "不能……也不能……"). For a first-year self-learner, the main result is hard to find. Two patterns appear on most pages:

- The "第二次学习" admonition (9 units) ends with "不因分两次学习增加核心课号". This sentence is for maintainers. Delete it from the student text.
- Boundary sentences repeat in every box. Use one fixed layout: **题设 → 解 → 检查 → 适用边界**, and keep the boundary to one line. Put long boundary notes in a collapsed `提高` block.

### 4.9 Small wording problems (P3)

| Location | Problem | Fix |
|---|---|---|
| 1.5 L697 | "标准温度298.15 K". IUPAC "standard temperature" (STP) is 273.15 K; the standard state does not fix a temperature. 6.x already says this. | "常用参考温度298.15 K" |
| 1.3 L259 | "这其实是正确配平的……" (left over from the old "错误写法" text) | "这是正确配平的……" |
| 14.6 L591 | "不得拼用13—19的pKa" — students cannot know that this means the H₂S pKa₂ range. | "H₂S的pKa₂在不同来源中约为13～19，不得混用" |
| 16.1 L408 vs §9 L413 | The box says "use the 18.1 workflow", and the next section gives a separate 16.1 workflow. | Keep one. Either shorten §9 to a link, or say that §9 is the d-block form of 18.1. |

### 4.10 The check script does not read the manuscript (P3, tooling)

`docs/check_revision.py` recomputes values from expressions typed into the script. It does not read the numbers in the Markdown. If a later edit changes a number in the text, the script still passes. Add a small check that each expected value (for example "132.14", "2.875", "0.001915") still appears in its target file.

## 5. Status of the round-1 book-level issues

| Round-1 § | Topic | Status now |
|---|---|---|
| 4.1 | Figures | Out of scope (owner decision). |
| 4.2 | Data tables | **Much improved.** Data are now in unit boxes and one main E° table (10.2). Remaining gaps match the revision log's honest list (lattice enthalpy table, Fe/Co/Ni hydroxide Ksp, Ce/Eu potentials, salt solubility table). A future book-level data appendix would collect the scattered tables in one place. |
| 4.3 | Worked numbers | **Closed** for Chapters 9–18. |
| 4.4 | Coverage gaps | **Mostly unchanged, on purpose.** Added: photoelectric effect, integrated van 't Hoff, Kp/Kc, degree of dissociation, uncertainty propagation, EDTA numeric, borax, alum, Irving–Williams, dimethylglyoxime, solubility guidelines. Still absent: phase diagram (needs a figure), Pauling oxoacid rules, Ellingham, Pourbaix, Hou Debang/Solvay, aqua regia, hydrazine/hydroxylamine, Pb₃O₄, Mond process, CrO₅, Prussian blue, Fehling, Nessler. See §7 for a minimum list. |
| 4.5 | Length and layering | **Partly addressed.** The course guide now states the real total (≈ 290–380 h) and calls 160–200 h a design target. Hints were added to early exercises. But no unit was split. Instead, 9 units have a "第二次学习" marker. 14.3 and 18.3 (recommended for splitting) got no marker, and 18.3 grew by 60 lines. No `estimated_study_time` value changed, although 94 units grew. |
| 4.6 | Duplication | **Partly addressed.** AgCl–NH₃ now has one main version (16.5) with links from 9.4, 11.3, 15.2 and a clear upgrade in 18.3. Good. The 16.1 / 18.1 workflow overlap remains (§4.9). The "kinds of charge" table and Ch. 16 vs Ch. 11 overlap did not change. |

## 6. Response to the GPT verdicts on round 1

This round accepts these GPT corrections to the round-1 review:

1. **XeF₃⁻ (round-1 errata 15).** NIST lists XeF₃⁻ and the gas-phase F⁻ + XeF₂ study. The round-1 wording "not an established species" was too strong. The new gas-phase qualifier in 15.4 is correct.
2. **HCP count (errata 9).** The two-atom parallelepiped cell and the six-atom hexagonal prism are both valid. The new 5.3 text is better than the round-1 fix.
3. **1.5 temperature (errata 5).** Keeping 298.15 K as a guard value is a valid convention. It is not an error. Only the new phrase "标准温度" is a problem (§4.9).
4. **0.1 ACS citation.** GPT verified it. The round-1 doubt is withdrawn.
5. **Error-rate statement.** The round-1 "≈ 15 issues in ≈ 12,000 lines of chemistry" had no defined denominator. This round does not use an error rate.
6. **Scope.** "Common in other textbooks" is not, by itself, a reason to add a topic to the core. This round agrees, and §7 lists only a small set.

## 7. Recommended priorities for round 3

1. **P1, ≈ 1 h:** remove the 842/770 leak (§4.1); fix the four citation mismatches (§4.2).
2. **P2, ≈ 2 h:** renumber sections (§4.3); fix the CO₂ text sketch (§4.4); clean the 19 chapter indexes (§4.5); move the misplaced boxes (§4.6).
3. **P3:** tidy the stray sentences, the caveat density and the small wording items (§4.7–4.9); make the check script read the manuscript (§4.10).
4. **Content, optional.** If the core is extended at all, the smallest set with the highest value for a Chinese first-year course is:
   - 侯氏制碱法 in 12.4 or 13.4, as a coupled-equilibrium example;
   - 王水 in 15.2 or 16.5, as complexation shifting a redox potential, which the book already teaches;
   - Pauling oxoacid rules in 8.1 or 14.6, one short box;
   - the Prussian blue and Fe(SCN)ⁿ tests in 16.4, as a short qualitative-analysis table.
   Each item uses a model that the book already has.
5. **Later:** recalibrate `estimated_study_time` after a reader trial; build a data appendix; add figures when the tool limit is lifted.

## 8. File index

- `00-front-matter.md`: home page and course guide.
- `00-orientation.md` … `18-integration-learning-paths.md`: one file per chapter. Each file covers the round-1 items, the new content that was checked (with recomputed values), and the new issues.
