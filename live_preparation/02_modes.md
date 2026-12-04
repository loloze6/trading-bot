# The four modes: one real piece added at a time

(Stage 2, `02_bot_portfolio.md`; agreed with the operator 2026-12-03. Replaces the three modes of
`02_portfolio_config.md`.)

## Business objective, one question
**How is the bot proven step by step, so that when something fails, the one piece that just became real is the
cause?**

## The ladder (agreed)
The same code in every mode; each mode makes **one** more piece real.
| # | Mode | Prices | Clock | Account (total, positions) | Orders | What it tests | Stage |
|---|---|---|---|---|---|---|---|
| 1 | `backtest` | the research's own price files (`trading-bot/local_data/`) | as fast as possible | simulated | filled in the simulation | the new capabilities (instances, records, scales, targets) against the research itself | 2 |
| 2 | `mock` | the exchange's API, a past period | simulated, fast | simulated | filled in the simulation | fetching bars from the exchange | 2, 5 |
| 3 | `paper` | the exchange's API, live | real | **real, read** from the API | computed and recorded, **not sent** | the real clock; reading the real account | 4 |
| 4 | `live` | the exchange's API, live | real | real | sent | orders | 6 |

**Built and proven in this order:** `backtest` first (`02_backtest_mode.md`), then `mock`, then `paper`, then `live` (stage 3: `03_live_mode.md`, built 2026-12-04).

## What changed in earlier decisions (2026-12-03)
- `paper` reads the real account (its total and positions) and sends nothing; it no longer fills in a simulated
  account. Consequence: the real position stays as it is (usually flat), so `paper`'s orders are what `live` would
  send from the account's actual position; that the account reaches its targets is proven in `backtest` and `mock`.
  `02_execution.md` and `02_stop_restart.md` are updated (no `account.json`).
- The simulated exchange account exists in `backtest` and `mock` only.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | Four modes, one real piece added each: backtest, mock, paper, live; built in this order | the operator | "should we have another mode backtest ... Then we implement and test and then go to mock ... Then we test paper ... Step by step?"; "Yes, write backtest mode up" |
| 2026-12-03 | `paper` reads the real account and sends nothing (no simulated account in paper) | the operator | "test paper to test portfolio retrieval" |
