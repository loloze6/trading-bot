---
backtest: 135-02.b1_two-day-rise-reversal-more-coins_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.079 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.055 | above 0 | no |
| Lowest Sharpe, one window left out | -1.215 | above 0 | no |
| Calmar | -0.7288 | above 0.75 | no |
| Trades per day | 0.2161 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 5.538 % |
| Yearly return | -79.6 % (over 3.9 years) |
| Days in a position | 88 % of the days of the regime |
| Mean daily return, on days in a position | -35.41 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 162 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/135-02.b1_two-day-rise-reversal-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
