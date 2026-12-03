---
backtest: 032-02.b1.b1_choppy-downside-break-rebound_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: choppy
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6629 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3403 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.5707 | above 0 | yes |
| Calmar | 1.181 | above 0.75 | yes |
| Trades per day | 0.01999 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.462 % |
| Yearly return | +5.7 % (over 6.26 years) |
| Days in a position | 4 % of the days of the regime |
| Mean daily return, on days in a position | 41.12 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 367 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/032-02.b1.b1_choppy-downside-break-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
