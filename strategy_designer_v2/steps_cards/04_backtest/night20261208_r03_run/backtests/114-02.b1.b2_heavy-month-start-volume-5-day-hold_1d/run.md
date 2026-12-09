# Backtest of 114-02.b1.b2_heavy-month-start-volume-5-day-hold_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02.b1.b2_heavy-month-start-volume-5-day-hold_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | 0.130778 | 0.0 |
| w9 | 2 | 0.057959 | -3.028 |
| w10 | 2 | -0.052436 | -0.055 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.022728 | -0.167 |
| w13 | 0 | -0.096091 | 0.0 |
| w14 | 1 | -0.305637 | -1.269 |
| w15 | 2 | 0.011984 | -0.112 |
| w16 | 0 | -0.032759 | 0.0 |
| w17 | 0 | -0.001855 | 0.0 |
| w18 | 2 | 0.041642 | 2.759 |
| w19 | 1 | -0.048395 | -2.08 |
| w20 | 2 | 0.0125 | -0.873 |
| w21 | 0 | 0.044898 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.031469 | 0.0 |
| w24 | 2 | 0.044265 | -1.207 |
| w25 | 4 | 0.569391 | 9.052 |
| w26 | 1 | -0.17708 | -5.356 |
| w27 | 0 | -0.018553 | 0.0 |
| w28 | 2 | 0.153859 | 6.687 |
| w29 | 0 | 0.042778 | 0.0 |
| w30 | 4 | 0.082448 | 2.785 |
| w31 | 0 | -0.024862 | 0.0 |
| w32 | 1 | -0.171232 | -10.513 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | 0.003517 | 0.0 |
| w14 | 2 | -0.025474 | 3.209 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.111211 | 2.447 |
| w17 | 2 | 0.004612 | 0.752 |
| w18 | 2 | -0.062659 | -0.246 |
| w19 | 4 | 0.018411 | 0.416 |
| w20 | 2 | -0.032915 | 0.812 |
| w21 | 2 | -0.012952 | -0.58 |
| w22 | 2 | -0.088668 | -1.51 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.124688 | -0.066 |
| w25 | 0 | 0.112704 | 0.0 |
| w26 | 2 | -0.017262 | 0.456 |
| w27 | 2 | 0.034911 | 0.741 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.030667 | 0.0 |
| w30 | 0 | 0.137906 | 0.0 |
| w31 | 4 | 0.122 | 0.697 |
| w32 | 0 | 0.123091 | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 1 | -0.154977 | -1.201 |
| w7 | 0 | -0.024613 | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 3 | -0.009106 | -4.975 |
| w10 | 2 | 0.343085 | 3.993 |
| w11 | 2 | -0.055654 | 0.33 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.151267 | 2.557 |
| w15 | 2 | -0.055712 | 0.551 |
| w16 | 2 | 0.068493 | 1.138 |
| w17 | 0 | -0.034944 | 0.0 |
| w18 | 2 | -0.037199 | 2.256 |
| w19 | 3 | -0.083787 | -3.43 |
| w20 | 0 | -0.098493 | 0.0 |
| w21 | 4 | -0.044996 | 0.648 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.007597 | 0.67 |
| w24 | 2 | -0.110011 | 1.067 |
| w25 | 0 | -0.002297 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.05313 | 0.447 |
| w28 | 2 | 0.094241 | 0.648 |
| w29 | 2 | 0.120465 | 2.026 |
| w30 | 2 | 0.11474 | -0.09 |
| w31 | 0 | 0.08651 | 0.0 |
| w32 | 2 | -0.13468 | -3.018 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.050279 | 2.051 |
| w19 | 0 | -0.027267 | 0.0 |
| w20 | 2 | 0.047832 | 3.275 |
| w21 | 0 | 0.070096 | 0.0 |
| w22 | 1 | -0.103329 | -0.692 |
| w23 | 4 | -0.107148 | -1.032 |
| w24 | 2 | -0.052509 | 2.911 |
| w25 | 0 | 0.092133 | 0.0 |
| w26 | 2 | 0.024926 | -1.991 |
| w27 | 2 | 0.107149 | 12.649 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.008656 | -0.131 |
| w31 | 2 | 0.078825 | -0.863 |
| w32 | 0 | 0.01791 | 0.0 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.030819 | 5.487 |
| w18 | 0 | -0.009887 | 0.0 |
| w19 | 1 | -0.091117 | -3.007 |
| w20 | 3 | -0.078968 | 0.337 |
| w21 | 0 | -0.031796 | 0.0 |
| w22 | 1 | -0.061357 | -1.105 |
| w23 | 2 | 0.016131 | 1.482 |
| w24 | 3 | 0.002477 | 1.942 |
| w25 | 1 | -0.106475 | -1.949 |
| w26 | 1 | -0.143515 | -2.471 |
| w27 | 2 | 0.021593 | 0.873 |
| w28 | 2 | -0.083215 | -1.31 |
| w29 | 0 | 0.024247 | 0.0 |
| w30 | 4 | -0.021378 | 0.314 |
| w31 | 2 | -0.035992 | -0.409 |
| w32 | 1 | -0.20652 | -2.976 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.180588 | 12.068 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | -0.013305 | 0.0 |
| w21 | 1 | -0.141651 | -2.715 |
| w22 | 4 | -0.118176 | -0.169 |
| w23 | 2 | -0.022797 | -1.941 |
| w24 | 2 | -0.057381 | 4.51 |
| w25 | 2 | 0.054999 | 2.765 |
| w26 | 3 | -0.132916 | -6.071 |
| w27 | 6 | 0.004566 | 3.536 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.039397 | -1.853 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.276619 | 3.52 |
| w32 | 2 | 0.046562 | 0.697 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.039967 | 1.6 |
| w23 | 1 | -0.066324 | -0.615 |
| w24 | 6 | -0.118304 | 4.948 |
| w25 | 0 | 0.065261 | 0.0 |
| w26 | 4 | -0.088514 | -2.204 |
| w27 | 4 | 0.047494 | 0.639 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.070387 | 0.0 |
| w30 | 0 | -0.027017 | 0.0 |
| w31 | 4 | 0.082005 | 1.632 |
| w32 | 0 | -0.064896 | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | -0.262051 | 0.0 |
| w3 | 2 | 0.025378 | 0.555 |
| w4 | 4 | 0.08482 | 4.407 |
| w5 | 2 | 0.108347 | 0.501 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.156886 | -3.076 |
| w8 | 0 | -0.060934 | 0.0 |
| w9 | 1 | 0.010636 | -4.722 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.066633 | -0.506 |
| w13 | 0 | 0.079912 | 0.0 |
| w14 | 2 | -0.11676 | 0.601 |
| w15 | 3 | -0.096454 | -5.992 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | -0.002577 | 0.0 |
| w18 | 5 | 0.008979 | 1.244 |
| w19 | 0 | -0.017748 | 0.0 |
| w20 | 2 | 0.019933 | 0.23 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.077486 | 0.0 |
| w24 | 5 | -0.184429 | -1.536 |
| w25 | 0 | -0.185213 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.004247 | -0.526 |
| w28 | 0 | 0.233788 | 0.0 |
| w29 | 0 | -0.050733 | 0.0 |
| w30 | 2 | 0.20203 | 1.988 |
| w31 | 2 | 0.121629 | -2.83 |
| w32 | 2 | 0.172583 | 4.443 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | 0.04952 | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.091536 | 0.0 |
| w14 | 4 | -0.082591 | 2.366 |
| w15 | 2 | 0.023804 | 0.347 |
| w16 | 0 | 0.055809 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | -0.040604 | 0.0 |
| w20 | 4 | 0.081169 | 1.072 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.025542 | 0.0 |
| w24 | 3 | 0.009171 | 9.162 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.036761 | -0.927 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.084932 | 0.288 |
| w30 | 2 | 0.265551 | 0.917 |
| w31 | 2 | 0.108564 | -0.413 |
| w32 | 5 | -0.108762 | -4.844 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.000687 | -1.333 |
| w16 | 2 | -0.007944 | 0.589 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.098291 | 2.499 |
| w19 | 1 | -0.027057 | -1.6 |
| w20 | 4 | -0.055786 | 6.088 |
| w21 | 2 | -0.07841 | -0.025 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.059617 | 0.507 |
| w24 | 2 | -0.025017 | -0.754 |
| w25 | 0 | -0.01128 | 0.0 |
| w26 | 2 | 0.036982 | 1.195 |
| w27 | 1 | -0.006948 | -1.924 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.034036 | 2.408 |
| w30 | 1 | 0.096542 | 0.289 |
| w31 | 2 | -0.039758 | -2.664 |
| w32 | 1 | -0.26438 | -3.105 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | 0.034711 | 0.119 |
| w19 | 2 | 0.120428 | -0.889 |
| w20 | 0 | -0.056656 | 0.0 |
| w21 | 0 | 0.024027 | 0.0 |
| w22 | 0 | 0.009718 | 0.0 |
| w23 | 2 | 0.041887 | -1.995 |
| w24 | 3 | -0.151645 | 7.977 |
| w25 | 1 | -0.020864 | 0.141 |
| w26 | 1 | -0.164507 | -3.983 |
| w27 | 2 | -0.084217 | 0.578 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.054558 | -1.433 |
| w30 | 2 | 0.143668 | 0.082 |
| w31 | 1 | -0.057664 | -0.625 |
| w32 | 0 | -0.213305 | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.153121 | 5.112 |
| w23 | 1 | -0.093744 | -0.708 |
| w24 | 5 | -0.208086 | -0.314 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.046412 | -0.026 |
| w27 | 1 | -0.126159 | -0.861 |
| w28 | 1 | -0.08968 | -1.22 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.070769 | -2.017 |
| w32 | 0 | 0.127196 | 0.0 |


