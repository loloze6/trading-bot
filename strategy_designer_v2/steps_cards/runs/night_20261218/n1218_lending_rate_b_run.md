# n1218_lending_rate_b_run: retest of the two lending-rate ideas after the fixes (stopped by the usage limit)

Branch `n1218_lending_rate_run`. Two fixes cherry-picked from `night20261218-data-on-market-raw` on the orchestrator's instruction (`978e01af341`, `f047643c781`; tests `test_regime_veto_history.py` and `test_built_components.py`: 179 passed). New run name; the first run's records (`runs/night_20261218/n1218_lending_rate_run.md`) are untouched. Same idea files, same brief, data use 2.

## The two retests
| | Before the fix (first run) | After the fix (this run) |
|---|---|---|
| 133-01 trades | 0 in every window | **6,231 trades**; 11 of 259 coin-windows with none: the veto now opens |
| 133-01 step 3 | plan | plan again (0.21 USD) |
| 133-01 step 4 | ran | ran (895 s) |
| 133-01 step 5 | not observable (0 cases) | **not run**: the model service refused the call (weekly limit, resets 08:00 UTC; the loop stopped at 07:27) |
| 133-01 step 6 | not profitable (Sharpe 0) | not run |
| 133-02 | trades yes; 73 % of days in position; step 5 mismatch (61 %); step 6 Sharpe 0.319, Calmar 0.104 | **not run**: step 3 refused |

So only one thing is shown: the fix works on 133-01 (trades appear). No step 5 or 6 verdict exists for either idea after the fix, and 133-02's days in position is not re-measured. The loop did not start.

## Counts and USD
Ideas retested to a verdict: 0 of 2. Spent in this run 0.21 USD (first run 5.10): 5.31 of 20 USD; 14.69 left. Real and paying: none. Components built: none.

## To resume (the operator decides)
`run_idea` on 133-01 (step 5 on its existing backtest) and 133-02, then `loop.py --run n1218_lending_rate_b_run --python /home/user/venv/bin/python --budget 14`.
