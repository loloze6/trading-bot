# Backtest of 114-02.b2.b1_month-start-volume-lift-wider_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02.b2.b1_month-start-volume-lift-wider_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | 0.130778 | 0.0 |
| w9 | 2 | 0.057959 | 0.182 |
| w10 | 2 | -0.052436 | 0.076 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.022728 | -0.103 |
| w13 | 0 | -0.096091 | 0.0 |
| w14 | 1 | -0.305637 | -3.322 |
| w15 | 2 | 0.011984 | -0.395 |
| w16 | 0 | -0.032759 | 0.0 |
| w17 | 0 | -0.001855 | 0.0 |
| w18 | 2 | 0.041642 | 0.279 |
| w19 | 1 | -0.048395 | -1.738 |
| w20 | 2 | 0.0125 | 1.217 |
| w21 | 0 | 0.044898 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.031469 | 0.0 |
| w24 | 2 | 0.044265 | -0.969 |
| w25 | 3 | 0.569391 | 11.652 |
| w26 | 1 | -0.17708 | -4.415 |
| w27 | 0 | -0.018553 | 0.0 |
| w28 | 2 | 0.153859 | 0.771 |
| w29 | 0 | 0.042778 | 0.0 |
| w30 | 4 | 0.082448 | 1.978 |
| w31 | 0 | -0.024862 | 0.0 |
| w32 | 1 | -0.171232 | -6.678 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | 0.003517 | 0.0 |
| w14 | 2 | -0.025474 | 1.099 |
| w15 | 0 | None | 0.0 |
| w16 | 1 | -0.111211 | 0.484 |
| w17 | 2 | 0.004612 | 0.239 |
| w18 | 1 | -0.062659 | -0.729 |
| w19 | 4 | 0.018411 | 1.934 |
| w20 | 2 | -0.032915 | 0.642 |
| w21 | 1 | -0.012952 | 0.166 |
| w22 | 2 | -0.088668 | -0.46 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.124688 | -2.539 |
| w25 | 0 | 0.112704 | 0.0 |
| w26 | 2 | -0.017262 | -0.069 |
| w27 | 1 | 0.034911 | 0.63 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.030667 | 0.0 |
| w30 | 0 | 0.137906 | 0.0 |
| w31 | 4 | 0.122 | 1.717 |
| w32 | 0 | 0.123091 | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 1 | -0.154977 | -2.218 |
| w7 | 0 | -0.024613 | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 3 | -0.009106 | 1.718 |
| w10 | 2 | 0.343085 | 2.0 |
| w11 | 2 | -0.055654 | 0.487 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 1 | -0.151267 | -1.077 |
| w15 | 1 | -0.055712 | 0.296 |
| w16 | 2 | 0.068493 | -0.288 |
| w17 | 0 | -0.034944 | 0.0 |
| w18 | 2 | -0.037199 | 0.554 |
| w19 | 2 | -0.083787 | -1.724 |
| w20 | 0 | -0.098493 | 0.0 |
| w21 | 4 | -0.044996 | 0.222 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.007597 | 0.751 |
| w24 | 1 | -0.110011 | 0.482 |
| w25 | 0 | -0.002297 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.05313 | 0.638 |
| w28 | 2 | 0.094241 | 0.079 |
| w29 | 2 | 0.120465 | 1.107 |
| w30 | 2 | 0.11474 | 0.848 |
| w31 | 0 | 0.08651 | 0.0 |
| w32 | 2 | -0.13468 | 1.746 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.050279 | 1.175 |
| w19 | 0 | -0.027267 | 0.0 |
| w20 | 2 | 0.047832 | 1.846 |
| w21 | 0 | 0.070096 | 0.0 |
| w22 | 1 | -0.103329 | -1.005 |
| w23 | 3 | -0.107148 | 0.257 |
| w24 | 2 | -0.052509 | 1.92 |
| w25 | 0 | 0.092133 | 0.0 |
| w26 | 2 | 0.024926 | -1.473 |
| w27 | 2 | 0.107149 | 9.25 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.008656 | 0.588 |
| w31 | 2 | 0.078825 | -0.207 |
| w32 | 0 | 0.01791 | 0.0 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.030819 | 3.622 |
| w18 | 0 | -0.009887 | 0.0 |
| w19 | 1 | -0.091117 | -0.21 |
| w20 | 2 | -0.078968 | -0.955 |
| w21 | 0 | -0.031796 | 0.0 |
| w22 | 1 | -0.061357 | -0.345 |
| w23 | 2 | 0.016131 | 3.07 |
| w24 | 3 | 0.002477 | -0.659 |
| w25 | 1 | -0.106475 | -1.249 |
| w26 | 1 | -0.143515 | -2.361 |
| w27 | 2 | 0.021593 | 0.509 |
| w28 | 2 | -0.083215 | -0.803 |
| w29 | 0 | 0.024247 | 0.0 |
| w30 | 4 | -0.021378 | -0.527 |
| w31 | 2 | -0.035992 | -0.049 |
| w32 | 1 | -0.20652 | -1.189 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.180588 | 11.051 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | -0.013305 | 0.0 |
| w21 | 1 | -0.141651 | -1.581 |
| w22 | 3 | -0.118176 | 2.74 |
| w23 | 1 | -0.022797 | 0.158 |
| w24 | 1 | -0.057381 | 0.076 |
| w25 | 2 | 0.054999 | 6.417 |
| w26 | 3 | -0.132916 | -4.736 |
| w27 | 5 | 0.004566 | 1.054 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.039397 | -1.073 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.276619 | 5.141 |
| w32 | 1 | 0.046562 | 0.258 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.039967 | 2.125 |
| w23 | 1 | -0.066324 | -0.91 |
| w24 | 4 | -0.118304 | 1.315 |
| w25 | 0 | 0.065261 | 0.0 |
| w26 | 4 | -0.088514 | -3.355 |
| w27 | 3 | 0.047494 | 0.694 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.070387 | 0.0 |
| w30 | 0 | -0.027017 | 0.0 |
| w31 | 4 | 0.082005 | 1.586 |
| w32 | 0 | -0.064896 | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | -0.262051 | 0.0 |
| w3 | 2 | 0.025378 | 1.142 |
| w4 | 4 | 0.08482 | 4.719 |
| w5 | 2 | 0.108347 | 0.575 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.156886 | -2.553 |
| w8 | 0 | -0.060934 | 0.0 |
| w9 | 1 | 0.010636 | -0.737 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.066633 | -0.056 |
| w13 | 0 | 0.079912 | 0.0 |
| w14 | 1 | -0.11676 | 0.173 |
| w15 | 3 | -0.096454 | -5.658 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | -0.002577 | 0.0 |
| w18 | 5 | 0.008979 | -0.747 |
| w19 | 0 | -0.017748 | 0.0 |
| w20 | 2 | 0.019933 | -0.075 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.077486 | 0.0 |
| w24 | 4 | -0.184429 | -2.72 |
| w25 | 0 | -0.185213 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.004247 | 0.728 |
| w28 | 0 | 0.233788 | 0.0 |
| w29 | 0 | -0.050733 | 0.0 |
| w30 | 2 | 0.20203 | 2.731 |
| w31 | 2 | 0.121629 | -1.715 |
| w32 | 2 | 0.172583 | 3.986 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | 0.04952 | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.091536 | 0.0 |
| w14 | 3 | -0.082591 | 1.911 |
| w15 | 2 | 0.023804 | -0.896 |
| w16 | 0 | 0.055809 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | -0.040604 | 0.0 |
| w20 | 3 | 0.081169 | 1.794 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.025542 | 0.0 |
| w24 | 3 | 0.009171 | 2.032 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.036761 | -0.758 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.084932 | 0.229 |
| w30 | 2 | 0.265551 | 1.643 |
| w31 | 2 | 0.108564 | 0.026 |
| w32 | 5 | -0.108762 | -1.385 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.000687 | 0.729 |
| w16 | 2 | -0.007944 | 0.046 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.098291 | 1.934 |
| w19 | 1 | -0.027057 | -1.891 |
| w20 | 4 | -0.055786 | 6.15 |
| w21 | 1 | -0.07841 | 0.539 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.059617 | 0.237 |
| w24 | 2 | -0.025017 | -0.711 |
| w25 | 0 | -0.01128 | 0.0 |
| w26 | 2 | 0.036982 | -0.376 |
| w27 | 1 | -0.006948 | -1.436 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.034036 | 1.647 |
| w30 | 1 | 0.096542 | 0.289 |
| w31 | 2 | -0.039758 | -0.473 |
| w32 | 1 | -0.26438 | -1.823 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | 0.034711 | 0.063 |
| w19 | 2 | 0.120428 | 0.114 |
| w20 | 0 | -0.056656 | 0.0 |
| w21 | 0 | 0.024027 | 0.0 |
| w22 | 0 | 0.009718 | 0.0 |
| w23 | 2 | 0.041887 | -0.613 |
| w24 | 3 | -0.151645 | -1.348 |
| w25 | 1 | -0.020864 | -0.901 |
| w26 | 1 | -0.164507 | -3.333 |
| w27 | 1 | -0.084217 | -0.024 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.054558 | -1.414 |
| w30 | 2 | 0.143668 | 0.597 |
| w31 | 1 | -0.057664 | -0.216 |
| w32 | 0 | -0.213305 | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.153121 | 3.528 |
| w23 | 1 | -0.093744 | -0.626 |
| w24 | 5 | -0.208086 | -0.086 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.046412 | 0.954 |
| w27 | 1 | -0.126159 | -1.235 |
| w28 | 1 | -0.08968 | -1.094 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.070769 | 0.91 |
| w32 | 0 | 0.127196 | 0.0 |


