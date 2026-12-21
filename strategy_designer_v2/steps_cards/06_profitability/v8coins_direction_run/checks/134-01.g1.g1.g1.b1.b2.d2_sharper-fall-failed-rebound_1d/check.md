---
backtest: 134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound_1d
data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1988 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.1865 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4745 | above 0 | no |
| Calmar | -0.2259 | above 0.75 | no |
| Trades per day | 0.1774 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.653 % |
| Yearly return | -20.6 % (over 5.25 years) |
| Days in a position | 82 % of the days of the regime |
| Mean daily return, on days in a position | -3.38 bps |
| Days of the regime | 29 % of the coins' days |
| Periods of the regime | 154 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
