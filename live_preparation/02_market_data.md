# Market data and bars: what each strategy receives, and when

(Feature B.2 of stage 2, `02_bot_portfolio.md`; closed with the operator 2026-12-03. Words: `02_slice.md`.)

## Business objective, one question
**Does every strategy on every coin receive, at the end of each of its bars, that bar's candle as its backtest
received it, and never before the bar has ended?**

## Today (2026-12-03)
- **The backtest** reads the coin's price file at the strategy's bar size (`local_data/kraken_<COIN>_<bar>.csv`,
  Kraken spot) and feeds the bars one by one to the bot's `CandleBuilder`, which hands each completed bar to
  `TradingBot._process_symbol_candle_completion`.
- **The live branch** (one strategy, one coin; removed 2026-12-04: the portfolio bot fetches 3 s after each hour, one
  retry 5 s later, `live/portfolio_paper.py`) asks Kraken Futures every 60 s for the hourly candles completed since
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

## The other coins of the portfolio (2026-12-18, branch `night20261218-market-raw`; on the working branch since 2026-12-20, on master since 2026-12-21 (E31); the host's commit in `06_live.md`, `4342b228232`, predates it)
Only when a strategy of the portfolio reads the other coins of its run's list (the feed family `other_coins`:
`trading-bot/data/other_coins.py`; the shared definition `strategy_designer_v2/steps_cards/common/run_coins.md`: the
market of a run is the coins it trades). Live, the list is **the portfolio's own coins**:
1. **No other request:** the run already fetches each traded coin's closed candles every hour; the other coins' rows
   are built from those same candles. A portfolio of 12 coins makes 12 requests an hour (plus the retries), reading the
   other coins or not. (The night before's version fetched 13 more coins: removed.)
2. **Recorded as today:** `candles/<COIN>.csv` (what a restart, a replay and the mock read): no new file.
3. **The rows:** for each strategy reading the other coins and each coin, built by the backtest's own function from
   the portfolio's candles (`live/portfolio_run.py`, `other_coins_rows`: per other coin, its candle at the bar), given
   to the strategy only for bars that have ended (`Fed.advance`), attached by its `DataManager` through the backtest's
   feed transform and causality guard (`push_feed_rows`), one column per other coin and field.
4. **A late candle of another coin:** the hour's decision is not delayed. On 1h bars that coin has no values at that
   bar (as an hour without a trade); on 4h and 1d bars its bar is built from the hours in by then. Live cannot tell a
   late candle from an hour without a trade; the backtest made later has the bar: the one difference, shown by the
   paper proof's replay on every recorded candle. The traded coin's own late candle: unchanged (no decision that hour;
   its bar's row comes with the candle).
5. **The research and live markets differ by their lists:** a strategy found on a research run's 12 drawn coins reads,
   live, the portfolio's coins (`run_coins.md`, consequence 3).
A portfolio that reads no other coin builds nothing more (tested). Proven (`trading-bot/tests/test_live_other_coins.py`):
the backtest mode's records equal the engine's (Test 2); a mock run and a paper run ask Kraken only for the portfolio's
coins and replay identically; no row is given before its bar has ended. The live steps for such a portfolio:
`strategy_designer_v2/steps_cards/runs/NIGHT_20261218_MARKET_RAW_RUN.md`, stage 7.

## The price series (2026-12-22, the operator's go; topic 09, `trading-bot/live/candles.py`)
**Which candles a run decides on is the portfolio's field `price_series`:**
| `portfolio.json` | Price | Volume | The history it warms up on |
|---|---|---|---|
| no field (v8, live today) | Kraken Futures | Kraken Futures | the exchange, as before |
| `"price_series": "joined"` | Kraken Futures | **Kraken spot** | the backtest's own joined file: spot's price before the coin's first Futures day, Futures' from it, spot's volume throughout |

With the field, the live bot reads the series the version was built and tested on, in its warm-up and at each hour.
1. **Each hour:** one more request per coin, Kraken's public spot candles (free, no key), for the hour's volume; an
   hour nobody traded on spot has a volume of 0, as in the file.
2. **An hour is given once its price and its volume are both there.** Spot late or not answering: the coin's hour waits,
   as a late Futures candle does, and is decided at the next cycle that has it; from 2 hours in a row, the alert
   *broken* names the coin. The account, the safety stop and the other coins go on.
3. **At the start,** each source from the end of the one before: the portfolio's folder (`history/<COIN>.csv.gz`), then
   what the run's earlier sessions recorded (`candles/<COIN>.csv`), then the exchange. Why a file: Kraken's spot candles
   reach 30 days back only. A gap longer than that is refused, with the command to run, never filled.
4. **The files:** `PRICE_SERIES=joined python live/tools/portfolio_from_research.py ...` writes the field;
   `python live/tools/warm_up_history.py portfolios/<name>` writes the history (as many hours as the longest warm-up) and
   says until when a run can start on it. On the host: nothing new to install or to type, the folder comes with `git pull`.

**Why this cannot leak:** only hours that have wholly passed on both markets; the history is past hours of the
backtest's file; nothing is rescaled or estimated.

The gap without the field is known and accepted (topic 09: on 321 days, 5 decisions differ, all at the 0.2 band's edge;
a volume of Futures is another thing than spot's).

## Parked
- Data missing or late for a while (the backtest's gap policy applies meanwhile; `02_portfolio_config.md`, parked).
- The exchange's request limits (one request per traded coin an hour, far below them: to measure).
- A candle revised after use (measured unchanged on the live branch; recorded if it happens).

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | One request per coin each hour, its candles shared by all the coin's strategies | the operator | "Yes" (one source per coin; 25 requests an hour instead of up to 15 × 25) |
| 2026-12-03 | On the clock: a few seconds after each hour, one retry if a candle is missing | the operator | "yes" (2 requests an hour per coin instead of 60; decided as close to the bar's end as the exchange allows) |
