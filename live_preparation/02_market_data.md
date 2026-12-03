# Market data and bars: what each strategy receives, and when

(Feature B.2 of stage 2, `02_bot_portfolio.md`; closed with the operator 2026-12-03. Words: `02_slice.md`.)

## Business objective, one question
**Does every strategy on every coin receive, at the end of each of its bars, that bar's candle as its backtest
received it, and never before the bar has ended?**

## Today
- **The backtest** reads the coin's price file at the strategy's bar size (`local_data/kraken_<COIN>_<bar>.csv`,
  Kraken spot) and feeds the bars one by one to the bot's `CandleBuilder`, which hands each completed bar to
  `TradingBot._process_symbol_candle_completion`.
- **The live branch** (one strategy, one coin) asks Kraken Futures every 60 s for the hourly candles completed since
  the last one fed (the forming one dropped: `live/kraken.py`, `fetch_completed_candles`), writes them to
  `candles.csv`, and feeds them to the same `CandleBuilder` (`DataManager.ingest_completed_rows`), which builds the
  strategy's 1h, 4h or 1d bar and closes it as soon as its last hour is in. Measured there: daily bars from hourly
  futures candles equal Kraken's daily candles on 913 of 913 days; an hour's candle is published within 2 s and was
  not changed afterwards.

## The mechanism (agreed)
1. **On the clock:** a few seconds after each hour (UTC), for each coin of the portfolio, **one request** for the
   hourly candles completed since the last one fed; if a coin's candle is not there yet, one retry a few seconds
   later (the live branch's planned step 3b).
2. **Recorded once per coin:** `live_runs/<NAME>/candles/<COIN>.csv`, every candle fed (warm-up included): what a
   restart, a replay and the mock read.
3. **Handed to every strategy on that coin:** each strategy's own `CandleBuilder` (unchanged code) builds its bar size
   from the hourly candles and closes its bar when the bar's last hour is in; the strategy then decides.

Bars: 1h every hour; 4h starting at 00, 04, 08, 12, 16, 20 UTC (`CandleBuilder._align`, as the research's 4h files);
1d starting at 00:00 UTC.

**Example: at 00:00 UTC** (the 23:00 hour just ended): ~00:00:03, 25 requests (one per coin) return the 23:00 candle;
on BTC, the 1h strategies close the 23:00 bar, the 4h strategies the 20:00 to 24:00 bar, the 1d strategies the day:
each decides. Then ETH, and so on. At 01:00 only the 1h strategies have a bar to close.

**Why this cannot leak:** only candles whose whole hour has passed are fetched; a bar is closed only when all its
hours are in.

## The source
Kraken Futures hourly candles of the linear perpetual (`PF_<COIN>USD`): the price the bot trades. The research used
Kraken spot: the gap is known and accepted (topic 09: on 321 days, 5 decisions differ, all at the 0.2 band's edge).

## Parked
- Data missing or late for a while (the backtest's gap policy applies meanwhile; `02_portfolio_config.md`, parked).
- The exchange's request limits (25 requests an hour, far below them: to measure).
- A candle revised after use (measured unchanged on the live branch; recorded if it happens).

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | One request per coin each hour, its candles shared by all the coin's strategies | the operator | "Yes" (one source per coin; 25 requests an hour instead of up to 15 × 25) |
| 2026-12-03 | On the clock: a few seconds after each hour, one retry if a candle is missing | the operator | "yes" (2 requests an hour per coin instead of 60; decided as close to the bar's end as the exchange allows) |
