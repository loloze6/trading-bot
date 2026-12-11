---
backtest: 101-01.b1_slip-from-high-more-coins_1d
data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.781 | above 0 | no |
| Sharpe minus holding's Sharpe | -3.334 | above 0 | no |
| Lowest Sharpe, one window left out | -1.947 | above 0 | no |
| Calmar | -0.8576 | above 0.75 | no |
| Trades per day | 0.1885 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 4.515 % |
| Yearly return | -85.8 % (over 4.44 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | -44.00 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 122 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/101-01.b1_slip-from-high-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
