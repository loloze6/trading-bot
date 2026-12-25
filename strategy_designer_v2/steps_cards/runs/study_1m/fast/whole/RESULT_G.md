# Work 19, part B group 3: result (checker C, 2026-12-25)
16 records of 16 made again in full, all complete. Lines: `G2.csv` (all 16); `G.csv` is the first one made one by one, kept as the proof of `make.py` (41,174 coin-days, byte for byte the same). Days: `days/G2/` (8.5 MB with G's).

| | Expected | Came |
|---|---|---|
| Step 5 turned | about 1 | **4** |
| Step 6 turned | about 1 | 1 |
| Confirmed AND profitable enough now | - | **0 of 16** (0 then) |

| Turned | Windows then / now | Step 5 | t | Step 6 |
|---|---|---|---|---|
| 070-01.g1, daily, calm decline long run break | 302 / 391 | inconclusive -> **confirmed** | 1.13 -> 2.11 | not profitable enough, unchanged (Sharpe 0.18 -> 0.58) |
| 070-01.b1.b1, daily, calm decline depth fade | 302 / 391 | inconclusive -> **confirmed** | 1.18 -> 2.14 | not profitable enough, unchanged (0.39 -> 0.49) |
| 031-01.b2.b1, daily, long up streaks | 308 / 341 | no effect -> inconclusive | 0.72 -> 1.04 | not profitable enough, unchanged |
| 016-03, hourly, up jump price reversal | 291 / 464 | inconclusive -> **no effect** | 1.33 -> 0.65 | **profitable enough -> not** (1.36 -> 1.22, Calmar 0.88 -> 0.70) |

- **All four had many windows missing** (33 to 173). None of the 11 records with 8 to 17 windows back turned; the fifth with many back, 058-02 (89), did not either.
- I was wrong on step 5: I expected none of the records with 89 windows missing to turn; two of three did, both towards "confirmed". The two pass narrowly and rest on almost the same idea, so they are not two proofs.
- The hourly one: nine coins had never been in it (ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE); 38 of the 173 windows back start in 2026.

## Old days
14 records: every old bar the same. Two differ, in the FORECAST only (close, position and value the same), on LTC's first window: retest_monday 011-01...d1, 3 bars; night6_longreversal 031-03...d1, 17 bars of 47,727 (largest gap 0.41).
For the first, the manifests show today's warm-up starting earlier (2014-07-28 against 2014-09-19), on prices full of holes. The second's old manifest was not kept: the same cause is likely, not shown. Not rerun with the old start.

Coins read: `common_record_coins()`, the 25. The shared records folder was not written.
