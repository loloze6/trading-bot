# Work 19, part D, group 1: 17 common records made again in full (2026-12-25)
**All 17 complete; every old day comes back the same; no answer of step 5 or step 6 turns.** Tables: `D.csv`, `D_sizes.md` (then and now, by size), days in `days/D/`. Expected turns were written before (`part_d.py`).

| | expected | seen |
|---|---|---|
| Step 5 turns (17 confirmed) | 1, an hourly one | 0 |
| Step 6 turns (5 profitable, 12 not) | 1 falls, 1 rises | 0 |
| Proof one: old coin-windows that differ | 0 | 0, in value, position and bars |

- **The holes still flattered the hourly ones**, all four already "not profitable enough": 179 of 464 coin-windows missing. Sharpe 0.90 to 0.80 (two of them), 0.28 to 0.17, 0.96 to 0.96; Calmar 0.63 to 0.47, 0.08 to 0.01, 0.53 to 0.54. The weakest is one of v28's (n 1): 4.1 % a year becomes 0.6.
- The two daily ones with 89 of 391 missing: Sharpe 0.70 to 0.67 and 1.15 to 1.08, Calmar 0.47 to 0.35 and 0.80 to **0.76: it stays profitable by a hair** (n 5, 0.75 asked).
- The eleven with 1 to 12 missing: Sharpe moves by -0.01 to +0.04, Calmar by -0.04 to +0.07.
- Step 5's t does not fall with the holes filled: up in 11, down in 5; two hourly ones gain 1.6 (8.45 to 10.01, 2.51 to 4.17). The effect is there on the new coins; the money less so.
- **What fails changes in 3 of 17**, the word stays: n 1 (v28's hourly) now passes the mean daily return, still fails holding and Calmar; n 8 and n 12 now pass Calmar (0.74 to 0.77) and fail holding only.
- Seen on the way: n 0 and n 2, and n 8 and n 12, have the same Sharpe and Calmar to two figures: they are the same book, day for day and coin for coin (56,025 and 56,144 coin-days, none different): one bet under two names. The replay never held both of a pair at once: its "distinct bets" rule did its work.
- A record left alone still says "in how many windows" only in its run.md: nothing in its result says it is incomplete.

Not done here: group 2 (6 records to checker C, 14 to the limits session), group 3 (twins session). Faults of mine on the way: seven `git status` calls killed for lack of memory (those windows' commit mark is "unknown", results untouched); the seconds of n 12 and n 14 are those of a second reading, not of the making.
