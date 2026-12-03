# Backtest of 102-01_long-lower-shadow-rise_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/102-01_long-lower-shadow-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 5 | 0.038677 | -2.328 |
| w15 | 12 | 0.112649 | 21.134 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | -0.113502 | -24.074 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.017263 | 6.192 |
| w23 | 9 | 0.235683 | 47.29 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.024569 | -0.887 |
| w27 | 3 | -0.264734 | -3.037 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.02024 | 6.573 |
| w30 | 6 | 0.022047 | 12.073 |
| w31 | 4 | -0.099043 | -23.384 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.029148 | -0.652 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.042664 | -1.853 |
| w22 | 11 | 0.174765 | 22.591 |
| w23 | 4 | -0.031865 | -5.957 |
| w24 | 4 | 0.087068 | 2.213 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.134946 | -22.209 |
| w30 | 6 | 0.036596 | -3.786 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.05628 | -6.586 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.039048 | -6.812 |
| w16 | 2 | 0.154527 | 18.349 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | 0.125959 | 10.447 |
| w19 | 9 | -0.151754 | -11.958 |
| w20 | 2 | -0.058585 | 0.59 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.13474 | -8.478 |
| w25 | 4 | -0.147778 | 0.623 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.090027 | -22.219 |
| w30 | 4 | -0.013485 | 12.888 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.159165 | 3.934 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.077021 | 0.889 |
| w30 | 4 | 0.095861 | 7.985 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.127374 | -8.218 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.177922 | 58.076 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.037711 | 23.194 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.023302 | -14.563 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 54.371 |
| w22 | 8 | 0.148695 | 18.418 |
| w23 | 6 | -0.03019 | -18.609 |
| w24 | 7 | -0.028404 | 16.7 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.003231 | -2.184 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.183624 | -19.951 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.035409 | -9.616 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | -0.00517 | -3.931 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.153203 | -7.232 |
| w11 | 4 | -0.025254 | 3.887 |
| w12 | 5 | 0.01837 | -24.803 |
| w13 | 3 | 0.071845 | 16.586 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | -0.041529 | -13.703 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.142346 | 1.881 |
| w24 | 7 | 0.009379 | 22.743 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.049744 | 0.943 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 6 | -0.043415 | -6.752 |
| w24 | 4 | 0.082245 | -2.349 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.191192 | -18.612 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.064344 | -8.645 |
| w30 | 6 | 0.070562 | -18.456 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 7 | -0.02459 | -5.894 |
| w14 | 8 | 0.257972 | 57.844 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.028131 | -0.314 |
| w18 | 14 | 0.05353 | 20.934 |
| w19 | 3 | 0.015497 | -0.353 |
| w21 | 0 | -0.080668 | 0.0 |
| w22 | 0 | -0.049796 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.005742 | -2.387 |
| w25 | 8 | 0.106365 | 16.989 |
| w26 | 2 | 0.097656 | 9.189 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.049126 | 16.613 |
| w30 | 3 | 0.070169 | 7.648 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.129436 | -4.585 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 5 | -0.001996 | -1.49 |
| w13 | 9 | 0.079464 | 25.078 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | 0.000233 | -3.451 |
| w19 | 2 | -0.190857 | -21.507 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.015417 | 5.35 |
| w22 | 11 | 0.091145 | 33.488 |
| w23 | 18 | 0.132913 | -0.005 |
| w24 | 11 | -0.055069 | -0.496 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.164326 | -3.815 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.398409 | -20.554 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | -0.312366 | -27.711 |
| w22 | 4 | 0.051514 | 11.657 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.097097 | 21.49 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.079242 | 21.919 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.018464 | -5.649 |
| w30 | 7 | -0.169207 | -19.871 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.028937 | -15.32 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 11 | -0.081036 | -13.332 |
| w24 | 12 | -0.041626 | -2.454 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.014989 | 0.448 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.039332 | 2.309 |
| w30 | 1 | -0.43983 | -19.39 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.115741 | -17.726 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 1017 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 20 | -1.252 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 986 | 0.205 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 11 | 0.339 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 1003 | 0.170 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 14 | 0.749 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 20 | -1.252 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 972 | 0.198 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 11 | 0.339 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 14 | 0.749 % |
