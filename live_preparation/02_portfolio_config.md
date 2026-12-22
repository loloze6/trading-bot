# The portfolio configuration: what a run trades

(Feature B.1 of stage 2, `02_bot_portfolio.md`; closed with the operator 2026-12-03. Uses the words of `02_slice.md`.)

## Business objective, one question
**What does the operator give the bot at launch so that it trades a research portfolio (several strategies, several
coins, fixed weights) with no portfolio written in the code?**

## Today (2026-12-03; this path, `run_live`, removed 2026-12-04)
The live branch (`live-kraken-futures`) runs one strategy on one coin: `python main.py run_live --run NAME --strategy
PATH --symbol BTCUSD`; it copies the strategy config into `live_runs/<NAME>/` and writes its settings in
`live_runs/<NAME>/live_config.json`.

## What is given at launch
Two things, and nothing else:
1. **A portfolio folder**: one new file, `portfolio.json`, on top of the strategy configs.
2. **The mode**, in the command: `backtest`, `mock`, `paper` or `live` (`02_modes.md`).

```
python main.py run_portfolio --portfolio portfolios/<name>/portfolio.json --mode backtest|mock|paper|live --run NAME
```

```
portfolios/<name>/
  portfolio.json
  strategies/
    074-01.b1.d2_run-break-fade-steep-slide_1d.json      a strategy config, unchanged
    092-01.e1.e1.e1_long-run-pause-continues_4h.json
```

`portfolio.json`:
```json
{
  "coins": ["BTCUSD", "ETHUSD", "XRPUSD"],
  "strategies": [
    {"config": "strategies/074-01.b1.d2_run-break-fade-steep-slide_1d.json", "bar": "1d", "weight": 0.2},
    {"config": "strategies/092-01.e1.e1.e1_long-run-pause-continues_4h.json", "bar": "4h", "weight": 0.1}
  ]
}
```

## The fields (what each is for, who uses it, what goes wrong without it)
| Field | For | Used by | Without it |
|---|---|---|---|
| `coins` | the coins the portfolio trades, in the research's naming (`BTCUSD`); their number N gives each coin's slice (account ÷ N) | the market data (one feed per coin), the slices (`02_slice.md`) | no coin to trade; no N |
| `strategies[].config` | the strategy's config, path from `portfolio.json`'s folder: **the research's strategy config, unchanged** (the file the backtest reads, `AdvancedStrategy(config_path)`) | each strategy on each coin, built as in the backtest | the strategy cannot decide as in its backtest |
| `strategies[].bar` | the strategy's bar size: `1h`, `4h` or `1d` (not in a strategy config: in the research it is the plan's `data-bar`, the backtest's `interval_seconds`) | the bars built for that strategy | the strategy would decide on bars it was not tested on |
| `strategies[].weight` | the strategy's fixed part of each coin's slice (research rule 5, `02_slice.md`) | the target per coin (B.4) | no way to add the strategies into one position per coin |
| `size`, `stop_fall`, `max_leverage`, `coin_scaling` (added in stage 3) | the size, the safety stop, the cap, coin scaling (`03_size.md`, `03_safety_stop.md`, topic 70, `03_coin_scaling.md`) | `live/portfolio.py` | size 1, no safety stop, no cap, no coin scaling |
| `price_series` (2026-12-22) | the candles every mode decides on: `joined`, the backtest's joined series (`02_market_data.md`, "The price series") | `live/candles.py`; the `backtest` mode and the proof | Kraken Futures' own candles, as v8 live today |

| Command argument | For | Without it |
|---|---|---|
| `--portfolio` | which portfolio to trade | nothing to run |
| `--mode` | `backtest`, `mock`, `paper`, `live`: one more real piece in each (`02_modes.md`); `backtest` has its own settings (`02_backtest_mode.md`) | the same code could not be tested, then watched, then trusted |
| `--run` | the run's folder, `live_runs/<NAME>/` (as today) | no place for the run's records and copies |

## Rules
- **The strategy configs are never edited for live.** Byte copies of the research's; the tool below writes them.
- **Every strategy trades every coin of the portfolio.** There is no per-strategy coin list: the research never chooses
  a strategy's coins (its common records run each strategy on every portfolio coin; a coin is missing only where data
  is missing). Which pairs can trade is **controlled by the data, not set by a parameter**: at start, every
  (strategy, coin) pair must have its warm-up covered by the exchange's history and be ready after it; otherwise the
  run refuses to start and names each pair and why (B.3). Stage 3 then changes the portfolio (e.g. leaves the coin
  out).
- **What the backtest reads from the bot's own files stays there**, read the same way: the band and risk controls
  (`config.json`, `risk_management`), the costs (`config/cost_model.json`). The portfolio file holds only what makes
  several strategies on several coins.
- **The exchange is Kraken Futures, fixed in the code** for now (linear perpetuals `PF_<COIN>USD`, as on the live
  branch); no setting.
- **At the first start, the run folder receives a copy** of `portfolio.json` and the configs; a restart reads the
  copies and refuses if the given portfolio differs (the live branch's rule for its one config). A later edit of the
  originals changes nothing in a running run.

## Refused at start (before any order, the message names the cause)
- a config that does not load (`AdvancedStrategy` refuses it), or that needs an aux feed (not supported live yet;
  since 2026-12-20 on the working branch (branch `night20261218-market-raw`, the operator's go) and since 2026-12-21 on master (E31): the other coins of the
  portfolio's list are accepted, `02_market_data.md`, "The other coins of the portfolio"; any other feed is still
  refused);
- a `bar` other than `1h`, `4h`, `1d`; a `weight` not above 0; a coin twice; a strategy twice;
- a coin with no Kraken Futures perpetual;
- a `size` not above 0, a `stop_fall` not between 0 and 1, a `max_leverage` not above 0, a `coin_scaling` block not valid, a `price_series` other than `joined`;
- a coin whose joined history is missing from the folder, or ends more than 30 days before the start (`price_series`);
- a pair whose warm-up the history does not cover, or not ready after it (B.3).

## From a research portfolio to this folder
A small tool, `live/tools/portfolio_from_research.py VERSION --coins "BTC, ETH, ..." --out portfolios/<name>/`: reads
the research version (`orchestration/combine/portfolios/<VERSION>/portfolio.json`: its strategies and weights), finds
each strategy's config as the research does (`common_record.find_plan`) and its bar size (the plan's `data-bar`), and
writes the folder. The coins are given to it (stage 3's choice). The folder is what trades; the bot never reads the
research's folders while running.

## Parked
- Data missing for a while during a run (a coin's candles stop coming): what the strategies on that coin do. Today's
  rule applies meanwhile: the backtest's gap policy (a hole of up to one day ignored; longer: that coin's position
  closed until a new warm-up has passed; `core/trading_bot.py`, gap tiers). The operator, 2026-12-03: "to be parked".
- The mock's own inputs (which recorded month, the start value): B.9.
- Another exchange: when needed.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | One `portfolio.json` on top of unchanged strategy configs; no `run.json`; exchange fixed in the code; mode at launch | the operator | "standard, simple" |
| 2026-12-03 | Three modes: mock, paper, live; **replaced the same day by four** (`02_modes.md`) | the operator | "There should be 3 targets" |
| 2026-12-03 | No per-strategy coins; which pairs trade is controlled by data availability and warm-up, not by a parameter | the operator | "If it's not used in research workflow, let's discard that"; "it should not be a parameter" |
| 2026-12-03 | Data missing during a run: parked | the operator | "Use case covering to be parked" |
