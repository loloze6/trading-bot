# Backtest of 096-02_rally-share-of-gap-fades_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/096-02_rally-share-of-gap-fades_1d.md`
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
| w8 | 34 | -0.082633 | -8.789 |
| w9 | 47 | 0.052993 | 50.477 |
| w10 | 9 | -0.20862 | -36.825 |
| w11 | 0 | None | 0.0 |
| w12 | 20 | -0.085201 | -7.562 |
| w13 | 14 | -0.039367 | -22.022 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 42 | 0.041963 | 14.164 |
| w20 | 4 | 0.182268 | 12.211 |
| w21 | 26 | 0.113378 | 27.396 |
| w22 | 8 | -0.168877 | -30.927 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.054077 | -13.463 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.067541 | -5.513 |
| w31 | 8 | 0.16101 | 28.013 |
| w32 | 31 | -0.037904 | -26.372 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | 0.020256 | 5.048 |
| w19 | 49 | -0.008656 | 10.59 |
| w20 | 3 | 0.162161 | 19.489 |
| w21 | 56 | 0.111486 | 38.744 |
| w22 | 10 | -0.21307 | -46.249 |
| w23 | 7 | -0.085719 | -6.088 |
| w24 | 18 | -0.027177 | -31.578 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.059467 | 12.52 |
| w27 | 18 | 0.011334 | -47.945 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.137464 | -20.466 |
| w30 | 11 | 0.103627 | 10.753 |
| w31 | 12 | 0.107479 | 8.975 |
| w32 | 53 | -0.188708 | -27.329 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 35 | -0.019778 | 5.199 |
| w13 | 4 | -0.114414 | -29.89 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | -0.124475 | -6.33 |
| w19 | 10 | -0.00733 | -3.603 |
| w20 | 0 | None | 0.0 |
| w21 | 29 | 0.085895 | 10.66 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | -0.279005 | -21.485 |
| w24 | 17 | -0.016096 | -5.927 |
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
| w24 | 12 | -0.001869 | -8.958 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 21 | 0.080795 | 18.956 |
| w31 | 22 | 0.076703 | 21.788 |
| w32 | 38 | -0.013555 | -48.582 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 14 | 0.020276 | -15.228 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.053488 | 7.477 |
| w27 | 27 | -0.005417 | -12.526 |
| w28 | 0 | None | 0.0 |
| w29 | 43 | 0.099456 | 15.73 |
| w30 | 16 | 0.040272 | 18.155 |
| w31 | 5 | 0.061262 | 4.246 |
| w32 | 37 | 0.17054 | 25.42 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 18 | -0.108414 | -57.145 |
| w22 | 9 | -0.049344 | -16.076 |
| w23 | 28 | -0.097918 | -3.991 |
| w24 | 15 | -0.096173 | -17.744 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.138415 | -26.051 |
| w30 | 9 | 0.095381 | 5.445 |
| w31 | 47 | 0.142014 | 13.316 |
| w32 | 57 | -0.066439 | -2.379 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 23 | -0.039257 | -27.012 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.038062 | 9.364 |
| w27 | 36 | -0.049454 | -24.61 |
| w28 | 2 | -0.062879 | -0.879 |
| w29 | 29 | 0.065273 | 9.375 |
| w30 | 26 | 0.028239 | 16.946 |
| w31 | 20 | 0.136779 | 7.309 |
| w32 | 59 | -0.05502 | -9.135 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 16 | -0.026573 | -14.039 |
| w14 | 12 | -0.034019 | -15.799 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 43 | 0.081362 | 16.251 |
| w21 | 0 | -0.210432 | 0.0 |
| w22 | 0 | -0.141372 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | -0.074149 | -16.642 |
| w26 | 6 | -0.23608 | -24.429 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.049308 | -14.921 |
| w30 | 11 | 0.045475 | 6.667 |
| w31 | 1 | 0.186998 | 13.645 |
| w32 | 50 | -0.14294 | -34.532 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 27 | -0.145833 | -31.347 |
| w22 | 28 | 0.141977 | 14.745 |
| w23 | 34 | 0.054199 | 18.916 |
| w24 | 30 | 0.019292 | -35.459 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.017072 | 5.834 |
| w27 | 34 | 0.072872 | -20.798 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.221823 | -33.889 |
| w30 | 21 | 0.094274 | 13.468 |
| w31 | 35 | -0.122713 | -11.831 |
| w32 | 20 | -0.066747 | -1.308 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 8 | 0.016158 | -0.087 |
| w27 | 23 | 0.026574 | -14.14 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.053143 | -9.38 |
| w30 | 0 | None | 0.0 |
| w31 | 23 | 0.026315 | 2.96 |
| w32 | 3 | -0.124383 | -27.436 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.057743 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.080036 | -9.161 |
| w8 | 19 | 0.030547 | 12.241 |
| w9 | 41 | -0.029508 | 14.606 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 28 | 0.071889 | 27.891 |
| w13 | 12 | -0.100807 | -34.77 |
| w14 | 13 | -0.104243 | -22.531 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.038304 | -5.043 |
| w19 | 38 | 0.066495 | 16.098 |
| w20 | 9 | 0.079903 | 10.29 |
| w21 | 34 | 0.005358 | -16.807 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.048241 | -7.16 |
| w25 | 14 | 0.030859 | -1.432 |
| w26 | 13 | 0.004541 | 2.286 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.052526 | -14.242 |
| w30 | 0 | None | 0.0 |
| w31 | 25 | 0.119755 | 14.648 |
| w32 | 64 | -0.152215 | -16.367 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | -0.042893 | 0.686 |
| w20 | 12 | 0.098217 | 14.853 |
| w21 | 20 | -0.075181 | -11.098 |
| w22 | 11 | -0.154617 | -20.598 |
| w23 | 31 | 0.086044 | 20.376 |
| w24 | 16 | -0.07932 | -28.959 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.084038 | 17.927 |
| w27 | 8 | 0.000422 | 0.424 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.080063 | -12.802 |
| w30 | 1 | 0.500668 | 3.2 |
| w31 | 25 | -0.008148 | -4.105 |
| w32 | 32 | -0.110869 | -17.964 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 5909 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 128 | -1.261 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 5781 | -0.073 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 5824 | -0.104 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 85 | 0.274 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 121 | -1.393 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 5703 | -0.077 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 85 | 0.274 % |
