---
backtest: 087-02_agitated-push-off-low-continues_1d
data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7178 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6454 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.4727 | above 0 | yes |
| Calmar | 0.5873 | above 0.75 | no |
| Trades per day | 0.09177 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.252 % |
| Yearly return | +15.5 % (over 2.97 years) |
| Days in a position | 21 % of the days of the regime |
| Mean daily return, on days in a position | 22.75 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 75 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/087-02_agitated-push-off-low-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
