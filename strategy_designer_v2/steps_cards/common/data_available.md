The data the workflow can test an idea on (Kraken; folds by year; each fold has its windows). A coin is run only in
the windows where it has data; the others are skipped.

**Bar sizes** (2026-11-18; counted 2026-12-21): the files hold daily, hourly and 4h bars (4h since 2026-12-15) for 66
coins (daily to 2026-11-17, 2026-11-25 or 2026-11-26; hourly and 4h to 2025-12-31, 2026-11-17 or 2026-11-26). Any other
bar size is built from the largest of them that divides it evenly: 2h from the hourly bars, 12h from the 4h bars (`trading-bot/data/coverage.py`, `data_bar`). The daily files are the hourly bars added up by day (measured:
identical on 2,921 days for each default coin).

**The coins with data in each fold** are derived from the files, never written by hand (`common/data_coins.py`; line
E37, the operator 2026-12-21): a coin with data has a daily file; its windows in a fold (A to D,
`trading-bot/backtest/research_folds.py`) are those `data_use.md`'s section 3 uses, the warm-up aside (after its first
90 days, no hole of more than one day, the file reaching the window's last day). The same list is what step 7 lets a
line name (`07_common/helper/analyse.py`, `data_coins.coins()`). It replaces the hand list of 2026-11-18 (19 coins; 15
of them equal to this rendering, 4 listed with fewer windows than the files give: `runs/E1221_COINS_RUN.md`).

<!-- the coins with data in each fold: rendered by common/data_coins.py from the files; never edited by hand -->
66 coins with a daily file; for each, how many of the fold's 6 windows it is used in (blank: none).
| Coin | A | B | C | D |
|---|---|---|---|---|
| AAVE | 6 | 1 | 1 | 6 |
| ADA | 6 | 5 | 4 | 6 |
| ALGO | 6 | 3 | 2 | 6 |
| ALICE | 3 |  |  | 6 |
| APE | 3 |  |  | 6 |
| APT | 2 |  |  | 6 |
| ARB | 1 |  |  | 6 |
| ATOM | 6 | 4 | 3 | 6 |
| AVAX | 5 |  |  | 6 |
| AXS | 6 | 1 | 1 | 6 |
| BAT | 6 | 3 | 3 | 6 |
| BCH | 6 | 6 | 6 | 6 |
| BTC | 6 | 6 | 6 | 6 |
| CFX | 6 | 1 |  | 6 |
| CHZ | 6 | 3 | 3 | 6 |
| COMP | 6 | 2 | 1 | 6 |
| CRV | 6 | 2 | 1 | 6 |
| CVX | 5 |  |  | 6 |
| DASH | 6 | 6 | 6 | 6 |
| DOGE | 6 | 3 | 2 | 6 |
| DOT | 6 | 2 | 1 | 6 |
| DYDX | 6 |  |  | 6 |
| EGLD | 6 | 2 | 1 | 6 |
| ENS | 5 |  |  | 6 |
| ETC | 6 | 6 | 6 | 6 |
| ETH | 6 | 6 | 6 | 6 |
| FET | 4 |  |  | 6 |
| FIL | 6 | 1 | 1 | 6 |
| FLOW | 6 | 1 | 1 | 6 |
| GALA | 6 |  |  | 6 |
| GRT | 6 | 1 | 1 | 6 |
| ICP | 4 |  |  | 6 |
| IMX | 5 |  |  | 6 |
| INJ | 6 |  |  | 6 |
| JASMY | 5 |  |  | 6 |
| LDO | 4 |  |  | 6 |
| LINK | 6 | 3 | 3 | 6 |
| LPT | 6 | 1 |  | 6 |
| LTC | 6 | 6 | 6 | 6 |
| MANA | 6 | 2 | 1 | 6 |
| NEAR | 3 |  |  | 6 |
| OCEAN | 6 | 1 |  | 6 |
| ONDO |  |  |  | 4 |
| OP | 4 |  |  | 6 |
| PAXG | 6 | 3 | 2 | 6 |
| PEPE | 1 |  |  | 6 |
| QNT | 4 |  |  | 6 |
| QTUM | 6 | 5 | 5 | 6 |
| RUNE | 6 | 2 | 1 | 6 |
| SAND | 6 | 2 | 1 | 6 |
| SHIB | 5 |  |  | 6 |
| SNX | 6 | 2 | 1 | 6 |
| SOL | 6 |  |  | 6 |
| STORJ | 6 | 2 | 1 | 6 |
| STX | 6 | 3 | 2 | 6 |
| SUI | 1 |  |  | 6 |
| SUSHI | 6 | 2 | 1 | 6 |
| TAO |  |  |  | 3 |
| TRX | 6 | 2 | 2 | 6 |
| UNI | 6 | 1 | 1 | 6 |
| XLM | 6 | 6 | 5 | 6 |
| XMR | 6 | 6 | 6 | 6 |
| XRP | 5 | 6 | 6 | 6 |
| XTZ | 6 | 4 | 4 | 6 |
| YFI | 6 | 1 | 1 | 6 |
| ZEC | 6 | 6 | 6 | 6 |
<!-- end of the rendered coins -->

