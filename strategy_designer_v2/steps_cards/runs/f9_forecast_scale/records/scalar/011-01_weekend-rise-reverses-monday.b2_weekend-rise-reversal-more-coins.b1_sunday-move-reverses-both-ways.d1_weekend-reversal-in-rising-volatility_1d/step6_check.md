---
backtest: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4087 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6765 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2999 | above 0 | yes |
| Calmar | 0.1151 | above 0.75 | no |
| Trades per day | 0.07744 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.697 % |
| Yearly return | +4.7 % (over 10.59 years) |
| Days in a position | 16 % of the days of the regime |
| Mean daily return, on days in a position | 9.47 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 465 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/../../../../../tmp/claude-0/s/505418365687/scratchpad/f9s/scalar/steps/04_backtest/retest_monday_run/common/backtests/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
