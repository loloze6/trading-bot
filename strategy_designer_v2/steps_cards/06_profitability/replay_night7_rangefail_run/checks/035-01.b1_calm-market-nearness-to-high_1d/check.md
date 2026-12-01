---
backtest: 035-01.b1_calm-market-nearness-to-high_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.197 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.812 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9977 | above 0 | yes |
| Calmar | 1.088 | above 0.75 | yes |
| Trades per day | 0.2424 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.926 % |
| Yearly return | +21.7 % (over 6.38 years) |
| Days in a position | 97 % of the days of the regime |
| Mean daily return, on days in a position | 5.98 bps |
| Days of the regime | 47 % of the coins' days |
| Periods of the regime | 237 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/035-01.b1_calm-market-nearness-to-high_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
