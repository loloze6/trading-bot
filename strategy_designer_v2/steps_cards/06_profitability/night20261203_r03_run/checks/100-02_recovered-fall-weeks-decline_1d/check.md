---
backtest: 100-02_recovered-fall-weeks-decline_1d
data: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM as BTCUSD, TRXUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AAVEUSD, INJUSD, ADAUSD, ETHUSD, ZECUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7355 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1823 | above 0 | no |
| Lowest Sharpe, one window left out | 0.441 | above 0 | yes |
| Calmar | 0.7764 | above 0.75 | yes |
| Trades per day | 0.003715 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.534 % |
| Yearly return | +7.2 % (over 3.77 years) |
| Days in a position | 2 % of the days of the regime |
| Mean daily return, on days in a position | 90.88 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 88 |

- Decided by: failed: Sharpe minus holding's Sharpe; Trades per day
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/100-02_recovered-fall-weeks-decline_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
