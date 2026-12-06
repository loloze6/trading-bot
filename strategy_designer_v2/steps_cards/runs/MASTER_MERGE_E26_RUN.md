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

## The merge
`master-merge-research` = the research branch (`8aa667dafcd`) + master (`4f47eb71fa5`), merge commit `1623e99755c`:
no conflict. What it changes on master in `trading-bot/` (besides tests and docs): `core/launcher.py`,
`core/trading_bot.py`, `strategies/main_strategy.py`, `registry.py`, `strategy_components.py`, `strategy_engine.py`;
and 45 files of `local_data/` (new files, and 22 hourly and 4-hour files of the 14 coins extended to mid-November 2026:
append-only, 0 of master's rows changed; `coverage.yaml` says so). Nothing in `live/`, `main.py`, `config/`, `data/`,
`backtest/`, `utils/`, `portfolios/`, `requirements.txt` or `deploy/`.

## Result: as expected, with one size effect larger than expected (explained)
Scripts and outputs: `runs/master_merge_e26/` (`proof2/`, `proof3/`, `fingerprint/`). Venv from
`trading-bot/requirements.txt` (pandas 2.3.3, numpy 2.5.1). No model call.

### 1. Test suites (merged tree, each alone)
| Suite | Result |
|---|---|
| cards' (`pytest -q strategy_designer_v2/steps_cards`) | **376 passed**, 0 failed |
| bot's (`cd trading-bot && pytest -q`) | **1,770 passed, 8 skipped, 75 deselected** (the suite's own markers), 0 failed |

### 2. v8's components, master's code against the merged code
15 configs × 14 coins = 210 pairs; each fed every bar of its file from the first fold's start less its warm-up
(2 × the merged `required_bars`) to the last fold's end (w32), one bar at a time through `AdvancedStrategy.update`;
each component's value read after every bar (`proof2/component_values.py`, `drive.py`, `compare.py`).

| | Count |
|---|---|
| component values compared (bars where both trees are ready) | 5,186,489 |
| identical | **5,149,425** |
| different | 37,064, all in **one component: `RSIPullbackComponent`** (001-01, `rsi_mom`, period 16) |
| ready in master only | 1,764 (the same component: ready at 161 bars, was 17) |
| `RangeInReturnStdComponent` (077-01, `vol_period` 30, `period` 1) | identical on every bar |
| every other component of the 15 configs | identical on every bar |
| `required_bars` changed | 001-01 only: 61 → 161 |

Why `RSIPullbackComponent` differs (the fix of 2026-12-04, `TOPIC62_STABLE_BARS_BUILD_RUN.md`): master averages its
RSI over the whole row buffer (`required_bars` + 100 rows), the merged code over the last 10 × period + 1 closes.
Size: on 37,078 bars, the median gap 0.0005 on a median value of 3.3 (0.016 %), 99 % of gaps below 0.006; 87 bars
above 0.01, 49 of them within 150 bars of the component's first ready bar (where master's buffer still held few rows)
and the others just after a restart of the buffer (a hole in the coin's file). Ready later: 10 × period + 1 = 161 bars.

### 3. The bot itself, master against merged
`main.py run_portfolio --mode backtest`'s function (`live/portfolio_run.py`, `run_backtest_mode`, unchanged by the
merge) on one start: the 14-coin copy of v8_20coins, the last complete month the guard allows (October 2026),
start value 10,000, the exchange steps read once from Kraken and given to both runs (`proof3/run_month.py`).
`--bars own` and `--bars 1h` were run; both give the same comparison (`proof3/compare_own.txt`, `compare_1h.txt`).

| Files (each run) | Count |
|---|---|
| files | 231 |
| byte-identical | **212**: every record of 14 strategies on 14 coins (196) and the run's copies of the portfolio and configs |
| different | 19: the 14 records of 001-01; `coins.csv`, `scales.csv`, `account.csv` (they follow those records); `session.json` (the commit, the start time, 001-01's warm-up 122 → 322 bars); `summary.md` (the name, the end total) |

What the 001-01 differences are:
- **Decisions**: the forecast's sign is the same on every coin-day (14 coins × 31 days); its size differs, up to 0.55
  on the ±20 scale (SUI), typically 0.1 to 0.3. **One trade moves: ETH, 001-01**: master trades on 2026-10-05 and
  not on 10-06, the merged code on 10-06 and not on 10-05 (the change in size crosses the minimum allocation change).
- **Orders**: 93 of 10,430 hourly coin orders differ, each by one to a few exchange steps (e.g. DOGE 2026-10-02
  00:00, 1,367 against 1,356 coins); targets differ by the same small amounts on most hours (001-01 is in every coin's
  target).
- **The account**: 9,859.20 (merged) against 9,858.52 (master) at the month's end, from 10,000.
- **Why larger than the component's own gap** (3 % on a forecast, against 0.016 % on the raw value): the bot loads
  2 × `required_bars` before its start. On master that is 122 bars, fewer than the 201 bars after which 001-01's
  values are final (its `stable_bars`, merged code): its standardised value is still moving. The merged code loads
  322 bars (> 201): its values are final. The difference is master's warm-up being short, now corrected.
- Stable bars itself does not reach the bot: the bot loads its own warm-up (`live/portfolio_run.py`, `warmup_start`,
  unchanged). It reaches the backtest engine only.

**The bot's own proofs after the merge:**
- `live/proof/portfolio_proof.py`, P1 `engine` (each instance's record against the backtest engine's own record, byte
  for byte; `proof3/engine_p1.py`, the tool unchanged, the run's month given): merged tree, `merged_1h`: **210 of 210
  identical**. The engine now loads `stable_bars` and the bot 2 × `required_bars`; the records still match, as topic 62
  proved (the values are final at `stable_bars`).
- `live/proof/backtest_fingerprint.py` (master's fixed backtests, run in both trees, compared): 24 files, 21
  identical; the 3 `manifest.json` differ only in their data block (bars loaded, its hash, its first day): the
  backtest's warm-up is now `stable_bars` bars, not 2 × `required_bars` (topic 62). Every record and trade file is
  identical (`fingerprint/compare.txt`).

### 4. What it changes elsewhere
- `trading-bot/live/` and `deploy/`: unchanged by the merge (0 lines).
- **The paper run as installed**: unchanged until the operator updates it (`deploy/trading_bot/RUNBOOK.md`,
  "Updating the bot's code": stop, `git pull`, `install.sh`, start; the run restarts from flat). After the update, 001-01's
  instances warm on 322 days instead of 122 (other v8 strategies already need up to 950), and its sizes move as in 3.
  The pinned packages do not change (`requirements.txt` identical).
- The backtest (shared with the research): the warm-up loads `stable_bars` (topic 62); v14's 17 books were rerun
  with it (topic 62); the other 294 common records are not yet (topic 62, "Next").

## Reading: p1 (as expected), one size effect bigger than written, explained
Every expected outcome held: 0 conflicts; both suites pass; every component value identical but
`RSIPullbackComponent`; the bot identical but 001-01. The bot's 001-01 sizes move more than the component's own fix
would (one ETH trade moves by a day), because master's 2 × `required_bars` warm-up of 122 bars was shorter than the
201 its values need; the merged warm-up (322) covers it. **Master can take the merge**: nothing breaks, the bot's
proofs still pass, and the one change in decisions is the correction of a too-short warm-up, named here.
