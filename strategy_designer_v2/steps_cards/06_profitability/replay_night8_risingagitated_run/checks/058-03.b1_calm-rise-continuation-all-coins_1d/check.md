---
backtest: 058-03.b1_calm-rise-continuation-all-coins_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.291 | above 0 | yes |
| Sharpe minus holding's Sharpe | 1.185 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.966 | above 0 | yes |
| Calmar | 6.161 | above 0.75 | yes |
| Trades per day | 0.2631 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.373 % |
| Yearly return | +155.9 % (over 3.39 years) |
| Days in a position | 64 % of the days of the regime |
| Mean daily return, on days in a position | 44.32 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 145 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/backtests/058-03.b1_calm-rise-continuation-all-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
