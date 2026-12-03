---
backtest: 077-01.b1.b2_choppy-calm-swing-momentum_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9445 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5485 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7112 | above 0 | yes |
| Calmar | 0.8918 | above 0.75 | yes |
| Trades per day | 0.3771 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.279 % |
| Yearly return | +49.8 % (over 3.75 years) |
| Days in a position | 97 % of the days of the regime |
| Mean daily return, on days in a position | 16.78 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 191 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/backtests/077-01.b1.b2_choppy-calm-swing-momentum_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