## What a strategy can read, per information (2026-12-17; rendered into steps 1 and 2)
**The steps' picture of the data is derived, never written in a prompt:** for each piece of information the table
below says, in plain words, what a strategy can read and what still cannot be tested. Code (`target_box.py`,
`data_text`) renders the rows of the information **provided** (next section: what a strategy is handed) into the
data block of steps 1 and 2 (`{{DATA_PROVIDED}}`) and the rule of `idea_definition.md` (`{{DATA_RULE}}`): a provided
row gives what a strategy reads; a row not provided gives what it cannot read; every row's last column gives what
cannot be tested even when it is provided. Information that becomes provided (a new column handed, a new feed)
reaches the steps with no other edit; a branch adds its row here.
| Information | What a strategy can read, in plain words | What cannot be tested |
|---|---|---|
| price | each bar's open, high, low and close of the coin it trades | |
| volume | each bar's traded volume of the coin, and the number of trades in the bar (so the average size of a trade) | who traded (no trade one by one, no trader's identity) |
| trades and the order book | the coin's perpetual future on the venue, each day: the volume takers bought and the volume they sold (daily bars) | the order book; buying against selling within a day |
| derivatives | the coin's perpetual future on the venue: its funding paid over each bar (each hour, or a day's on daily bars), the contracts open at each day's end, the volume liquidated each day; and bitcoin's options-implied volatility (DVOL) at each day's end, for every coin; and the price of leverage: the rate traders pay on Bitfinex to borrow dollars for 30 days to trade on margin, at each day's end, for every coin | the futures' premium over spot (basis); each coin's own options |
| on-chain | what the coin's own blockchain records | |
| sentiment and news | the market's mood: the Fear and Greed index, one value a day, read the day after; the attention a coin gets: the views of its Wikipedia article each day, read two days after (8 coins: BTC, ETH, LTC, DOGE, XRP, BCH, FIL, ALGO) | the news |
| macro and other markets | the other coins of the run's own list at the same time (the market of a run is the coins it trades: 12 drawn coins in a research run, 25 in a common record), each one's bars (open, high, low, close, volume), read together, never one coin by name: how the coins moved on average, how many rose or fell together, the coin's place among them, the coins that moved most; the S&P 500, the VIX and the US 10-year and 2-year yields at each day's close, read the next trading day | one named coin's own bars (BTC's trend for an altcoin, a spread between two named coins); a coin outside the run's list |
| calendar | the time of each bar: its hour, weekday and date | |

