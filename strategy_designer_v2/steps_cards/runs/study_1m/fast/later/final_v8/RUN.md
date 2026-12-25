# V8's own final test, on whole records (2026-12-25, asked by the study session)
**The test:** `orchestration/combine/final_tests/final_XLM-SOL-DASH-UNI-LINK-FET-SHIB.json`, made on 2-3 December on Kraken spot prices; v8 went live on its answer (all five checks met: Sharpe 1.479, 1.104 above holding, 1.376 with the worst window left out, Calmar 1.312, 1.42 trades a day).
**The count** (the size session's, `tables/count.csv`, remade here before the run): 1,766 coin-windows asked for by today's rule, 163 absent without a reason valid today (9 %): 122 by the longer warm-up of that time, 40 on dates not fetched then (hourly and 4-hour, 2026), 1 where the engine stopped (XLM w8).

## Rules, written before anything is run
- **Run only the 163,** same plans and configs, Kraken spot, the engine's costs, today's warm-up, in `/root/final_v8` (nothing shared is written). Price files cut at 2026-08-31.
- **Proof first:** for each of the 15 strategies, windows w24 and w28 on LINK and SHIB, where the old test has them, must come back identical, bar by bar and trade by trade.
- **The reading, once,** by the test's own code (`final_test.portfolio_checks`, `update.measure`), on the old records first (it must give the published figures back), then on the whole ones; both side by side, by coin and by year, the holes counted. The 4 windows the old test has and today's rule would not ask are KEPT in both: this reading only adds.
- **The pass line is December's:** the five checks of step 6 (Sharpe above 0; above holding's; above 0 with any window left out; Calmar above 0.75; at least 0.01 trade a day). Nothing else decides. If it no longer passes, the study session is told at once.
- **Closed:** ICP, CVX, QNT, MANA; every day since 2026-09-01 (the old records' last bar is checked first).
**Expected:** it still passes the five. Sharpe between 1.35 and 1.65, about 1.5: the most missing are two daily strategies that weigh a lot (077-01, a third; 067-02, a ninth) in the first year or so of each coin, which should add a little; the 40 of 2026 are hourly and 4-hour ones, which lost after costs on the bot's coins that year, and take a little away. Calmar is the closest to its line: between 1.1 and 1.5. Holding hardly moves (nearly all these coin-days already had another strategy).
**What it cannot say:** whether v8 will gain. These coins are used, and I have already read v8 on five of them since 2022 (`../two/`), with another match and another cost scale: the guess above is not blind.
**Why this can't leak:** finished plans; each window by the engine on data up to each bar; no day after 2026-08-31 in the folder it reads (asserted).

## Before the reading (10:05 Paris)
- **The count agrees:** remade here from the price files, the same windows asked for; 163 absent without a reason.
- **The published answer comes back exactly** from the old records with the test's own code (the five figures, gap 0).
- **Proof: 106 of 110 tables identical, bar by bar, 792 trades in them.** The 4 that differ are one strategy, 001-01 (RSI), by a rounding: position 0.2202 then, 0.2206 now, on some bars. Its warm-up is longer today, and an RSI remembers its first days. **It has no missing window, so nothing of it is run or changed;** the 14 strategies that are run all come back identical. (I had written "must come back identical" for all 15: it does not for that one.)

## The reading (10:00 Paris, 2026-12-25; read once): v8 still passes the five
162 of the 163 windows run and added; XLM w8 of strategy 032-01 stops again (not ready after its warm-up, the hole in XLM's prices of early 2018). Added by year: 2018 6, 2019 18, 2020 9, 2021 11, 2022 27, 2023 31, 2024 21, 2026 40 (one of 2018 stopped).

| Check of step 6 | Line | December, with holes | Whole | Passed |
|---|---|---|---|---|
| Sharpe | above 0 | 1.479 | **1.496** | yes |
| Sharpe less holding's | above 0 | 1.104 | **1.101** | yes |
| Lowest Sharpe, one window left out | above 0 | 1.376 | **1.396** | yes |
| Calmar | above 0.75 | 1.312 | **1.362** | yes |
| Trades a day | at least 0.01 | 1.42 | **1.51** | yes |

Yearly +18.2 -> +18.8 %, worst fall 13.9 -> 13.8 %, 3,258 days both, coin-days 15,095 -> 15,336. The move of the Sharpe, +0.017, is inside its own error (0.038; the Sharpe's is 0.33).

| Sharpe | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (to August) |
|---|---|---|---|---|---|---|---|---|---|---|
| December | 3.12 | 1.38 | 0.05 | 2.42 | 1.71 | -0.33 | 2.40 | 2.82 | 0.43 | -0.52 |
| Whole | 3.12 | 1.44 | 0.21 | 2.45 | 1.78 | -0.24 | 2.37 | 2.86 | 0.43 | **-0.77** |

| Sharpe | DASH | FET | LINK | SHIB | SOL | UNI | XLM |
|---|---|---|---|---|---|---|---|
| December | 0.76 | 1.76 | 1.10 | 0.82 | 0.84 | 0.71 | 0.94 |
| Whole | 0.78 | 1.71 | 1.18 | 0.67 | 0.83 | 0.70 | 0.92 |
| Holding, whole | 0.27 | 0.68 | 0.71 | 0.04 | 0.31 | 0.12 | 0.29 |
| Windows added | 15 | 23 | 33 | 25 | 25 | 25 | 16 |

- **The holes did not make v8's answer.** Each coin stays above 0 and above holding.
- **What gets worse is 2026** (-3.1 to -5.9 % a year over 8 months): the 40 windows of the hourly and 4-hour strategies whose prices were not fetched in December lost. SHIB loses most of all (0.82 to 0.67).
**Expected:** passes; Sharpe about 1.5 (1.35 to 1.65), Calmar 1.1 to 1.5, holding hardly moves, 2026 a little worse. All as written.
**Limits:** the hourly and 4-hour files of DASH and FET stop at 2025-12-31, so their 2026 is still absent, by lack of data; the engine's costs, not the measured ones; spot prices; coins already used. It says the December answer was not made by the holes, not that v8 will gain.
**For the checker:** `tables/new_chart_bars.csv.gz` and `new_chart_trades.csv.gz` (the 162 windows as the engine gave them), `added.csv`, `count.csv`, `reading.json`; December's records are in `04_backtest/<run>/final_XLM-SOL-DASH-UNI-LINK-FET-SHIB/`.

| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| v8's final test of December had 9 % of its windows missing; on whole records it still passes its five checks | Sharpe 1.479 -> 1.496 (move's error 0.04), Calmar 1.312 -> 1.362 | 2017-26, 7 coins | the missing ones were in each coin's first year (longer warm-up then) and in 2026 (prices not fetched) | 2026 is worse than was shown: Sharpe -0.52 -> -0.77 | the live version's go stands on its own test | `later/final_v8/RUN.md` |
