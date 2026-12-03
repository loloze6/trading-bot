---
backtest: 059-01.b1.b1.d1.b1.b1.d3_choppy-calm-confirmed-rise-continues_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9928 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5968 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8057 | above 0 | yes |
| Calmar | 1.165 | above 0.75 | yes |
| Trades per day | 0.246 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.011 % |
| Yearly return | +36.2 % (over 3.75 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | 15.40 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 191 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/backtests/059-01.b1.b1.d1.b1.b1.d3_choppy-calm-confirmed-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
