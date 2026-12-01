---
backtest: 034-01.b1_nearness-to-high-10-days_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.768 | above 0 | yes |
| Sharpe minus holding's Sharpe | 1.058 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.552 | above 0 | yes |
| Calmar | 2.951 | above 0.75 | yes |
| Trades per day | 0.1977 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.015 % |
| Yearly return | +38.3 % (over 5.63 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 9.59 bps |
| Days of the regime | 35 % of the coins' days |
| Periods of the regime | 262 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/034-01.b1_nearness-to-high-10-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
