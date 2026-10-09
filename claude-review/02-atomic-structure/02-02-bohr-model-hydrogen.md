# Review — 2.2 The Bohr Model of the Hydrogen Atom

- **Source:** `content/chapters/02-atomic-structure/02-02-bohr-model-hydrogen.md` (836 lines)
- **Blueprint target:** stationary states, energy levels, transitions, model limitations.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Correct; limitations are stated precisely. |
| Calculations | 5 | All energies and wavelengths verified to 4 s.f. |
| Structure | 5 | Very clear sign convention and success/limitation split. |
| Content depth | 4 | No derivation and no Bohr radius; acceptable for core, weak for the "theoretical chemistry" audience. |

## 1. Factual errors and calculation checks

### Verified correct

| Item | Book value | Check |
|---|---|---|
| E₁ | −2.1799×10⁻¹⁸ J = −13.606 eV | Correct (this is R∞hc) |
| Level table n = 2, 3, 4 | −5.4498 / −2.4221 / −1.3624 ×10⁻¹⁹ J; −3.4015 / −1.5118 / −0.8504 eV | Correct |
| Example 1 (3→2) | 3.0277×10⁻¹⁹ J, 656.1 nm | Correct |
| Example 2 (1→3) | 1.9377×10⁻¹⁸ J, 102.5 nm | Correct |
| Example 3 (ionisation from n = 2) | 5.4498×10⁻¹⁹ J, 328.2 kJ mol⁻¹, 365 nm | Correct |
| Exercise 2 (4→2) | 4.0873×10⁻¹⁹ J, 486.0 nm | Correct |
| Exercise 3 (1→2) | 1.6349×10⁻¹⁸ J, 121.5 nm | Correct |
| Exercise 4 (ionisation from n = 1) | 91.12 nm | Correct |

### Minor consistency note

- The energy constant 2.1799×10⁻¹⁸ J (13.606 eV) is **R∞hc** (infinite nuclear mass). The true hydrogen value includes the reduced-mass correction: 13.598 eV (2.1787×10⁻¹⁸ J). §4 then correctly warns "不能把 R_H 与 R∞ 混为一谈", but §2 labels the R∞ value as "氢原子……的近似能量". Add one clause: 「此常数对应无限重核；考虑约化质量后氢原子为 13.598 eV，本课忽略此差别」. This makes the text consistent with its own warning.

## 2. Structural issues

- Strong points: the orbit vs orbital warning box (§1), the unified "compute E_f − E_i first" procedure (§3), and the explicit success (§7) / failure (§8) lists.
- Misconception 5 (above-threshold photons cannot drive bound–bound transitions) is an excellent and rarely taught distinction.
- No energy-level diagram figure. A vertical level diagram with Lyman/Balmer/Paschen arrows is the canonical figure for this unit; currently only a table exists.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **No derivation of E_n.** The unit states E_n without showing where it comes from (Coulomb force = centripetal force + angular-momentum quantisation mvr = nħ). The curriculum targets 应用化学与理论化学 students; a 1-page "提高" derivation would be very valuable and is standard in Chinese textbooks.
- **No Bohr radius.** r_n = n²a₀ (a₀ = 52.9 pm) is not mentioned. a₀ reappears naturally in 2.5 (radial distribution maximum of 1s at a₀). Mention it here and link forward.
- **Missing link to Chapter 3:** E_ion(n = 1) = 1312 kJ mol⁻¹ is the first ionisation energy of hydrogen. Computing it in Exercise 4 in kJ mol⁻¹ would give a direct bridge to 3.3.
- Example 3's discussion "excess photon energy becomes electron kinetic energy" is effectively the photoelectric relation. Use it to compensate for the missing photoelectric effect in 2.1, or cross-reference.

## 4. Other observations

- The hydrogen-like ion section (§6) and its "氢样不等于含氢" note are clear.
- References to NIST atomic spectroscopy pages are appropriate.

## 5. Action items (priority order)

1. Add the R∞ vs reduced-mass clause in §2.
2. Add an advanced-box derivation of E_n and r_n (Bohr radius).
3. Add an energy-level diagram figure.
4. Express the n = 1 ionisation energy in kJ mol⁻¹ (1312) and link to 3.3.
