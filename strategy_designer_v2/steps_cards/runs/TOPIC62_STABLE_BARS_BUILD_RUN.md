# Topic 62 build: stable bars instead of twice the required bars (2026-12-04; purpose and outcomes written before the proof)

## Purpose
The operator's go (2026-12-04) to build topic 62 step 1's recommendation in shared code (`trading-bot/`), with its
proof: before each window the backtest loads the bars after which every value is final ("stable bars"), not
2 × `required_bars`; step 4's coin-window check asks the same. Then the plan only (not run) of the reruns.

## Expected outcomes (before the proof)
- **p1, as step 1 said**: on the coin-windows both runs hold, identical files; the only difference the coin-windows
  added (about 302 → 391 for a regime book); no window stops.
- **p2, a difference on shared coin-windows**: a value or a trade changes (a warm-up still too short, or the gap rule
  seeing a hole the old load held and the new one does not): find the cause before anything is claimed.
- **p3, windows stop**: the new load is too short somewhere (a hole): fix the rule, not the case.

## Result: p3 first (fixed), then p1
Scripts and outputs: `runs/topic62_stable_bars_build/` (`proof_run.py`, `compare.py`, `proof/compare_*.json`;
`check_hourly.py` → `check_hourly.json`; `gap_risk.py` → `gap_risk.json`; `plan_counts.py` → `plan_counts.json`).
No model call.

