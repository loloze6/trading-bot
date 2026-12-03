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

### A.0 The words, and where each is defined
| Word | In one line | Card |
|---|---|---|
| Portfolio | the coins, and the strategies with their weight and bar size, given at launch | `02_portfolio_config.md` |
| Instance | one strategy on one coin: its strategy, decision code, simulated account and bar builder, as in the backtest | `02_warm_up.md` |
| The coin's slice | the money given to one coin: the account ÷ N coins | `02_slice.md` |
| A strategy's weight | its fixed part of each coin's slice (research rule 5) | `02_slice.md` |
| A strategy's part | weight × the coin's slice | `02_slice.md` |
| What a strategy invests | the share of its part it puts in the coin, bought or sold short, decided at each bar | `02_slice.md` |
| The account's position on a coin | what the coin's instances hold, added: one position per coin on the exchange | `02_slice.md` |
| Bar | a 1h, 4h or 1d candle built from the exchange's completed hourly candles | `02_market_data.md` |
| Cut-off, warm-up, ready | the first traded bar; 2 × `required_bars` fed before it without trading; able to decide | `02_warm_up.md` |
| Mode | `mock`, `paper`, `live`, given at launch | `02_portfolio_config.md` |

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
| B.1 | The launch configuration: what runs | **closed** (2026-12-03): `02_portfolio_config.md` |
| B.2 | Market data and bars | **closed** (2026-12-03): `02_market_data.md` |
| B.3 | Warm-up | **closed** (2026-12-03): `02_warm_up.md` |
| B.4 | From the instances to one target per coin | **in discussion** |
| B.5 | Execution: orders | to discuss (market orders, exchange minimum agreed) |
| B.6 | The clock: when each thing happens | **agreed**: the backtest's rule (2026-12-03) |
| B.7 | State: stop and restart | to discuss |
| B.8 | Records | to discuss |
| B.9 | The mock exchange and the proof | to discuss |

### B.1 The launch configuration: what runs (closed 2026-12-03: `02_portfolio_config.md`)
One `portfolio.json` (the coins; per strategy its config, bar size, weight) on top of the research's strategy configs,
unchanged; the mode (`mock`, `paper`, `live`) in the launch command; the exchange fixed in the code; every strategy
trades every coin, the pairs controlled by data and warm-up at start, not by a parameter. The full card:
`02_portfolio_config.md`.

### B.2 Market data and bars (closed 2026-12-03: `02_market_data.md`)
On the clock, a few seconds after each hour: one request per coin for its completed hourly candles (one retry if
missing), recorded once per coin, handed to every strategy on that coin; each strategy builds its own 1h, 4h or 1d bar
with the backtest's `CandleBuilder` and decides when its bar closes. Source: Kraken Futures. The full card:
`02_market_data.md`.

### B.3 Warm-up (closed 2026-12-03: `02_warm_up.md`)
One instance per strategy and coin; one hourly history fetched per coin; each instance fed exactly 2 ×
`required_bars` of its own bars before its cut-off (the bar forming at launch), readiness checked on a copy; the run
refuses to start if any instance cannot be warmed. The full card: `02_warm_up.md`.

### B.4 From the instances to one target per coin (in discussion; the slice 1/N agreed)
**What it is.** The step that turns what every instance holds in its simulated account into what the real account
must hold on each coin, so that the account earns what the research's portfolio earns (`02_slice.md`).

**The difficulty, in plain words.** Each instance's simulated account has its own size: it started at 1,000 USD at
launch (as in a backtest) and has since grown or shrunk with its own results. The real money given to that instance
is something else: its part = weight × the coin's slice. So the instance's holding must be **scaled** from its
simulated account to its real part.

**The research's rule, read exactly** (rule 6, `combine.py`, `per_coin`): each day, a coin's return is the sum of
weight × each instance's return **that day** (its simulated account's value at the day's close ÷ at the previous
close − 1), then the mean over the coins. In money: at each day's start, every instance's part is set to weight ×
the account ÷ N; during the day, that part grows or shrinks exactly as the instance's simulated account does (its
intraday trades included); the next day starts again from weight × account ÷ N.

