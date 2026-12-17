The data the workflow can test an idea on (Kraken; folds by year; each fold has its windows). A coin is run only in
the windows where it has data; the others are skipped.

**Bar sizes** (2026-11-18): the files hold daily and hourly bars for the 19 coins (daily to 2026-11-17, hourly to
2025-12-31). Any other bar size is built from the largest of them that divides it evenly: 4h, 2h or 12h from the
hourly bars (`trading-bot/data/coverage.py`, `data_bar`). The daily files are the hourly bars added up by day (measured:
identical on 2,921 days for each default coin).

The coins with data in each fold (the same on daily and hourly bars):

- All four folds A, B, C and D: BTC, ETH, LTC, XMR, XRP, ZEC (the default data).
- Folds A and D, and part of B and C: ADA, DOGE, LINK, TRX, UNI, AAVE (in B and C: ADA 8 of 12 windows, DOGE 5,
  LINK 6, TRX 4, UNI 2, AAVE 1).
- Folds A and D only: AVAX, SOL, INJ, NEAR (NEAR in fold A: its last window only).
- Fold D only: SUI, TAO, ONDO.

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
| volume | each bar's traded volume of the coin | |
| trades and the order book | how much of each bar's volume was bought against sold, on the coin | |
| derivatives | the coin's perpetual future: its funding rate | |
| on-chain | what the coin's own blockchain records | |
| sentiment and news | the market's mood: a sentiment index, the news | |
| macro and other markets | the crypto market as a whole at the same time: its move over each bar (the average move of 25 large coins, each counting equally) and the coin's place among those coins | another single coin's own bars (one coin leading another, a spread between two coins) |
| calendar | the time of each bar: its hour, weekday and date | |

## The information the data provides (2026-12-04; topic 61, the designer's amendment)
**The information the workflow's data provides is the set of `idea_category.md` question 1 values that the bar files
the backtest reads hold.** Derived by code from the files themselves, never a hand list (`target_box.py`,
`available_information`): the Kraken bar files (`trading-bot/local_data/kraken_*.csv`, the files above), each column
that has a value on at least one bar, classed by the table below (the classing rule of `idea_category.md`: columns to
information). **Provided means a strategy can read it:** until 2026-12-17 the backtest gave a strategy one coin's bars
only, so **macro and other markets** (another coin, BTC's trend for an altcoin) was not provided, though the files hold
several coins (2026-12-06, the operator's go: `loop20261206_r01_run`, a variety run aimed at it, stopped at step 1, "not
researchable": each coin is tested on its own bars). **Since 2026-12-17 (the market layer, branch
`night20261217-market-layer`, `runs/NIGHT_20261217_MARKET_LAYER_RUN.md`) a strategy reads the market's columns**, which
the bot builds from these same files (`trading-bot/data/market.py`: the average move of the portfolio group's coins,
the coin's place among them); they are classed below and count as provided when they hold a value (`target_box.py`,
`market_columns`). A strategy still reads no other coin's own bars.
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
| number_of_trades | volume | a count per bar, not the trades one by one: no size, no aggressor side |
| taker_buy_base_asset_volume | trades and the order book | the aggressor side (buying against selling volume) |
| taker_buy_quote_asset_volume | trades and the order book | the same in dollars |
| funding | derivatives | the perpetual's funding rate |
| market_return | macro and other markets | the market's move over the bar (other coins' moves), built by the bot from the coins' files |
| market_coins | macro and other markets | how many coins the market counts at the bar |
| coin_rank | macro and other markets | the coin's place among the other coins over the bar |
A column with values that the table does not class is reported beside the result (`unclassed`), not guessed.
Measured 2026-12-04 (85 Kraken files, 19 coins): values in timestamp, open, high, low, close, volume, close_time,
quote_asset_volume, number_of_trades; the taker-buy columns are empty, `ignore` is always 0. **Provided: price,
volume, calendar.** Not provided: trades and the order book, derivatives, on-chain, sentiment and news, macro and other
markets (no strategy reads another asset's bars; above) (a funding feed and a Fear and Greed fetcher exist in the bot, but no file of them is
read for the workflow's coins).
Measured 2026-12-17 on branch `night20261217-market-layer` (`target_box.available_information()`): **Provided: price,
volume, macro and other markets, calendar**; unclassed: none.
**Why this cannot leak:** it reads which columns hold values, never a value used by a decision.
