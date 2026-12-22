# Warm-up: every instance ready at its first traded bar, as in its backtest

(Feature B.3 of stage 2, `02_bot_portfolio.md`; closed with the operator 2026-12-03. Words: `02_slice.md`,
`02_portfolio_config.md`, `02_market_data.md`.)

## Business objective, one question
**At its first traded bar, is every strategy on every coin in the state its backtest would be in, starting at the
same bar, and does the bot refuse to trade when one cannot be?**

## The words
| Word | Meaning |
|---|---|
| **An instance** | one strategy on one coin: its own strategy object (`AdvancedStrategy` on its config), decision code (`TradingBot`), simulated account and bar builder (`CandleBuilder`), built as the backtest builds them. A portfolio of S strategies on N coins has S × N instances |
| **`required_bars`** | the number of the strategy's own bars it needs before it can decide, computed by the bot from the strategy's config (`AdvancedStrategy.required_bars`); counted in bars, so its length in time depends on the bar size (`portfolio.json`'s `bar`) |
| **The cut-off** | an instance's first traded bar: the bar of its size still forming at launch. Launched at 14:20 UTC: 1h: the 14:00 bar (decided ~15:00:03); 4h: the 12:00 bar (decided at 16:00); 1d: today's bar (decided at 00:00 tomorrow) |
| **Warm-up** | feeding an instance the bars before its cut-off without trading: **exactly 2 × `required_bars`** of its own bars, as the backtest does (`core/launcher.py`, `run_backtest`, `warmup_prefetch`; `TradingBot.warmup_cutoff_timestamp`). Why twice: a component is ready after `required_bars`, and its standardisation needs a history of its own values after that; twice is the bound proven in `run_backtest`'s docstring |
| **Ready** | the strategy can decide: its buffer, regime detector and components have enough bars (`AdvancedStrategy.is_ready`) |

## The mechanism (agreed)
1. **One hourly history per coin**, fetched at launch from the exchange: the completed hourly candles covering the
   longest warm-up among the portfolio's strategies (v8: 962 days for its longest daily strategy, about 23,000
   candles per coin; measured on the live branch: 912 days in about 10 s; 25 coins: a few minutes). Recorded in
   `candles/<COIN>.csv` (`02_market_data.md`).
2. **Each instance receives the same hourly candles of its coin** and its own bar builder turns them into its bar size;
   the warm-up does not need to know the bar size: the instance knows it from `portfolio.json`.
3. **Each instance is fed from exactly 2 × `required_bars` × its bar size before its cut-off**, not earlier: so its
   state at the cut-off is the one a backtest starting at that cut-off would have (the condition for the replay
   proof). Example: a daily strategy with `required_bars` 61: 122 days (2,928 hourly candles); an hourly one with
   1,441: 2,882 hours.
4. **Readiness is checked on a copy of each instance**, then the copy is thrown away (`copy.deepcopy`,
   `core/trading_bot.py`). Why a copy: checking readiness classifies the bar's regime, which counts things inside the
   strategy (bars in the current regime, a veto's consecutive bars: `strategies/regime_engine.py`, `classify`,
   `_tick`); done on the real instance it would count one bar twice (measured on the live branch: one record column
   differed on replay; a veto's streak could even move a decision). No operational impact: the real instance is
   untouched; the cost is one copy per instance, once.
5. **Refuse to start** if, for any instance, the history does not cover its warm-up or it is not ready after it: the
   message lists every such instance and why; nothing is traded.

**A portfolio on the joined prices** (`"price_series": "joined"`, `02_market_data.md`): the history of point 1 comes from
the portfolio's folder first, then the run's own sessions, then the exchange; points 2 to 5 unchanged.

**Why this cannot leak:** only completed candles are fetched (the bar forming at launch is not in the history: the
warm-up of a 1h instance launched at 14:20 ends with the 13:00 bar); warm-up bars never trade.

**Example (v8 on its 25 coins, 2026-12-03; `v8_24coins`, `06_live.md`'s file, has no TAO):** one instance is refused: the daily strategy 011-01 (turbulent weekend fall
rebound) on TAO needs 962 days; Kraken's TAO perpetual has 889. The run does not start; stage 3 leaves TAO out, or
waits until about mid-February 2027.

## Today, for comparison
| Where | Warm-up | Not ready |
|---|---|---|
| The backtest | 2 × `required_bars` before each window | the run stops (`core/backtester.py`, `warmup_not_ready`) |
| The research | the same, through the backtest | a coin's window is left out before running when the history does not cover the warm-up (`common/data_use.md`, section 3) |
| The live branch (one instance; removed 2026-12-04) | 2 × `required_bars`, checked on a copy | refuses to start |
| **The portfolio (this card)** | 2 × `required_bars` per instance, from one history per coin, checked on a copy | **refuses to start**, listing every instance |

## Parked
- Leaving a not-warmed instance out instead of refusing the whole run (re-checked at each start).
- Warming again after a long data gap during a run (with `02_portfolio_config.md`'s missing-data case).

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | Refuse to start when any instance is not warmed; the per-instance alternative parked | the operator | "I will go simple and refuse to start. We can park the topic" |
| 2026-12-03 | Exactly 2 × `required_bars` per instance, from one hourly history fetched per coin; readiness on a copy | the operator | "Yes, close B.3" (after the copy's impact, the first traded bar and the per-instance bar size were explained) |
