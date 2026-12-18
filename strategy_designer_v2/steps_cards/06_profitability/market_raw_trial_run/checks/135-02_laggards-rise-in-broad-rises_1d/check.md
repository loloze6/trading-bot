---
backtest: 135-02_laggards-rise-in-broad-rises_1d
data: XRP, ALGO, ZEC, CRV, GRT, DOGE, TRX, BCH, DOT, ADA, ATOM, ETH as XRPUSD, ALGOUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, BCHUSD, DOTUSD, ADAUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7065 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.4604 | above 0 | no |
| Lowest Sharpe, one window left out | 0.5506 | above 0 | yes |
| Calmar | 0.4368 | above 0.75 | no |
| Trades per day | 0.07609 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.287 % |
| Yearly return | +15.5 % (over 10.59 years) |
| Days in a position | 24 % of the days of the regime |
| Mean daily return, on days in a position | 19.83 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 262 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/market_raw_trial_run/backtests/135-02_laggards-rise-in-broad-rises_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