**Mechanism proposed: one scale per instance, set once a day.**
1. **At 00:00 UTC** (after the daily bars are decided), for each instance:
   `scale = its part ÷ its simulated account's value = (weight × account value ÷ N) ÷ simulated value`.
2. **At any moment**, the instance's real holding (in coins) = scale × what its simulated account holds (in coins).
   Between two trades of the simulated account, the real holding does not move: it drifts with the price, as the
   simulated one does.
3. **The coin's target** = the sum of its instances' real holdings (bought +, sold short −), in coins.
4. The target changes only when an instance's simulated account trades (its holding changes) or at 00:00 (the scales
   are set again). This is B.6's agreed rule ("a coin when one of its strategies trades, every coin once a day"),
   which here comes out of the arithmetic by itself.

**Example.** Account 10,000 USD at 00:00, N = 25 coins: BTC's slice 400 USD. BTC at 55,000 USD.
| Instance on BTC | Weight | Its part | Its simulated account | Scale | Simulated holding | Real holding |
|---|---|---|---|---|---|---|
| 077-01 | 0.333 | 133.3 USD | 1,250 USD | 133.3 ÷ 1,250 = 0.1067 | bought 0.0136 BTC (750 USD: 60 %) | bought 0.00145 BTC (80 USD) |
| 074-01 | 0.2 | 80 USD | 900 USD | 80 ÷ 900 = 0.0889 | sold short 0.0082 BTC (450 USD: 50 %) | sold short 0.00073 BTC (40 USD) |
| 001-01 | 0.1 | 40 USD | 1,100 USD | 0.0364 | nothing | nothing |
| **Target on BTC** | | | | | | **bought 0.00073 BTC (40 USD)** |
If 074-01 later closes its short (its simulated holding becomes 0), the target becomes 077-01's holding alone,
bought 0.00145 BTC: the order is buy 0.00073, rounded to the exchange's step (0.0001 BTC): **buy 0.0007 BTC**.
If BTC rises 2 % during the day: 077-01's simulated account gains 15 USD (1.2 %), its part 1.60 USD; 074-01's loses
9 USD (−1.0 %), its part −0.80 USD; the real BTC holding (40 USD) gains 0.80 USD: the research's +0.80.

**Why this is exact (and simple).** The real holding is the simulated holding times a number fixed for the day, so
the real profit on the coin is that number times the simulated profit: weight × the slice × the instance's return
that day, which is rule 6. The instances decide on their simulated accounts only; the real account never feeds back
into a decision.

**What is read, and where.**
| Input | Source |
|---|---|
| Each instance's simulated value and holding | its simulated account (the backtest's `MockPortfolioInfo`), after its last decision |
| The account value at 00:00 | the account the orders go to: the exchange account in `live`; a simulated exchange account in `mock` and `paper` (see the question below) |
| Weights, N | `portfolio.json` |

**Questions to close B.4.**
1. The scale set once a day at 00:00 from the account's value: agreed?
2. In `paper`, orders are not sent, so the real account never holds the targets. To read an account value and
   positions that follow the orders, `paper` would fill its orders in a **simulated exchange account** (the same as
   `mock`'s, at the exchange's live prices): `mock` = recorded prices + simulated account; `paper` = live prices +
   simulated account; `live` = live prices + the real account. Agreed?

Parked: the account value's exact definition on Kraken Futures (margin balance with open profit or loss: B.5 / stage
3); fees paid by the real account versus the simulated ones (B.8).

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
| 2026-12-03 | B.1 closed, its card `02_portfolio_config.md`; which pairs trade is controlled by data and warm-up, not a parameter; data missing during a run parked | the operator | "it should not be a parameter"; "B1 closed when you will have created a dedicated section" |
| 2026-12-03 | B.2 closed, its card `02_market_data.md`: one request per coin, on the clock | the operator | "Yes and yes" |
| 2026-12-03 | B.3 closed, its card `02_warm_up.md`: exactly 2 × `required_bars` per instance from one hourly history per coin, readiness on a copy, refuse to start | the operator | "Yes, close B.3" |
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
