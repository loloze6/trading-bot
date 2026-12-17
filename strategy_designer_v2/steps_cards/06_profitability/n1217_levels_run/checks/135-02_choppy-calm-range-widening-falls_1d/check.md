---
backtest: 135-02_choppy-calm-range-widening-falls_1d
data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.01 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.636 | above 0 | no |
| Lowest Sharpe, one window left out | -1.222 | above 0 | no |
| Calmar | -0.4487 | above 0.75 | no |
| Trades per day | 0.2193 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.304 % |
| Yearly return | -42.0 % (over 4.17 years) |
| Days in a position | 58 % of the days of the regime |
| Mean daily return, on days in a position | -21.18 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 145 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/135-02_choppy-calm-range-widening-falls_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
