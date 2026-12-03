# Stage 2: the bot runs a portfolio

Status: **mechanism design, discussed feature by feature with the operator** (started 2026-12-03). Nothing is built;
nothing in `trading-bot/` changes before the operator's go on the specification (CLAUDE.md, "Shared code needs the
operator's go").
Where: `live_preparation/` (`00_plan.md`, stage 2). Branch `live-prep-bot-portfolio`.

**Scope (the operator, 2026-12-03): this stage builds the bot's capabilities, not its parameters.** Which strategies,
which coins, which weights, how many coins, the account size: all of it is written in the configuration given at
launch, and chosen in stage 3. v8 appears here only as the example the mechanism must be able to run.

How to read this card: part A is the mechanism as a whole (read first); part B takes each feature in turn, in the
order they are to be discussed; part C lists the parked sub-topics; part D records decisions; annex E holds the
measured state of the code that part A reuses.

---

## A. The mechanism, as a whole

### A.1 Business objective, one question
**Can the bot run, in one exchange account, any portfolio the research builds (several strategies, each on several
coins, at fixed weights), with each strategy deciding exactly as its backtest decides, and the account holding on each
coin the position the portfolio's own arithmetic gives?**

### A.2 From the bot of today to a portfolio, one step at a time (agreed 2026-12-03; the full definition: `02_slice.md`)
**Today:** the bot trades **1 coin with 1 strategy**: all the account's money is that strategy's, on that coin.

