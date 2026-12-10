# Replay, part step5: the held books' bars rebuilt (the proof, then the replay)

Why: `step5.md` replayed only 3 of the 15 held books, because git keeps no bars. Here the bars of the 15 held books of
v8 (`trading-bot/portfolios/v8_24coins/portfolio.json`) are rebuilt by running step 4 again, unchanged
(`04_backtest/helper/run_backtest.py`, today's code), on each book's own plan, with the record's coins, bar size and
folds (092-01.e1.e1.e1: its record's `data_use.json`, `--data-use`). The bars are written outside git
(`/home/user/step5_bars/<key>/<plan id>/`); none is committed. The step5 part reads them when told where
(`--bars-root DIR` or `REPLAY_STEP5_BARS`); a book without rebuilt bars is read as before.

## Expected outcomes (written before any backtest is run)
1. **Rebuilt:** 15 of 15 run to the end (the data files are in git; every coin and window of the record's run.md).
   I expect some books' windows to differ from the record where the data files were extended since (092-01: its
   record says BCH w7 "not fetched"; today it may run). I do not know how many.
2. **Proof (step 5 at today's setting: `make_verdict.py --measure` with the saved measure, every window, no model
   call):** a book reproduces when its status equals today's (its verdict folder's `result.json`). I expect most of
   the 15 to reproduce with the main measure equal to today's to 1e-9 (the same engine, the same data, the same
   config), and a few not, where the engine or step 4 changed since the record was made (e.g. the regime columns
   added 2026-11-30, the gap rule, the warm-up rule of topic 62). Guess: 11 to 15 reproduce. A book that does not
   reproduce is not replayed and is listed with the reason.
3. **Time:** the 15 backtests in about 1.5 hours on 4 cores (three hourly books dominate).
4. **H010** (chosen on 2022-01-01 to 2023-12-31, judged from 2024-01-01): `step5.md` found 2 of 3 held books fail on
   2022-2023 (092-01.e1.e1.e1, 074-01.b1.d2). The hypothesis predicts at least 3 of 15 fail. I do not know the count
   on the books that reproduce; I expect the judge's verdict to stay "helps" only if the leavers are weak on 2024+.
5. **H006** (2016-2021, judged from 2022-01-01; 2022 to the last day described): the hypothesis predicts at least 4
   of 15 confirmed on 2016-2021 and not on 2022 to the last day. I do not know the count. The fold records hold no
   window before 2018 (folds B and C are 2018-2021).

## What was found (runs of 2026-12-10; files in `step5_bars/`)

### 1. Rebuilt: 15 of 15 ran to the end (return code 0), in 3 h 04 min (12:51 to 15:55 UTC), one book after another, each on 4 cores
Hourly books 11 to 21 min, 19-coin daily 16 to 19 min, 6-coin daily 7 to 8 min, the 4h book 16 min. Expected 1.5 h:
**not met** (the 19-coin daily books were 2.5 times my guess). Bars kept in `/home/user/step5_bars/` (not in git).
- **092-01.e1.e1.e1 (4h, data use 2) ran on more than its record:** today's data files cover what was "not fetched"
  when the record was made (BCH, FIL, GRT: 0 windows in the record, 16 to 26 today; the other 9 coins: w31, w32, and
  ADA w10, XMR w5). Its rebuilt record was cut to the record's own coins and windows (the extra coin and window folders
  moved to `/home/user/step5_bars_aside/`; each coin is its own engine call and each window its own run, so the rest
  is what step 4 writes on those coins and windows). With them, the main measure was 0.00809 (−6.1 %), still
  confirmed; without them, exact.

