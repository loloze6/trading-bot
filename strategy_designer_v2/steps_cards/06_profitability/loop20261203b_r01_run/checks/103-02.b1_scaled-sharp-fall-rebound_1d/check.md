---
backtest: 103-02.b1_scaled-sharp-fall-rebound_1d
data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8713 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2183 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6364 | above 0 | yes |
| Calmar | 0.6378 | above 0.75 | no |
| Trades per day | 0.3854 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.648 % |
| Yearly return | +25.3 % (over 3.5 years) |
| Days in a position | 67 % of the days of the regime |
| Mean daily return, on days in a position | 11.21 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 103 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/103-02.b1_scaled-sharp-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
