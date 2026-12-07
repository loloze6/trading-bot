# Backtest cost override: a per-run cost model in the backtest wrapper (2026-12-07, branch `backtest-cost-override` from master `2ab53c58ed2`)

(The operator's go, relayed by the designer, 2026-12-07: "Yes now", point 3 of `COIN_CHOICE_REPLAY_RUN.md`'s proposal.
Shared code (`trading-bot/`): CLAUDE.md's rule applies: proof that what runs today gives the same files, and what it
changes elsewhere. Purpose and expected outcomes below were set by the designer's brief before the build; the proofs
were run before this file was written.)

## Purpose
The coin-choice tool needs each coin's measured cost in the backtest. The wrapper (`trading-bot/backtest/run_protocol.py`)
takes a fee (`--commission-bps`) but no slippage; the launcher's `run_backtest` already accepts a cost model
(`cost_model_override`) that the wrapper never passed. Build: `--cost-model-override FILE`, forwarded to it; absent =
today's behaviour exactly.

## What a cost model is (business definition, first)
The cost of one trade on a coin, as a share of the price: the venue's one-way taker **fee** (on the traded value,
both legs) plus how far each **fill** lands from the bar's close against the trade: **half the order book's spread
plus the slippage of an order of the run's size**. `config/cost_model.json` holds one estimate per venue (Kraken
Futures: fee 5 bps, slippage per listed coin, 18.2 bps for every other); a **measured** one, per coin, comes from the
coin-choice tool's measure stage (`live_preparation/coin_choice.md`). The file:
`{"fee_bps": 5.0, "slippage_bps": {"FILUSD": 8.7, "default": 18.2}}` (a table needs `"default"`; either key may be
absent; `slippage_bps` may be one number). Written in `trading-bot/DOC/USER_GUIDE.md` (the wrapper's costs section)
and in `load_cost_model_override`'s docstring.
**Why this cannot leak:** the costs are fixed inputs, measured before the run and read once at its start; no price of
the run's windows (or later) enters them.

## The change (`trading-bot/backtest/run_protocol.py`, 1 file of code; 1 test file; 1 doc section)
| Part | What |
|---|---|
| `--cost-model-override FILE` | the option |
| `load_cost_model_override` | reads the file; refuses any other shape before a backtest (`EXIT_NO_DATA_TOUCHED`): missing file, unknown key, a non-number or negative cost, a table without `default` |
| after the venue block | the override's fee becomes the run's commission and the diagnostics' cost, unless `--commission-bps` is given (it still wins) |
| both `run_backtest()` calls (research windows, holdout) | `cost_model_override=` the file's content, **only when given** (absent: the call's arguments are exactly today's) |
| `protocol_summary.json` | a `cost_model_override` block (file and numbers), only when given |

## Expected (the designer's brief)
(A) without the option, every file identical to the same run before the change, allowed differences named; (B) with an
override equal to today's `cost_model.json` for those coins: identical to A; (C) with a different override: only the
cost-dependent numbers move, and the trades' charged cost equals the override's per coin. Tests for the option.

## Proofs (all happened as expected)
The fixed run (`backtest_cost_override/proof.py`): v8's `031-01.g1_weekly-gains-carry-into-saturday_1d` (night6_yearlow_run),
its config unchanged, on FIL, XRP, BTC, research window w28, called exactly as step 4 calls the wrapper
(`--legacy-verdict-retired --trades-file-in-out-dir`, Kraken Futures venue); 12 files per coin, 36 in all; compared
file by file (text, gz decompressed, spreadsheets by cell values).
**Allowed differences, named:** run ids and wall-clock times (`20261207T232109Z_...` in folder names, `protocol_run_id`,
`run_id`, manifest times) and the run's label in paths. Two runs of today's code differ by these only
(`compare_before1_before2.json`: 36 of 36 identical after them).

| Proof | Compared | Identical | Different | The differences |
|---|---|---|---|---|
| (A) changed code, no option, against today's code | `before1` vs `A` | 33 of 36 | 3 | each window's `manifest.json`: `git_sha` gains `-dirty` (the change was not committed when the proof ran); nothing else (`compare_before1_A.json`) |
| (B) override = today's cost model (fee 5; FIL 18.2, XRP 3.0, BTC 0.1, default 18.2) against A | `A` vs `B` | 30 of 36 | 6 | provenance only: `protocol_summary.json` gains the `cost_model_override` block; `manifest.json`'s cost model lists the override's table in place of `cost_model.json`'s whole table. Every result, trade, bar, metric and diagnostic identical (`compare_A_B.json`) |
| (C) a different override (fee 7; FIL 4, XRP 10, BTC 2, default 50) against A | `A` vs `C` | 9 of 36 | 27 | the cost-dependent files: trades (prices, fees, P&L), bars and states (equity, allocation share), metrics, diagnostics, the summary. **Same trades** (side, entry and exit times, forecast at entry) on all 3 coins, same closes and forecasts on every bar; the allocation share moves by at most 0.0007 (the equity differs by the costs) (`compare_A_C.json`) |

**The charged cost, per coin, every trade** (`charged_A.json`, `charged_C.json`: fee per leg = total_commission_percent / 2;
slippage per leg = the fill's adverse move from its bar's full-precision close):
| Coin | trades | A: fee / slippage per leg (bps) | C: fee / slippage per leg (bps) | C's override |
|---|---|---|---|---|
| FIL | 7 | 5.0 / 18.2 (cost_model.json's default: FIL unlisted) | 7.0 / 4.0 | 7 / 4 |
| XRP | 8 | 5.0 / 3.0 | 7.0 / 10.0 | 7 / 10 |
| BTC | 10 | 5.0 / 0.1 | 7.0 / 2.0 | 7 / 2 |
(min = max on every coin: every leg charged exactly the override.)

## Tests
`trading-bot/tests/test_cost_model_override_option.py`: 18 tests, all pass: 4 accepted shapes, 10 refused shapes and a
missing file (refused before any backtest), and the wiring through `run_protocol.main` up to its first `run_backtest()`
call: without the option no `cost_model_override` argument and cost_model.json's 5 bps commission; with it, the
override and its 7 bps fee; with `--commission-bps 3` as well, the override and 3 bps. **The bot's whole suite** (`cd trading-bot && pytest -n 4`): 1823 passed, 8 skipped, 1 failed:
`tests/test_live_kraken.py::test_target_switch` (`ModuleNotFoundError: truststore`, a package this environment lacks; it
fails the same way without the change).

## What it changes elsewhere
Nothing that runs today: no caller passes the option (step 4's helper, step 9, step 12, the research loop call the
wrapper without it), and without it every file is the same (proof A). The coin-choice tool can use it (below).

## The coin-choice tool's use of it (not on master; for the working branch after this is merged)
Today `live_preparation/coin_choice/helper/backtest.py` adds the engine's costs back from each bar's traded share and
re-charges the measured cost (rule 7 of its card). With the option, its records would be made at the measured costs
directly: the tool writes one override file per run (fee from the venue's schedule; `slippage_bps[<COIN>USD]` = half
the book spread + the slippage at the order size, from the ranking's `coins.csv`; `default` = the largest measured),
step 4's call of the wrapper passes it (`run_backtest.call_protocol` and `common_record.backtest` gain an optional list
of extra wrapper arguments, empty by default: today's calls unchanged), and `portfolio()` reads the records' net return
as the after-costs column (`net x ratio` = the charge on rounded trades), the add-back kept only for the "before costs"
columns. Its proof on one list (the same table within rounding) needs every record of that list made again at the
measured costs (top 12: 15 strategies x 12 coins = 180 runs, about 4 to 5 hours here): see the status line below.
