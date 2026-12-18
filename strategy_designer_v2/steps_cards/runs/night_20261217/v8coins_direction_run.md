# v8coins_direction_run: results (resumed 2026-12-17/18, stopped: budget reached 48.68 of 48.00 USD)

## The brief (quoted, brief 133, reused: no new brief was written)
"In a rising, agitated market, a sharp fall that is followed by only a feeble rebound leads to a further decline over the next days. The weaker the rebound recovers the fall, the larger the decline that follows. The effect should be strongest in coins whose usual swings are largest." (instruments: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA; need v8coins; data use 2.) Briefs 134-138 were written earlier from discoveries.

## Counts (36 ideas tested; at the stop 35 candidates were still queued)
| What | Count |
|---|---|
| Step 5 | confirmed 9, inconclusive 18, no effect 7, not observable 1, mismatch 1 |
| Step 6 | **0 pay**: 36 of 36 "not profitable enough" (Calmar failed in 31; 5 failed Sharpe too) |
| Judge: reduces the cause in the need's window | **33 of 36** (3 do not: 133-02, 135-01, 135-02.b2) |
| ...and also outside the window (confirmed outside) | 26 of 33 (7 reduce in the window only) |
| Real and paying | 0 |
| Real AND reduces the cause in both windows | **7** (below) |

Real and reduces in both windows (points: in the window / outside). None has a common record folder (`04_backtest/v8coins_direction_run/common/backtests/` does not exist: no book paid) and no register key. Box (07 folder) not read, see `07*/v8coins_direction_run/INDEX.md`.
| Idea id | Idea | Step 5 | Points in / outside |
|---|---|---|---|
| 134-01.g1.b1.g1_falling-calm-weak-rebound-slide | calm falling market, weak rebound, slide continues | +2.66 | +0.67 / +6.31 |
| 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days | same slide, 20-day horizon | +2.11 | +1.55 / +1.88 |
| 135-02.b1_two-day-rise-reversal-more-coins | choppy agitated two-day rise reverses, more coins | -2.50 (confirmed, negative sign) | +15.50 / +3.49 |
| 134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues | falling calm slide continues | +2.32 | +0.67 / +6.31 |
| 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues | sharpest unrecovered fall continues | +2.50 | +1.88 / +2.87 |
| 134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip | unrecovered fall graded by slip | +2.46 | +0.67 / +6.31 |
| 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days | falling calm slide, 20 days | +2.10 | +1.55 / +1.88 |

Note: the same judge values (0.67/6.31, 1.55/1.88, 1.19/0.95) repeat across ideas, so the trades behind them overlap heavily: these are about 3 distinct effects, not 7. 135-02.b1's confirmed sign is negative; read before use.

## Follow-ups and line 7.d
Cause-reducing ideas' follow-ups come first by rule (select_next group 1.5, card line 189); the queue shows the chain stayed on the 134-01 slide line (generations 8-9 by the end). I did not audit line 7.d's prompt for the judge, nor each turn's order: not verified.

## Other
- Components built: 2 wishes answered (0.12 and 1.17 USD); LaggedFallToSlideRatioComponent earlier.
- USD by step (36 ideas, 42.67): step 3 9.76; step 5 7.52; 7.g 11.40; 7.b 6.30; 7.d 3.99; 7.c 3.34; 7.a 0.35; steps 4, 6, judge 0. Rest to 48.68: steps 1-2, components.
- Failures: model service refused a call 2 times (usage limit): 135-02.b1 step 5 (2026-12-17 03:58) and 134-01...b1.b1.d2 step 7.b (2026-12-18 00:28); both retried after resets and finished. Container restarted once; the idea cut in the middle was rerun. 0 ideas lost.
- Ideas cut by the stop: 35 candidates unrun (e.g. 134-01.g1.b1.g1.d1.d2.b1.b1, 135-02.g1, 133-01.c1.c1, 137-01, 138-01).

## Reading (five lines)
1. Judge says the direction works as a cause: 33/36 ideas reduce v8's side-loss, 26 outside the window too.
2. But 0/36 books pay: Calmar fails in 31, so reducing the cause has not made a profitable book.
3. 7 real+cause-reducing ideas are about 3 effects (calm slide after failed rebound; 20-day version; choppy two-day rise reversal).
4. Next aspect to test: the step 6 bar (Calmar) on these cause-reducing books, e.g. as an overlay on v8 rather than a standalone book.
5. The loop is stuck in one line (134-01, depth 11): a candidate from another brief (137/138, 135-02.g1) deserves a turn.
