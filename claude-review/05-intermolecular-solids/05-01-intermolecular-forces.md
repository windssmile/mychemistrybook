# Review — 5.1 Intermolecular Forces

- **Source:** `content/chapters/05-intermolecular-solids/05-01-intermolecular-forces.md` (744 lines)
- **Blueprint target:** dispersion, dipole–dipole, induction, hydrogen bonding.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Modern and correct (IUPAC 2011 hydrogen-bond definition, dispersion as correlated fluctuations). |
| Calculations | n/a | No numbers. |
| Structure | 4 | Clear; one stale/forward prerequisite reference. |
| Content depth | 3 | Conceptually rich; no energy magnitudes, no distance laws beyond the LJ form, no property data. |

## 1. Factual errors and calculation checks

Verified correct:

- Distinction between intra- and intermolecular interactions (water evaporation does not break O–H bonds).
- Lennard-Jones form U = A/r¹² − C₆/r⁶; the r⁻¹² term correctly called an empirical convenience.
- Dispersion present for all species; polarisability-driven; molar mass only a correlate.
- Dipole–dipole orientation dependence and thermal averaging; induced dipoles; quadrupole note for CO₂.
- Hydrogen bond donors/acceptors table (H₂O, NH₃, HF, CH₃OH, CH₃OCH₃, NH₄⁺). Correct.
- IUPAC 2011 definition is cited correctly; hydrogen bonds include electrostatic, polarisation, charge-transfer (σ*) and dispersion contributions. Correct.

No errors found.

### Minor issues

| Location | Issue | Fix |
|---|---|---|
| 「学习本课之前」 | Lists 「8.1样章中Lewis酸碱的电子对供受只作背景」. Chapter 8 comes later, and "样章" (sample chapter) is project-internal wording that a reader does not understand. | Remove, or replace with a forward pointer: "Lewis 酸碱的电子对供受将在8.1系统讨论". |
| Exercise 7 answer | Ends with 「具体沸点必须查数据」 without giving the data. | Quote the data: HCl b.p. −85 °C vs I₂ b.p. 184 °C. This turns the conclusion into evidence and is exactly what the unit argues. |

## 2. Structural issues

- The sequence (bond vs IMF → potential → dispersion → dipole → induction → H-bond → intra/inter H-bond → ion–dipole → multiple contributions → why no fixed hierarchy → workflow) is excellent.
- Several sections end with "定量处理留给5.2和第6章". This is fine, but 5.1 itself gives the learner no feel for scale.
- No figures: an H-bond geometry sketch, the LJ potential plot, and an ion-hydration picture would help.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **No energy scales.** A table of typical magnitudes (dispersion between small molecules ≈ 0.1–10 kJ mol⁻¹; dipole–dipole ≈ 1–5; H-bond ≈ 5–40; ion–dipole ≈ 40–600; covalent bonds ≈ 150–1000 kJ mol⁻¹) is a standard and useful reference. The unit argues that the "H-bond > dipole > dispersion" ladder is unreliable; quantitative ranges are the best way to show the overlap.
- **No distance dependences.** For the theory-oriented audience, an advanced box with the r⁻⁶ forms (Keesom ∝ μ₁²μ₂²/(kT r⁶), Debye ∝ μ²α/r⁶, London ∝ α₁α₂ I/r⁶) and ion–dipole ∝ r⁻² would unify §2–§4 and explain the temperature dependence of Keesom averaging mentioned in §3.1.
- **No boiling-point data** for the halogen series (Example 1) or the CH₄/HCl/H₂O/I₂ comparison (Example 2). 5.2 may provide some; at least Example 1 should show F₂ −188 °C, Cl₂ −34 °C, Br₂ 59 °C, I₂ 184 °C.
- **Halogen bonding** (σ-hole) is an increasingly standard inorganic topic and relevant to Chapter 15 (polyhalides). One paragraph as an "extension" would be valuable.

## 4. Other observations

- The donor/acceptor separation (§5.2) and the intramolecular H-bond competition (§6.2) are well done.
- The "evidence for H-bonding" list (§6.3) fits the book's evidence-first philosophy.

## 5. Action items (priority order)

1. Add a table of typical interaction-energy ranges.
2. Add boiling-point data to Examples 1–2 and Exercise 7.
3. Add an advanced box on distance dependences (Keesom/Debye/London, ion–dipole).
4. Fix the 「8.1样章」 prerequisite line.
5. Optionally add halogen bonding as an extension.
