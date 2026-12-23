# Anti-Wick ordering does not restore the operator clock bound on a null cone

Author: Michaël Perreault (ORCID 0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-23.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25582442.svg)](https://doi.org/10.5281/zenodo.25582442)
(DOI: [10.5281/zenodo.25582442](https://doi.org/10.5281/zenodo.25582442))

## Result

In the one-mode quantized null-cone clock model with anti-Wick (Berezin-Toeplitz) ordering, the untruncated operator inequality F_eps(T_ell) <= T_tau is false on the vacuum for every eps in (0,1) and every s with 0.42 <= s/Lambda <= 1 - 10^(-150), where Lambda = ln(1/eps). The proof combines an elementary growth bound for F_eps with one interval-certified spectral window of phi(Q)+phi(P).

The exact hypotheses are in the statements in the paper. Nothing is claimed below s/Lambda = 0.42. The inequality for
expectation values is not affected, and neither is the classical clock bound.

## Contents

- `paper.md`, `anti-wick-operator-clock-counterexample.pdf`: the paper.
- `intro/`: a shorter introduction.
- `figures/`: its figure and the program that draws it.
- `certificate/`: the interval programs, their recorded output and floating-point cross checks.
- `lean/`: Lean 4 check of the algebraic steps. The analysis is not formalized.
- `PROVENANCE.md`: how the work was done.
- `SHA256SUMS`: digests of the programs and recorded outputs.

## Re-run

The programs need Python 3 with mpmath and NumPy, run without `-O`. From the top of the archive:

```
sha256sum -c SHA256SUMS
python3 certificate/level_certificate.py levels_replay.json 24.0961375449949813:1440 27.5055091425035272:1800 31.9444332566706848:2400 39.9812439069923116:3900 50.0327747440042572:5900
python3 certificate/replay_cells.py cells_replay.json 1/10 certificate/levels.json certificate/cells_eps_1_10.json
python3 certificate/uniform_check.py
python3 certificate/cross_checks.py
cd lean && lean AntiWickCounterexample.lean
```

The five spectral levels took about half an hour on a busy machine, and each cell run about two minutes. The other
`cells_eps_*.json` files are replayed the same way with their value of eps. The interval programs rely on the outward
rounding of the elementary functions in mpmath's `iv` context, which is not itself verified in a proof assistant.

## Cite as

M. Perreault, *Anti-Wick ordering does not restore the operator clock bound on a null cone*, version 1.0.1, 2026, https://github.com/mik-tf/anti-wick-operator-clock-counterexample (DOI: [10.5281/zenodo.25582442](https://doi.org/10.5281/zenodo.25582442)).

## Licences

Text, introduction and figures: CC BY 4.0 (`LICENSE-paper.md`). Code: MIT (`LICENSE`).
