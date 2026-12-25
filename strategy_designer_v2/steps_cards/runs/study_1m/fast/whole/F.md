# Work 19, part F: the last 17 records of part A, group 2, made again in full (checker B, 2026-12-25)

Asked: does each record, once complete, keep its answer? Expected turns: `EXPECTED_F.md`, committed first. Numbers: `F.csv`; days: `days/F/`; gone days: `gone_F.py`, `gone_why_F.py`.

| | Expected | Found |
|---|---|---|
| Records made, complete by today's rule | 17 | 17 |
| Step 5 loses "confirmed" | 0, at most 1 | 0 |
| Step 6 loses "profitable enough" | 1, at most 2 | 0 |
| Old coin-days that differ (of the 897,708 both have) | 0 | 0 |
| Old coin-days gone (of 900,966) | XRP window 20 only | 3,258: XRP window 20 in 11 records (1,320), and 1,938 more in two records |

**No answer turned.** Expected one, on the 4 h record: it held.

- **Size of the changes:** average Sharpe 1.40 then, 1.38 now; 10 up, 7 down. t up in 14, down in 3.
- **Largest falls in Sharpe:** the 4 h stretch-above-average 1.99 -> 1.80 (280 coin-windows then, 465 now); resistance-breakout-all-coins 1.50 -> 1.35; resistance-breakout-in-uptrend 1.58 -> 1.44.
- **Closest to the line in step 5:** 523c4ccbe56a (vol-scaled 20-day high) t 2.13 -> 2.23; 49e807cc35b5 2.45 -> 2.50; 0f703dc43797 3.02 -> 2.73.

**Not expected: 1,089 coin-days gone in each of the two resistance-breakout records.** 120 are XRP window 20 (a hole of 2 days in the prices). 969 are one early window each of AAVE, AVAX, DOGE, ETH, INJ, ONDO, SUI and XMR: the plan loads 180 days before a window and the coin's history was shorter, so today's rule leaves the window out. The old records ran them, and they paid: sum of daily gains +308 % of 3,983 % and +289 % of 4,288 % (ETH early 2016 and XMR mid-2017 are over 200 points of each). Only 2 coin-windows were added in these two records, so their fall is mainly the lost windows, not new evidence against the idea. The split was not computed.

**Limits:** the same rule, plans and engine as the records: this says the answers do not depend on the missing coin-windows, not that the ideas are right. Records read: the 25 coins of `coins.common_record_coins()`; ICP, CVX, QNT, MANA not read. Shared records folder not written.
