# Review — 5.6 Solid Types, Defects and Introduction to Band Theory

- **Source:** `content/chapters/05-intermolecular-solids/05-06-solid-types-defects-bands.md` (798 lines; estimated study time 130–180 min)
- **Blueprint target:** molecular / ionic / network / metallic solids; point defects and non-stoichiometry; qualitative conductor–semiconductor–insulator picture.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Defect chemistry and band picture correct. |
| Calculations | 5 | Fe₁₋ₓO charge balance (y = 2x) and YSZ compensation correct. |
| Structure | 3.5 | Overloaded unit (four topics, 25 sections, ~2–3 h); one undefined key term. |
| Content depth | 4 | Broad and careful; lacks band-gap data and Kröger–Vink notation. |

## 1. Factual errors and calculation checks

Verified correct:

- Solid-type table and the caveats (graphite, ZnS, layered materials).
- Schottky defects: stoichiometric vacancy sets (1:1 for MX, 1:2 for MX₂); density decrease is a bulk-occupancy statement. Careful and correct.
- Frenkel defects: vacancy + interstitial of the same species; composition and mass unchanged.
- F-centres (electron trapped at anion vacancy) and colour.
- Fe₁₋ₓO: 3y + 2(1 − x − y) = 2 → y = 2x. Correct.
- YSZ: 2 Y³⁺ on Zr⁴⁺ sites compensated by one O²⁻ vacancy. Correct.
- Band formation from N orbitals; valence band / conduction band / gap; holes; n-type (P in Si) and p-type (B in Si); doped materials remain neutral. Correct.
- Semiconductor conductivity rises with T; metal resistivity rises with T. Correct.

No errors found.

### Minor issues

| Location | Issue | Fix |
|---|---|---|
| §17.1 | 「费米能级附近电子」 — the Fermi level is used without definition anywhere in the book. | Add a one-sentence definition (highest occupied level at 0 K / chemical potential of electrons) or rephrase as "最高占据能级附近". |
| §10.1 | The defect equation `MX(s) -> M+(reservoir) + X-(reservoir) + V_M + V_X` is non-standard and could confuse. | Use Kröger–Vink notation (e.g., null ⇌ V_Na′ + V_Cl•) in an advanced box, or describe in words only. |

## 2. Structural issues

- **The unit is overloaded.** It covers four distinct topics — solid classification, point defects, non-stoichiometry/doping/ionic conduction, and band theory — in 25 sections with an estimated 130–180 min study time (the blueprint targets 75–100 min per unit). Consider splitting into "5.6 固体类型与缺陷" and an "5.6+ 能带入门（提高）" page, or trimming §6–§7 and §19.
- The "structure → defects → bands" causal chain (§19) is a good closing synthesis.
- No figures: a band diagram for metal / semiconductor / insulator and Schottky/Frenkel defect sketches are standard.

## 3. Content depth and coverage

- Blueprint coverage complete, and deeper than required on defect chemistry.
- **No band-gap values.** A small table (Ge 0.67 eV, Si 1.12 eV, GaAs 1.42 eV, ZnO ≈ 3.3 eV, TiO₂ ≈ 3.0–3.2 eV, diamond ≈ 5.5 eV, NaCl ≈ 8.5 eV) would make §17.4 ("no universal threshold") concrete and connects to the photon-energy calculations of 2.1 (e.g., Si absorbs below ≈ 1100 nm; TiO₂ absorbs UV — the 0.1 Exercise 2 "white pigment" question).
- **Kröger–Vink notation** is the standard language of defect chemistry; an advanced box would serve students going on to materials chemistry.
- **Metallic bonding:** the "electron sea" model is mentioned; a simple band-filling explanation of why Mg (filled 3s) is still metallic (s–p band overlap) would illustrate §17.1's "or overlapping bands".
- Optional: amorphous vs crystalline SiO₂ (glass vs quartz) as a concrete example for §7.

## 4. Other observations

- The careful wording around Schottky density (体相占位 vs total sample mass) is unusually precise.
- Misconception 8 (n-type is not negatively charged) is valuable.

## 5. Action items (priority order)

1. Define the Fermi level (or avoid the term).
2. Split or trim the unit to a manageable study time.
3. Add a band-gap data table and link it to photon energies.
4. Add band and defect figures.
5. Add Kröger–Vink notation as an advanced box.
