---
backtest: 087-01.b1_scaled-burst-continues-more-coins_1d
data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8874 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.815 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.482 | above 0 | yes |
| Calmar | 0.9014 | above 0.75 | yes |
| Trades per day | 0.2001 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.520 % |
| Yearly return | +24.2 % (over 2.97 years) |
| Days in a position | 42 % of the days of the regime |
| Mean daily return, on days in a position | 16.66 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 75 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/087-01.b1_scaled-burst-continues-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
