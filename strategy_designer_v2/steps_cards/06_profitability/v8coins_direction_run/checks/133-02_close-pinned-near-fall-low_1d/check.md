---
backtest: 133-02_close-pinned-near-fall-low_1d
data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2483 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.8974 | above 0 | no |
| Lowest Sharpe, one window left out | -0.7802 | above 0 | no |
| Calmar | -0.121 | above 0.75 | no |
| Trades per day | 0.009567 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.149 % |
| Yearly return | -0.7 % (over 4.3 years) |
| Days in a position | 3 % of the days of the regime |
| Mean daily return, on days in a position | -6.47 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 98 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar; Trades per day
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/133-02_close-pinned-near-fall-low_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