## The regime (common/regime.md, A regime's measures)

28126 coin-days, 557 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 412 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 188 | 36.0 | 49.7 | 136 | 0.101 % |
| choppy | 21.3 % | 243 | 21.0 | 24.7 | 120 | 0.117 % |
| falling | 45.2 % | 209 | 61.0 | 60.9 | 298 | 0.059 % |
| unknown | 0.2 % | 3 | 21.0 | 21.3 | 3 | 0.267 % |

**Agitation**: false changes 27 of 371 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.5 % | 200 | 58.5 | 61.2 | 320 | 0.005 % |
| agitated | 29.8 % | 162 | 45.5 | 51.7 | 81 | 0.117 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 156 | 0.224 % |

**Regime**: false changes 57 of 665 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 98 | 19.0 | 27.9 | 49 | -0.237 % |
| rising agitated | 13.9 % | 99 | 31.0 | 39.5 | 35 | 0.285 % |
| choppy calm | 10.2 % | 133 | 19.0 | 21.6 | 73 | 0.073 % |
| choppy agitated | 5.4 % | 85 | 19.0 | 17.9 | 9 | -0.225 % |
| falling calm | 23.6 % | 156 | 30.0 | 42.5 | 198 | 0.040 % |
| falling agitated | 10.5 % | 85 | 32.0 | 34.7 | 37 | 0.040 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 156 | 0.224 % |
