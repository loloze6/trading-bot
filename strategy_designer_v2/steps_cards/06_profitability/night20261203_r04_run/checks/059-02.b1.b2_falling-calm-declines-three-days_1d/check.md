---
backtest: 059-02.b1.b2_falling-calm-declines-three-days_1d
data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.256 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1763 | above 0 | yes |
| Lowest Sharpe, one window left out | -0.008387 | above 0 | no |
| Calmar | 0.01752 | above 0.75 | no |
| Trades per day | 0.4364 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.438 % |
| Yearly return | +1.3 % (over 4.79 years) |
| Days in a position | 91 % of the days of the regime |
| Mean daily return, on days in a position | 3.58 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 141 |

- Decided by: failed: Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/059-02.b1.b2_falling-calm-declines-three-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
