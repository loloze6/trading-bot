---
backtest: 104-02.d2_range-stretch-ten-day-rise_1d
data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5927 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5202 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.2115 | above 0 | yes |
| Calmar | 0.4818 | above 0.75 | no |
| Trades per day | 0.3783 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.398 % |
| Yearly return | +18.2 % (over 2.97 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 7.52 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 75 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/104-02.d2_range-stretch-ten-day-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
