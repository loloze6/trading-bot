---
backtest: 074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: falling
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.143 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.7168 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9526 | above 0 | yes |
| Calmar | 1.599 | above 0.75 | yes |
| Trades per day | 0.03051 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.598 % |
| Yearly return | +13.2 % (over 5.92 years) |
| Days in a position | 6 % of the days of the regime |
| Mean daily return, on days in a position | 58.35 bps |
| Days of the regime | 39 % of the coins' days |
| Periods of the regime | 265 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_chopdeep_run/backtests/074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