## The regime (common/regime.md, A regime's measures)

28126 coin-days, 927 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 412 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 188 | 36.0 | 49.7 | 227 | 0.092 % |
| choppy | 21.3 % | 243 | 21.0 | 24.7 | 201 | 0.163 % |
| falling | 45.2 % | 209 | 61.0 | 60.9 | 494 | -0.008 % |
| unknown | 0.2 % | 3 | 21.0 | 21.3 | 5 | -0.245 % |

**Agitation**: false changes 27 of 371 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.5 % | 200 | 58.5 | 61.2 | 531 | -0.022 % |
| agitated | 29.8 % | 162 | 45.5 | 51.7 | 134 | 0.021 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 262 | 0.218 % |

**Regime**: false changes 57 of 665 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 98 | 19.0 | 27.9 | 79 | -0.112 % |
| rising agitated | 13.9 % | 99 | 31.0 | 39.5 | 58 | 0.121 % |
| choppy calm | 10.2 % | 133 | 19.0 | 21.6 | 127 | 0.180 % |
| choppy agitated | 5.4 % | 85 | 19.0 | 17.9 | 15 | -0.250 % |
| falling calm | 23.6 % | 156 | 30.0 | 42.5 | 325 | -0.079 % |
| falling agitated | 10.5 % | 85 | 32.0 | 34.7 | 61 | -0.008 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 262 | 0.218 % |
