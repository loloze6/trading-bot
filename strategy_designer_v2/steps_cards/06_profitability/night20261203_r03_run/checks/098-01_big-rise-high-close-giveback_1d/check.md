---
backtest: 098-01_big-rise-high-close-giveback_1d
data: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM as BTCUSD, TRXUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AAVEUSD, INJUSD, ADAUSD, ETHUSD, ZECUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.421 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.338 | above 0 | no |
| Lowest Sharpe, one window left out | -1.583 | above 0 | no |
| Calmar | -0.6197 | above 0.75 | no |
| Trades per day | 0.4745 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.829 % |
| Yearly return | -60.1 % (over 3.77 years) |
| Days in a position | 83 % of the days of the regime |
| Mean daily return, on days in a position | -25.33 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 88 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-01_big-rise-high-close-giveback_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
