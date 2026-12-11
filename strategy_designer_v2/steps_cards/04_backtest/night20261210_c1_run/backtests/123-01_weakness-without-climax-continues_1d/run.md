# Backtest of 123-01_weakness-without-climax-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c1_run/plans/123-01_weakness-without-climax-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | -0.189364 | -29.036 |
| w8 | 34 | -0.100698 | 9.021 |
| w9 | 10 | -0.103553 | -26.912 |
| w10 | 25 | -0.087364 | -16.421 |
| w11 | 19 | 0.031338 | -12.359 |
| w12 | 28 | -0.007845 | 17.047 |
| w13 | 10 | -0.09353 | -18.881 |
| w14 | 11 | -0.01388 | -13.577 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.035252 | -8.342 |
| w18 | 0 | None | 0.0 |
| w19 | 19 | 0.022735 | 25.519 |
| w21 | 0 | -0.045885 | 0.0 |
| w22 | 7 | 0.017687 | -17.676 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.047339 | -7.446 |
| w26 | 30 | -0.035333 | -32.459 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.072067 | -15.361 |
| w30 | 10 | -0.017748 | 12.456 |
| w31 | 40 | 0.04945 | -1.721 |
| w32 | 33 | 0.077691 | 13.367 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 18 | -0.18854 | -15.629 |
| w13 | 9 | -0.029801 | -18.393 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.191436 | -12.478 |
| w19 | 34 | -0.189419 | -27.695 |
| w20 | 33 | -0.076947 | 14.5 |
| w21 | 37 | -0.059657 | 20.744 |
| w22 | 7 | -0.142676 | -27.376 |
| w23 | 12 | 0.015237 | 9.06 |
| w24 | 22 | 0.099443 | -22.19 |
| w25 | 0 | None | 0.0 |
| w26 | 33 | 0.083395 | -2.325 |
| w27 | 22 | 0.019954 | -72.219 |
| w28 | 6 | -0.047639 | -5.417 |
| w29 | 12 | 0.088773 | 9.996 |
| w30 | 19 | 0.031213 | 41.371 |
| w31 | 28 | -0.064344 | 10.78 |
| w32 | 24 | 0.158013 | 15.361 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 6 | -0.03909 | -5.213 |
| w8 | 26 | -0.038984 | -7.301 |
| w9 | 29 | -0.249442 | -17.525 |
| w10 | 17 | 0.076681 | -7.454 |
| w11 | 11 | -0.009 | -9.922 |
| w12 | 27 | -0.15419 | -15.143 |
| w13 | 9 | -0.05006 | -27.124 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.030185 | -2.864 |
| w18 | 9 | -0.094468 | -16.799 |
| w19 | 15 | -0.293952 | -48.79 |
| w20 | 23 | 0.025126 | 18.768 |
| w21 | 21 | -0.052237 | 12.598 |
| w22 | 28 | -0.178022 | -25.149 |
| w23 | 25 | 0.070973 | 43.384 |
| w24 | 20 | -0.106685 | -23.011 |
| w25 | 11 | -0.004016 | -8.153 |
| w26 | 13 | -0.076013 | -24.474 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | -0.08599 | -24.324 |
| w29 | 4 | -0.027429 | -5.744 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | -0.089017 | -13.695 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 27 | 0.027912 | 28.245 |
| w21 | 15 | -0.014887 | -6.883 |
| w22 | 3 | 0.003668 | -9.961 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 31 | -0.105857 | -25.631 |
| w27 | 23 | -0.149621 | -43.533 |
| w28 | 27 | -0.044771 | 14.177 |
| w29 | 14 | -0.077817 | -7.164 |
| w30 | 24 | -0.014162 | 29.656 |
| w31 | 22 | -0.026144 | -3.816 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 35 | -0.034422 | 18.387 |
| w19 | 30 | 0.020623 | 19.927 |
| w20 | 26 | 0.050677 | 24.743 |
| w21 | 25 | -0.083125 | 5.921 |
| w22 | 3 | -0.031144 | -5.161 |
| w23 | 20 | 0.048657 | 10.449 |
| w24 | 16 | 0.048819 | -14.881 |
| w25 | 0 | None | 0.0 |
| w26 | 29 | -0.028001 | 14.764 |
| w27 | 23 | -0.081585 | -34.547 |
| w28 | 15 | -0.059102 | 19.087 |
| w29 | 31 | -0.089778 | -9.441 |
| w30 | 22 | 0.012511 | -97.21 |
| w31 | 30 | -0.067903 | 10.295 |
| w32 | 35 | -0.056624 | 1.773 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.000711 | -0.059 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | 0.030684 | 12.632 |
| w19 | 36 | -0.205245 | -31.267 |
| w20 | 28 | -0.095244 | -4.832 |
| w21 | 23 | -0.03746 | -81.608 |
| w22 | 3 | -0.106015 | -4.914 |
| w23 | 12 | -0.061901 | 4.174 |
| w24 | 20 | 0.025804 | -28.582 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.132832 | -18.769 |
| w27 | 5 | -0.026521 | -6.159 |
| w28 | 13 | -0.154308 | -14.443 |
| w29 | 19 | 0.021035 | -8.226 |
| w30 | 14 | 0.051396 | 35.373 |
| w31 | 16 | -0.155109 | -6.342 |
| w32 | 32 | 0.072074 | -9.701 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | -0.102193 | -10.274 |
| w8 | 29 | 0.084761 | 11.758 |
| w9 | 34 | -0.102708 | 38.261 |
| w10 | 12 | 0.065493 | -0.349 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | -0.216624 | -29.674 |
| w13 | 6 | -0.129871 | -10.846 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | -0.021857 | -6.534 |
| w18 | 0 | None | 0.0 |
| w19 | 21 | -0.062183 | -4.925 |
| w20 | 29 | 0.120995 | 72.374 |
| w21 | 25 | -0.140502 | -19.307 |
| w22 | 2 | 0.013392 | -9.917 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.055291 | -2.04 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.071675 | -6.205 |
| w28 | 2 | -0.034078 | -5.548 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.156487 | -14.379 |
| w31 | 30 | 0.018504 | 35.205 |
| w32 | 28 | 0.151838 | -21.74 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 33 | -0.115171 | -7.015 |
| w22 | 3 | -0.069371 | -31.456 |
| w23 | 14 | 0.076658 | 55.698 |
| w24 | 12 | 0.161359 | 5.749 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | -0.021865 | 0.489 |
| w27 | 17 | -0.083967 | -39.208 |
| w28 | 19 | -0.093481 | -2.778 |
| w29 | 19 | 0.052113 | -2.692 |
| w30 | 15 | 0.0123 | 19.14 |
| w31 | 23 | -0.028145 | 8.748 |
| w32 | 28 | 0.097374 | 9.703 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.017375 | -4.661 |
| w18 | 0 | None | 0.0 |
| w19 | 26 | -0.090081 | -4.731 |
| w20 | 2 | -0.047345 | -0.058 |
| w21 | 18 | -0.079666 | -3.435 |
| w22 | 2 | 0.020234 | -9.45 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.070007 | -0.247 |
| w31 | 7 | -0.036665 | -4.506 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 26 | 0.000499 | 11.47 |
| w9 | 20 | -0.082824 | -16.773 |
| w10 | 18 | 0.058837 | -3.6 |
| w11 | 0 | None | 0.0 |
| w12 | 16 | -0.021377 | -19.418 |
| w13 | 10 | -0.10995 | -26.364 |
| w14 | 17 | -0.034008 | -15.671 |
| w15 | 5 | -0.043543 | -13.958 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.026791 | -4.901 |
| w18 | 20 | -0.190517 | -21.578 |
| w19 | 30 | -0.040998 | 4.361 |
| w20 | 29 | 0.153526 | 69.179 |
| w21 | 28 | -0.101465 | -10.059 |
| w22 | 3 | -0.058744 | -17.353 |
| w23 | 6 | 0.048199 | 3.657 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.013556 | 0.775 |
| w27 | 18 | -0.071274 | -36.119 |
| w28 | 13 | -0.032061 | -13.998 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | -0.050383 | -6.998 |
| w32 | 26 | 0.02595 | -27.536 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.020209 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 12 | -0.172756 | -8.602 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.017878 | -3.043 |
| w8 | 36 | -0.00031 | 30.343 |
| w9 | 31 | -0.161292 | 1.057 |
| w10 | 8 | 0.031037 | -5.241 |
| w11 | 0 | None | 0.0 |
| w12 | 36 | -0.132734 | 9.306 |
| w13 | 13 | -0.141943 | -28.966 |
| w14 | 15 | -0.029534 | -21.235 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.05058 | -10.773 |
| w18 | 6 | 0.038689 | 5.323 |
| w19 | 30 | -0.119251 | -1.555 |
| w20 | 25 | -0.028437 | 27.83 |
| w21 | 16 | -0.077158 | -19.847 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.011778 | 4.471 |
| w24 | 20 | -0.162484 | -18.918 |
| w25 | 10 | 0.020196 | -4.113 |
| w26 | 14 | 0.16913 | 14.705 |
| w27 | 10 | 0.005332 | -14.829 |
| w28 | 8 | -0.011759 | -0.395 |
| w29 | 10 | -0.003083 | -7.044 |
| w30 | 6 | -0.018402 | 2.684 |
| w31 | 34 | -0.090637 | 7.299 |
| w32 | 34 | 0.089327 | 4.135 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 20 | -0.055863 | 0.403 |
| w4 | 0 | -0.003206 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.162725 | -25.689 |
| w8 | 31 | 0.020343 | 33.405 |
| w9 | 29 | -0.074623 | 0.444 |
| w10 | 14 | -0.05652 | -17.475 |
| w11 | 0 | None | 0.0 |
| w12 | 20 | 0.010163 | -3.041 |
| w13 | 7 | -0.022915 | -13.412 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 22 | -0.211934 | -27.742 |
| w20 | 40 | 0.149584 | 68.36 |
| w21 | 28 | -0.095574 | -20.127 |
| w22 | 5 | -0.063279 | -12.743 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.029666 | -25.273 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.021163 | 0.488 |
| w27 | 19 | -0.126216 | -43.16 |
| w28 | 22 | -0.006431 | 35.109 |
| w29 | 7 | -0.136984 | -19.815 |
| w30 | 7 | -0.1209 | -7.865 |
| w31 | 27 | 0.035022 | 8.753 |
| w32 | 31 | 0.155129 | -6.697 |


