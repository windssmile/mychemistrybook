# Review — 5.2 From Intermolecular Forces to Macroscopic Properties

- **Source:** `content/chapters/05-intermolecular-solids/05-02-forces-to-macroscopic-properties.md` (742 lines)
- **Blueprint target:** melting point, boiling point, viscosity, vapour pressure, limits of "like dissolves like".

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Correct (dynamic equilibrium, boiling condition, Clausius–Clapeyron, ice density, surface tension as surface work). |
| Calculations | n/a | Clausius–Clapeyron is shown but never used numerically. |
| Structure | 4.5 | Clear, with a good comparison workflow (§10). |
| Content depth | 3 | No data (boiling points, vapour pressures, viscosities); **no phase diagram anywhere in the book**. |

## 1. Factual errors and calculation checks

Verified correct:

- Vapour pressure independent of liquid amount when two phases coexist (Instant check 1, Exercise 1 including the all-evaporated case).
- Boiling condition p_vap(T_b) = p_ext; normal boiling point at 101 325 Pa.
- ln(p₂/p₁) = −(Δ_vapH/R)(1/T₂ − 1/T₁). Correct.
- Melting depends on packing, polymorphism and fusion entropy; impurities lower and broaden melting.
- Ice less dense than liquid water due to the open H-bond network. Correct.
- Surface tension γ = (∂W/∂A); tends to zero near the critical point. Correct.
- Dissolution as balance of solute–solute, solvent–solvent, solute–solvent interactions plus mixing entropy and possible reactions. Correct.

No errors found.

## 2. Structural issues

- Very good structure; every property is introduced with its operational definition before any trend.
- Section 9 (ionic dissolution) overlaps with 5.5 and Chapter 6; acceptable as a preview.
- No figures: vapour-pressure curves, a hydride boiling-point plot (groups 14–17), and a viscosity/temperature sketch would substantially help.

## 3. Content depth and coverage

- Blueprint items covered conceptually.
- **No phase diagram — and a grep confirms no phase diagram, triple point or critical point treatment exists anywhere in the book.** The single-component p–T phase diagram (water and CO₂: triple point, critical point, negative solid–liquid slope of water, sublimation of dry ice) is a standard first-year topic and connects directly to §3 (boiling vs pressure), §5.3 (ice), and Chapter 6 (Clapeyron, Gibbs energy of phases). This is a notable book-level gap; 5.2 is its natural home.
- **No data at all.** Essential examples:
  - Group 14–17 hydride boiling points (CH₄ −161, SiH₄ −112; NH₃ −33, PH₃ −88; H₂O 100, H₂S −60, H₂Se −41, H₂Te −2; HF 20, HCl −85, HBr −67, HI −35 °C) — the classic evidence for §5.2.
  - Pentane isomers (n-pentane 36 °C, isopentane 28 °C, neopentane 9.5 °C b.p.; neopentane m.p. −16.6 °C vs n-pentane −130 °C) — a perfect, real illustration of §4.1/§5.1 (branching lowers b.p. but symmetry raises m.p.). The unit describes this effect without naming any molecule.
  - Water boiling point at altitude (e.g., ~ 90 °C at ~ 70 kPa) for Example 1, using Clausius–Clapeyron with Δ_vapH = 40.7 kJ mol⁻¹ — this would give the formula a worked numerical example.
- **Trouton's rule** (Δ_vapS ≈ 85–88 J K⁻¹ mol⁻¹, with H-bonded liquids as exceptions) would connect intermolecular forces to entropy and is an easy bridge to Chapter 6.
- Glycerol vs a small ether (Example 2) — quoting viscosities (glycerol ≈ 1.4 Pa s; diethyl ether ≈ 0.22 mPa s at 20 °C) would make the contrast concrete.

## 4. Other observations

- Instant check 2 (one boiling point does not order vapour pressures at all temperatures) is a precise and valuable point.
- Exercise 10 (data needed to compare melting points) is a good meta-cognitive item.

## 5. Action items (priority order)

1. Add a single-component phase-diagram section (water, CO₂) — fills a book-level gap.
2. Add hydride boiling-point data (and a plot).
3. Use pentane isomers as the real example for the boiling vs melting contrast.
4. Add a numerical Clausius–Clapeyron example (boiling point at altitude).
5. Mention Trouton's rule.
