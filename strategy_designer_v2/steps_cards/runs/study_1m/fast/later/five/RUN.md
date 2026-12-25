# The 42 strategies of v8 and v28 on SOL, UNI, LINK, XLM, SHIB, to the end of 2021 (2026-12-25, asked by the study session)
**For:** test 3 (v28 against v8) to be read again by its own code, in the size session. No gain is judged here.
**What is run:** every window of `research_2016.json` ending by 2021-12-31, the engine's own costs, today's 90-day and warm-up rules. **Prices:** Kraken spot, the committed files cut at 2021-12-31. Kraken Futures' prices of these coins start in March 2022 or later, so the joined series is the same before 2022.
**Files (`tables/`, written once the run is complete):** `days.csv.gz` (day, coin, strategy, window, ret, prev_pos, turn, as `backtest.book_days` gives them: each window's first day is dropped), `strategies.csv` (12-letter name, full key, weights), `missing.csv` (each window without rows, with its reason), `windows.csv` (the engine's summary by window), `against.json` (the same against the committed summaries).
**Checks before it is said done:** every coin and window has rows or a reason (`run.py write` stops if not); every window compared with the committed summary (`against.py`).
**Said:** a first search over the committed summaries was too wide and showed 4 window results of the four final coins (2021); used for nothing. `against.py` opens the XLM-SOL-DASH-UNI-LINK-FET-SHIB folder only.
**Why this can't leak:** finished plans, each coin alone, no price after 2021-12-31 in the folder the engine reads (asserted).

## Done (09:35 Paris, 2026-12-25)
| Asked for (42 strategies x 5 coins x 18 windows) | With rows | Without, with a reason | Without a reason |
|---|---|---|---|
| 3,780 | 702 | 3,078 | 0 |

- **Coins with rows:** XLM from w8 (May 2018) to w18, LINK from w13 (January 2020), UNI w17 and w18. SOL and SHIB none (the first 90 days).
- **Reasons:** first 90 days 2,856; history shorter than the warm-up 128; holes in XLM's spot prices 90 (46, 122 and 9 days: w5, w6, w7: May 2017 to April 2018); the engine stopped 4 (XLM w8, four daily strategies, not ready after the warm-up because of the same hole).
- **Against the committed summaries:** 13 of the 42 strategies have one for these coins (13 of v8's 15); 177 windows are in both, 177 identical (trades and net return). 27 windows are here and not there (18 on LINK, 8 on XLM, 1 on UNI; all 13 strategies have at least one), all 27 left out then, with that reason written, by the longer warm-up asked before 2026-12-04 (for one strategy 950 days asked, 475 today). None is there and not here. The other 29 strategies have no committed summary on these coins: not compared, same code and same prices.
- 84,893 rows in `days.csv.gz`. No gain was judged.

**What the committed summaries are (corrected 09:45 Paris):** those of v8's FINAL TEST (`04_backtest/<run>/final_XLM-SOL-DASH-UNI-LINK-FET-SHIB/`, run from 2026-12-02 22:23 to 2026-12-03 00:52 UTC, on Kraken spot prices), not test 3's own records (joined prices, 22 and 23 December, never committed). I told two sessions that test 3's old records had the 27 gaps too: that was wrong and is taken back.
