---
backtest: 122-02_concentrated-fall-share-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6734 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1229 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.3597 | above 0 | yes |
| Calmar | 0.5241 | above 0.75 | no |
| Trades per day | 0.3422 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.929 % |
| Yearly return | +19.8 % (over 3.26 years) |
| Days in a position | 78 % of the days of the regime |
| Mean daily return, on days in a position | 8.71 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 166 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night20261210_c2b_run/common/backtests/122-02_concentrated-fall-share-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
