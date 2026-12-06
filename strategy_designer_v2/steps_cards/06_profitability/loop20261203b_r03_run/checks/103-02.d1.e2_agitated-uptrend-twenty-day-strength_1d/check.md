---
backtest: 103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d
data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.024 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.9519 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6853 | above 0 | yes |
| Calmar | 1.146 | above 0.75 | yes |
| Trades per day | 0.1769 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.221 % |
| Yearly return | +41.5 % (over 2.97 years) |
| Days in a position | 70 % of the days of the regime |
| Mean daily return, on days in a position | 17.13 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 75 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
