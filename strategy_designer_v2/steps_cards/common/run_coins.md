What "the market of a run" is: the coins of the run's own list (operator, 2026-12-17: "I would have prefer the
component to have raw data of the market (coin in used in the backtest/live traded list of coin) - at least the close /
volume for each coin, even better of all ohlcv. And then make the aggregation into the component itself"; built
2026-12-18, `runs/NIGHT_20261218_MARKET_RAW_RUN.md`). Read by the bot's feed family `other_coins`
(`trading-bot/data/other_coins.py`), the components that read it (`strategies/strategy_components.py`, "THE RUN'S
COINS"), step 4 and the records' runners (who give the list), the live run, and `data_available.md`'s row "macro and
other markets".

**The market of a run is the coins of the run's own list: the coins the run trades.** A strategy on one coin reads its
coin's own bars, as always, and the bars of the other coins of its run's list, each coin as it traded, raw (each bar's
open, high, low, close and volume). It reads them together, by their place in the list, never one coin by name; what
it makes of them (an average, a count, a rank) is its components' own measure.

| Run | Its list: its market | Who gives the list |
|---|---|---|
| a research run (`run_idea`, step 4) | the run's coins: its 12 drawn coins with `--data-use 2` (`data_use.md`), else the plan's coins | step 4's helper (`04_backtest/helper/run_backtest.py`: every call's protocol carries `coin_list`) |
| the unseen test on coins (`unseen_test --coins`) | the plan's unseen coins (`unseen_coins.md`) | the same helper, given `--coins` |
| a common record (step 9) | the 25 coins of the common records (`coins.py`, `common_record_coins()`, `RECORDED`; `portfolio_group()` has 35 since 2026-12-18) | `orchestration/common_record` (`backtest`, the same protocol) |
| a final test (step 12) | the final coins (`coins.py`, `FINAL`: 4 today) | `orchestration/combine/helper/final_test.py`, through the common record's runner |
| the live portfolio | the portfolio's coins (`portfolio.json`, `coins`: 24 in `v8_24coins`, the file the host trades per `live_file_records.py`; `deploy/trading_bot/install.sh` writes `v8_20coins`, 20 coins) | `trading-bot/live/` (the run's own candles of its coins: no other coin is fetched) |
Open (found 2026-12-21, not decided): `live_file_records.py` and `deploy/trading_bot/install.sh` name different
portfolio files (`v8_24coins`, `v8_20coins`); which one the host runs is not known here.

**The words**
| Word | Meaning |
|---|---|
| the run's list | the coins a run trades, given by the run's caller before the run (the table above); fixed for the run |
| the other coins | the list without the coin a backtest trades; the coin traded need not be in the list (then every coin of the list is another coin) |
| a coin with no bar at a bar | not listed yet, in its first 90 days (`data_use.md`: "never used"), an hour without a trade, its file ended, days outside its file's coverage: its values are empty there; a component decides what an empty value means (the components of the bot: the coin does not count at that bar) |

**Consequences, named plainly**
1. **A measure of the market must hold for any list size** (12, 25, 4, 24, or 2 unseen coins): a share, an average, a
   rank, a third of the coins, never a count or a sum over coins.
2. **A result on a short list is noisier**: an average over 4 coins moves more than over 25; the same idea gives other
   numbers on another list. A run's result is about its own list.
3. **The market of a research run is not the live portfolio's**: an idea found on 12 drawn coins is then tested on the
   25 portfolio coins (the common record) and on the final coins, as every idea is; live, its market is the portfolio's
   own coins.
4. **A coin's bars are read only at the traded coin's bars**: the strategy decides on its own coin's bars; a bar where
   the traded coin has none is not seen (the next bar's move then spans both, for every coin alike).

**Why this cannot leak**
- The list is fixed before the run by its caller (drawn, the portfolio group, the final group, the portfolio).
- A row stamped T holds each other coin's bar T, read from its file by the price's own path (coverage, holdout seal
  guards) and built by the one candle engine: closed by T + bar, when the strategy decides on its own bar T. Whether a
  coin has values at T depends only on its file (its first day, before T; its bar at T).
- It enters the strategy through the bot's feed path, whose causality guard refuses a row whose bar would end after the
  traded bar's close. Tested (`trading-bot/tests/test_other_coins.py`): cutting the other coins' files after a day
  changes no value and no decision before it.
