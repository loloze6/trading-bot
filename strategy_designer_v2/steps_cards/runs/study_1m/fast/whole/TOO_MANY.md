# Windows too many: do the 76 records counted complete hold coin-windows today's rule refuses?
Asked by the study session (2026-12-25, 13:40 Paris). Records: the register's 291 common records less the 215 of `jobs.csv`; v8's 15 apart. Read only: no backtest, no record changed (`too_many.py`).

- **Too many** = a coin-window in the record's chart file that `common_record.coin_windows` refuses today (first 90 days; history shorter than the warm-up asked; a hole of 2 days or more), with the plan's own warm-up and today's price files.
- **Does an answer depend on it:** step 6's five measures again, with the rule's own function (`check_profitability.judge`), on the chart file with and without those windows. Step 5: the plan's own `measure.py` on bars rebuilt from the chart file, with and without. **Proof asked first:** with every window, the figures must be those the record holds; where they are not, no answer is given for that record.

## Expected, before any count (2026-12-25)
| | Expected |
|---|---|
| Records with a window too many | 10 to 25 of the 76, nearly all daily, made before 2026-11-29 |
| Which windows | XRP w20 in most; a coin's first window after its 90 days (ADA w10, XRP w6, XMR w5, SUI w24) where the warm-up is long |
| Windows a record | 1 to 5 of about 460 |
| Share of a record's gains | within -3 to +3 % for most |
| Step 5 or 6 answers that turn | 0 to 1 of the 76 |
| v8's 15 | 2 to 5 hold one, 0 answers turn |

## What came (2026-12-25; `too_many.csv` a line a record, `too_many_windows.csv` a line a window)
**No answer turns, and v8's 15 hold no window too many.** 3 of the 76 records do, 90 windows in all, and there they are many.

| Record (all daily) | Made | Windows too many | Days with a position there | Share of the record's gains | Step 5, t: record, without | Step 6, Sharpe: record, without | Calmar (bar 0.75) |
|---|---|---|---|---|---|---|---|
| `001-01...high-rsi-uptrend-continuation` | 2026-11-27 | 20 of 462 | 937 of 2,413 | 10.8 % | confirmed, 5.45, 4.59 | profitable enough, 1.76, 1.59 | 1.98 to 1.68 |
| `010-03...rsi-side-predicts-next-week` | 2026-11-27 | 20 of 462 | 2,412 of 2,413 | 12.1 % | confirmed, 6.18, 5.51 | profitable enough, 1.09, 0.95 | 1.20 to 0.97 |
| `011-01...percent-weekend-fall-rebound` | 2026-11-29 | 50 of 434 | 1,086 of 6,042 | 8.4 % | confirmed, 6.22, 5.77 | not profitable enough, 0.94, 0.98 | 0.49 to 0.51 |

- **Which windows.** The two of 27 November: the first window of 19 coins after their 90 days (ETH w1, ZEC w5, XMR w5, XRP w6, BCH w7, ADA w10, ATOM w12, DOGE w14, TRX w15, DOT w16, AAVE, FIL and GRT w17, INJ w19, AVAX w20, NEAR w22, SUI w24, ONDO w27, TAO w28), and XRP w20 (a hole of 2 days). The third: the two or three windows after those, for each coin.
- **Two causes.** 27 November: only the "first 90 days" rule existed. 29 November: the warm-up rule existed, but this plan's warm-up was counted as 244 days; today's count asks 501.
- **The nearest to turning:** `010-03` beats holding by 0.014 in Sharpe, 0.011 without the windows (bar: above 0).
- **The two of 27 November are helped by them:** 4 % of the windows, 11 and 12 % of the gains; ETH w1 (early 2016), XMR w5 and XRP w6 (2017) give most.
- **Who holds these three:** none is in v8 or v28. They were candidates there, left out.
- **The proof held for all three**, steps 5 and 6: with every window, the same answers, t within 0.012, Sharpe and Calmar within 0.0001. Two measures read a column the chart file does not keep; it was put back (`too_many.py`, `column`). For `010-03` its situation check could not be made again.
- **Against what was expected:** 3 records, not 10 to 25; 20 to 50 windows each, not 1 to 5; 8 to 12 % of the gains, not under 3; no turn, as expected; v8: none, not 2 to 5.
- **For the 215 made again:** `pull/tables/stale.csv` counted 77 of the old ones with windows too many, 181 windows: mended by the remake.
- **Coins read:** the 25 of `common_record_coins()`, named. ICP, CVX, QNT, MANA were not read.
