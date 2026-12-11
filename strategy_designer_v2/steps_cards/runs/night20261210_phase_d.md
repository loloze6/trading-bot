# Night 2026-12-10, phase D: are tonight's real and paying strategies admitted, and does the judge say they help?

(Session `night20261210_phase_d`, branch of the same name, from `ccr-6624e33e-aakrpv` at 57072e0392b; written before
running, 2026-12-11.)

## Purpose
The research run `night20261210_c2a_run` (direction H007: rises confirmed by heavy volume carry on) has two ideas
confirmed by step 5 and paying by step 6: `122-01_heavy-volume-up-day-continues` and
`122-03.e3_calm-uptrend-volume-surge-continues`. Phase D of the night (`NIGHT_20261210_REASONING_DIRECTION_RUN.md`):
1. merge the run's branch as it stands (`night_merge`, `--no-tests`): the register rebuilt, `update.py` builds a
   version if the candidates changed; read whether the portfolio's rules admit either strategy, or the rule that left
   it out (the version's `left_out` lines);
2. the judge's `add` of each on the live portfolio (v8, 24 coins): the return at the accepted fall (all years, from
   2022), Calmar, worst fall, Sharpe, size, and the verdict.

## Expected outcomes (written before)
1. **Admitted and helps:** a new version holds one or both, and the judge's `add` gives a higher return at the
   accepted fall on all years and from 2022: the night's success criterion met.
2. **Left out by the rules, or does not help** (the most likely, by the baseline of 2026-12-08: 1 real and paying,
   0 admitted): both strategies are long in rising markets, boxes the portfolio already fills; rule 4 (correlated with
   a held strategy on the shared boxes' days) or rule 2 (a box with a return shown negative on the common record) leaves
   them out, and/or the judge says "does not help" (the effect is already in the book).
3. **The judge cannot take a candidate:** not in a version's candidates or the register, or no common record on the
   portfolio's coins; said exactly.
4. **The merge stops** on a conflict no rule covers: reported, nothing judged until solved.

## Findings
(after the runs)
