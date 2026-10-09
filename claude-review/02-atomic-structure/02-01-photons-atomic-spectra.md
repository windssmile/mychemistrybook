# Review — 2.1 Photons and Atomic Spectra

- **Source:** `content/chapters/02-atomic-structure/02-01-photons-atomic-spectra.md` (729 lines)
- **Blueprint target:** wavelength, frequency, photon energy, emission and absorption spectra, evidence for quantisation.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Constants (c, h exact in SI 2019) and spectroscopy statements correct. |
| Calculations | 5 | All numerical answers verified. |
| Structure | 4 | Clear evidence chain; but the photon concept is asserted, not motivated. |
| Content depth | 3 | The evidence for photons (photoelectric effect) is missing from the whole chapter. |

## 1. Factual errors and calculation checks

### Verified correct

| Item | Book value | Check |
|---|---|---|
| Example 1, 486.1 nm | ν = 6.167×10¹⁴ s⁻¹, E = 4.087×10⁻¹⁹ J | Correct |
| §3, molar photon energy | 246.1 kJ mol⁻¹ | Correct |
| Instant check 3 | 181 kJ mol⁻¹ | Correct |
| Example 2, 3.03×10⁻¹⁹ J | 656 nm | Correct |
| Exercises 1–5 | 4.997×10¹⁴ s⁻¹; 4.966/2.483×10⁻¹⁹ J; 203.1 kJ mol⁻¹; 497 nm; 3.0×10⁻¹⁹ J, ~660 nm | All correct |

### Minor precision notes

- 486.1 nm (Hβ) and 589.0 nm (Na D₂) are **air** wavelengths. The unit converts them with the vacuum speed of light and calls Example 2's result a "真空波长". The difference is ~0.03 % (vacuum Hβ ≈ 486.13 nm air → 486.27 nm vacuum). The closing note already flags vacuum vs air; this is acceptable for teaching, but one sentence in Example 1 ("本例忽略空气与真空波长的微小差别") would be cleaner.
- Example 3 (589.0 nm, sodium): the Na D line is a doublet (589.0 / 589.6 nm). This is a perfect, real illustration of the resolution question in Exercise 7.3. Consider using it.

## 2. Structural issues

- The evidence chain in §5.3 (discrete lines → discrete photon energies → discrete energy differences) is clear and properly hedged.
- **Logical gap:** §2 introduces photons with 「光的能量以光子为单位交换」 and E = hν as a given. The unit title is 「光子与原子光谱」, yet no evidence for the photon concept appears. Inside the unit's own epistemic framework (Chapter 0: separate evidence from model), this is the one place where a model is stated without its evidence.
- Sections 6–8 (line intensity, width, fingerprint limits, minimal spectrometer) are valuable for an applied-chemistry audience, but they are long relative to the core quantitative content. Consider marking §6 and §8 as "提高".

## 3. Content depth and coverage

- **Missing: photoelectric effect.** A grep of the whole chapter finds no mention of the photoelectric effect or blackbody radiation. The photoelectric effect is the standard evidence for E = hν and the work-function relation (E_k = hν − Φ) is a common first-year calculation. Add a short section (threshold frequency, kinetic energy of electrons, one example), or at least a box.
- **Missing: electron-volt unit.** Later chapters (ionisation energies, band gaps) use eV. Introduce 1 eV = 1.602 176 634×10⁻¹⁹ J here, with one conversion.
- **Missing: wavenumber.** §6 mentions 「波数」 on the axis but never defines it (ṽ = 1/λ, cm⁻¹). The Rydberg formula in 2.2 can also be presented in wavenumbers. One line of definition is enough.
- No spectrum figure. A real hydrogen emission line spectrum and an absorption spectrum figure are almost mandatory in this unit.

## 4. Other observations

- The sign convention for photon energy vs atomic ΔE (§2.1, §5) is very clearly handled.
- The notation clash ν (frequency) vs ν (stoichiometric number) is explicitly flagged. Good.
- Gold Book link `terms/view/08550` uses a numeric ID; check that it resolves.

## 5. Action items (priority order)

1. Add the photoelectric effect as evidence for photons (with one calculation).
2. Add the eV unit and wavenumber definition.
3. Add spectrum figures (emission vs absorption).
4. Note the air/vacuum wavelength simplification in Example 1.
5. Consider marking the intensity/width/instrument sections as "提高".
