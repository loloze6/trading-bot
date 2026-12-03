# Stage 2: the build, step by step, with each step's proof

(The operator's go, 2026-12-03: "Yes go for the test", after features B.1 to B.8 and the `backtest` mode were agreed:
`02_bot_portfolio.md`. Shared code (`trading-bot/`): each step's proof below, as CLAUDE.md asks; merging into master
stays the operator's go.)

## Step 1: the live branch merged (`live-kraken-futures` into `live-prep-bot-portfolio`)
**What changed.** The operator's live mode (one strategy, one coin, Kraken Futures) joins this branch:
`trading-bot/live/` (runner, kraken, proof), `live_runs/` (its three paper runs' settings and summaries), and its
changes to shared files: `core/launcher.py` (`build_risk_and_forecast_managers` as a function), `core/trading_bot.py`,
`data/data_manager.py` (`ingest_completed_rows`), `execution/execution_handler.py` and `execution/portfolio_info.py`
(the Binance live code removed), `main.py` (`run_live`, `live_check`), `config/settings.py`, `requirements.txt`
(`python-binance` and `python-dotenv` removed, `truststore` added).
Two resolutions: `.gitignore` (both sides' lines kept); `live/runner.py` takes the backtest's gap rule for its bar size
(`default_gap_policy(interval)`; master had replaced the fixed `DEFAULT_GAP_POLICY` since the live branch was made).

**What it changes elsewhere.** Nothing a backtest reads: the proof below. The research's helpers do not import the
removed Binance code (the cards' suite passes). A Binance live run (`main.py run_bot`) no longer exists (it was not
usable: `02_bot_portfolio.md`, E.2).

**Proof (2026-12-03, pinned venv).**
| Check | Before (this branch) | After (merged) | Result |
|---|---|---|---|
| Fixed backtests, file by file (`live/proof/backtest_fingerprint.py`: BTCUSD daily, two fold-A windows; hourly candles combined into daily) | run | run | 24 of 24 files identical; allowed differences: `created_utc`, `git_sha`, `run_id` |
| Fixed backtests of v8's 4h strategy (092-01) and one 1h strategy (018-05) on BTCUSD, window w28 (scratch script, same compare) | run | run | 16 of 16 files identical; the same allowed differences |
| Bot suite (`cd trading-bot && pytest -q`) | 1,702 passed, 8 skipped | 1,708 passed, 8 skipped (the 6 live tests added) | 0 failed |
| Cards' suite (`pytest -q strategy_designer_v2/steps_cards`) | | 338 passed | 0 failed |
