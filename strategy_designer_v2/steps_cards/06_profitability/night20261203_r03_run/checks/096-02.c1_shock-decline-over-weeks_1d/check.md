---
backtest: 096-02.c1_shock-decline-over-weeks_1d
data: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM as BTCUSD, TRXUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AAVEUSD, INJUSD, ADAUSD, ETHUSD, ZECUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.5198 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.438 | above 0 | no |
| Lowest Sharpe, one window left out | -0.6959 | above 0 | no |
| Calmar | -0.258 | above 0.75 | no |
| Trades per day | 0.03647 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.416 % |
| Yearly return | -16.3 % (over 3.77 years) |
| Days in a position | 25 % of the days of the regime |
| Mean daily return, on days in a position | -15.54 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 88 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/096-02.c1_shock-decline-over-weeks_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
