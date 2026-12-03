# Stage 3: the mechanisms that let the bot be set

Status: **mechanisms agreed with the operator, specified one at a time** (started 2026-12-03). Branch
`live-prep-bot-parameters`. Nothing in `trading-bot/` changes before the operator's go on each card (CLAUDE.md,
"Shared code needs the operator's go").

**Scope (the operator, 2026-12-03): this stage builds mechanisms, not values.** As in stage 2, which coins, how much
money, how large a fall are chosen later and written in the launch file; this stage makes the bot able to take them.

## Business objective, one question
**What must the bot be able to do so that the operator can set how much it trades and when it must stop, and then
let it send real orders?**

## What already exists (stage 2, measured)
| Need | Mechanism | Where |
|---|---|---|
| Trade a list of coins and strategies at fixed weights | `portfolio.json` | `02_portfolio_config.md` |
| Know the money it has | the account's value read from Kraken (`paper`, `live`) or simulated (`backtest`, `mock`) | `02_target_per_coin.md` |
| Round orders to Kraken's smallest quantity | the coin's step, read from Kraken at start | `02_execution.md` |
| Refuse a strategy that is not warmed up | refuse to start, listing every pair | `02_warm_up.md` |
| Stop by hand | a stop closes every position | `02_stop_restart.md` |

## What is missing: three mechanisms, built in this order
| # | Mechanism | In plain words | Card | Status |
|---|---|---|---|---|
| 1 | **Size** | one number that multiplies every position: 1 as in the research, 0.5 half, 2 double | `03_size.md` | specified, to approve |
| 2 | **Safety stop** | if the account falls X % below its highest value, the bot closes everything and stops; only the operator restarts it | `03_safety_stop.md` | to write |
| 3 | **`live` mode** | the bot sends its orders to Kraken: the trading key, an order refused or partly filled, a switch at launch against sending by mistake | `03_live_mode.md` | to write (open from stage 2, `02_modes.md`) |

## After these three: what can be launched
| Mode | Can run today | After the three mechanisms | Still needed before it runs for real |
|---|---|---|---|
| `backtest` | yes | yes, with size and stop | nothing |
| `mock` | yes (Kraken's public candles, no key) | yes | nothing; stage 5's comparison month is its own work (`05_mock_paper_trading.md`) |
| `paper` | yes, built and tested offline (no real run yet) | yes | the read-only key and the host (stage 4) |
| `live` | no | yes | the trading key and the host (stage 4); the values chosen (coins, money, size, stop); stages 4 and 5 passed (`00_plan.md`) |

## Values, for later (measured 2026-12-03, not decided)
Kept so they are not measured again; the operator chooses them when the mechanisms are built. The measurement
scripts: `parameters/`.
- Coins: 40 of the 375 (strategy, coin) pairs of v8 on its 25 coins are in no test result (the hourly and four-hour
  strategies were never run on ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE: no hourly research data; 077-01 and
  067-02 never on ONDO, TAO). The 21 coins where all 15 strategies were tested: AAVE, ADA, AVAX, BTC, DOGE, ETH, INJ,
  LTC, NEAR, SUI, TRX, XMR, XRP, ZEC and the 7 final coins. TAO warms up for every strategy from about 2027-02-15.
- Money in use at size 1: on average 7 % of the account, at most 70 % (no borrowing needed).
- Rounding to Kraken's steps (21 coins): at 5,000 USD × size, 1.7 % of the targets misplaced; at 2,000, 4.2 %; at
  10,000, 0.8 %.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | This stage builds mechanisms, not values | the operator | "This session should not focus on parametization of the bot, but on building the mechanism" |
| 2026-12-03 | Three mechanisms, in this order: size, safety stop, `live` mode | the operator | "Yes go" |
