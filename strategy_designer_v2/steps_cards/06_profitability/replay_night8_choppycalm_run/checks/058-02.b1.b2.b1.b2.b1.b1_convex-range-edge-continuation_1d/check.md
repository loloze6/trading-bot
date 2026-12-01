---
backtest: 058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.13 | above 0 | yes |
| Sharpe minus holding's Sharpe | 1.024 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.856 | above 0 | yes |
| Calmar | 5.194 | above 0.75 | yes |
| Trades per day | 0.3171 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.044 % |
| Yearly return | +192.3 % (over 3.39 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 35.30 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 145 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
