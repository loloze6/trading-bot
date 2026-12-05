# Fix RSIPullback history (2026-12-04): does RSIPullbackComponent's value depend only on a stated window of bars? (written before the reruns; read 2026-12-05)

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
(2026-12-05; `fix_rsipullback_history/check_load.json`, `check_load_base.json`, `compare.json`)

**Outcome: F1, then F2 on the daily books and a large change on the 1h books (none of F2 to F4 alone).**

**1. Its value against the load** (2,000 bars per book and coin, 2 load sizes):
| Book | Base: differing bars BTC / ETH | Fix: differing bars BTC / ETH | Fix: required / stable bars |
|---|---|---|---|
| 001-01.a1.c1 trend 1d | 161 / 220 | 0 / 0 | 161 / 201 |
| 001-01.a1.c1 uptrend 1d | 66 / 162 | 0 / 0 | 161 / 201 |
| 010-03.e1 1d | 533 / 531 | 0 / 0 | 161 / 201 |
| 001-01.a1.c1 uptrend 1h | 1,019 / 513 | 0 / 0 | 3,445 / 3,697 |
| 010-03.e1 1h | 1,570 / 1,547 | 0 / 0 | 3,445 / 3,698 |
| 001-02 1h | 129 / 198 | 0 / 0 | 161 / 201 |
The daily books too depended on the load (3 % to 27 % of bars), not only the 1h one of the finding.

**2. The books, rerun** (step 5 with the recorded measure; step 6 by today's rule file, which no longer holds the mean
daily return measure, so the recorded column is read for its status only). Coin-windows: the same count base and fix
(144, 144, 48, 144, 144, 48): F4 did not happen.
| Book | Step 5 recorded / base / fix | Step 6 (Sharpe) recorded / base / fix | Trades base → fix |
|---|---|---|---|
| 001-01.a1.c1 trend 1d (portfolio, paying) | confirmed t 3.48 / 3.49 / 3.47 | profitable 1.04 / 1.06 / 1.05 | 4,423 → 4,404 |
| 001-01.a1.c1 uptrend 1d (portfolio, paying) | confirmed t 3.17 / 3.21 / 3.16 | profitable 1.06 / 1.08 / 1.07 | 3,143 → 3,133 |
| 010-03.e1 1d (portfolio, paying) | confirmed t 2.93 / 2.86 / 2.92 | profitable 0.99 / 0.98 / 0.99 | 2,527 → 2,534 |
| 001-01.a1.c1 uptrend 1h (register, confirmed) | confirmed t 3.40 / 3.46 / 3.62 | not profitable −2.05 / −1.66 / **0.50** (still not) | 96,328 → **28,548** |
| 010-03.e1 1h (register, confirmed) | confirmed t 2.28 / 2.06 / 2.45 | not profitable −1.50 / −0.53 / **profitable 1.21** | 69,042 → **14,637** |
| 001-01.a1.c1 trend 1h (no result) | inconclusive t 4.74 / 4.83 / 4.74 | not profitable −2.07 / −1.70 / 0.77 (still not) | 93,707 → 25,087 |

- **Base against the record:** not identical (t 3.49 vs 3.48, etc.): the records were made before topic 62's load
  rule, and the old class's values depend on the load, so no rerun can give them back. Same verdicts and checks.
- **The daily books (the 3 portfolio candidates):** the same verdict and check; t moves by 0.05 at most, Sharpe by
  0.01; their trade counts change by 0.3 % to 0.4 %. They stand.
- **The 1h books:** the verdicts stand (t up), but the fix cuts their trades by 70 % to 79 %: the old average restarted
  from a shorter buffer as rows dropped out, so its value jittered from bar to bar (51 % to 78 % of 1h forecasts
  differed between loads) and the strategy traded on that noise. Without it, 010-03.e1 1h becomes **profitable enough
  (Sharpe 1.21)**; the two 001-01 1h books move from about −1.7 to +0.5 and +0.8, still not. The cause of the trade
  drop is read from the counts, not measured bar by bar.

**3. Tests.** The bot's: 1,708 passed, 16 skipped, 0 failed (8 tests that need pytest's log capture, run without it
by mistake, passed when run with it: 69 of 69 in their 4 files). The cards': 354 passed, 2 failed, and the same 2 fail
on the base commit (`night_merge` rule 8's replay: "refusing to merge unrelated histories" in this clone;
`regime_or_strategy` split by box and window): not this fix's.

**Step back: what does it show, and what one change would a practitioner make?** A component whose value depends on
how much history it is given is not one indicator but many: on 1h it made three books trade four times too often and
hid that one of them pays. One change: the register's and the portfolio's next rerun (topic 62's rerun plan) takes
these 6 records from this code; 010-03.e1 1h is then a paying book to consider. A check over every class (feed 2 load
sizes, count differing values) would tell whether another component reads more than its periods: for the operator, as
a topic; not built.
