---
backtest: 058-02.b2_calm-range-position-continues_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9482 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5034 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7413 | above 0 | yes |
| Calmar | 1.242 | above 0.75 | yes |
| Trades per day | 0.5234 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.930 % |
| Yearly return | +46.2 % (over 3.07 years) |
| Days in a position | 94 % of the days of the regime |
| Mean daily return, on days in a position | 15.41 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b2_calm-range-position-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
