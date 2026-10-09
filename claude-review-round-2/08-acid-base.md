# Round 2 — Chapter 8: Acid–Base

## Round-1 items

| Item | Status |
|---|---|
| 8.3 pH rounding (2.876) | Fixed: 2.875 |
| 8.4 weak-acid salt pH (8.873) | Fixed: 8.872 |
| 8.4 Ex. 5 quadratic not solved | Fixed: x = 0.00951249, pH ≈ 2.02 |
| 8.2 promises H₂SO₄ in 8.4, 8.4 does not deliver | Fixed: full Ka₂ example in 8.4 |
| Carbonate only qualitative | Fixed: closed NaHCO₃ example (8.4) and speciation in 13.4 |
| 8.6 §17 author note | Removed (numbering gap, see below) |
| Ch. 8 review "本章复核结论" | Removed |

## New content checked

| Location | Calculation | Result |
|---|---|---|
| 8.2 | Kw 80 °C 2.4 × 10⁻¹³ → pH_n 6.31; 100 °C 5.6 × 10⁻¹³ → 6.13 | ✓ (values match the cited OpenStax page) |
| 8.3 | Ka table: CH₃COOH 1.8 × 10⁻⁵, HF 6.4 × 10⁻⁴, HCN 4.9 × 10⁻¹⁰, B(OH)₃ 5.4 × 10⁻¹⁰ | ✓ (OpenStax appendix H) |
| 8.3 | HF 0.0100 M: x = 2.23 × 10⁻³, pH 2.65, 22.3 % | ✓ |
| 8.4 | H₂SO₄ 0.0100 M, Ka₂ = 0.0100: x = 0.0041421, [H⁺] = 0.0141421, pH 1.849; charge balance 0.0058579 + 2(0.0041421) = 0.0141421 | ✓ |
| 8.4 | NaHCO₃: pH 8.34; ratios 97.7 and 0.0102; HCO₃⁻ fraction 98.0 % | ✓ |
| 8.5 | Buffers: 4.7447 → 4.727 (Δ −0.017) and 4.569 (Δ −0.176); unbuffered 1.018 × 10⁻³ M → pH 2.992 | ✓ |
| 8.6 | Methyl orange 3.1–4.4, bromothymol blue 6.0–7.6, phenolphthalein 8.2–10.0 | ✓ |

## New issues

1. **8.6 — section numbers skip (P2).** §16 "本课小结" → "## 章末复习入口" (no number) → §18. Renumber.
2. **8.1 L555 — strong-acid wording (P3).** "观察到都近乎完全给出H₃O⁺" for HCl, HBr, HI is correct for dilute solution. HF is described as "不完全电离的酸" in the same sentence. Add the reason in one clause (strong H–F bond and the stable F⁻···H₃O⁺ ion pair), because 15.2 later relies on it.
3. **8.1 — Pauling oxoacid rules still absent (P3, optional).** This was a round-1 coverage item. A five-line box (pKa₁ ≈ 8 − 5p for O_pE(OH)_q, successive pKa +5) fits after §6 and links to 14.6 and 15.3, which already compare oxoacids.
