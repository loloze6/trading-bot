---
backtest: 133-01_coin-ahead-of-the-market-keeps-its-lead_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2247 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3294 | above 0 | no |
| Lowest Sharpe, one window left out | -0.08483 | above 0 | no |
| Calmar | 0.04517 | above 0.75 | no |
| Trades per day | 0.4263 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.337 % |
| Yearly return | +2.5 % (over 7.94 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 1.57 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 144 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/market_trial_run/backtests/133-01_coin-ahead-of-the-market-keeps-its-lead_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
