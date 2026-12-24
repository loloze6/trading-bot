# Running the bot's strategies on other coins: how to use `bot_at_the_time.py`

The bot's own engine, not one line changed, reads other coins' prices from a private copy of the code outside git. State on 2026-12-24, 02:20 Paris: `run` has done 67 of 77 strategies without a failure; `judge` was only tried on partial files for crashes, its figures not read, so **not proven yet**.

**1. The private copy** (374 MB; from the repository's root; `local_data` left out on purpose: the engine reads its prices there)
```
R=$HOME/replica; mkdir -p $R/strategy_designer_v2/steps_cards
tar cf - --exclude=trading-bot/local_data trading-bot live_preparation/coin_choice strategy-research/tools | tar xf - -C $R
cd strategy_designer_v2/steps_cards && tar cf - common components 03_test_plan 04_backtest/helper 04_backtest/windows orchestration/common_record/helper orchestration/combine/helper orchestration/components | tar xf - -C $R/strategy_designer_v2/steps_cards
```
**2. Before `data`:** `share/candles.py`, `unseen_coins.py fetch`, `unseen_breakouts.py fetch` (the lists of the time, 4 minutes); `choose_trades.py` once (`jobs` and `judge` read its cache `~/study_cache/replay_days.pkl`).
**3. `data`** writes the prices, **`jobs`** the list (strategy, coins, windows), **`carry`** the stopped coins' last price, **`run`** the coin-days, **`judge`** the tables. Always with the venv's python.
**4. To resume:** start `run` again: a strategy with its file in `bot_at_the_time/` is skipped, one cut in the middle starts again. Never two at once (both would take the same strategy). `run 2` does two only: start with that.
**5. Time, 4 processes on 4 cores:** 1.0 s a strategy, coin and window on 1d and 4h, 3.0 s on 1h (one hourly strategy measured).

## To feed other coins or other years
- One file a coin and bar: `~/replica/trading-bot/local_data/kraken_<COIN>USD_<1d|4h|1h>.csv`, columns as `data()` writes them, and a line for each in `coverage.yaml`. The name says Kraken whatever the source.
- The strategies held to 2021 read only prices, volume, number of trades: no funding or other file. Check it again for those held later (`_config.json`, the components' classes).
- 2021 is written in many places: the fetches behind the lists of the time (`share/candles.py`, `unseen_coins.py`, `unseen_breakouts.py`), the two cuts in `data()`, the filter in `jobs()`, the assertion in `one()`, the filter and the days in `judge()`. Move them all to the end allowed, and keep the assertion: it is the guard.
- Give each coin its history BEFORE the first window too: warm-up reads it, and the engine leaves a coin out for its first 90 days.

## Traps met
- `PRICE_SERIES` is read when the engine is imported: unset it means `spot`, but `joined` in the environment points to other prices. `engine()` sets `spot` first and asserts that the code and data are the copy's; keep those assertions.
- Plans are found in the REAL repository (`jobs`), the engine runs in the copy: the two import modules of the same names, so never in one process.
- Missing `strategy-research/tools` makes every run fail (`recorder` not found).
- The replay leaves out the first day of each window, so compare books on the same days.
- `ret` of the coin-days already has the engine's cost in it: `judge` adds it back, then charges its own.
- A coin entering or leaving the list is a trade: charged in `judge`, not in the engine.
- Fewer coin-windows run than asked is normal (young coins, warm-up); an empty "not run" list is what says nothing failed.

- **The engine leaves out WHOLE a window a coin does not finish** (`coins.left_out`), so a coin that stops vanishes with its loss. Found by the session running 2022-24. To 2021: 4 coins, 104 coin-windows asked (BCC, BCHSV, BCHABC, LEND). `carry` writes the last price on, `dead` runs those windows; the coin counts to its last day and is sold the day after.
- Holes in the monthly archive files: checked, none of a day or more in a window run to 2021 (COCOS and BTCST have 4 days out, trading stopped for a change of unit; neither is run).

## Not met here, to check for 2022-2024
- A ticker used again for another coin: LUNA on Binance after May 2022 is not the coin that fell. Joined, the two make a false jump.
- Perpetuals have shorter histories than spot: more coins fall to the warm-up. Coins quoted by the thousand (1000SHIB) have another name than on spot.
