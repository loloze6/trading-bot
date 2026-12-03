---
backtest: 058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.251 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1896 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.045 | above 0 | yes |
| Calmar | 1.441 | above 0.75 | yes |
| Trades per day | 0.3827 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.145 % |
| Yearly return | +28.4 % (over 2.28 years) |
| Days in a position | 65 % of the days of the regime |
| Mean daily return, on days in a position | 11.59 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 55 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