### 1. What was built (one rule)
| Where | What |
|---|---|
| `strategies/registry.py` | `history_op_values_read`: the history values a component's ops READ once its history is full (a standardise op its window + 1; an op over the whole history the deque's length; identity 1) |
| `strategies/strategy_engine.py` | `get_stable_periods()`: for each component, its periods − 1 + the history values it needs before its value is final = max(the values its forecast waits for, max(2, its ops' minimum), the values its ops read); a block regime with its standardisation's window |
| `strategies/main_strategy.py` | `AdvancedStrategy.stable_bars = max(required_bars, the engine's stable periods)`, beside `required_bars` (the regime detector's periods are in it). Readiness (`required_bars`) unchanged |
| `core/launcher.py` | `warmup_prefetch` loads `stable_bars` **bars** before the window (`_warmup_fetch_start`: a hole moves the first day back by the bars it leaves missing; the step doubles across a longer hole; stops at the file's coverage or a stretch as long as the warm-up with no bar). Docstring says the rule |
| `core/trading_bot.py` | the not-ready message names `stable_bars` (was "2x-required_bars") |
| `steps_cards/common/coins.py` | `plan_warmup` asks `stable_bars` (`PREFETCH_FACTOR` removed); the detector alone: its required periods; `left_out` counts the coin's recorded days before the window against the warm-up's bars |
| Docs | `trading-bot/DOC/USER_GUIDE.md` §5.1 (the rule and its reason), `common/data_use.md`, `04_backtest/card.md`, `live_preparation/05_mock_paper_trading.md` (warm-up line) |
| Tests | `trading-bot/tests/test_stable_bars.py` (5: the values read, the count, fed stable bars = the whole history and required bars ≠, the load in bars past a hole, across a longer hole); `common/test_coins.py` (bars past a hole; the real-file count 331 → 329, see 4) |

**Why this cannot leak:** only bars before the window's first bar are loaded, as before; reaching back past a hole
adds only earlier days; the holdout guard is unchanged.

**The numbers** (this build's `AdvancedStrategy`): 077-01.b1 475 (was 950 loaded), 074-01.b1.d2 92 (122), 032-01…d2
182 (228), 031-01.g1.g1.g1.g3 385 (770). Step 1's 91 and 181 are the bars strictly needed; `stable_bars` counts the
window's first bar too, as `required_bars` does (one bar more).

### 2. What the doubling was hiding (found while building)
| Found | By | Fixed how |
|---|---|---|
| A component with no history op is ready one bar after `required_bars` (its forecast waits for 2 history values, `required_bars` counts 1) | the bot's `test_warmup_check` (457 bars loaded, not ready) | `stable_bars` counts that guard; `required_bars` not changed (it drives the gap rule and the live readiness) |
| The load was in calendar days: a missing day in the last 475 days leaves 474 bars and the run stops (not ready). On the proof plans: 19 coin-windows of 077-01.b1, 20 of 031-01 have a hole in the new load | `gap_risk.py` | the launcher loads bars, reaching back past a hole; step 4 counts bars |
| The first reach-back stopped when a step landed inside a longer hole: LTC w1-w2, ETH w3 of 031-01 stopped at 383 of 385 bars | the proof's first pass | the step doubles; test added |
| 11 of 1,855 step 4 configs need more than 2 × `required_bars` (8 daily, 3 hourly; e.g. 032-02.b1 560 vs 362): their first window bars were not final | counted over every config | the rule loads them in full; 1 of them has a common record (`retest_monday_run` 011-01.b2: 770 vs 962 loaded, so it was covered) |
| `RSIPullbackComponent` (an average with no end over the whole row buffer) reads more than its periods: 001-02 (1h) differs from the long history on 8.2 % of bars with `stable_bars` and 8.6 % with 2 × (2,822 and 2,976 of 34,500, BTC) | `check_hourly.py` | **not fixed** (outside this build; the same today): a component must say in its periods what it reads. For the operator |

### 3. The proof: three plans rerun on the 25-coin common record, base code against the build
Each record made by the common record's own `backtest` (step 4's `run_part`), into a scratch folder, once from a
worktree of the base commit (`3923e7ed4ae`) and once from the build; compared file by file (`compare.py`).
| Plan | Coin-windows old → new | Shared: bars, trades, forecast distribution byte-identical | Stopped | Removed |
|---|---|---|---|---|
| 074-01.b1.d2 (no regime, 122 → 92) | 457 → 465 (+8) | **457 of 457** | 0 | 0 |
| 077-01.b1 (choppy agitated, 950 → 475) | 302 → 391 (+89) | **302 of 302** | 0 | 0 |
| 031-01.g1.g1.g1.g3 (no regime, 770 → 385) | 332 → 405 (+73) | **332 of 332** | 0 | 0 |
**The named differences, all expected:** in `manifest.json` the run id, its time, the commit, and the loaded history
(`data.start`, `data.bar_count`, `data.data_sha256`: a shorter load); in `metrics.json` `data_quality.events` and
`gaps_detected` on 9, 33 and 34 coin-windows: holes that were inside the old load and are before the new one (recorded
as seen, they changed no trade). The standardise values: no difference, because the old 2 × already covered these
three plans' windows (step 1's differences were with `required_bars` alone).
**Gap-rule risk** (`gap_risk.json`): holes of 2 days or more inside the old load only: 2, 104 and 102; the closest
ends 1 day before its blocking (required bars after the hole) would reach the window; none changed a file.

### 4. The rule on the 1h and 4h books (step 1 did not measure them)
Forecasts fed `k` bars before windows of 500 bars, against the same strategy fed 3 × stable bars more
(`check_hourly.json`; bars differing of bars compared):
| Plan | required → stable | `required_bars` | 2 × | `stable_bars` |
|---|---|---|---|---|
| N2-04.e1 (1h, regime) | 1561 → 1941 | 8,541 / 32,000 and 8,087 / 29,000 | 0 | **0** |
| 091-01.c1 (4h, regime) | 451 → 721 | 0 | 0 | **0** |
| 001-02 (1h, RSI) | 35 → 75 | 3,910 / 34,500 | 2,976 | 2,822 (the component above) |
Step 4's real-file count at a 790-day warm-up: 331 → 329 coin-windows (LTC w1, w2 hold 614 and 735 recorded days).

### 5. Tests
The bot: 1,714 passed, 0 failed (slow suite: 71 skipped here, no Binance caches; 1 failure,
`test_run_backtest_kraken_aux_feed_fails_loud`, the same on the base commit). The cards: 339 passed, 1 failed
(`regime_or_strategy` `test_the_split_by_box_and_by_window_adds_up`, the same on the base commit); `night_merge`
fails here on "refusing to merge unrelated histories" (this container's shallow clone), not run in the final pass.

### 6. What it changes elsewhere
- **Every new step 4 record**: more coin-windows (a regime book naming the agitation: 302 → 391 of 800 on the common
  record), identical values on the others; the research draw's `detector_warmup` (950 → 475 days) changes the
  drawable coins of future runs only.
- **The live bot**: readiness is `required_bars`, unchanged. The live launcher loads **no history** today
  (`core/launcher.py`, the warm-up TODO in `run_bot`); a live instance becomes ready after `required_bars` live
  bars. Nothing follows automatically: when stage 4/5 builds the live warm-up, it should load `stable_bars` bars (the
  same `_warmup_fetch_start`), 475 days for a regime instance, not 950.
- `required_bars` is not changed: the gap rule's thresholds and the buffer size are the same.

## The plan (not run): what to rerun
Counted by `plan_counts.py` on the 311 common records (25 coins, 32 windows):
| Group | Records | Coin-windows now → after | Engine time recorded |
|---|---|---|---|
| **v14's books** (first) | 17 | 6,724 → 7,332 (+608) | 17,729 s (4.9 h) |
| Regime books, agitation (475 d) | 36 | 11,849 → 14,531 (+2,682) | 40,418 s |
| Regime books, trend only (220 d) | 58 | 19,714 → 23,525 (+3,811) | 39,554 s |
| No full regime, old load ≥ 700 d (e.g. 031-01 770, 011-01.b2 962, 026-03 790) | 37 | 15,432 → 16,072 (+640) | 56,128 s |
| No full regime, shorter | 180 | 81,303 → 82,943 (+1,640) | 103,167 s |
| **All** | **311** | 128,298 → 137,071 (+8,773) | 239,266 s (66 h; here about 15 min per record on 4 cores: about 78 h) |
Every common record gains coin-windows; on the windows it holds, the proof says nothing changes. The runs' own step 4
records (12 coins each) are not rerun: they are the record of what each run decided.

**Order and commands** (on the operator's go; each a merge of this branch first):
1. Step 4, 5, 6 on the common data, v14's 17 books first, then the rest by shard (the existing result is moved aside
   first: the helper skips a book whose result exists):
   `python3 orchestration/common_record/helper/common_record.py --register --keys-file FILE --shard i/n --python VENV_PYTHON`
2. The register: `VENV_PYTHON orchestration/ideas_similarities_check/helper/ideas_similarities_check.py --all`
3. The boxes and the portfolio: `VENV_PYTHON orchestration/combine/helper/boxes.py`, then
   `VENV_PYTHON orchestration/combine/helper/update.py --measure-again v13 v14` (and a new version if the list
   changes: `update.py`), its analysis following.
Estimated: v14's books about 4.5 h here (17 × 15 min), the whole register about 78 h on one 4-core container, or a
few hours over parallel shards; steps 2 and 3 minutes.

## The live warm-up (designer's answer (a), 2026-12-04): read only, the live edit left to the live branch
The live code (`live-prep-hosting`, `live-prep-bot-parameters`) shares no commit with this branch, so it is not edited
here. Its call sites, for the live branch's session: `portfolio_run.py:78-81, 196, 201, 373`,
`portfolio_paper.py:93-99`, `proof/portfolio_proof.py:147`. They should load `stable_bars` **bars** (reaching back
past holes, as `_warmup_fetch_start`), not days. Table: `runs/topic62_stable_bars_build/v8_live_warmup.md`. v8's 15
strategies: every new load ≤ the old one (e.g. 077-01.b1 950 → 475 days; 026-03 1h 18,960 → 9,480 bars;
011-01…b1 962 → 770). Its 210 instances on the 14 non-final coins of v8's 21: every coin's file holds both loads (the
fewest bars: SUIUSD, 1,304 daily). The 7 final coins were not read.

## The rerun (the operator's go, 2026-12-04): v14's 17 books, the register, the portfolio
`ccr-6624e33e-aakrpv` merged into this branch first (`6c2e25bcd0e`). Then
`common_record.py --register --keys-file <v14's 17 keys> --shard 1/1` (22:33 to 03:00 UTC, about 4.5 h: as planned),
`ideas_similarities_check.py --all` (30 min), `boxes.py`, `update.py --measure-again v14 v15`, and
`analyse_portfolio.py v8`. The earlier records were moved aside first (the helper skips a book with a result).
**Expected:** more coin-windows, the same verdicts, the portfolio about the same. **Found:** as expected, except one
book (047-01.b1) that loses its step 5 and step 6 on the added windows.

### Per book (`books_before_after.py` → `books_before_after.json`); before = the stored record, after = this build
| Book | Coin-windows | Step 5 | statistic | Step 6 | Sharpe | minus holding | Calmar |
|---|---|---|---|---|---|---|---|
| 077-01.b1 choppy agitated | 302 → 391 | confirmed | 2.26 → 2.42 | paying | 1.48 → 1.31 | 0.42 → 0.34 | 1.40 → 1.26 |
| 074-01.b1.d2 | 462 → 465 | confirmed | 2.14 → 2.21 | not | 0.42 → 0.41 | −0.65 → −0.67 | 0.15 → 0.15 |
| 026-04…heavy-weekend-falls (1h) | 289 → 291 | confirmed | 5.16 → 5.09 | not | 0.46 → 0.49 | −0.64 → −0.61 | 0.40 → 0.43 |
| **047-01.b1** | 302 → 391 | **confirmed → inconclusive** | 2.04 → 1.95 | **paying → not** | 1.02 → 0.84 | 0.36 → 0.29 | 0.88 → 0.64 |
| 031-01.g1.g1.g1.g3 | 378 → 405 | confirmed | 2.60 → 2.55 | not | 0.78 → 0.76 | −0.14 → −0.13 | 0.58 → 0.56 |
| 030-03…b1 | 462 → 465 | confirmed | 4.62 → 4.93 | not | 0.85 → 0.85 | −0.22 → −0.24 | 0.79 → 0.79 |
| 103-02.g1.d1.b1 | 302 → 391 | confirmed | 2.83 → 2.78 | paying | 1.03 → 0.86 | 0.85 → 0.57 | 1.07 → 0.78 |
| 092-01.e1.e1.e1 (4h) | 276 → 280 | confirmed | 3.02 → 2.92 | paying | 1.45 → 1.46 | 0.21 → 0.21 | 1.21 → 1.22 |
| 031-01.g1.g1.g2.g1.d1 | 462 → 465 | confirmed | 5.83 → 5.71 | paying | 1.25 → 1.24 | 0.18 → 0.16 | 1.01 → 0.99 |
| 031-01.g1 | 462 → 465 | confirmed | 2.88 → 2.79 | not | 0.74 → 0.74 | −0.33 → −0.35 | 0.55 → 0.54 |
| 032-01…d2 | 453 → 446 | confirmed | 4.37 → 4.25 | paying | 1.09 → 1.04 | 0.04 → 0.11 | 0.84 → 0.80 |
| 001-01…a1 | 462 → 465 | confirmed | 7.70 → 7.53 | paying | 1.72 → 1.73 | 0.64 → 0.64 | 1.87 → 1.88 |
| 018-05…b1 (1h) | 289 → 291 | confirmed | 5.01 → 5.02 | paying | 1.28 → 1.31 | 0.18 → 0.21 | 1.14 → 1.13 |
| 067-02.b1.b1.d3 | 302 → 391 | confirmed | 2.15 → 2.23 | paying | 1.05 → 0.89 | 0.87 → 0.60 | 1.63 → 1.15 |
| 011-01…d2 (night6) | 462 → 465 | confirmed | 4.76 → 4.89 | not | 0.38 → 0.39 | −0.70 → −0.70 | 0.10 → 0.11 |
| 011-01…b1 turbulent | 356 → 330 | confirmed | 5.56 → 5.28 | paying | 0.97 → 0.96 | 0.03 → 0.10 | 0.87 → 0.88 |
| 026-03…d3 (1h) | 243 → 244 | confirmed | 5.86 → 5.92 | not | 1.03 → 1.00 | 0.07 → 0.02 | 0.70 → 0.66 |
Coin-windows: 6,264 → 6,641. The three regime books naming the agitation (077-01.b1, 103-02, 067-02) and 047-01.b1
gain 89 each: those added windows are weaker (each book's Sharpe falls 0.15 to 0.18). **Two books lose coin-windows**
(032-01 453 → 446, 011-01…b1 356 → 330), not because of the build: their stored records were made under an earlier data
use; today's old rule gives 439 and 298 (`plan_counts.json`), the new one 446 and 330. Their before/after therefore
mixes that earlier change with this one (also 031-01.g1.g1.g1.g3: stored 378, old rule today 332).

### The register and the portfolio
- The register (`books.json`): 443 books, the same kinds; 133 paying before and after (a book's kind is its own run's
  step 6, not its common record's). So `update.py` would build no new version (the candidates and the rules unchanged).
- **v14 (= v15, the same 17 strategies), measured again** (`measured_again.json` beside the untouched `measures.json`):
  | | Sharpe | holding | yearly | worst fall | Calmar | at a 20 % worst fall |
  |---|---|---|---|---|---|---|
  | stored | 2.173 | 1.058 | +22.3 % | 6.8 % | 3.30 | x 3.07, +80.4 % |
  | measured again | 2.122 | 1.064 | +22.1 % | 7.2 % | 3.06 | x 2.86, +72.6 % |
  Still ready (Sharpe above holding's); 3,864 days either way.
- **In/out, if the rules chose again** (v15's 133 candidates, `update.select` read only, `v15_select_now.json`; the
  combine helper has not changed since v15 was built): **out** 047-01.b1 (step 5 on its common record inconclusive)
  and 011-01…b1 turbulent (does not earn in its box falling calm long: −0.00001); **in** 034-01.b2.b1
  falling-agitated-fall-three-day-rebound and a second 026-04 (…heavy-weekend-falls), both on records **not rerun**
  (outside v14's 17); weights: 077-01.b1 0.33 → 0.50, 074-01.b1.d2 and 026-04 0.20 → 0.17. That list measures Sharpe
  2.125 (holding 1.064), ready: the same as v14 measured again. No version written: none was asked and the list rule
  does not fire.
- **v8's stored analysis rewritten** with the current code (`analyse_portfolio.py v8`, the operator: v8 only): Sharpe
  2.161 → 2.126, yearly +21.6 → +21.3 %, sum of daily returns +211.6 → +209.1 %; the same 6 weak windows (w12, w18, w21,
  w28, w30, w31) and the same direction (rising agitated, long).

### Tests (after the rerun)
The bot: 1,727 passed, 8 skipped, 0 failed. The cards (`night_merge` deselected: this container's shallow clone): 350 passed, 0 failed (the earlier `regime_or_strategy` failure is gone with the merge of ccr). Run alone, each on 4 workers. Both suites run at the same time (8 workers on 4 cores) first gave 4 failures in `test_built_components` and 1 in `test_ideas_similarities_check`; each file passes alone (141 and 19), and so does each whole suite.

## Recommendation (one)
Merge this branch on the operator's go (shared code: proof above, the differences named), then rerun v14's 17 books
first and read v14 again before the rest. Separately, for the operator: `RSIPullbackComponent` (and any component
smoothing over the whole buffer) should state what it reads; a topic card if wanted.
