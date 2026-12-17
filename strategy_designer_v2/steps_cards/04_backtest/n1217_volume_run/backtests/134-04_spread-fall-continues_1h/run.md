# Backtest of 134-04_spread-fall-continues_1h

- Plan: `../../../../03_test_plan/n1217_volume_run/plans/134-04_spread-fall-continues_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM as XRPUSD, ADAUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, GRTUSD, CRVUSD, INJUSD, AVAXUSD, ATOMUSD; 1h bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 51 | -0.007169 | -6.196 |
| w7 | 16 | 0.025843 | 6.349 |
| w8 | 17 | 0.023076 | 17.194 |
| w9 | 27 | 0.01901 | -4.744 |
| w10 | 13 | -0.003094 | -4.011 |
| w11 | 15 | -0.012646 | -0.989 |
| w12 | 9 | 0.015474 | 3.082 |
| w13 | 16 | -0.009307 | -2.958 |
| w14 | 33 | 0.002112 | 2.39 |
| w15 | 39 | 0.02749 | -2.554 |
| w16 | 40 | 0.017332 | -3.253 |
| w17 | 10 | -0.015484 | -4.337 |
| w18 | 10 | 0.028411 | 24.889 |
| w19 | 4 | -0.017782 | 3.429 |
| w21 | 2 | -0.105289 | -3.318 |
| w22 | 6 | 0.00045 | 0.852 |
| w23 | 6 | 0.014411 | -30.135 |
| w24 | 14 | -0.015075 | -2.864 |
| w25 | 24 | 0.006596 | -1.551 |
| w26 | 12 | 0.024654 | -0.679 |
| w27 | 31 | 0.009511 | -22.435 |
| w28 | 35 | 0.016797 | -7.172 |
| w29 | 32 | -0.018275 | -15.721 |
| w30 | 50 | 0.00883 | 3.154 |
| w31 | 34 | 0.008927 | -14.283 |
| w32 | 27 | 0.024502 | 29.44 |

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 2 | -0.061049 | 1.424 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 9 | 0.009849 | -0.642 |
| w15 | 12 | -0.013715 | 3.49 |
| w16 | 99 | 0.01268 | -30.245 |
| w17 | 64 | -0.013846 | -25.1 |
| w18 | 20 | -0.002609 | -7.779 |
| w19 | 7 | 0.003189 | 10.516 |
| w20 | 19 | -0.05452 | -3.986 |
| w21 | 3 | 0.016664 | 1.855 |
| w22 | 6 | -0.007136 | -2.069 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.049287 | -6.979 |
| w25 | 6 | -0.015877 | 5.337 |
| w26 | 0 | None | 0.0 |
| w27 | 28 | -0.015806 | -21.322 |
| w28 | 7 | 0.041707 | 1.509 |
| w29 | 6 | 0.003872 | 10.05 |
| w30 | 5 | 0.004157 | -3.944 |
| w31 | 12 | 0.034975 | 3.985 |
| w32 | 11 | -0.002816 | 3.881 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 13 | 0.003693 | -6.271 |
| w7 | 7 | -0.010894 | -10.635 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.004456 | -1.037 |
| w16 | 6 | -0.017378 | -5.551 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.012201 | -6.889 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.005411 | -8.096 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.010853 | 1.635 |
| w29 | 0 | None | 0.0 |
| w30 | 31 | -0.000839 | 0.012 |
| w31 | 4 | -0.048289 | 0.025 |
| w32 | 17 | 0.013638 | 23.16 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.013766 | 6.873 |
| w18 | 2 | -0.011861 | 0.236 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.01699 | -8.274 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.028448 | -11.87 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.004347 | -3.061 |
| w30 | 2 | 0.014944 | 0.567 |
| w31 | 4 | -0.00408 | -2.008 |
| w32 | 0 | None | 0.0 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | -0.001139 | -0.654 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.072647 | 5.549 |
| w20 | 2 | 0.022386 | 2.522 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.008178 | -2.458 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.046704 | -0.989 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.030209 | 5.628 |
| w31 | 5 | -0.005988 | 3.308 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 41 | 0.016136 | -24.39 |
| w17 | 23 | -0.004061 | 10.572 |
| w18 | 15 | -0.004713 | 5.474 |
| w19 | 5 | 0.000671 | 1.567 |
| w20 | 2 | -0.030182 | 7.037 |
| w21 | 11 | -0.031726 | -4.388 |
| w22 | 3 | 0.003114 | 0.907 |
| w23 | 5 | 0.011509 | 1.457 |
| w24 | 10 | 0.012486 | 2.002 |
| w25 | 25 | -0.002984 | -2.683 |
| w26 | 23 | 0.001232 | 6.331 |
| w27 | 20 | -0.004503 | 20.054 |
| w28 | 18 | 0.019499 | 5.091 |
| w29 | 3 | -0.002846 | 0.629 |
| w30 | 4 | 0.015453 | 2.341 |
| w31 | 13 | 0.023805 | 7.365 |
| w32 | 14 | 0.005895 | -2.829 |

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 23 | -0.00531 | 0.951 |
| w8 | 1 | 0.0522 | 0.839 |
| w9 | 9 | -0.019613 | 7.116 |
| w10 | 8 | -0.003282 | 3.229 |
| w11 | 13 | 0.00544 | 7.489 |
| w12 | 8 | -0.014151 | -3.01 |
| w13 | 23 | -0.016906 | -16.389 |
| w14 | 20 | -0.014771 | -1.345 |
| w15 | 37 | -0.040927 | -11.822 |
| w16 | 47 | 0.019284 | -23.799 |
| w17 | 51 | 0.000928 | 2.207 |
| w18 | 0 | None | 0.0 |
| w19 | 9 | 0.009998 | 1.801 |
| w20 | 5 | -0.011676 | 2.067 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.016281 | -8.143 |
| w24 | 2 | 0.03741 | 0.45 |
| w25 | 2 | -0.019113 | 6.383 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.017862 | -2.264 |
| w32 | 2 | 0.014494 | -1.064 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.02042 | 0.073 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.002209 | 6.886 |
| w26 | 1 | 0.014225 | 5.728 |
| w27 | 2 | -0.014044 | -4.443 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | -0.002892 | -0.735 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.012958 | 1.435 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.010889 | 3.13 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.006735 | -13.659 |
| w28 | 5 | -0.01621 | 1.448 |
| w29 | 2 | -0.003104 | -1.753 |
| w30 | 2 | -0.023013 | -0.842 |
| w31 | 6 | 0.028638 | 0.183 |
| w32 | 1 | 0.043234 | 1.782 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 1 | 0.03061 | 3.615 |
| w20 | 9 | -0.019193 | -3.453 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.000102 | 1.898 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.013601 | -21.276 |
| w25 | 35 | -0.00488 | 0.957 |
| w26 | 19 | -0.026118 | -17.141 |
| w27 | 14 | -0.016204 | -13.611 |
| w28 | 2 | -0.021264 | 1.9 |
| w29 | 8 | -0.001509 | 1.897 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | -0.023401 | -5.443 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 15 | 0.011709 | -2.979 |
| w21 | 2 | -0.016124 | -1.987 |
| w22 | 2 | 0.005613 | -3.748 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.013175 | -6.335 |
| w25 | 7 | -0.009423 | 0.83 |
| w26 | 2 | 0.012849 | 2.734 |
| w27 | 4 | 0.007509 | 5.794 |
| w28 | 2 | 0.00184 | 3.587 |
| w29 | 14 | -0.001765 | 5.223 |
| w30 | 9 | -0.024058 | -4.145 |
| w31 | 14 | 0.036113 | -0.831 |
| w32 | 4 | 0.006298 | -0.305 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.018737 | -1.959 |
| w15 | 2 | 0.009201 | -0.196 |
| w16 | 15 | -0.037642 | -4.022 |
| w17 | 18 | 0.017362 | -7.243 |
| w18 | 16 | 0.042842 | -6.353 |
| w19 | 30 | -0.008742 | 4.467 |
| w20 | 2 | -0.077623 | -2.894 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.000718 | -0.198 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.057146 | -3.061 |
| w25 | 2 | -0.006338 | -2.998 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.037284 | 3.801 |
| w28 | 2 | -0.012385 | -4.874 |
| w29 | 24 | 0.012798 | 10.455 |
| w30 | 2 | -0.010874 | 1.141 |
| w31 | 3 | -0.002069 | 0.902 |
| w32 | 7 | -0.005179 | -2.195 |


## The regime (common/regime.md, A regime's measures)

28612 coin-days, 1677 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 70 of 470 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 23.5 % | 171 | 31.0 | 39.3 | 749 | -0.132 % |
| choppy | 26.9 % | 285 | 23.0 | 27.0 | 447 | -0.120 % |
| falling | 45.5 % | 235 | 46.0 | 55.3 | 401 | 0.051 % |
| unknown | 4.2 % | 14 | 89.0 | 85.7 | 80 | -0.044 % |

**Agitation**: false changes 31 of 348 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 201 | 60.0 | 64.0 | 509 | -0.085 % |
| agitated | 24.9 % | 146 | 40.5 | 48.9 | 634 | -0.021 % |
| unknown | 30.1 % | 236 | 20.0 | 36.5 | 534 | -0.149 % |

**Regime**: false changes 72 of 680 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 6.3 % | 82 | 18.0 | 22.0 | 97 | -0.342 % |
| rising agitated | 10.6 % | 86 | 26.0 | 35.3 | 429 | -0.024 % |
| choppy calm | 12.9 % | 156 | 21.0 | 23.6 | 190 | -0.023 % |
| choppy agitated | 6.5 % | 99 | 19.0 | 18.9 | 134 | -0.196 % |
| falling calm | 25.8 % | 174 | 29.0 | 42.4 | 222 | -0.026 % |
| falling agitated | 7.8 % | 82 | 15.5 | 27.3 | 71 | 0.328 % |
| unknown | 30.1 % | 236 | 20.0 | 36.5 | 534 | -0.149 % |
