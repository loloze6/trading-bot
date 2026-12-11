---
backtest: 122-02_floor-break-small-swings_1d
data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1888 | above 0 | yes |
| Sharpe minus holding's Sharpe | -1.175 | above 0 | no |
| Lowest Sharpe, one window left out | -0.09673 | above 0 | no |
| Calmar | 0.06375 | above 0.75 | no |
| Trades per day | 0.02804 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.679 % |
| Yearly return | +1.6 % (over 4.31 years) |
| Days in a position | 8 % of the days of the regime |
| Mean daily return, on days in a position | 8.22 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/122-02_floor-break-small-swings_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