### 2. The proof (`step5_bars/proof.py`, `proof.json`): step 5 at today's setting on the rebuilt bars
| Book (held) | Rebuilt | Windows | Today → rebuilt status | Main measure today → rebuilt |
|---|---|---|---|---|
| 077-01.b1_1d | yes | 24 | confirmed → confirmed | 0.011022 → 0.011022 (exact) |
| 074-01.b1.d2_1d | yes | 24 | confirmed → confirmed | 0.009219 → exact |
| 026-04.b2.d1.d2.d2_1h | yes | 24 | confirmed → confirmed | 0.014926 → exact |
| 031-01.g1.g1.g1.g3_1d | yes | 24 | confirmed → confirmed | 0.001152 → exact |
| 067-02.b1.b1.d3_1d | yes | 24 | confirmed → confirmed | 0.001148 → exact |
| 030-03.b1.b2.d1_1d | yes | 24 | confirmed → confirmed | 0.001280 → exact |
| 092-01.e1.e1.e1_4h | yes (cut to the record's coins and windows) | 30 | confirmed → confirmed | 0.008613 → exact |
| 031-01.g1.g1.g2.g1.d1_1d | yes | 24 | confirmed → confirmed | 0.001270 → exact |
| 031-01.g1_1d | yes | 24 | confirmed → confirmed | 0.008925 → exact |
| 032-01.b1.b1.e2.d1.d1.d2_1d | yes | 24 | confirmed → confirmed | 0.001359 → exact |
| **001-01.a1.c1_1d** | yes | 24 | confirmed → confirmed | 0.0019793 → **0.0019774 (−0.09 %)**: **not reproduced, not replayed** |
| 018-05.b1_1h | yes | 24 | confirmed → confirmed | 0.006449 → exact |
| 011-01.b2.b1.d1_1d | yes | 24 | confirmed → confirmed | 0.009742 → exact |
| 011-01.b2.b2.b1.d3.b1_1d | yes | 24 | confirmed → confirmed | 0.021499 → exact |
| 026-03.d3.d1.d1_1h | yes | 24 | confirmed → confirmed | 0.001251 → exact |

**14 of 15 reproduce exactly** (status and main measure, equal floats; counts equal). Expected 11 to 15: met.
- **001-01: why it does not reproduce.** Its record was made 2026-11-21 with a warm-up of 61 bars; today's engine
  loads 141 (the warm-up rule of topic 62, 2026-12-04: `manifest.json`, `engine.warmup`; window w1 starts 2021-06-14
  today, 2021-09-01 in the record). Its counts are equal, its status the same; the main measure differs by 0.09 %. The
  rule asked for the main measure exactly, so it is not replayed (its rebuilt record moved to `step5_bars_aside/`;
  the part then finds no bars for it and lists it). It stays held in every replayed portfolio.
- The 13 others were made before or after that change too, but their measures read the same bars (exact).

### 3. The replays (on the 14 held books that reproduced, plus the 7 not held that reproduce on their chart file)
Each run reads the 122 books combine read for v8: 21 replayed (14 on rebuilt bars, 7 on chart files), 18 not
reproduced on chart files (not held), 83 with no bars or a failing measure (1 held: 001-01). `check.today_reproduced`
is false in the files because of the 18 not-held chart-file books (as in `step5.md`); every held book read reproduced.

| Held book | Today (all windows) | 2016-2021 (H006) | 2022-2023 (H010) | 2022 to last day (described) |
|---|---|---|---|---|
| 077-01.b1_1d | confirmed | confirmed (12 w, t 2.59) | not observable (6 w, t 0.11) | inconclusive (12 w, t 1.61) |
| 074-01.b1.d2_1d | confirmed | confirmed (12 w, t 3.46) | no effect (6 w, t 0.52) | inconclusive (12 w, t 1.20) |
| 026-04.b2.d1.d2.d2_1h | confirmed | **no effect** (12 w, t 0.93) | confirmed (6 w, t 3.62) | confirmed (12 w, t 4.20) |
| 031-01.g1.g1.g1.g3_1d | confirmed | **inconclusive** (12 w, t 1.97) | inconclusive (6 w, t 1.57) | inconclusive (12 w, t 1.55) |
| 067-02.b1.b1.d3_1d | confirmed | **inconclusive** (12 w, t 1.16) | inconclusive (6 w, t 1.63) | confirmed (12 w, t 2.17) |
| 030-03.b1.b2.d1_1d | confirmed | confirmed (12 w, t 5.20) | inconclusive (6 w, t 1.56) | inconclusive (12 w, t 1.13) |
| 092-01.e1.e1.e1_4h | confirmed | confirmed (18 w, t 2.14) | inconclusive (6 w, t 2.23) | inconclusive (12 w, t 2.24) |
| 031-01.g1.g1.g2.g1.d1_1d | confirmed | confirmed (12 w, t 3.04) | inconclusive (6 w, t 1.37) | confirmed (12 w, t 3.50) |
| 031-01.g1_1d | confirmed | **not observable** (12 w, t 2.46) | not observable (6 w, t 0.67) | not observable (12 w, t 2.47) |
| 032-01.b1.b1.e2.d1.d1.d2_1d | confirmed | confirmed (12 w, t 4.64) | no effect (6 w, t 0.77) | no effect (12 w, t 0.77) |
| 001-01.a1.c1_1d | confirmed | not replayed | not replayed | not replayed |
| 018-05.b1_1h | confirmed | confirmed (12 w, t 3.03) | no effect (6 w, t 0.78) | inconclusive (12 w, t 1.81) |
| 011-01.b2.b1.d1_1d | confirmed | confirmed (12 w, t 3.50) | confirmed (6 w, t 2.39) | confirmed (12 w, t 4.23) |
| 011-01.b2.b2.b1.d3.b1_1d | confirmed | **inconclusive** (12 w, t 3.68) | no effect (6 w, t 0.47) | confirmed (12 w, t 3.18) |
| 026-03.d3.d1.d1_1h | confirmed | confirmed (12 w, t 5.08) | confirmed (6 w, t 3.22) | confirmed (12 w, t 3.06) |

(The fold records' first part is 2018-2021, folds B and C: they hold no 2016-2017 window; 092-01 reads 2016-2021.)

**H010 (chosen on 2022-2023, judged from 2024-01-01): 11 of the 14 leave** (not confirmed on 2022-2023); 3 stay
(026-04, 011-01.b2.b1.d1, 026-03), with 001-01 (not replayed). The hypothesis's E1 (at least 3 of 15 fail): met on the
14 read. Rule 5 weights the 4 that stay 0.333 each.
| H010 judge | Return at the accepted fall, all years | Same, judge part (from 2024) | Sharpe, judge part | Worst fall, judge part | Size |
|---|---|---|---|---|---|
| Today (live file) | 0.4672 | 0.2409 | 1.355 | 17.2 % | 0.936 |
| Replayed (4 books) | **0.6790** | **0.4063** | 1.589 | 18.8 % | 1.254 |
Verdict: **helps** (both returns higher). Read with care: the portfolio falls from 15 books to 4; its worst fall on the
judge part is deeper (18.8 % against 17.2 %).

**H006 (chosen on 2016-2021, judged from 2022-01-01): 5 of the 14 leave** (026-04, 031-01.g1.g1.g1.g3, 067-02,
031-01.g1, 011-01.b2.b2.b1.d3.b1); 10 stay. Confirmed on 2016-2021 and not on 2022 to the last day: **6 of 14**
(077-01, 074-01, 030-03, 092-01, 032-01, 018-05): the hypothesis's E1 (at least 4): met on the 14 read. Confirmed on
2022 to the last day: 6 of 14 (E2, at least 13: not met).
| H006 judge | Return at the accepted fall, all years | Same, judge part (from 2022) | Sharpe, judge part | Worst fall, judge part | Size |
|---|---|---|---|---|---|
| Today (live file) | 0.4672 | 0.2624 | 1.474 | 17.2 % | 0.936 |
| Replayed (10 books) | 0.5150 | **0.2354** | 1.265 | 18.3 % | 0.954 |
Verdict: **does not help** (judge part 0.2354 not above 0.2624). Rule 5's weights here give 077-01.b1 1.0 and 074-01
0.25, the others 0.125 (the judge's `rule5`, unchanged; not checked further here).

**2022 to the last day (described, not judged): 8 of 14 leave** (077-01, 074-01, 030-03, 092-01, 031-01.g1.g1.g1.g3,
031-01.g1, 032-01, 018-05).

Not held, replayed on their chart files (7): H010: 4 no effect, 2 inconclusive, 1 not observable; H006: 5 confirmed,
2 inconclusive; 2022 to the last day: 5 inconclusive, 2 confirmed. None is added (entering needs step 6 and admission).

### Against `step5.md` (3 held books on chart files)
The 3 books read there give the same statuses here; 011-01.b2.b1.d1's t on 2022 to the last day is 4.23 here, 4.18
there (the chart file rounds forecasts). H010 there: 2 leave, "helps" (0.2409 → 0.2643); here 11 leave, "helps"
(0.2409 → 0.4063).

### Expected outcomes, met or not
1. Rebuilt 15 of 15: met; 092-01's windows differed (expected), handled by cutting to the record's.
2. 11 to 15 reproduce: met (14).
3. 1.5 h: not met (3 h 04 min).
4. H010: 11 of 14 fail on 2022-2023; "helps".
5. H006: 6 of 14 confirmed on 2016-2021 and not after; on 2016-2021 alone, 5 leave; "does not help".

### Not done, open
- 001-01 is not replayed (warm-up changed since its record). Replaying it on today's engine would compare it against a
  verdict made on other bars; the operator may accept the 0.09 % (status equal) and include it.
- 031-01.g1 is "not observable" on every subset of windows, while confirmed on all 24: step 5's own answer on fewer
  windows; not investigated.
