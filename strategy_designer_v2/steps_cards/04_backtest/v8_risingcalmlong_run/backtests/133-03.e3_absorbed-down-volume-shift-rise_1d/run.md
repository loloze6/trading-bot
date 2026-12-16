# Backtest of 133-03.e3_absorbed-down-volume-shift-rise_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/133-03.e3_absorbed-down-volume-shift-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.051463 | -3.684 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | 0.002615 | -0.789 |
| w15 | 11 | 0.007935 | 2.284 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.076637 | 2.268 |
| w18 | 22 | -0.043793 | -14.116 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.005578 | 0.0 |
| w22 | 0 | -0.05387 | 0.0 |
| w23 | 0 | -0.038761 | 0.0 |
| w24 | 18 | 0.013809 | -5.335 |
| w25 | 4 | -0.100533 | -13.149 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.024336 | 0.498 |
| w30 | 10 | 0.134517 | 6.809 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.230369 | 2.775 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.259583 | 9.892 |
| w19 | 15 | -0.014993 | -9.049 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.041752 | -1.885 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 15 | -0.14889 | -20.461 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 21 | 0.003105 | 17.771 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.333356 | 43.196 |
| w19 | 5 | 0.037911 | -2.754 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.175241 | 0.253 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.014856 | 34.315 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.001285 | -1.31 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.078563 | -5.487 |
| w23 | 2 | 0.169043 | 0.635 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.004164 | 1.737 |
| w30 | 5 | 0.013842 | 1.715 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.273332 | 2.881 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.030619 | 2.912 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | -0.028522 | -3.172 |
| w18 | 4 | 0.018836 | 0.809 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.010602 | -2.956 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.005701 | 4.552 |
| w25 | 2 | -0.127703 | -13.81 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.021333 | -0.68 |
| w30 | 12 | 0.118011 | 7.817 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 4 | 0.030102 | 27.102 |
| w5 | 0 | None | 0.0 |
| w6 | 12 | 0.168975 | 52.486 |
| w7 | 7 | -0.00683 | -5.78 |
| w8 | 1 | -0.057819 | 1.085 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.03344 | 1.875 |
| w11 | 29 | -0.091833 | -9.479 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.067515 | -9.046 |
| w14 | 15 | -0.083904 | 20.025 |
| w15 | 2 | 0.009093 | -2.567 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 44 | 0.10633 | 11.869 |
| w19 | 6 | -0.088229 | -13.277 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 34 | 0.056109 | 19.838 |
| w23 | 38 | -0.111272 | -18.152 |
| w24 | 11 | 0.028851 | 8.571 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.148033 | 10.192 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | 0.026155 | 1.719 |
| w2 | 18 | -0.038813 | -0.479 |
| w3 | 20 | 0.030762 | 27.814 |
| w4 | 7 | -0.221775 | -24.884 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.007311 | 0.919 |
| w11 | 6 | 0.134682 | 8.937 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.067661 | -14.598 |
| w14 | 20 | -0.006064 | 8.297 |
| w15 | 48 | 0.00705 | 48.96 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 5.6e-05 | -1.453 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 38 | -0.089502 | 9.878 |
| w23 | 40 | -0.042338 | -6.249 |
| w24 | 12 | 0.06385 | 9.989 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 21 | 0.035102 | 4.933 |
| w28 | 12 | 0.064189 | 14.706 |
| w29 | 14 | -0.035613 | 1.94 |
| w30 | 19 | -0.021227 | 0.605 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | -0.023071 | -0.805 |
| w11 | 12 | 0.091309 | 2.907 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.006776 | 0.0 |
| w14 | 9 | -0.017231 | -4.921 |
| w15 | 1 | -0.378999 | -18.323 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 34 | -0.008956 | -1.147 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.04091 | 5.791 |
| w25 | 1 | -0.118756 | -3.785 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.009471 | -1.771 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | -0.035648 | 1.352 |
| w30 | 17 | 0.005121 | 3.245 |
| w31 | 3 | -0.153911 | -5.639 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 7 | -0.025766 | -5.965 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.025276 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.021686 | -0.71 |
| w30 | 14 | 0.131095 | -0.798 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | -0.013321 | 6.541 |
| w25 | 3 | 0.079032 | 2.133 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.044849 | -1.693 |
| w30 | 14 | 0.078563 | -3.881 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 11 | -0.144432 | 0.51 |
| w23 | 34 | 0.141853 | 12.45 |
| w24 | 37 | -0.067891 | 36.929 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.224696 | -16.254 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.055598 | -5.279 |
| w30 | 7 | 0.056525 | 1.034 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | -0.121553 | -16.951 |


## The regime (common/regime.md, A regime's measures)

26908 coin-days, 2047 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 398 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 185 | 35.0 | 48.2 | 1970 | 0.098 % |
| choppy | 21.8 % | 240 | 20.0 | 24.5 | 77 | 0.280 % |
| falling | 45.0 % | 194 | 63.0 | 62.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 399 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.6 % | 206 | 57.0 | 60.9 | 2012 | 0.109 % |
| agitated | 34.3 % | 179 | 45.0 | 51.6 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 35 | -0.120 % |

**Regime**: false changes 66 of 705 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 109 | 20.0 | 29.4 | 1935 | 0.102 % |
| rising agitated | 15.2 % | 107 | 28.0 | 38.3 | 0 | - |
| choppy calm | 10.7 % | 136 | 19.0 | 21.2 | 77 | 0.280 % |
| choppy agitated | 6.7 % | 92 | 19.0 | 19.5 | 0 | - |
| falling calm | 24.0 % | 149 | 28.0 | 43.3 | 0 | - |
| falling agitated | 12.4 % | 98 | 31.0 | 34.2 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 35 | -0.120 % |
