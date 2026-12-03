---
backtest: 103-02.d1.e1.d2_wide-day-scaled-by-trend_1d
data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4443 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3718 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.08108 | above 0 | yes |
| Calmar | 0.2615 | above 0.75 | no |
| Trades per day | 0.1171 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.967 % |
| Yearly return | +10.6 % (over 2.97 years) |
| Days in a position | 30 % of the days of the regime |
| Mean daily return, on days in a position | 15.32 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 75 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02.d1.e1.d2_wide-day-scaled-by-trend_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
