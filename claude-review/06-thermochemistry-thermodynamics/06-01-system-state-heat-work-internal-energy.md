# Review — 6.1 System, State, Heat, Work and Internal Energy

- **Source:** `content/chapters/06-thermochemistry-thermodynamics/06-01-system-state-heat-work-internal-energy.md` (824 lines)
- **Blueprint target:** system boundary, state functions, path, heat, work, first law.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | IUPAC sign convention used consistently; all definitions correct. |
| Calculations | 5 | All worked examples and 12 exercises verified. |
| Structure | 4.5 | Very clear; exercises use the lighter single-layer answer format. |
| Content depth | 4 | Strong conceptual core; reversible work is absent. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| Example 1 | +250 − 90 = +160 J | Correct |
| Instant check 2 | −400 + 150 = −250 J | Correct |
| Example 2 (1.50 bar, 5.00 → 3.00 L) | +300 J | Correct |
| Example 3 (cycle) | w = −1.20 kJ | Correct |
| Exercises 4–9, 12 | +410 J; −0.85 kJ; −500 J; 0; +480 J; +2.5 kJ; ΔU = 300 J, w_B = +200 J | All correct |
| Unit conversions | 1 L bar = 100 J; 1 L atm = 101.325 J | Correct |

Conceptual statements verified: open/closed/isolated; adiabatic ≠ isolated; isothermal ≠ q = 0; isochoric removes only pV work; free expansion w = 0 and ΔT = 0 only for an ideal gas; cycle q = −w. All correct.

No errors found.

## 2. Structural issues

- Excellent sequence (boundary → system types → state → intensive/extensive → state vs path functions → heat → work → first law → pV work → units → special processes → cycles → bookkeeping procedure).
- The comparison table of isothermal / adiabatic / isochoric / isolated (§12) is very useful.
- Exercises: 「本课练习 / 练习答案」 with one answer layer (same reduced format as Chapter 5). The book's stated "分层答案" promise applies inconsistently from Chapter 5 on.

## 3. Content depth and coverage

- Blueprint coverage complete.
- **Reversible vs irreversible work is missing.** The unit mentions quasi-static states and irreversible expansion, but never shows the reversible isothermal work w = −nRT ln(V_f/V_i) or compares one-step vs multi-step vs reversible expansion on a p–V diagram. This is the standard demonstration that work is a path function (it makes §5.2 quantitative) and it is needed later for entropy (6.4: q_rev) and for the "maximum work" interpretation of ΔG (6.5). A grep confirms reversible work does not appear in 6.1 or 6.2.
- **p–V diagram** (work as area) is a natural figure here; none is present.
- Optional: heat capacity link ΔU = nC_V,mΔT for an ideal gas, so that Instant-check-style adiabatic examples can be quantified (6.2 introduces heat capacity; a forward link would help).

## 4. Other observations

- The explicit statement that some physics textbooks use ΔU = q − w (by-system work) and that both are self-consistent is very helpful for students.
- Exercise 12 (path A vs path B) is an elegant check that ΔU is a state function while q and w are not.

## 5. Action items (priority order)

1. Add reversible isothermal work (−nRT ln V_f/V_i) and a one-step vs reversible comparison with a p–V diagram.
2. Restore layered hints for at least the multi-step exercises.
3. Optionally link ΔU to C_V for ideal gases.