## The information the data provides (2026-12-04; topic 61, the designer's amendment)
**The information the workflow's data provides is the set of `idea_category.md` question 1 values that the bar files
the backtest reads hold.** Derived by code from the files themselves, never a hand list (`target_box.py`,
`available_information`): the Kraken bar files (`trading-bot/local_data/kraken_*.csv`, the files above), each column
that the engine hands a strategy (`handed_bar_columns`) and that has a value on at least one bar and is not 0 on every
bar, classed by the table below (the classing rule of `idea_category.md`: columns to
information). **Provided means a strategy can read it:** until 2026-12-17 the backtest gave a strategy one coin's bars
only, so **macro and other markets** (another coin, BTC's trend for an altcoin) was not provided, though the files hold
several coins (2026-12-06, the operator's go: `loop20261206_r01_run`, a variety run aimed at it, stopped at step 1, "not
researchable": each coin is tested on its own bars). **Since 2026-12-18 (branch `night20261218-market-raw`,
`runs/NIGHT_20261218_MARKET_RAW_RUN.md`; the night before's market of 25 fixed coins replaced) a strategy reads the
other coins of its run's own list, raw** (`run_coins.md`): each other coin's candle at each bar, built by the bot from
these same files (`trading-bot/data/other_coins.py`, the feed family `other_coins`); its components aggregate them.
The family is classed below and counts as provided when it holds a value (`target_box.py`, `feed_columns`). A strategy
reads no coin by name and no coin outside its run's list.
**Since 2026-12-17 (the data map, branch `night20261217-data-map`, `runs/NIGHT_20261217_DATA_MAP_RUN.md`) a feed the
bot fetches from outside and stores (funding, fear and greed) counts too**, when the feed, built from the local files
for the first portfolio coin (bitcoin) on the Kraken venue over the last 90 days of its daily file, holds a value
(`target_box.py`, `feed_columns`; the venue's drop list is not read: Open below; the backtest reads the
file the engine's own fetcher names, e.g. the Kraken venue reads funding from `krakenfutures_<SYMBOL>_funding_1h.csv`).
The backtest reads those files only, inside their coverage (`trading-bot/local_data/README.md`, 3.3b): a window before
a coin's first rate is not run. The funding files (48 coins) hold Kraken Futures' own hourly rates from 2025-12-10 and,
before them, Binance's (a declared stand-in, per hour) from each contract's listing (BTC 2020-01-01; most coins 2020).
| Column | Information | Why |
|---|---|---|
| timestamp | calendar | the time itself |
| close_time | calendar | the bar's end time |
| open | price | |
| high | price | |
| low | price | |
| close | price | |
| volume | volume | the quantity traded in the bar |
| quote_asset_volume | volume | the same quantity in dollars |
| number_of_trades | volume | a count per bar, not the trades one by one: no size, no aggressor side; the bars handed to a component do not carry it (the engine's candles are OHLCV only): read through the feed `trade_count` (2026-12-17) |
| taker_buy_base_asset_volume | trades and the order book | the aggressor side (buying against selling volume) |
| taker_buy_quote_asset_volume | trades and the order book | the same in dollars |
| funding | derivatives | the perpetual's funding rate |
| other_coins | macro and other markets | a feed family: each other coin of the run's list, its candle at the bar (`other_<field>_<k>`), built by the bot from the coins' files |
| funding_rate | derivatives | the perpetual's funding paid over the bar (its hourly rates summed over the bar: an hour's rate on 1h bars, the day's funding on 1d bars), a feed read from `local_data/krakenfutures_<SYMBOL>_funding_1h.csv` on the Kraken venue (2026-12-17) |
| taker_buy_volume | none: fetched, not yet usable | readable by a backtest, not counted as provided (the data map's checklist, 2026-12-17): no known live source (Binance's API refuses this machine) and another market's flow (Binance spot: median correlation 0.10 with the venue's own). The volume bought by takers (the aggressor side) per day on the coin's Binance spot pair, a feed read from `local_data/binance_<PAIR>_taker_1d.csv` (2026-12-17; daily bars only) |
| taker_total_volume | none: fetched, not yet usable | the whole volume per day on the same pair, the same feed's second column (as `taker_buy_volume`) |
| perp_buy_volume | trades and the order book | the takers' buying volume per day on the coin's Kraken Futures perpetual, a feed read from `local_data/krakenfutures_<SYMBOL>_analytics_1d.csv` (2026-12-17; daily bars only) |
| perp_sell_volume | trades and the order book | the takers' selling volume per day on the same perpetual, the same feed's file |
| liquidation_volume | derivatives | the volume of positions closed by force per day on the same perpetual |
| open_interest | derivatives | the contracts open at each day's end on the same perpetual (from 2023-03-07) |
| sp500 | macro and other markets | the S&P 500's daily close (FRED), a market-wide feed read from `local_data/fred_SP500_1d.csv`, each close stamped when FRED publishes it (2026-12-17) |
| vix | macro and other markets | the VIX's daily close (FRED), from `local_data/fred_VIXCLS_1d.csv`, the same way |
| dvol | derivatives | bitcoin's options-implied volatility (Deribit's DVOL), one value a day, a market-wide feed read from `local_data/deribit_DVOL_BTC_1d.csv` (2021-03-24 on), each value stamped at its day's end (2026-12-17) |
| trade_count | volume | the trades counted in the bar (the price file's `number_of_trades`, added up over the run's bar), a feed on the run's bar (2026-12-17) |
| fear_greed | sentiment and news | the Fear and Greed index, a feed read from `local_data/fear_greed_daily.csv` (2018-02-01 on; written 2026-12-17 by `tools/fetch_fear_greed.py`), used one day after its date |
| bitfinex_usd_lending | derivatives | Bitfinex's 30-day dollar loan rate (a rate per day, the day's last loan), a market-wide feed read from `local_data/bitfinex_fUSD_p30_1d.csv` (2016-07-31 on), each day stamped at its end (2026-12-18) |
| us_10y_yield | macro and other markets | the US 10-year Treasury yield's daily close (FRED DGS10), a market-wide feed read from `local_data/fred_DGS10_1d.csv` (2016 on), stamped when FRED publishes it (2026-12-18) |
| us_2y_yield | macro and other markets | the US 2-year Treasury yield (FRED DGS2), from `local_data/fred_DGS2_1d.csv`, the same way |
| wiki_views | sentiment and news | the views of the coin's Wikipedia article each day, its redirects summed, a per-coin feed read from `local_data/wikipedia_<SYMBOL>_views_1d.csv` (8 coins), each day stamped at the end of the next (2026-12-18) |
A column with values that the table does not class is reported beside the result (`unclassed`), not guessed.
Measured 2026-12-04 (85 Kraken files, 19 coins): values in timestamp, open, high, low, close, volume, close_time,
quote_asset_volume, number_of_trades; the taker-buy columns are empty, `ignore` is always 0. **Provided: price,
volume, calendar.** Not provided: trades and the order book, derivatives, on-chain, sentiment and news, macro and other
markets (no strategy reads another asset's bars; above) (a funding feed and a Fear and Greed fetcher exist in the bot, but no file of them is
read for the workflow's coins).
Measured 2026-12-17 on branch `night20261217-market-layer` (`target_box.available_information()`): **Provided: price,
volume, macro and other markets, calendar**; unclassed: none.
Measured 2026-12-17 on branch `night20261217-data-map` (session 3's layer merged): **Provided: price, volume,
derivatives, macro and other markets, calendar**; unclassed: none. With the taker volume files (series 2, the same
night): **price, volume, trades and the order book, derivatives, macro and other markets, calendar**; with the Fear and
Greed file (the same night): **price, volume, trades and the order book, derivatives, sentiment and news, macro and
other markets, calendar**.
Measured 2026-12-17 03:30 on branch `night20261217-data-map` (session 3's rule `762984d5b46` merged; `feed_columns`
reads a market-wide feed under its own name, as the engine does): **Provided: price, volume, trades and the order
book, derivatives, sentiment and news, macro and other markets, calendar**; unclassed: none. Information "none:
fetched, not yet usable" is a feed a backtest can read that fails the data map's checklist (a map row, a no-leak note,
a rerun proof, a live need): it is never rendered as provided.
Merged 2026-12-18 (session C on session B's line, branch `night20261218-data-on-market-raw`): the family
`other_coins` in place of the three market columns, with every outside feed above.
**Why this cannot leak:** it reads which columns hold values, never a value used by a decision.
Settled (2026-12-21, line E37): step 7's `analyse.py` took the coins a line may name from every word of 2 to 5 capital
letters in this card (22 words, some not coins); it now reads `data_coins.coins()`, the coins with a daily file (above).
Open (found 2026-12-21, not decided): `feed_columns` judges a feed from one coin only (bitcoin, the last 90 days) and
does not read the venue's drop list, so a per-coin feed counts as provided for every coin when bitcoin has it.

## What the data gives a component, and its version (session E, 2026-12-18; for the components step)
**What the data gives a component is the rows it is handed at a bar:** the bar's columns and the feeds' columns merged
into them, each built as the bot's data code builds it (which feed, which column, how a feed's prints become one value
per bar). It is narrower than the information above: the same column can give more or less (on 2026-12-17 a daily bar's
`funding_rate` was the day's last hourly print; since `93fdec8ce4a` it is the funding paid over the bar).
**Its version** is the version of that code, so it is read from the code, never written by hand: the first 12 hex
digits of the SHA-256 of `trading-bot/data/data_manager.py`, `trading-bot/data/feed_registry.py` and every file of
`trading-bot/data/fetchers/` (`common/lib.py`, `data_version`). Any change to that code changes the version, also a
change that gives a component nothing new: a "cannot build" that is a limit of the data is then asked once more for
nothing (one model call; `components/card.md`, "A limit of the data").
