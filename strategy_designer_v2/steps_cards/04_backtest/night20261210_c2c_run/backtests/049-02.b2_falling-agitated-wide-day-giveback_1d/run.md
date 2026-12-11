# Backtest of 049-02.b2_falling-agitated-wide-day-giveback_1d

- Plan: `../../../../03_test_plan/night20261210_c2c_run/plans/049-02.b2_falling-agitated-wide-day-giveback_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA as BTCUSD, NEARUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, AAVEUSD, AVAXUSD, ZECUSD, ATOMUSD, INJUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 27 | 0.00739 | 0.716 |
| w8 | 4 | -0.055308 | -2.263 |
| w9 | 0 | None | 0.0 |
| w10 | 28 | 0.027362 | -5.979 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 23 | -0.026476 | -3.877 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 44 | -0.134107 | -22.57 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 44 | -0.136908 | -6.435 |
| w21 | 8 | -0.09359 | -6.787 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.07361 | -7.327 |
| w28 | 5 | -0.218514 | -7.132 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 54 | -0.066167 | -7.573 |
| w32 | 10 | -0.024939 | -2.884 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 47 | 0.044362 | 12.729 |
| w29 | 25 | -0.056892 | -11.024 |
| w30 | 23 | 0.000705 | 0.498 |
| w31 | 8 | -0.030297 | -0.795 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 38 | 0.106435 | 3.062 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.03946 | -2.079 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | -0.068833 | -13.166 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 38 | -0.089589 | -13.838 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 50 | -0.019176 | -1.288 |
| w26 | 23 | 0.02811 | -3.905 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 32 | -0.066161 | -12.13 |
| w32 | 32 | -0.007339 | -6.986 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 38 | -0.109732 | -14.776 |
| w21 | 8 | 0.048757 | 3.198 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.011903 | -1.154 |
| w26 | 101 | 0.12402 | 22.436 |
| w27 | 35 | 0.160902 | 6.841 |
| w28 | 11 | -0.071449 | -6.021 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 56 | -0.073034 | -11.866 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.008087 | 0.067 |
| w27 | 0 | None | 0.0 |
| w28 | 29 | 0.072324 | 11.452 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 57 | -0.0941 | -4.601 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | -0.141503 | -16.11 |
| w27 | 19 | 0.05841 | -4.165 |
| w28 | 35 | -0.043837 | -1.659 |
| w29 | 7 | 0.04454 | 1.373 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 80 | -0.039994 | -6.769 |
| w21 | 11 | 0.040621 | 3.706 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 31 | -0.030783 | -12.809 |
| w27 | 0 | None | 0.0 |
| w28 | 26 | 0.042987 | 8.787 |
| w29 | 9 | -0.090696 | -10.791 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.016897 | 1.856 |
| w32 | 1 | -0.010713 | -0.241 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.10439 | 1.178 |
| w27 | 0 | None | 0.0 |
| w28 | 57 | 0.043707 | 13.734 |
| w29 | 27 | -0.022988 | -6.954 |
| w30 | 39 | 0.012895 | 8.919 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.045001 | 0.995 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | -0.010474 | -2.453 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 36 | -0.066723 | -18.259 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 31 | -0.069038 | -5.798 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | -0.127791 | -13.932 |
| w26 | 16 | -0.098875 | -17.469 |
| w27 | 0 | None | 0.0 |
| w28 | 46 | -0.095488 | -10.112 |
| w29 | 7 | -0.120357 | -8.942 |
| w30 | 0 | None | 0.0 |
| w31 | 25 | -0.185649 | -22.789 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 43 | -0.106357 | -24.593 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.023739 | -1.249 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 37 | 0.081336 | 19.775 |
| w27 | 0 | None | 0.0 |
| w28 | 56 | 0.009778 | 1.12 |
| w29 | 15 | -0.083046 | -11.673 |
| w30 | 30 | -0.057198 | -0.532 |
| w31 | 2 | -0.20569 | -17.197 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.040272 | 3.767 |
| w27 | 10 | -0.04109 | -5.126 |
| w28 | 59 | 0.037005 | 12.932 |
| w29 | 29 | -0.158543 | -30.083 |
| w30 | 42 | 0.003415 | 10.09 |
| w31 | 4 | -0.134625 | -9.537 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 57 | -0.113503 | -13.459 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 32 | 0.052221 | 8.55 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | -0.026893 | -1.743 |
| w29 | 8 | -0.158448 | -12.403 |
| w30 | 3 | 0.036549 | 2.498 |
| w31 | 6 | -0.111858 | -8.807 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

24723 coin-days, 2514 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 372 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.4 % | 162 | 36.5 | 49.4 | 0 | - |
| choppy | 23.0 % | 231 | 22.0 | 24.6 | 0 | - |
| falling | 44.6 % | 182 | 61.0 | 60.6 | 2514 | -0.122 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 371 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 193 | 61.0 | 60.3 | 0 | - |
| agitated | 33.8 % | 158 | 45.0 | 52.9 | 2514 | -0.122 % |
| unknown | 19.1 % | 223 | 19.0 | 21.2 | 0 | - |

**Regime**: false changes 76 of 667 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 89 | 18.0 | 27.7 | 0 | - |
| rising agitated | 16.6 % | 99 | 30.0 | 41.5 | 0 | - |
| choppy calm | 11.7 % | 132 | 19.0 | 21.8 | 0 | - |
| choppy agitated | 6.8 % | 92 | 19.0 | 18.2 | 0 | - |
| falling calm | 25.5 % | 150 | 28.0 | 42.0 | 0 | - |
| falling agitated | 10.4 % | 85 | 23.0 | 30.3 | 2514 | -0.122 % |
| unknown | 19.1 % | 223 | 19.0 | 21.2 | 0 | - |
