---
backtest: 098-02.g1.g1.g1.b1_thin-volume-rise-day-fade_1d
data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.6213 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.175 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8146 | above 0 | no |
| Calmar | -0.2991 | above 0.75 | no |
| Trades per day | 0.264 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.659 % |
| Yearly return | -22.0 % (over 4.44 years) |
| Days in a position | 52 % of the days of the regime |
| Mean daily return, on days in a position | -10.43 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 122 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/098-02.g1.g1.g1.b1_thin-volume-rise-day-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
