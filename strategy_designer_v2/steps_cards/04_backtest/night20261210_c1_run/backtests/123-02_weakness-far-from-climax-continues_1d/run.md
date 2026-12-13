# Backtest of 123-02_weakness-far-from-climax-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c1_run/plans/123-02_weakness-far-from-climax-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7 (the coin's history is shorter than the plan's warm-up: 298 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 31 | -0.051522 | 18.945 |
| w9 | 14 | -0.061012 | -33.988 |
| w10 | 20 | -0.073364 | -2.511 |
| w11 | 14 | -0.03078 | -17.53 |
| w12 | 26 | 0.08457 | 23.562 |
| w13 | 15 | -0.111109 | -21.282 |
| w14 | 13 | -0.023085 | -12.544 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.033426 | -7.276 |
| w18 | 0 | None | 0.0 |
| w19 | 20 | 0.021823 | 26.054 |
| w21 | 0 | -0.054662 | 0.0 |
| w22 | 5 | 0.03323 | -22.412 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.047051 | -7.414 |
| w26 | 26 | -0.095913 | -40.902 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.077642 | -12.953 |
| w30 | 16 | -0.028796 | 8.653 |
| w31 | 38 | 0.09294 | 6.299 |
| w32 | 29 | 0.065641 | 10.514 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 298 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 24 | -0.187163 | -15.988 |
| w13 | 8 | -0.03207 | -23.008 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.199178 | -14.856 |
| w19 | 32 | -0.147526 | -18.793 |
| w20 | 33 | -0.087119 | -1.622 |
| w21 | 31 | 0.030969 | 36.303 |
| w22 | 3 | -0.092333 | -24.126 |
| w23 | 10 | -0.004364 | 11.327 |
| w24 | 15 | 0.089854 | -9.764 |
| w25 | 0 | None | 0.0 |
| w26 | 27 | 0.098961 | -4.357 |
| w27 | 22 | -0.002261 | -72.474 |
| w28 | 4 | -0.05141 | -5.322 |
| w29 | 17 | 0.080307 | 2.25 |
| w30 | 16 | 0.016333 | 28.833 |
| w31 | 26 | -0.108867 | 10.113 |
| w32 | 28 | 0.06333 | 28.426 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 298 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 4 | 0.008086 | 2.915 |
| w8 | 25 | -0.035346 | -6.409 |
| w9 | 36 | -0.167823 | -16.944 |
| w10 | 25 | 0.056475 | 0.6 |
| w11 | 12 | -0.030626 | -10.763 |
| w12 | 30 | -0.12294 | -6.247 |
| w13 | 9 | -0.050532 | -27.566 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.025309 | 0.884 |
| w18 | 5 | -0.033166 | -15.657 |
| w19 | 11 | -0.219025 | -35.325 |
| w20 | 19 | 0.009106 | 15.296 |
| w21 | 31 | -0.035615 | 6.45 |
| w22 | 20 | -0.063913 | -14.937 |
| w23 | 29 | -0.02857 | 7.634 |
| w24 | 16 | -0.083895 | -20.681 |
| w25 | 9 | 0.007213 | -3.656 |
| w26 | 12 | -0.081158 | -25.458 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | -0.11457 | -32.091 |
| w29 | 4 | -0.032351 | -5.403 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.124456 | -7.714 |
| w32 | 0 | None | 0.0 |

- INJUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20 (the coin's history is shorter than the plan's warm-up: 298 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 14 | -0.053072 | -10.782 |
| w22 | 3 | 0.003587 | -9.989 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 27 | 0.029219 | -18.669 |
| w27 | 25 | -0.154328 | -45.426 |
| w28 | 20 | 0.003659 | 14.644 |
| w29 | 15 | -0.079724 | -9.016 |
| w30 | 16 | 0.010946 | 32.134 |
| w31 | 22 | -0.234331 | -17.354 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 298 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 38 | -0.067543 | 8.366 |
| w19 | 35 | 0.046052 | 25.077 |
| w20 | 35 | 0.09206 | 28.083 |
| w21 | 31 | -0.062812 | 1.416 |
| w22 | 4 | -0.023636 | -14.707 |
| w23 | 13 | 0.057719 | 19.589 |
| w24 | 14 | 0.018017 | -11.265 |
| w25 | 0 | None | 0.0 |
| w26 | 31 | 0.055021 | 10.183 |
| w27 | 21 | -0.057903 | -15.059 |
| w28 | 16 | -0.086246 | 7.691 |
| w29 | 23 | -0.087117 | 7.713 |
| w30 | 19 | 0.016172 | -50.578 |
| w31 | 26 | -0.179755 | -10.475 |
| w32 | 22 | 0.046905 | 21.006 |

- DOGEUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15 (the coin's history is shorter than the plan's warm-up: 298 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.017651 | 6.269 |
| w19 | 32 | -0.108457 | -3.212 |
| w20 | 28 | -0.057478 | 13.941 |
| w21 | 24 | -0.002194 | -36.733 |
| w22 | 3 | -0.107317 | -6.77 |
| w23 | 15 | -0.054259 | 10.469 |
| w24 | 21 | -0.003974 | -29.631 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.117166 | -6.597 |
| w27 | 7 | -0.029816 | -7.684 |
| w28 | 15 | -0.141964 | -15.289 |
| w29 | 19 | 0.045826 | -6.122 |
| w30 | 14 | 0.039915 | 31.078 |
| w31 | 20 | -0.168191 | -12.451 |
| w32 | 36 | 0.117155 | -3.056 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | -0.083004 | -10.109 |
| w8 | 27 | 0.047281 | 3.14 |
| w9 | 26 | -0.053508 | 37.545 |
| w10 | 17 | 0.067126 | -0.204 |
| w11 | 0 | None | 0.0 |
| w12 | 16 | -0.176673 | -32.228 |
| w13 | 7 | -0.057894 | -19.754 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | -0.008439 | -13.076 |
| w18 | 0 | None | 0.0 |
| w19 | 21 | -0.011107 | -1.8 |
| w20 | 28 | -0.027172 | 51.963 |
| w21 | 32 | -0.081968 | -17.669 |
| w22 | 2 | 0.013392 | -9.917 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.055168 | -1.422 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.068207 | -9.313 |
| w28 | 3 | -0.034078 | -14.859 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | -0.176023 | -11.722 |
| w31 | 30 | -0.064428 | 25.681 |
| w32 | 32 | 0.027134 | -35.784 |

- AVAXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21 (the coin's history is shorter than the plan's warm-up: 298 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.06057 | -32.245 |
| w23 | 20 | 0.05055 | 55.132 |
| w24 | 14 | 0.155467 | 2.136 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.038818 | -3.812 |
| w27 | 20 | -0.098798 | -40.699 |
| w28 | 18 | -0.083619 | 0.884 |
| w29 | 20 | 0.044556 | -1.807 |
| w30 | 14 | -0.001411 | 21.725 |
| w31 | 22 | -0.113823 | -4.445 |
| w32 | 29 | 0.09341 | 10.976 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 298 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.01265 | -3.167 |
| w18 | 0 | None | 0.0 |
| w19 | 26 | -0.024808 | -4.432 |
| w20 | 2 | -0.047345 | -0.058 |
| w21 | 26 | -0.104088 | -13.808 |
| w22 | 6 | -0.015855 | -23.641 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | -0.046108 | 3.136 |
| w31 | 6 | -0.059623 | -3.485 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 298 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 22 | -0.087859 | -26.454 |
| w10 | 16 | 0.115562 | 0.896 |
| w11 | 0 | None | 0.0 |
| w12 | 16 | -0.015821 | -5.48 |
| w13 | 12 | -0.118798 | -27.927 |
| w14 | 19 | -0.062694 | -6.481 |
| w15 | 4 | 0.00743 | -12.723 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.030006 | -8.085 |
| w18 | 18 | -0.145162 | -24.074 |
| w19 | 27 | -0.045874 | 6.589 |
| w20 | 36 | 0.118842 | 63.265 |
| w21 | 31 | -0.085921 | -5.402 |
| w22 | 3 | -0.060604 | -15.712 |
| w23 | 8 | 0.000205 | -23.965 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.043689 | 2.841 |
| w27 | 20 | -0.119833 | -36.837 |
| w28 | 14 | -0.111078 | -14.234 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 15 | -0.056409 | -4.675 |
| w32 | 30 | 0.139902 | 20.107 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.011734 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 18 | -0.243276 | -52.88 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.01746 | -2.745 |
| w8 | 29 | -0.0008 | 19.996 |
| w9 | 28 | -0.094844 | 8.082 |
| w10 | 6 | 0.029933 | -6.302 |
| w11 | 0 | None | 0.0 |
| w12 | 39 | -0.09863 | 4.146 |
| w13 | 12 | -0.065024 | -22.403 |
| w14 | 16 | -0.038705 | -5.932 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.049973 | -10.639 |
| w18 | 5 | -0.021425 | -5.432 |
| w19 | 30 | -0.049169 | 7.554 |
| w20 | 34 | -0.053333 | 19.341 |
| w21 | 13 | -0.044179 | -13.542 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.018843 | 6.336 |
| w24 | 19 | -0.044988 | -11.673 |
| w25 | 10 | 0.002637 | -5.527 |
| w26 | 15 | 0.175442 | 8.927 |
| w27 | 11 | -0.015754 | -14.662 |
| w28 | 9 | -0.041913 | 0.294 |
| w29 | 10 | -0.010332 | -6.519 |
| w30 | 12 | -0.033514 | 0.97 |
| w31 | 30 | -0.146291 | 5.013 |
| w32 | 26 | 0.048559 | 5.199 |

- ETHUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 298 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 15 | 0.048249 | 28.5 |
| w4 | 2 | -0.003206 | -5.373 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | -0.121559 | -25.204 |
| w8 | 31 | 0.111168 | 39.14 |
| w9 | 21 | -0.072055 | -3.273 |
| w10 | 15 | -0.032737 | -6.371 |
| w11 | 0 | None | 0.0 |
| w12 | 23 | -0.04719 | -9.345 |
| w13 | 9 | -0.025804 | -21.837 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 18 | -0.208213 | -21.591 |
| w20 | 24 | 0.071863 | 39.725 |
| w21 | 29 | -0.086851 | -13.727 |
| w22 | 6 | -0.059685 | -12.821 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.016203 | -18.025 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.091275 | 0.79 |
| w27 | 21 | -0.141845 | -46.689 |
| w28 | 15 | -0.084078 | 42.035 |
| w29 | 7 | -0.138793 | -19.856 |
| w30 | 8 | -0.123769 | -7.691 |
| w31 | 23 | -0.092526 | -13.618 |
| w32 | 31 | 0.112224 | -36.888 |


## The regime (common/regime.md, A regime's measures)

31891 coin-days, 10553 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 73 of 482 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.2 % | 232 | 36.0 | 49.8 | 0 | - |
| choppy | 21.9 % | 287 | 20.0 | 24.3 | 260 | -0.532 % |
| falling | 41.9 % | 225 | 48.0 | 59.4 | 10293 | -0.063 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 466 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.3 % | 237 | 60.0 | 61.0 | 5690 | -0.062 % |
| agitated | 32.9 % | 204 | 41.5 | 51.4 | 2477 | -0.150 % |
| unknown | 21.8 % | 287 | 19.0 | 24.2 | 2386 | -0.026 % |

**Regime**: false changes 78 of 827 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.9 % | 130 | 22.0 | 31.6 | 0 | - |
| rising agitated | 15.7 % | 128 | 28.0 | 39.1 | 0 | - |
| choppy calm | 9.9 % | 158 | 19.0 | 20.1 | 164 | -0.930 % |
| choppy agitated | 7.0 % | 112 | 19.0 | 19.9 | 56 | 0.460 % |
| falling calm | 22.5 % | 167 | 27.0 | 42.9 | 5526 | -0.037 % |
| falling agitated | 10.2 % | 107 | 29.0 | 30.5 | 2421 | -0.164 % |
| unknown | 21.8 % | 287 | 19.0 | 24.2 | 2386 | -0.026 % |
