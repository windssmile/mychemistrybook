# Review — 4.2 Lewis Structures, Formal Charge and Resonance

- **Source:** `content/chapters/04-chemical-bonding/04-02-lewis-formal-charge-resonance.md` (840 lines)
- **Blueprint target:** electron counting, skeleton choice, formal charge, resonance.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 4 | Chemistry correct; one ASCII Lewis drawing shows the wrong number of electron pairs. |
| Calculations | 5 | All electron counts and formal charges verified. |
| Structure | 4 | Very good algorithm and checklist; ASCII structures are a weak medium. |
| Content depth | 4 | Thorough for core. |

## 1. Factual errors and calculation checks

### Verified correct

- Valence electron totals: CO₂ 16; NH₄⁺ 8; CO₃²⁻ 24; NO₃⁻ 24; O₃ 18; NO 11; CH₂O 12; NH₂⁻ 8; H₃O⁺ 8; NO₂⁺ 16; NO₂ 17; BF₃ 24; HCN 10.
- Formal charges: CO₂ all 0; NH₄⁺ N +1; N≡O with two lone pairs → O +1, total +1 → NO⁺ (Instant check 3); CO₃²⁻ (0, 0, −1, −1); O₃ central +1; NO₃⁻ N +1; HCN all 0; H₃O⁺ O +1.
- NH₄⁺: formal charge on N = +1, oxidation state = −3 — the comparison is correct and pedagogically strong.
- Average bond order 4/3 (CO₃²⁻, NO₃⁻) and 1.5 (O₃). Correct.
- Exercise 4: the N–N single-bond candidate uses 14 electrons and FC = −2 per N. Correct.

### Drawing error

| Location | Problem | Fix |
|---|---|---|
| §4.1, single-bond CO₂ drawing | The text says each O has three lone pairs, but the ASCII art `:O:–C–:O:` with `..` above and below shows **four** pair markers around each O (left, right, top, bottom) plus the bond — i.e., 10 electrons on O. The colon between O and the bond reads as an extra lone pair. | Draw `:Ö–C–Ö:` style or, better, replace ASCII art with rendered structures. At minimum remove the colon on the bonded side. |
| §7, CO₃²⁻ resonance drawing | Lone pairs are omitted entirely, while §1 states the convention that lone pairs are drawn. Formal charges are shown as superscript "⁻" glyphs. | Either state "lone pairs omitted" under the figure or draw them. |

## 2. Structural issues

- The six-step algorithm + three-way check (electron total, sum of formal charges, duet/octet) is excellent and directly reusable.
- **Medium problem:** all Lewis structures are ASCII art in code blocks. Alignment depends on font, superscript glyphs (⁺ ⁻) vary in width, and lone-pair placement is ambiguous (see error above). The project already uses MathJax + mhchem; mhchem can draw simple bond lines but not lone pairs. Consider SVG figures (or a chemfig-to-SVG pipeline) for this unit, 4.3 and 4.4.
- The resonance section (§7–§8) is accurate and clearly separates resonance arrows from equilibrium arrows.

## 3. Content depth and coverage

- Blueprint coverage complete.
- Suggested additions:
  - **Oxoacid example with H placement** (e.g., HNO₃ or H₂SO₄ skeleton: H on O, not on the central atom). Instant check 5(2) touches this; a full worked example would help because students often put H on N/S.
  - **Thiocyanate or cyanate (SCN⁻ / OCN⁻)** as a classic "choose among non-equivalent resonance contributors" example; this directly exercises §6 rules 2–4 and appears again in Chapter 11 (ambidentate ligands).
  - **Benzene** is not needed here (organic), but a one-line forward reference to delocalisation in 4.8 would close the resonance discussion.

## 4. Other observations

- The careful wording "共振稳定化依赖参考模型" (§8.2) is more rigorous than most textbooks.
- Exercise 8 (BF₃ "alarm") is a well-designed bridge to 4.3.
- Gold Book "formal charge" link uses a numeric ID (08169); verify it resolves.

## 5. Action items (priority order)

1. Fix the single-bond CO₂ ASCII drawing (extra lone pairs).
2. Replace ASCII Lewis drawings with rendered figures, or document the drawing conventions.
3. Add an oxoacid skeleton example and an SCN⁻/OCN⁻ non-equivalent resonance example.