## The regime (common/regime.md, A regime's measures)

32623 coin-days, 10838 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 75 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 237 | 36.0 | 49.7 | 0 | - |
| choppy | 21.8 % | 293 | 20.0 | 24.3 | 249 | -0.557 % |
| falling | 42.1 % | 230 | 48.5 | 59.7 | 10589 | -0.061 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 466 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.3 % | 237 | 60.0 | 61.0 | 5668 | -0.075 % |
| agitated | 32.2 % | 204 | 41.5 | 51.4 | 2436 | -0.135 % |
| unknown | 23.5 % | 293 | 19.0 | 26.2 | 2734 | -0.015 % |

**Regime**: false changes 78 of 827 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.6 % | 130 | 22.0 | 31.6 | 0 | - |
| rising agitated | 15.3 % | 128 | 28.0 | 39.1 | 0 | - |
| choppy calm | 9.7 % | 158 | 19.0 | 20.1 | 152 | -1.156 % |
| choppy agitated | 6.8 % | 112 | 19.0 | 19.9 | 61 | 0.666 % |
| falling calm | 22.0 % | 167 | 27.0 | 42.9 | 5516 | -0.045 % |
| falling agitated | 10.0 % | 107 | 29.0 | 30.5 | 2375 | -0.155 % |
| unknown | 23.5 % | 293 | 19.0 | 26.2 | 2734 | -0.015 % |
