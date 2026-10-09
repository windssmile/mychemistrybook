# Review — 10.4 The Nernst Equation and Real Conditions

- **Source:** `content/chapters/10-redox-electrochemistry/10-04-nernst-nonstandard.md` (566 lines)
- **Blueprint target:** concentration, pH, partial-pressure effects on potential; precipitation and complexation effects.

## Verdict

| Dimension | Rating (1–5) | Comment |
|---|---|---|
| Factual accuracy | 5 | Derivation, Q rules, pH slope −0.05916 m/n correct. |
| Calculations | 5 | All values verified. |
| Structure | 4.5 | Clear calculation workflow. |
| Content depth | 3.5 | Precipitation and complexation effects are qualitative only; no K_sp-from-E example; no real conditional-potential example. |

## 1. Factual errors and calculation checks

| Item | Book value | Check |
|---|---|---|
| §4 Zn–Cu, Q = 10 | 1.070 V | Correct |
| §7 O₂ reduction pH slope | −0.05916 V/pH; O₂ term 0.01479 log p | Correct |
| §8 concentration cell (n = 2, ratio 100) | 0.05916 V | Correct |
| Ex. 2 | 1.159 V | Correct |
| Ex. 4 | −0.05916 V for 100× dilution (n = 2) | Correct |
| Ex. 5 | −0.1775 V at pH 3.00 | Correct |
| Ex. 6 | −0.1183 V for +2 pH | Correct |
| Ex. 7 | 0.08874 V | Correct |

No errors found.

## 2. Structural issues

- Strong: the Nernst equation is derived, not stated; Q rules (no electrons, no pure phases, p/p°) are explicit; the measurement-boundary list (§12) is realistic.
- No figure: E vs pH line for the O₂/H₂O and H⁺/H₂ couples (the "water stability window") would be natural here and prepares Pourbaix diagrams (check whether 10.6 covers them).

## 3. Content depth and coverage

- Blueprint coverage complete in principle.
- **§10 (precipitation) and §11 (complexation) contain no numbers.** Standard worked examples that tie Chapters 9–11 together:
  - **E°(AgCl/Ag) from E°(Ag⁺/Ag) and K_sp:** 0.799 + 0.05916 log(1.8×10⁻¹⁰) = +0.222 V (or the reverse: K_sp from two E° values). This also fulfils the missing "K from E°" application noted in 10.3.
  - **Cu²⁺/Cu⁺ vs CuI precipitation** (why Cu²⁺ oxidises I⁻ although E°(Cu²⁺/Cu⁺) < E°(I₂/I⁻)) — the classic iodometric copper determination and a vivid inorganic example of precipitation shifting a potential.
  - **Co³⁺/Co²⁺ (+1.82 V) vs [Co(NH₃)₆]³⁺/[Co(NH₃)₆]²⁺ (+0.11 V)** or Fe³⁺/Fe²⁺ vs [Fe(CN)₆]³⁻/⁴⁻ — demonstrates complexation shifting E dramatically; supports Chapters 11 and 16.
- **Water stability window** (E vs pH for H₂ and O₂ evolution) is a key inorganic tool for judging which oxidants/reductants survive in water; it follows directly from §6–§7 and is used in Chapters 12–16.

## 4. Other observations

- The general pH-slope formula −0.05916·m/n is useful and correctly limited to 298 K.

## 5. Action items (priority order)

1. Add AgCl/Ag (K_sp ↔ E°) and Cu²⁺/CuI worked examples for §10.
2. Add a Co or Fe complexation example with real potentials for §11.
3. Add the water stability window (E–pH lines) with a figure.
