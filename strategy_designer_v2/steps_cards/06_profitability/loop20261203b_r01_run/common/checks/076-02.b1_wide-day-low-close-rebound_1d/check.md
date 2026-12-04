---
backtest: 076-02.b1_wide-day-low-close-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.151 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.08877 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8797 | above 0 | yes |
| Calmar | 0.7998 | above 0.75 | yes |
| Trades per day | 0.1629 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.722 % |
| Yearly return | +38.4 % (over 3.6 years) |
| Days in a position | 33 % of the days of the regime |
| Mean daily return, on days in a position | 31.78 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 135 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r01_run/common/backtests/076-02.b1_wide-day-low-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
