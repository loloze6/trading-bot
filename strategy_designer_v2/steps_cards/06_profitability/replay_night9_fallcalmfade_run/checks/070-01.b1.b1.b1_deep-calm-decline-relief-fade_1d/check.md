---
backtest: 070-01.b1.b1.b1_deep-calm-decline-relief-fade_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: falling calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.141 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.7822 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8936 | above 0 | yes |
| Calmar | 0.9618 | above 0.75 | yes |
| Trades per day | 0.04589 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.608 % |
| Yearly return | +13.4 % (over 4.44 years) |
| Days in a position | 9 % of the days of the regime |
| Mean daily return, on days in a position | 39.23 bps |
| Days of the regime | 20 % of the coins' days |
| Periods of the regime | 165 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/070-01.b1.b1.b1_deep-calm-decline-relief-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
