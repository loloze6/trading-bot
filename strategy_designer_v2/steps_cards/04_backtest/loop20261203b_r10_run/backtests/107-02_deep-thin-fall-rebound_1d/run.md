# Backtest of 107-02_deep-thin-fall-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r10_run/plans/107-02_deep-thin-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, ZEC, CRV, FIL, DOGE, INJ, LTC, ADA, GRT, AAVE, ATOM as BTCUSD, TRXUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, INJUSD, LTCUSD, ADAUSD, GRTUSD, AAVEUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.067128 | 3.213 |
| w11 | 0 | None | 0.0 |
| w12 | 11 | -0.105131 | -16.918 |
| w13 | 11 | -0.026286 | -38.445 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | 0.006668 | 11.151 |
| w19 | 4 | -0.113345 | -11.245 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.109559 | 0.612 |
| w23 | 5 | -0.03738 | -4.959 |
| w24 | 9 | 0.008814 | 6.959 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | -0.146915 | -22.586 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | 0.165924 | 52.352 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.153151 | 21.584 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.095724 | 0.624 |
| w31 | 14 | 0.112374 | 5.219 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.01962 | 4.609 |
| w16 | 4 | 0.008737 | 3.082 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | -0.033222 | 5.017 |
| w19 | 20 | -0.127644 | -17.681 |
| w20 | 3 | -0.183666 | -15.403 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.062839 | 15.769 |
| w25 | 4 | -0.131614 | -10.997 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.012564 | -0.692 |
| w30 | 2 | 0.107801 | 1.721 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | 0.0203 | -19.151 |
| w24 | 12 | 0.101765 | 11.187 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.120685 | 11.349 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.016327 | -6.686 |
| w30 | 6 | -0.166912 | -3.874 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.006504 | 3.446 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 4 | 0.096966 | -3.442 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.085665 | 7.526 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.029996 | -4.8 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.045954 | -8.108 |
| w23 | 21 | -0.105709 | -23.691 |
| w24 | 9 | 0.096841 | 21.687 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.03839 | 11.516 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.059794 | 4.544 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.045637 | -1.539 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.018451 | 7.708 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.107452 | 4.555 |
| w30 | 6 | -0.173437 | -7.039 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.290223 | 17.717 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 1 | 0.114256 | -0.066 |
| w4 | 2 | -0.116694 | 0.996 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | 0.084801 | 0.27 |
| w8 | 18 | -0.067211 | -11.708 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.094361 | 6.25 |
| w14 | 5 | 0.084819 | 17.348 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 28 | 0.067327 | 23.051 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | 0.097178 | 3.215 |
| w22 | 8 | 0.239063 | 22.063 |
| w23 | 19 | 0.169841 | 25.6 |
| w24 | 9 | -0.00896 | -0.916 |
| w25 | 17 | 0.062563 | 25.337 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.023762 | 5.797 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.008434 | 2.736 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.046565 | -2.441 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.000374 | -22.418 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 25 | -0.047859 | 4.694 |
| w23 | 17 | -0.036509 | -16.334 |
| w24 | 3 | 0.078056 | 5.695 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.012014 | -1.455 |
| w30 | 10 | 0.109252 | 2.144 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.108188 | 1.537 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.232915 | 6.195 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | 0.014983 | -27.539 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 13 | 0.07996 | 21.368 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.046788 | -0.158 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.100344 | 7.692 |
| w30 | 13 | 0.087675 | -11.026 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 28 | -0.023604 | -13.828 |
| w20 | 0 | None | 0.0 |
| w21 | 33 | 0.099914 | -6.991 |
| w22 | 25 | -0.010776 | 2.649 |
| w23 | 12 | 0.085947 | -4.273 |
| w24 | 5 | -0.047518 | -1.183 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.118503 | 5.188 |
| w30 | 20 | 0.053245 | -21.713 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | -0.167448 | -33.461 |


## The regime (common/regime.md, A regime's measures)

21548 coin-days, 1721 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 48 of 320 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 142 | 36.0 | 49.1 | 67 | 0.270 % |
| choppy | 22.2 % | 194 | 22.0 | 24.7 | 1578 | 0.047 % |
| falling | 45.4 % | 161 | 61.0 | 60.8 | 76 | -0.579 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 315 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 166 | 64.0 | 62.4 | 1689 | 0.012 % |
| agitated | 33.5 % | 137 | 40.0 | 52.6 | 0 | - |
| unknown | 18.5 % | 189 | 19.0 | 21.1 | 32 | 0.845 % |

**Regime**: false changes 63 of 572 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 77 | 22.0 | 30.5 | 64 | 0.293 % |
| rising agitated | 16.1 % | 88 | 26.5 | 39.3 | 0 | - |
| choppy calm | 10.8 % | 109 | 19.0 | 21.4 | 1551 | 0.032 % |
| choppy agitated | 7.2 % | 76 | 19.5 | 20.6 | 0 | - |
| falling calm | 26.3 % | 133 | 28.0 | 42.6 | 74 | -0.647 % |
| falling agitated | 10.2 % | 77 | 23.0 | 28.5 | 0 | - |
| unknown | 18.5 % | 189 | 19.0 | 21.1 | 32 | 0.845 % |
