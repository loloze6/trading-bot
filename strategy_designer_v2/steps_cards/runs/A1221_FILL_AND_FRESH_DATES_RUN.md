# A1221: fill the data, then rerun the fresh dates (session A, 2026-12-21)

The operator's choice (2026-12-21, through the designer): **"fill the data first, then rerun fresh dates"**, option (a)
of `A1220_NEXT_VERSION_RUN.md` section 6. Branch `a1221-fill-and-fresh-dates`, from `2f8c9a6fe52`. Nothing here
touches the live file (`trading-bot/portfolios/v8_24coins/portfolio.json`).

## 1. The fill (written before it starts)
**Purpose:** the hourly, 4-hour and daily Kraken files of the 25 portfolio coins (the common records' coins) carried
from their last row (hourly and 4-hour 2026-11-17, daily 2026-11-26) to **2026-12-20**, the last finished UTC day when
the fill starts, by the files' own source and the existing tools, so that every strategy of v27 and v24 can be read on
the same fresh dates.

**How** (`a1221_fill_and_fresh_dates/fill.py`; the tools' functions imported unchanged, nothing in `trading-bot/`
changed but the data files and `coverage.yaml`):
- hourly: Kraken's public Trades made into hourly bars (`extend_kraken_hourly.trade_bars`, `row`). The tool checks a
  coin's trades against the archive's last published day before using them; no archive quarter is published after
  2026-11-17, so the same check (`same`: prices equal, volume within 1e-9, trade count equal) is made against the
  file's own last day, itself written from the trades and checked against the 2026Q3 archive. On **ETH, XRP and LTC**
  the check covers 3 days (72 hours), as BTC and ZEC were checked on 2026-12-20. A coin whose check differs gets nothing.
- 4-hour: rebuilt from the hourly file by `derive_kraken_bars.derive`. Checked before the fill: re-deriving today's
  hourly files gives the 25 stored 4-hour files byte for byte, so the rebuild can only add rows.
- daily: `extend_kraken_daily.extend` (Kraken's public daily candles; days present must have equal prices).
- proof that no row changed: every file must start with its bytes at `2f8c9a6fe52`, checked before each commit
  (`fill_proof.json`), and `git diff --numstat 2f8c9a6fe52` shows 0 deleted lines per file.
- one commit per coin; a tracked background task; the order: the daily files (a minute), then the hourly coins from the
  fewest trades to the most (BTC last, about 2.5 hours).

**Expected outcomes:**
- **F1:** every coin's check is equal; the 25 coins' hourly and 4-hour files reach 2026-12-20, the daily files too;
  about 6 to 7 hours (the estimate of `A1220_NEXT_VERSION_RUN.md`: 15,100 calls).
- **F2:** one or more coins' check differs: those coins are not filled; the fresh-dates window of a strategy reading
  them stays at 2026-11-17 (the forward record's rule: the last day every file read covers).
- **F3:** Kraken refuses or slows the calls (its rate limit): the fill stops part way; the coins done are committed and
  the rest resume from the saved progress.

**Why this can't leak:** only finished days are written (2026-12-20 was finished when the fill started); an hourly
bar holds only its own hour's trades and is stamped with the hour's start; a 4-hour bar holds only its four hours; the
engine hands each bar's decision the rows up to that bar.

**What happened: F1.** 09:48 to 16:09 UTC (6 h 20 min, the task stopped three times by its 2-hour limit and resumed
from the saved progress, nothing lost).
- daily: the 25 coins, 24 days each (2026-11-27 to 2026-12-20); on every coin the 696 days present were equal
  (`039f65ce350`).
- hourly and 4-hour: the 25 coins, 792 hours each (2026-11-18 00:00 to 2026-12-20 23:00; LDO 779: 13 hours with no
  trade, no row, as the file already had: 29 such hours from 2026-08-01 to 11-17); every check 0 differences (24 hours each; 72 hours on ETH, XRP and LTC). One commit per
  coin, `42182e64659` (GRT) to `1c9f0f4824f` (PEPE). PEPE was left out of the first launch by a mistake in the coin
  list, seen at the check and filled last.
- new last row: **hourly 2026-12-20 23:00, 4-hour 2026-12-20 20:00 (the bar of 20:00 to 24:00), daily 2026-12-20**, on
  the 25 coins.
- proof: the 75 files each start with their bytes at `2f8c9a6fe52`; `git diff --numstat 2f8c9a6fe52 -- trading-bot`:
  76 files (the 75 and `coverage.yaml`), 25,637 lines added, 0 deleted; no other file in `trading-bot/` changed.
- not done: the other coins with Kraken files (not in the portfolio); the rerun comes first.

## 2. The rerun (after the fill)
v27 and v24, every strategy, by `a1220_next_version/fresh_dates_test.py --name fresh_dates_2026-09-01_filled`, on
the window the forward record gives (the last complete day every file the version reads covers). The expected outcomes
are those of `a1220_next_version/fresh_dates_expected.md` (commit `e431d550708`, written before the first run),
unchanged. The daily strategies' days to 2026-11-17 are read a second time (the first run, 2026-12-21).

## 3. The reading
(after the rerun)
