# Backtest of 074-01.b1.g2.d1_calm-downtrend-relief-fade-week_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/074-01.b1.g2.d1_calm-downtrend-relief-fade-week_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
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
| w8 | 25 | 0.172951 | 6.749 |
| w9 | 30 | 0.136711 | 58.234 |
| w10 | 7 | -0.068496 | -10.577 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | -0.084893 | -4.092 |
| w13 | 9 | 0.060714 | -17.699 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 22 | -0.078399 | 7.367 |
| w20 | 3 | 0.043712 | 11.093 |
| w21 | 16 | -0.120496 | 4.919 |
| w22 | 2 | 0.011472 | -0.367 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.042821 | -10.07 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.133623 | -5.394 |
| w31 | 4 | -0.026581 | 21.397 |
| w32 | 14 | -0.037417 | -21.145 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.008931 | 0.43 |
| w19 | 28 | 0.053479 | 44.785 |
| w20 | 3 | 0.048209 | 2.895 |
| w21 | 35 | -0.003307 | 13.819 |
| w22 | 6 | -0.095777 | -10.748 |
| w23 | 10 | 0.00977 | -1.733 |
| w24 | 14 | 0.035319 | -24.534 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.174636 | 8.35 |
| w27 | 11 | -0.041884 | -61.232 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.063148 | -7.286 |
| w30 | 9 | 0.002776 | 12.392 |
| w31 | 10 | 0.035532 | 5.682 |
| w32 | 24 | -0.039867 | -11.376 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 16 | -0.059558 | -7.249 |
| w13 | 3 | -0.019861 | -18.653 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.153496 | -0.488 |
| w19 | 16 | 0.088299 | -0.702 |
| w20 | 0 | None | 0.0 |
| w21 | 21 | 0.024778 | 1.025 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.118102 | -11.173 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.059644 | -23.421 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.070157 | -2.717 |
| w31 | 15 | -0.100403 | 16.756 |
| w32 | 21 | 0.05968 | -33.983 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 21 | 0.011729 | -37.519 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.095461 | -3.121 |
| w27 | 21 | -0.058002 | -39.601 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.075037 | 15.55 |
| w30 | 11 | -0.003579 | 13.006 |
| w31 | 3 | 0.164275 | 5.199 |
| w32 | 22 | 0.02004 | 24.467 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | -0.062081 | -29.319 |
| w22 | 4 | 0.037464 | -6.411 |
| w23 | 22 | 0.057216 | 9.388 |
| w24 | 19 | -0.000892 | -18.786 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.078328 | -10.976 |
| w30 | 5 | 0.01607 | 11.382 |
| w31 | 25 | -0.00701 | 21.709 |
| w32 | 34 | -0.136307 | 0.706 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | -0.045329 | -38.047 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.090335 | -2.062 |
| w27 | 23 | -0.061138 | -25.222 |
| w28 | 2 | 0.070087 | -6.639 |
| w29 | 19 | -0.103581 | 2.135 |
| w30 | 28 | -0.056221 | 18.758 |
| w31 | 24 | 0.006309 | 0.807 |
| w32 | 34 | 0.100131 | 28.766 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.017061 | -13.722 |
| w14 | 7 | -0.02285 | -8.932 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 28 | 0.042866 | 16.804 |
| w21 | 0 | -0.034588 | 0.0 |
| w22 | 0 | -0.013834 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.049674 | -11.399 |
| w26 | 4 | 0.114709 | -22.217 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.046791 | -10.809 |
| w30 | 6 | -0.013916 | 8.695 |
| w31 | 1 | 0.055299 | 15.312 |
| w32 | 24 | 0.009043 | -7.909 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 15 | -0.014736 | -29.122 |
| w22 | 13 | -0.022076 | 1.965 |
| w23 | 34 | 0.051151 | 25.83 |
| w24 | 22 | -0.001994 | -35.261 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.114286 | -5.944 |
| w27 | 19 | 0.041227 | -23.644 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.045638 | -5.883 |
| w30 | 14 | 0.036866 | 6.348 |
| w31 | 25 | -0.027127 | -11.433 |
| w32 | 11 | -0.032322 | -12.852 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 2 | 0.113068 | -7.973 |
| w27 | 10 | -0.100537 | -33.86 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.059664 | -6.638 |
| w30 | 0 | None | 0.0 |
| w31 | 22 | -0.004421 | 5.811 |
| w32 | 4 | -0.100709 | -15.632 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.110083 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 24 | 0.232849 | 35.193 |
| w9 | 29 | 0.180157 | 33.518 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 23 | -0.08128 | -1.99 |
| w13 | 11 | -0.00868 | -21.562 |
| w14 | 7 | 0.017799 | -16.179 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.05117 | -11.1 |
| w19 | 36 | 0.02468 | 24.38 |
| w20 | 5 | 0.170854 | 21.652 |
| w21 | 20 | 0.049465 | -12.363 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.000265 | -14.899 |
| w25 | 8 | 0.007247 | -5.81 |
| w26 | 5 | 0.014985 | 1.09 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.044163 | -8.235 |
| w30 | 0 | None | 0.0 |
| w31 | 23 | -0.024034 | 17.324 |
| w32 | 30 | 0.062701 | 13.54 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | 0.006068 | 18.847 |
| w20 | 20 | 0.139648 | 8.916 |
| w21 | 16 | -0.050816 | -16.679 |
| w22 | 4 | -0.052156 | -7.788 |
| w23 | 33 | 0.070767 | 49.749 |
| w24 | 20 | -0.048768 | -38.507 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.033758 | 0.791 |
| w27 | 6 | -0.073788 | -8.104 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.019735 | -8.69 |
| w30 | 0 | None | 0.0 |
| w31 | 22 | -0.036578 | -12.094 |
| w32 | 23 | 0.064296 | -9.305 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 4821 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 127 | -1.093 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 4694 | -0.026 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 4752 | -0.056 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 69 | 0.074 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 122 | -1.175 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 4630 | -0.026 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 69 | 0.074 % |
