---
backtest: 058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.089 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.7042 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8998 | above 0 | yes |
| Calmar | 1.254 | above 0.75 | yes |
| Trades per day | 0.6205 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.407 % |
| Yearly return | +48.9 % (over 6.38 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 13.99 bps |
| Days of the regime | 47 % of the coins' days |
| Periods of the regime | 237 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