**Three words** (the operator's vocabulary, 2026-12-03):
| Word | Meaning | Example |
|---|---|---|
| **The coin's slice** | the money given to trading one coin: the account ÷ N coins | 10,000 USD, 25 coins: BTC's slice is 400 USD |
| **A strategy's weight** | the part of a coin's slice given to one strategy | weight 0.2: 0.2 × 400 = 80 USD of BTC's slice for that strategy |
| **What a strategy invests** | how much of its part the strategy puts in the coin, decided bar by bar by its own rules (forecast, sizing): from 0 (out) to 200 %, **bought (long)** or **sold short** | it invests 80 % of its 80 USD: it buys 64 USD of BTC |

**The weight is fixed, not recomputed at time t.** The research's rule 5 (`orchestration/combine/card.md`) sets it
**once**, when the portfolio is built: 1 ÷ the number of strategies in the most crowded "box" the strategy trades in
(a box is a market regime and a side, e.g. "falling calm, long"; a strategy's boxes are where it held positions on at
least 10 % of its days in the research's backtests). The regime is used once, to set the weight; while trading, the
weight does not change. That is why weights differ between strategies (v8, `portfolios/v8/portfolio.json`):
| v8 strategy | Its most crowded box | Strategies in that box | Weight |
|---|---|---|---|
| 077-01 choppy-agitated-width-graded-rebound (1d) | choppy agitated, long | 3 | 1/3 = 0.333 |
| 074-01 run-break-fade-steep-slide (1d) | falling calm, short | 5 | 1/5 = 0.2 |
| 001-01 high-rsi-trend-continuation (1d) | falling calm, long | 10 | 1/10 = 0.1 |
**Confirmed twice (2026-12-03), at the operator's request:**
1. *The code:* `combine.py`, `choose` computes each weight once (`1 / max(crowd[b] for b in boxes[k])`); `per_coin`
   multiplies each strategy's daily return by that one number on every day, with no regime read; `update.py`
   (`measure`, which measured v8) and `final_test.py` call the same `portfolio`; `RULES` says "fixed".
2. *The data:* v8 recomputed from its 15 strategies' records at its stored fixed weights gives exactly its recorded
   result (3,864 days, Sharpe 2.161, yearly 21.6 %, worst fall 6.57 %, `measures.json`).

**Worked example (the operator's, three regimes):** regimes "agitated rising", "agitated falling", "choppy": 3 × 2
sides = **6 boxes**. Four strategies, each placed in the boxes where its backtest held positions on at least 10 % of
its days in a position:
| Strategy | Its boxes | Strategies in each of its boxes | Most crowded | Weight |
|---|---|---|---|---|
| S1, all regimes, both sides | all 6 | AR long 3, AR short 2, AF long 1, AF short 2, choppy long 1, choppy short 1 | 3 | 1/3 |
| S2, agitated rising, long | AR long | 3 | 3 | 1/3 |
| S3, agitated rising, long and short | AR long, AR short | 3, 2 | 3 | 1/3 |
| S4, agitated falling, short | AF short | 2 | 2 | 1/2 |
On a day the coin is agitated rising **and** on a day it is agitated falling: the same weights, 1/3, 1/3, 1/3, 1/2.
What changes with the regime is not the weight but **what each strategy invests**: each strategy's own rules (its
config's regime detector) put it in a position or out; S4 is mostly out on an agitated rising day, S2 and S3 mostly
out on an agitated falling day, and an out strategy holds nothing whatever its weight. Two different "regimes" exist:
the research's six regimes (used once, to place and weigh strategies) and each strategy's own filter (used every bar,
inside the strategy, to decide when it invests).

Moving the money each day to the strategies in position that day (weights changing at time t) was considered by the
research and **parked** (combine card, "Parked", topic 53 option D).
Since strategies of different regimes are rarely in a position at the same time, the weights of one coin add up to
more than 1 (v8: 1.97): measured, the strategies' investments on a coin exceed the coin's slice on 0.06 % of
coin-days.

**Step 1: one coin, several strategies.** BTC's slice is 400 USD. Three v8 strategies trade BTC (what they invest is
an illustration):
| Strategy | Weight | Its part of BTC's slice | What it invests now | What it holds |
|---|---|---|---|---|
| 077-01 | 0.333 | 133 USD | 60 %, bought | **bought** 80 USD of BTC |
| 074-01 | 0.2 | 80 USD | 50 %, sold short | **sold short** 40 USD of BTC |
| 001-01 | 0.1 | 40 USD | nothing | nothing |
| **The account holds on BTC** | | | | **bought 40 USD of BTC** (80 bought − 40 sold) |
The exchange holds **one** BTC position for the account: what the three hold, added (a short counts negative).
This is the research's rule 6: on a coin, each strategy's result × its weight, added. If BTC rises 2 %: 077-01 gains
1.60 USD, 074-01 loses 0.80, 001-01 nothing: +0.80 USD; the account's 40 USD bought gains 0.80 USD too.

**Why each strategy keeps its own accounts.** Each strategy decides as in its backtest, from **what it holds itself**.
Example: its backtest refuses a change smaller than 20 % of its part (the band). 077-01 invests 60 %; if it now asks
for 50 %, the change is 10 %: no trade. To know it holds 60 %, it cannot ask the exchange: the exchange says "bought 40
USD of BTC", the three strategies together. So the bot keeps, for each strategy on each coin, the accounts its
backtest keeps: its part, what it holds, its last bet and for how long (the live branch keeps exactly this for its
single strategy: its "local book").

**Step 2: several coins.** Each coin gets its slice (1/N, agreed) and does step 1. Once a day every slice is set back
to account ÷ N (the research averages the coins day by day; agreed in B.6).

**The other order** (one strategy on several coins first): in the research a strategy never shares money between
coins (each coin is a separate backtest), and the exchange holds one position per coin, so the adding is per coin in
any case. **Recommended: coin first**, as rule 6 is written.

### A.3 The blocks
```
                launch configuration  (which strategies, weights, coins, venue, mode)
                          │
   exchange ──candles──► [1 Market data]  one hourly feed per coin
                          │  same completed candles to every pair of that coin
                          ▼
                       [2 Pairs]  one per (strategy, coin): the backtest's TradingBot + strategy + simulated account
                          │  each builds its own bar size (1h / 4h / 1d), warms up [3], decides at its bar's close
                          │  out: its allocation
                          ▼
                       [4 Portfolio]  per coin: target = (account value ÷ N coins) × Σ weight × allocation
                          │  out: target position per coin
                          ▼
   exchange ◄──orders── [5 Execution]  per coin: one market order for (target − position), exchange minimum
                          │
                       [6 Clock]  drives 1 → 5 every hour       [7 State]  stop / restart
                       [8 Records]  everything in and out, replayable   [9 Mock exchange + proof]
```

### A.4 Why this shape (and not another)
| Alternative | Why not |
|---|---|
| One bot process per pair, each trading the account | one account holds **one** position per coin; several processes writing the same coin's position overwrite each other; a coordinator is needed anyway |
| One process per coin | the account's value is shared by all coins; a coordinator again |
| Make `TradingBot` multi-coin, multi-strategy | changes the backtest's own decision code: the research's results would no longer come from the code that trades; `TradingBot` refuses several coins on purpose ("a capable multi-symbol path is a separate orchestrator, not this class behind a flag", `core/trading_bot.py:97`) |
| **Two layers in one process (chosen to discuss)** | every pair is the backtest's code, so its decisions can be proven identical by replay (already done for one pair); the portfolio layer is small, new, and testable by hand values |

### A.5 What is reused, what is new
| Block | Reused (where) | New |
|---|---|---|
| 1 Market data | `live/kraken.py` `fetch_completed_candles`; `DataManager.ingest_completed_rows` → `CandleBuilder` (live branch) | one fetch per coin handed to all its pairs |
| 2 Pairs | `live/runner.py` `build_book` (live branch): the backtest's classes, costs, band, gap policy; `TradingBot`, `AdvancedStrategy` unchanged | many pairs in one process |
| 3 Warm-up | `run_backtest`'s rule (2 × `required_bars`, cut-off, check on a copy) as the live branch applies it | the outcome per pair when not ready (B.3) |
| 4 Portfolio | `combine.py` rule 6's arithmetic | the target per coin, live |
| 5 Execution | nothing (orders are off on the live branch; this branch's Binance code is removed by the merge) | orders on Kraken Futures |
| 6 Clock | the live branch's polling loop | one loop for all coins |
| 7 State | the live branch: restart = warm up again, book restarts flat; stop closes the book | to discuss (B.7) |
| 8 Records | the live branch's run folder (`candles.csv`, `local_book.csv`, `summary.md`) | per coin: targets, orders, fills |
| 9 Mock + proof | the live branch's replay proof (byte-identical book on recorded candles) and its injectable clock | a mock exchange with orders; the proof over many pairs |

---

## B. The features, one by one (to discuss in this order)
Each feature: what it is, the mechanism proposed, what it reuses, the choices, the recommendation. Status: **to
discuss** until the operator rules; then **agreed** with the date. Details below a feature's mechanism are parked
(part C) until the feature is discussed.

| # | Feature | Status |
|---|---|---|
| A.2 | From one coin and one strategy to a portfolio: the two steps, their order, the weight | **agreed** (2026-12-03); the definition: `02_slice.md` |
| B.0 | The base: the live branch merged | agreed (Q1, 2026-12-03); the merge itself is step 1 of the build |
| B.1 | The launch configuration: what runs | **in discussion**: one `portfolio.json` on top of unchanged strategy configs; mode at launch |
| B.2 | Market data and bars | to discuss |
| B.3 | Warm-up | **agreed**: refuse to start when a pair is not warmed (2026-12-03); details parked |
| B.4 | From the pairs to one target per coin | to discuss (the share 1/N agreed) |
| B.5 | Execution: orders | to discuss (market orders, exchange minimum agreed) |
| B.6 | The clock: when each thing happens | **agreed**: the backtest's rule (2026-12-03) |
| B.7 | State: stop and restart | to discuss |
| B.8 | Records | to discuss |
| B.9 | The mock exchange and the proof | to discuss |

### B.1 The launch configuration: what runs (in discussion)
**What it is.** Everything a run trades is written in files given at launch; nothing about a portfolio is in the
code. Today the live branch takes one strategy config and one coin on the command line (`run_live --strategy PATH
--symbol BTCUSD`) and writes its settings in `live_runs/<name>/live_config.json`.

**Mechanism proposed (the operator, 2026-12-03: "standard, simple"): one new file, `portfolio.json`, on top of the
strategy configs, which stay exactly the research's strategy configs.**
- **The strategy configs**: unchanged, the same files the backtest reads (`strategy_config.json` format,
  `AdvancedStrategy(config_path)`), byte copies of the research's. Nothing is added to them.
- **`portfolio.json`**: only what turns one strategy on one coin into several strategies on several coins: the coins
  (their number N gives each coin's slice, `02_slice.md`) and, per strategy, its config file, its bar size and its
  weight (the bar size is not in a strategy config: in the research it is the plan's `data-bar`, the backtest's
  `interval_seconds`).
- **No `run.json`**: the exchange is Kraken Futures, fixed in the code for now (as on the live branch); **the mode is
  given at launch** in the command.
- What the backtest reads from the bot's own files stays there, read the same way: the band and risk controls
  (`config.json`, `risk_management`), the costs (`config/cost_model.json`).

```
portfolios/<name>/                   (where the operator keeps a portfolio to trade)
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
- `coins`: the portfolio's coins (any number).
- per strategy: `config` (path from `portfolio.json`'s folder), `bar` (1h, 4h, 1d), `weight`. **Every strategy trades
  every coin of the portfolio** (the operator, 2026-12-03: no per-strategy coins). Why: the research never chooses a
  strategy's coins; its common records run each strategy on every portfolio coin, and a coin is missing only where
  data is missing (the hourly and 4-hour strategies ran on the 16 coins with hourly files; two daily ones on 23, the
  warm-up not covered). Kraken Futures has hourly candles for every coin, so live has no such gap; a coin whose
  history does not cover a strategy's warm-up makes the run refuse to start (B.3), and stage 3 then leaves that coin
  out of the portfolio.
- Launch: `python main.py run_portfolio --portfolio portfolios/<name>/portfolio.json --mode mock|paper|live --run NAME`.
  At the first start, the run folder (`live_runs/<NAME>/`, as today) receives a copy of `portfolio.json` and the
  configs, so a later edit of the originals changes nothing in a running run (the live branch's rule for its one
  config).

**The three modes** (agreed), chosen in the command:
| Mode | Prices | Orders | Clock |
|---|---|---|---|
| `mock` | recorded candles (files) | computed, filled by the mock with the backtest's costs | simulated: a past month in hours |
| `paper` | the exchange's, live | computed and recorded, **not sent** | real |
| `live` | the exchange's, live | sent | real |

**How a research portfolio becomes this folder.** A small tool reads a research version (its strategies and
weights), finds each strategy's config as the research does (`common_record.find_plan`) and its bar size (the plan's
`data-bar`), and writes the folder; the coins are given to it (stage 3's choice).

Parked: the mock's own inputs (which recorded month, the start value): B.9.

### B.2 Market data and bars
**What it is.** Each pair needs the completed candles of its coin at its bar size (1h, 4h, 1d), on the exchange it
trades.

**Mechanism proposed.** Every hour, for each coin of the run: fetch the completed hourly candles since the last one
fed (one request per coin), record them, and give the same rows to every pair of that coin; each pair's own
`CandleBuilder` closes its 1h, 4h or 1d bar and the pair decides (the live branch's path, unchanged:
`ingest_completed_rows`). Hourly to daily on Kraken Futures was measured exact on the live branch (913 of 913 days).

**Choice.** One hourly feed per coin shared by its pairs (recommended: one request per coin and hour, one source of
truth per coin), or one feed per pair (simpler code, up to 15 identical requests per coin).

Parked: spot versus futures candles (topic 09, known and accepted); a candle missing or revised (the gap policy
applies as in backtests); exchange rate limits.

### B.3 Warm-up (the operator's question: how is it done, what happens if a strategy is not warmed)
**How it is done today, everywhere the same rule:**
- A strategy needs `required_bars` bars before it can decide (the bot's own count, `AdvancedStrategy.required_bars`).
- Before the first bar it trades, the bot feeds it **2 × `required_bars`** earlier bars **without trading**
  (`run_backtest`, `warmup_prefetch`; `TradingBot.warmup_cutoff_timestamp`). Why twice: a component is ready after
  `required_bars`, and its standardisation needs a history of its own values after that; twice is the bound proven in
  `run_backtest`'s docstring.
- At the first traded bar, readiness is checked on a **copy** of the strategy (checking the real one moves its state).

**What happens when a strategy is not warmed, today:**
| Where | Rule |
|---|---|
| The research (`common/data_use.md`, section 3) | **before** running, a coin's window is left out when the coin's history does not cover the warm-up; the reason is counted |
| The backtest engine | if the copy is still not ready at the first traded bar, the run **stops** (`core/backtester.py:367`) |
| The live branch (one pair) | the whole run **refuses to start** (`SystemExit`, `live/runner.py`, `warm_up`) |

**Decided (the operator, 2026-12-03): refuse to start**, as the live branch does: if any pair is not warmed, the run
does not start, and the message names each such pair and why. The per-pair alternative below is parked (part C).
Consequence: the launch configuration (stage 3) lists only pairs whose history covers their warm-up.

*Parked alternative (not adopted):* one rule, the research's. At start, each pair is warmed from its coin's history; a
pair whose history does not cover its warm-up, or which is not ready after it, is **left out**: it does not trade, it
counts as allocation 0 in its coin's target, and the reason is written in the run's summary. The other pairs run. It
is checked again at each start (a restart after the history has grown includes it). Not a refusal of the whole run:
one short coin (TAO for one strategy, today) must not stop 334 other pairs.

Example (v8 today): one pair of 335 would be left out (one daily strategy needs 962 days on TAO; Kraken's TAO
perpetual has 889).

### B.4 From the strategies to one target per coin (the share 1/N agreed)
**What it is.** A.2's steps 1 and 2, written as one formula: on coin c, what the account should hold (in USD) is the sum, over the
strategies trading c, of (account ÷ N) × weight × what the strategy invests (bought +, sold short −).
N is the number of coins in the launch configuration (agreed, Q6). ÷ the price: the target in coins.

**The order, continuing A.2's example** (BTC at 55,000 USD): the account should hold bought 40 USD = 0.00073 BTC;
it holds 0.0005 BTC: **buy 0.00023**, rounded to Kraken Futures' minimum step (0.0001 BTC): **buy 0.0002 BTC** at
market (the 0.00003 left is the rounding gap, recorded). If 074-01 then closes its short, the account should hold
bought 80 USD = 0.00145 BTC: buy 0.00075, rounded **0.0008**. Two strategies that partly cancel need one order, not two.

### B.5 Execution: orders (market orders and the exchange minimum agreed)
**What it is.** Bring each coin's real position to its target: one **market** order for (target − position), rounded
to the exchange's own minimum step; no order when the rounded difference is zero (agreed, Q5, Q7). On Kraken Futures:
the linear perpetual `PF_<COIN>USD`, 1 contract = 1 coin.

Parked until discussed: an order refused or partly filled; the account's margin; reduce-only.

### B.6 The clock: when each thing happens (the operator did not understand Q8; said simply here)
**The question.** Prices move every hour, so even with no new decision, each coin's position slowly stops matching
its target (its value moves, the account's value moves). When do we recompute the targets and send orders?

**Example.** At 00:00 BTC's target is +44 USD and the position is +44. By 15:00 BTC rose 5 %: the position is worth
+46.2, no strategy decided anything. Do we sell 2.2 USD of BTC at 15:00?
| Option | Rule | For | Against |
|---|---|---|---|
| (a) every hour, every coin | recompute all targets each hour, order where the difference reaches the minimum | one rule, simplest | many tiny orders (costs) that the research never paid: within a day, its books just drift with the price |
| (b) **a coin when one of its pairs decided, and every coin once a day at 00:00 UTC** | within a day positions drift, as the research's books do; once a day every coin is reset to its share, as the research's daily weighting does | matches the research's arithmetic (a daily return per pair, weighted each day) | two triggers instead of one |

**Agreed (the operator, 2026-12-03): follow the backtest's rule, which is (b).** Why (b) is the backtest's rule: in
the research, a pair's book changes its position only when the pair trades, and drifts with the price between trades;
the portfolio weighs the pairs' returns **day by day** (rule 6), which is the same as giving every coin back its share
once a day. So: a coin is rebalanced when one of its pairs trades, and every coin at 00:00 UTC (when the daily bars
close). The mock measures the gap that remains (rounding, timing).

### B.7 State: stop and restart (the operator's question: what is done now)
**What is done now: close.** The backtest closes every position at the end of each 4-month window
(`BacktestEngine._end_of_backtest` → `TradingBot.stop`); the live branch closes its simulated account's position at a stop
(operator 2026-11-17: "close for security"; no real order exists yet), and a restart warms up again and starts the
book flat.

**What a portfolio adds.** With real money and many pairs, a stop can be wanted (an update, a host restart) or not (a
crash). The choices are about two things, to discuss together:
- at a stop: close the real positions, or leave them;
- at a restart: start every pair flat again (today), or resume every pair exactly where it was.
A first idea for "resume": every candle fed is recorded; at restart every pair is rebuilt by feeding them again
(the code is deterministic), so its state is exactly the uninterrupted one, with no change to the strategy classes.
To discuss.

### B.8 Records
What the run writes so that a reader can audit any hour and replay it: the candles fed, each pair's per-bar record
(the backtest's own columns), each coin's target, position, order and fill, the account's value. Builds on the live
branch's run folder. To discuss after B.7.

### B.9 The mock exchange and the proof
A mock with the exchange's interface (candles from recorded files on a simulated clock; fills at the close with the
backtest's cost model), so the whole bot runs a past month in hours: stage 5's instrument, and the build's tests.
The proof: every pair's record byte-identical to the backtest engine on the same candles from the same warm-up start;
each coin's position equal to its target within the exchange minimum. To discuss last.

---

## C. Parked sub-topics (not discussed yet)
| Topic | Belongs to | Note |
|---|---|---|
| Warm-up: leave a not-warmed pair out instead of refusing the run; re-check at each start | B.3 | parked by the operator, 2026-12-03 |
| Account-level risk limits (a stop on a fall, a cap on exposure) | stage 3 | the risk gate exists per pair, off; nothing added without the operator's ask |
| Funding paid: recorded per coin and day | B.8 | `01_funding_check.md`: about 1.2 points a year on v8 |
| Order refused, partly filled, exchange down | B.5 | |
| Margin, leverage, the account's currency | B.5 / stage 3 | |
| Exchange rate limits for many coins | B.2 | one request per coin and hour |
| Spot candles in the research, futures candles live | B.2, topic 09 | accepted; 5 decisions in 321 days differ |
| The research's 4-month windows restart flat; live is continuous | B.9 | the proof compares against one backtest window over the same span |
| Aux feeds live (refused today on the live branch) | B.2 | no v8 strategy needs one |
| Limit orders | B.5 | market orders agreed |
| Notifications, monitoring, a viewer | topics 12, 14 | |
| Hosting | stage 4, topic 11 | |
| Replacing a traded portfolio by a newer version | `00_plan.md` | rule to write before stage 6 |
| Real fees and slippage against the modelled ones | B.8 | recorded beside the books' |

## D. Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | Stage 2 builds capabilities, not parameters: coins, strategies, weights, sizing and account size come from the configuration at launch (stage 3 chooses them) | the operator | "this session is to develop the bot capabilities (step 2), not to parametrize it" |
| 2026-12-03 | Q1: build on the `live-kraken-futures` branch, merged | the operator | "Yes merge" |
| 2026-12-03 | Q5: the smallest order is the exchange's own minimum | the operator | "Exchange own minimum" |
| 2026-12-03 | Q6: each coin's share is 1/N, N the number of coins in the run (any number) | the operator | "1 on number of coins parallelized (can be 25 or more or less)" |
| 2026-12-03 | Q7: market orders | the operator | "Market order" |
| 2026-12-03 | B.3: a run refuses to start when any pair is not warmed (the live branch's rule); the per-pair alternative parked | the operator | "I will go simple and refuse to start. We can park the topic" |
| 2026-12-03 | B.6: rebalance by the backtest's rule: a coin when one of its pairs trades, every coin once a day at 00:00 UTC | the operator | "We should indeed follow the backtest rule" |
| 2026-12-03 | B.1: three modes: mock, paper (real prices, no orders), live (the split into several files replaced the same day, below) | the operator | "There should be 3 targets" |
| 2026-12-03 | A.2: the slice (the coin's money, account ÷ N), the weight (a fixed part of the slice per strategy), each strategy deciding on its part as in its backtest, the account holding the sum per coin; its own card `02_slice.md` | the operator | "Clear"; "create a dedicated card for the slice" |
| 2026-12-03 | The operator's remark on rule 5 (weight per box) sent to the research designer; not a stage 2 matter | the operator | "send it to the designer. Then we forget and continue" |
| 2026-12-03 | B.1: no `run.json` (the exchange fixed in the code for now; the mode given at launch); strategy configs unchanged; one `portfolio.json` on top | the operator | "I don't think we need run.json ... the mod could be set at launch ... standard, simple" |
| 2026-12-03 | B.1: no per-strategy coins; every strategy trades every coin of the portfolio | the operator | "If it's not used in research workflow, let's discard that. We do simple" |
| 2026-12-03 | The way of working: mechanism first, then feature by feature, sub-topics parked | the operator | "a slow deep thinking from high-level mechanism design reusing what we have, feature per feature discussion with a list of parked topics" |

## E. Annex: the current state, measured (2026-12-03)

### E.1 The research's backtest (the reference)
`04_backtest/helper/run_backtest.py` → `trading-bot/backtest/run_protocol.py` → `core/launcher.py` `run_backtest` (one
coin, one window) → `BacktestEngine` → `TradingBot._process_symbol_candle_completion` per bar.
| Aspect | What it does |
|---|---|
| Unit | one strategy, one coin, one 4-month window; book starts at 1,000, flat; closed at the window's end |
| Config | `AdvancedStrategy(config_path)`; the 0.2 band from `config.json` unless overridden; `strategies.sizing` → `ForecastManager`; `strategies.min_holding_bars` → `HoldingPeriod` |
| Venue, costs | `("kraken", "perp")` → `backtest/venue_resolver.py`: Kraken spot prices as a proxy, Kraken futures fee 5 bps and per-coin slippage (`config/cost_model.json`), no funding |
| Bars | the plan's bar size; files `local_data/kraken_<COIN>_<bar>.csv` |
| Warm-up | 2 × `required_bars`, holdout guarded; not ready → the run stops |
| Portfolio | none in the engine: `combine.py` after the fact |

### E.2 This branch's live path (`main.py run_bot`)
One strategy (`strategy_config.json`), one coin (`TradingBot` refuses more, `trading_bot.py:97`), Binance margin
(`execution_handler.py`), no warm-up (`launcher.py:372`, a TODO), no usable records (no tracker passed,
`trading_bot.py:678`, `:744`), no test. Not usable for a portfolio; the merge replaces it.

### E.3 The live branch `live-kraken-futures` (2026-11-18, not merged)
`trading-bot/live/`: one pair per process on Kraken Futures `PF_`; completed hourly candles → bar; the backtest's
classes for the book; warm-up 2 × `required_bars`, readiness on a copy; orders off; restart = warm up again, book flat;
stop closes the book; replay proof byte-identical (60 simulated days); backtest unchanged (24 of 24 files). Real run:
1 bar decided, then stopped (2026-11-18). Shared files it changes: `core/launcher.py`, `core/trading_bot.py`,
`data/data_manager.py`, `execution/execution_handler.py`, `execution/portfolio_info.py`, `main.py`,
`config/settings.py`, `requirements.txt`.
**Merge onto this branch, measured** (`git merge-tree`, base `5a24022249a`): one text conflict (`.gitignore`); it
does not run as merged: `live/runner.py` imports `DEFAULT_GAP_POLICY`, replaced on master by
`default_gap_policy(interval_seconds)` (`core/launcher.py:622`). With that line adapted on a scratch copy: live tests
6 of 6 pass.
| Bot suite (pinned venv, 2026-12-03) | Passed | Skipped | Failed |
|---|---|---|---|
| This branch | 1,702 | 8 | 0 |
| The merged tree (scratch copy outside git, gap line adapted) | 1,700 | 16 | 0 |
The 8 extra skips are not explained yet (likely tests needing the repository); the merge step reruns on the real
merge and explains every difference.

### E.4 The example portfolio v8 in the bot
| Check | Result |
|---|---|
| Configs found (`find_plan`) and loaded by `AdvancedStrategy` | 15 of 15, unchanged; no aux feed |
| Bar sizes | 11 daily, 3 hourly, 1 four-hour |
| Sizing, band, holding | all `vol_target` (`max_allocation` 2); no band override; holding 1 to 72 bars (one none) |
| Pairs in the research's common records | 335 (hourly and 4-hour strategies on the 16 coins with hourly data) |
| Warm-up | daily 122 to 962 days; 4h 120 days; 1h 120 days (two), 790 days (one) |
| Kraken Futures history | covers 334 of 335 pairs today (TAO short for one strategy) |
| Exchange minimum steps at today's prices | 0.003 USD (PEPE) to 7.16 USD (ZEC); BTC 5.52 |

## What this card does not do
It does not choose the strategies, coins, weights, account size or risk limits (stage 3), the host (stage 4), or the
mocked month (stage 5).
