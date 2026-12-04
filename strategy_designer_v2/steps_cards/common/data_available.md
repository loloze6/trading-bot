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

## The information the data provides (2026-12-04; topic 61, the designer's amendment)
**The information the workflow's data provides is the set of `idea_category.md` question 1 values that the bar files
the backtest reads hold.** Derived by code from the files themselves, never a hand list (`target_box.py`,
`available_information`): the Kraken bar files (`trading-bot/local_data/kraken_*.csv`, the files above), each column
that has a value on at least one bar, classed by the table below (the classing rule of `idea_category.md`: columns to
information); and **macro and other markets** when the files hold more than one asset (a coin can be read against
the other coins; equities, rates and the dollar are not in the files).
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
A column with values that the table does not class is reported beside the result (`unclassed`), not guessed.
Measured 2026-12-04 (85 Kraken files, 19 coins): values in timestamp, open, high, low, close, volume, close_time,
quote_asset_volume, number_of_trades; the taker-buy columns are empty, `ignore` is always 0. **Provided: price,
volume, calendar, macro and other markets (other coins).** Not provided: trades and the order book, derivatives,
on-chain, sentiment and news (a funding feed and a Fear and Greed fetcher exist in the bot, but no file of them is
read for the workflow's coins).
**Why this cannot leak:** it reads which columns hold values, never a value used by a decision.
