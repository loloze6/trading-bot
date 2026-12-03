---
backtest: 066-02_falling-agitated-year-scaled-fall-rebound_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD, ADAUSD, DOGEUSD, LINKUSD, TRXUSD, UNIUSD, AAVEUSD, AVAXUSD, SOLUSD, INJUSD, NEARUSD, SUIUSD, TAOUSD, ONDOUSD; 1d bars; folds A, B, C, D
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.146 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.08512 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.968 | above 0 | yes |
| Calmar | 1.093 | above 0.75 | yes |
| Trades per day | 0.3206 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.198 % |
| Yearly return | +26.6 % (over 2.7 years) |
| Days in a position | 55 % of the days of the regime |
| Mean daily return, on days in a position | 12.95 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 112 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/066-02_falling-agitated-year-scaled-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
