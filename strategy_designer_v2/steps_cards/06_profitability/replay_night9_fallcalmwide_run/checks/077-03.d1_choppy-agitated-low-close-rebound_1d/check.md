---
backtest: 077-03.d1_choppy-agitated-low-close-rebound_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: choppy agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.095 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.595 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9368 | above 0 | yes |
| Calmar | 1.099 | above 0.75 | yes |
| Trades per day | 0.3858 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.652 % |
| Yearly return | +34.6 % (over 3.22 years) |
| Days in a position | 65 % of the days of the regime |
| Mean daily return, on days in a position | 14.45 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 132 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/backtests/077-03.d1_choppy-agitated-low-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
