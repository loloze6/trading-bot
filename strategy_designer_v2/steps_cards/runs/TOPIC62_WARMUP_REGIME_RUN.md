# Topic 62: a strategy's warm-up includes its regime's (2026-12-04; written before the measure)

## Purpose
The operator (2026-12-04): "let's finish topic 62 as it might impact portfolio results". Rule proposed: a strategy's
warm-up = max(its components' warm-up, its regime's history need when it names a regime); the days before are not the
strategy's days. Measure, without changing `trading-bot/`, whether today's records already follow that rule, and if
not, what the rule would change in steps 5 and 6, in rule 2 per box and in the portfolio (v8 and v13, the latest).

## Expected outcomes (before measuring)
- **o1, the rule is already in force**: the regime's components are in the strategy's own `regime_detector`, so they
  enter the bot's `required_bars`; the wrapper loads twice that before each window and step 4 leaves a coin out of a
  window whose history is shorter. Then a regime strategy's records hold **0** "regime not ready" coin-days, nothing
  is diluted, the effect is nil, and the topic closes with no build (the live bot's check is then the only open part).
- **o2, the rule is not in force**: regime strategies' records hold not-ready coin-days counted as flat days; their
  averages, Sharpe and exposure are diluted; the recount changes some measures, perhaps a verdict or an admission.
- **o3, mixed**: a few such coin-days remain (another definition of "history" than the engine's, e.g. hourly books,
  or the regime label read from another file), with a small effect.

## Result: o1, the rule is already in force (and stricter than asked)
No change to `trading-bot/`; no model call. Scripts and their outputs: `runs/topic62_warmup_regime/`
(`count_not_ready.py` → `count_v8.json`, `count_v13.json`; `count_windows.py` → `count_windows.json`).

### 1. How it is today, read in the code
| Step | What the code does | Where |
|---|---|---|
| Step 3 puts the regime in the strategy | the regime's components (200-day mean held 20 days; 90-day swing against a year held 20 days) go into the plan's own `regime_detector`, with vetoes sending bars outside the regime to a flat slot | `03_test_plan/helper/make_test_plan.py:207-223` |
| The bot's warm-up includes them | `required_bars = max(regime detector's periods, components' periods, 24)`; the strategy is not ready while the buffer is shorter or the regime engine is not ready | `trading-bot/strategies/main_strategy.py:74-78, 94, 151-155` |
| The wrapper loads twice that | `warmup_prefetch`: fetches `2 * required_bars` before each window, no trading on them | `trading-bot/core/launcher.py:655-672, 983-990` |
| A strategy not ready at the window's first bar stops the run | `warmup_not_ready` → `AssertionError` | `trading-bot/core/trading_bot.py:365-371`, `core/backtester.py:367-368, 383-384` |
| So step 4 leaves such a coin out of the window, before the engine runs | "the coin's history is shorter than the plan's warm-up: N days asked" (window skipped for that coin; no delayed start, no flat days) | `common/coins.py:123-135, 164-167`; `04_backtest/helper/run_backtest.py:336-347` |
| Step 6 counts a regime book on its regime's days only | its returns, Sharpe, Calmar and "days in a position" are on the coin-days inside the regime | `06_profitability/helper/check_profitability.py:104-131, 239` |
| The portfolio counts every day | a book flat outside its regime adds 0 that day (idle money, as live) | `orchestration/portfolio_analysis/helper/analyse_portfolio.py:141-153` |

So a regime strategy's warm-up is already max(its components', its regime's), **times two**: 950 days for a regime
naming the agitation (475 × 2), 440 for the trend alone.

### 2. How much: "regime not ready" coin-days inside the regime strategies' records
| Version | Regime books | Their wrapper warm-up | Coin-days in their records | Not ready | Shortest coin history in a record |
|---|---|---|---|---|---|
| v8 | 2 of 15 (077-01 choppy agitated, 067-02 choppy calm) | 950 days | 36,466 each (common record) | **0** | 954 days |
| v13 | 4 of 17 (+ 047-01 falling agitated, 103-02 choppy calm) | 950 days | 36,466 each; own run records 22,459 and 21,619 | **0** | 954 days |
| The register | 53 records of regime books (common and own) | | 1,751,848 | **0** | 443 days (a trend-only book: needs 220) |
The 32.9 points of v8 on not-ready coin-days (`NIGHT_READINGS_A25_B28_RUN.md`) are all from the 13 books naming no
regime, which trade every day whatever the label: they are those books' days, by their own warm-up, and the rule does
not touch them. (Seen, not this topic: 6,731 of a regime book's 36,466 coin-days, 18 %, are "regime unknown", the
agitation unsettled; flat as built, and outside step 6's count since they are not the regime's days.)

### 3. The effect of the operator's rule on today's numbers
**None.** No coin-day to remove: every regime strategy's step 5 verdict, step 6 measures, rule 2 per box and the
portfolio (v8, v13: books in/out, Sharpe 2.161 / 2.173, yearly, worst fall, return at a 20 % fall) stay as they are.
Nothing was recomputed because nothing changes.

### 4. What the measure found instead: the warm-up is twice the regime's need
The rule as the operator wrote it ("the larger of the two") would load 475 days; today's engine asks 950. On the 25
portfolio coins and the 32 research windows (800 coin-windows), the coin-windows a strategy can be tested on:
| Warm-up | All windows | Check half (2022 on) |
|---|---|---|
| none (90-day and hole rules only) | 465 | 316 |
| trend once, 220 days | 441 | 308 |
| trend twice, 440 (today) | 398 | 291 |
| agitation once, 475 days | **391** | **287** |
| agitation twice, 950 (today) | **302** | **233** |
A strategy naming the agitation loses **89 coin-windows (23 %)**, 54 of them in the check half, that the operator's
rule would keep; the same doubling hits books naming no regime with long components (790, 770, 962 days in v13).
Why it is twice, read not measured: the launcher's factor 2 is its proven bound for the bot's readiness, and the bot
sets the components' history warm-up to `required_bars` (`main_strategy.py:94`, CUL-273), so a regime's 475 days are
also asked again as the components' own history after they are ready. Whether a regime strategy could be ready at
about 475 days plus its components' own warm-up is **not measured**.

## Recommendation (one)
**Close topic 62's question as "already so": no build for it.** A regime strategy's days before its regime is ready
are not in its records (0 coin-days of 1.75 million), so no measure, verdict or admission is diluted. Open instead,
as a new question for the operator, the doubling (section 4): it removes data, it does not add false days.
If the operator wants it opened, the plan (not built; shared code):
1. **Measure first, no change:** feed one coin's bars to the bot's `AdvancedStrategy` on a regime plan and on its
   plan without the regime, from the coin's first day, and record the first ready bar of each (read only).
2. **If ready at about max(475, components) rather than 950:** the smallest standard change is in the bot, where the
   warm-up is defined (the components' history warm-up from the components' own periods, not from `required_bars`
   that includes the regime), so the wrapper's `2 × required_bars` and step 4's `plan_warmup` follow unchanged. Not
   in the measures' day count: the days are already excluded there.
3. **Proof:** rerun fixed plans (a book naming no regime, short components; one naming a regime) on fixed coins and
   windows; files compared one by one: identical for the first; for the second, the same coin-windows identical and
   the named difference = the added coin-windows. Elsewhere: step 4's count of usable windows (`data_use.md`, 331 →
   more), the draw's rule (`detector_warmup`), and the live bot: a regime instance needs about 475 days of history
   instead of 950 (`live_preparation/05_mock_paper_trading.md`, warm-up line); all 25 coins have more than 475 days,
   so the live bot meets no not-ready day either way.
