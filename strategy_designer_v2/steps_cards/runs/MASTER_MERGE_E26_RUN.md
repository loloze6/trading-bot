# E26: the research working branch merged into master, and its proof (2026-12-06; purpose and outcomes written before the proof)

## Purpose
The operator's go (2026-12-06, "Go for 6"; next steps line E26): merge master (head `4f47eb71fa5`, the live bot and
its paper run on `portfolios/v8_20coins`) with the research working branch (`ccr-6624e33e-aakrpv`, head
`8aa667dafcd`), on branch `master-merge-research`, and prove, as CLAUDE.md's rule on shared code asks, that what runs
today on master gives the same files after the merge, every difference named. The designer session pushes to master
after reading this; this session pushes only `master-merge-research`.

The research side changes shared code that master runs: "stable bars" (topic 62: `core/launcher.py`,
`core/trading_bot.py`, `strategies/strategy_engine.py`, `main_strategy.py`, `registry.py`) and
`strategies/strategy_components.py` (20 new classes, 10 changed; v8 uses 2 of the 10: `RSIPullbackComponent`,
`RangeInReturnStdComponent`).

## The four checks, and what each is expected to show
| # | Check | Expected |
|---|---|---|
| 1 | Both test suites on the merged tree, each alone (the cards', the bot's) | all pass, or the failures master already has, named |
| 2 | v8's components: every component value of v8_20coins' 15 configs, bar by bar, master's code against the merged code, same bars | identical everywhere, except `RSIPullbackComponent` (fix of 2026-12-04: its RSI now reads the last 10 × period + 1 closes, not the whole buffer; expected: tiny differences, and the component ready later). `RangeInReturnStdComponent` at its default `period` 1 (v8's setting): identical |
| 3 | The bot itself (`run_portfolio --mode backtest`, `live/portfolio_run.py` unchanged by the merge) on one fixed month, master against merged, its files compared one by one | stable bars does not reach the bot (the bot loads 2 × `required_bars` itself); the only expected change is through `RSIPullbackComponent` in 001-01: a later first ready bar (`required_bars` 61 → 161) so an earlier warm-up start, and the RSI's tiny value change; any decision or order that changes is named by coin and day |
| 4 | What the merge changes elsewhere: `trading-bot/live/`, `deploy/`, the paper run as installed | no change to live/ or deploy/; the paper run changes only when the operator pulls master on the server |

Two choices made for the brief, said here before the results:
- **The final coins are left out of checks 2 and 3.** v8_20coins holds 6 of the 7 final coins (XLM, SOL, DASH, UNI,
  LINK, SHIB; `common/coins.py`, `FINAL`), which are kept for the final test, once. Checks 2 and 3 use the other 14
  coins (AAVE, ADA, AVAX, BTC, DOGE, ETH, INJ, LTC, NEAR, SUI, TRX, XMR, XRP, ZEC); check 3's portfolio is v8_20coins'
  15 strategies and weights on those 14 coins.
- **Check 3's month**: the last complete month that the holdout guard allows and that the 14 coins' files cover (their
  hourly files after the merge end in mid-November 2026): October 2026, after the last fold (w32). Both trees read
  the same files: master's 22 hourly and 4-hour files of these coins end at 2025's end, the merged ones extend them
  (append-only, see 4), so the merged files are given to both. `backtest` mode (`02_backtest_mode.md`), not `mock`:
  `mock` reads Kraken's API, which is not a fixed input. Both bar settings are run: `own` (the research's own input)
  and `1h` (bars built from hourly candles, the live path).
