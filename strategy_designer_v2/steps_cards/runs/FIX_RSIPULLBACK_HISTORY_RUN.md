# Fix RSIPullback history (2026-12-04): does RSIPullbackComponent's value depend only on a stated window of bars? (written before the reruns)

**The operator (2026-12-04):** "fix or delete" `RSIPullbackComponent`, by one rule: fix it if a portfolio candidate or a
register book uses it, delete it otherwise. Shared code (`trading-bot/`): proof by rerun on fixed inputs. No model call
(step 5 is rerun with each book's recorded `measure.py`). Branch `fix-rsipullback-history` (from `topic62-stable-bars`),
not merged.

## Purpose
One question: **can the books that use `RSIPullbackComponent` be trusted, i.e. is each of its values the same whatever
history is loaded before the window, and what do their verdicts (step 5) and checks (step 6) become once it is?**

Why: `TOPIC62_STABLE_BARS_BUILD_RUN.md` found that the class averages (Wilder's EWM) over the whole row buffer, whose
length is `required_bars + 100` once full and the bars loaded so far before that: on 001-02 (1h) 8.2 % of the forecasts
differ from the long history even with `stable_bars` loaded. Its `get_required_periods` said `period + 1` (15); it read
up to the whole buffer.

## The rule: fix (the users of the class)
20 files of the cards name the class (19 plan configs, and one config copied into a record). Matched by book id
against the register (`orchestration/ideas_similarities_check/register/books.json`) and the portfolio versions
(`orchestration/combine/portfolios/v1`..`v14/portfolio.json`):

| Book (the run of its record) | Plan configs naming the class | Register | Portfolio |
|---|---|---|---|
| 001-01.a1.c1 high-rsi-trend-continuation 1d (`paying_rerun_run`) | `validation_run` | paying | candidate, v1 to v14 |
| 001-01.a1.c1 high-rsi-uptrend-continuation 1d (`paying_rerun_run`) | `validation_run` | paying | candidate, v1 to v14 |
| 010-03.e1 rsi-side-predicts-next-week 1d (`paying_rerun_run`) | `hold_paying_run`, `hold2_rerun_run`, `night_rsi_run` | paying | candidate, v1 to v14 |
| 001-01.a1.c1 high-rsi-uptrend-continuation 1h (`retest_1h_run`) | `retest_1h_run` | confirmed | no |
| 010-03.e1 rsi-side-predicts-next-week 1h (`retest_1h_run`) | `retest_1h_run` | confirmed | no |
| in no result (register or portfolio) | `retest_1h_run` 001-01.a1.c1 trend 1h; `validation_run` 001-01.a1 1d; `hourly_run` 001-01, 001-02, 001-03, 001-04 (1h); `05_verification/cut_records` 001-01 1d (plan and record); `05_verification/planted_test` 001-01 1d (4 configs); `topics/08_review/combo-in-between_1d` | | |

Three portfolio candidates and five register books use it: **fix**. Outside the cards: the bot's shipped
`trading-bot/strategy_config.json` (the live default config) and three of the bot's tests.
These configs are records of the past: none is edited. Run again on this code they give the fixed values.

## What was changed (shared code)
| Where | What |
|---|---|
| `trading-bot/strategies/strategy_components.py` | `RSIPullbackComponent`: Wilder's RSI (unchanged formula) over the last `10 × period + 1` closes, never more; `is_ready` and `get_required_periods` at that window (`WINDOW_PERIODS = 10`), so `required_bars` and `stable_bars` cover it. The weight the old average gave outside the window: (1 − 1/period)^(10 × period), below 5e-5 |
| `03_test_plan/helper/reference/component_catalogue.md` | its row: the window, its periods `10 × period + 1` (141) |
| `trading-bot/tests/test_rsi_pullback_window.py` | new: the same value with 0, 50 or 300 closes before its window; ready and required at 141 for period 14 |
| `trading-bot/tests/test_cul273_nan_policy.py` | its three RSI tests fed 60 bars, not 20 (period 5 is now ready at 51) |
| `trading-bot/tests/test_history_op_readiness.py` | the shipped config's `required_bars`: 120 → 170 (the engine's own number, 44 → 170, is now the larger one) |

The classing row (`common/idea_category_components.csv`) is unchanged: what the class measures did not change.

**Why this cannot leak:** it reads only closes at or before the bar, and fewer of them than before.

**Why 10 × period and not the RSI over `period` alone:** it keeps Wilder's RSI, the one the plans name and the books
were tested with (within 5e-5 of its weight); a simple average of `period` changes would be another indicator.
The cost: a 1h book with `period` 336 waits 3,361 bars (140 days) before its first value (it waited 337).

## Method
1. **Its value against the load** (`fix_rsipullback_history/check_load.py`, the bot's own `AdvancedStrategy` fed bar by
   bar): each register book that uses the class, and 001-02 (1h, the finding's book), on BTC and ETH, 4 windows of 500
   bars spread over the coin's file: the forecasts fed `stable_bars` before the window against fed 3 × `stable_bars`
   more (2 load sizes). Run on the base commit (`76cb7d57d21`, a worktree) and on the fix.
2. **The books, rerun** (`rerun.sh`, then `compare.py`): the 5 register books (and the 1h trend book of the same run),
   step 4 (`run_backtest.py`, the plan as it is), step 5 (`make_verdict.py --measure` with the book's recorded
   `measure.py`: no model call), step 6, into a scratch folder, once by the base commit's code and once by the fix.
   Base against the record: is the record reproduced today? Fix against base: what the fix changes.
3. The bot's and the cards' test suites.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| F1 | the fix: 0 differing forecasts between the 2 loads on every book; the base differs | `check_load.json` | the class now reads a stated window |
| F2 | the books keep their verdict and check (confirmed / paying), numbers moved a little | `compare.json`: step 5 status and t, step 6 status | the register and portfolio stand; their records are rerun as planned (topic 62's rerun) |
| F3 | a book loses its verdict or its check | the same | its result came partly from the history loaded: the register and the portfolio drop it at their rerun |
| F4 | a 1h book loses coin-windows (140 days of warm-up the file lacks) | `coin_windows` base vs fix | stated, not hidden: those windows are not measurable with this indicator |

## Reading
(to come)
