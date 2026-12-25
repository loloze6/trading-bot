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
