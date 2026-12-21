# Backtest of 133-01_large-trade-move-continues_1d

- Plan: `../../../../03_test_plan/n1217_tradesize_run/plans/133-01_large-trade-move-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | 0.032128 | 13.398 |
| w8 | 1 | 0.17427 | -0.304 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.039645 | 3.17 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.029685 | -26.414 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.102766 | -12.499 |
| w19 | 4 | 0.296276 | 4.169 |
| w20 | 4 | -0.113026 | 0.016 |
| w21 | 6 | 0.049239 | -30.731 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.034847 | -8.129 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.025078 | 1.518 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.247959 | 6.469 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.031539 | -1.347 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.054006 | -7.193 |
| w21 | 4 | -0.178016 | -7.153 |
| w22 | 4 | 0.046637 | 44.851 |
| w23 | 7 | -0.03391 | 5.646 |
| w24 | 4 | 0.049677 | -4.568 |
| w25 | 2 | 0.026033 | 2.809 |
| w26 | 1 | 0.084651 | 25.053 |
| w27 | 3 | -0.015708 | 45.487 |
| w28 | 2 | -0.086981 | -10.757 |
| w29 | 2 | -0.02213 | 6.05 |
| w30 | 5 | 0.014188 | -3.936 |
| w31 | 5 | 0.027866 | 1.08 |
| w32 | 2 | -0.081514 | 11.701 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 4 | -0.083802 | 10.489 |
| w6 | 3 | 0.090853 | -9.664 |
| w7 | 4 | -0.024246 | 1.457 |
| w8 | 7 | -0.035154 | 0.599 |
| w9 | 6 | -0.125383 | -22.605 |
| w10 | 3 | -0.046443 | -5.994 |
| w11 | 2 | -0.005849 | -1.021 |
| w12 | 5 | 0.166253 | -6.276 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.162156 | -13.499 |
| w15 | 1 | -0.002484 | 4.309 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.003519 | 0.653 |
| w18 | 11 | 0.160279 | -14.944 |
| w19 | 6 | 0.1234 | 12.224 |
| w20 | 8 | -0.023876 | -25.415 |
| w21 | 10 | 0.115703 | -2.556 |
| w22 | 5 | -0.039626 | -21.523 |
| w23 | 5 | 0.095771 | 16.816 |
| w24 | 6 | 0.09713 | 2.778 |
| w25 | 6 | 0.081458 | -14.482 |
| w26 | 2 | -0.004093 | 0.927 |
| w27 | 1 | -0.039347 | -10.923 |
| w28 | 2 | 0.038657 | 0.882 |
| w29 | 3 | -0.0256 | -18.65 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 14 | -0.081788 | -20.529 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.005806 | 3.021 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.013731 | -5.166 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.085064 | -6.717 |
| w29 | 2 | -0.117723 | -2.163 |
| w30 | 1 | -0.047333 | -7.109 |
| w31 | 4 | 0.042985 | -2.274 |
| w32 | 2 | -0.064339 | 2.678 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | -0.183835 | -24.709 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | -0.004826 | -0.241 |
| w21 | 9 | 0.018558 | -40.961 |
| w22 | 2 | -0.004457 | 0.391 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.010545 | -11.389 |
| w25 | 5 | 0.050208 | 1.069 |
| w26 | 2 | 0.030904 | 9.888 |
| w27 | 2 | -0.041864 | 7.718 |
| w28 | 6 | -0.051044 | -6.55 |
| w29 | 4 | -0.052472 | -12.526 |
| w30 | 5 | -0.003711 | 20.739 |
| w31 | 6 | -0.075561 | -5.306 |
| w32 | 1 | 0.431331 | 28.682 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.011385 | 177.101 |
| w15 | 2 | -0.05119 | -5.683 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.004622 | -0.753 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.041476 | -74.402 |
| w22 | 2 | 0.002315 | -0.835 |
| w23 | 3 | -0.086248 | 6.392 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.011298 | -3.418 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.041575 | -5.638 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.02559 | 6.292 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.018798 | 13.077 |
| w20 | 11 | -0.12226 | -32.971 |
| w21 | 4 | 0.09294 | -5.242 |
| w22 | 5 | 0.026809 | 1.164 |
| w23 | 4 | 0.072299 | 32.339 |
| w24 | 3 | -0.062415 | 7.334 |
| w25 | 2 | -0.046762 | 11.441 |
| w26 | 2 | 0.076093 | 10.539 |
| w27 | 1 | 0.0231 | 0.355 |
| w28 | 2 | -0.034448 | -1.896 |
| w29 | 2 | -0.025956 | 15.106 |
| w30 | 3 | 0.036287 | 12.105 |
| w31 | 9 | -0.042752 | -4.746 |
| w32 | 3 | 0.13539 | 14.961 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | -0.061388 | -14.369 |
| w21 | 3 | 0.005628 | -0.627 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.029962 | 1.718 |
| w24 | 6 | 0.012792 | -23.02 |
| w25 | 2 | -0.074195 | -9.126 |
| w26 | 2 | 0.099559 | 12.53 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.05121 | -6.633 |
| w30 | 1 | 0.056639 | 1.931 |
| w31 | 4 | -0.047004 | -6.347 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | 0.415826 | 12.297 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.024696 | -11.719 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.001787 | -12.57 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.001943 | 5.424 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.053528 | -25.373 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.072661 | -4.849 |
| w20 | 4 | 0.044627 | -10.324 |
| w21 | 4 | -0.014729 | -8.747 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.055037 | 10.125 |
| w24 | 6 | -0.015441 | -25.253 |
| w25 | 6 | -0.102191 | -5.217 |
| w26 | 10 | 0.026802 | -2.382 |
| w27 | 31 | 0.056203 | -32.389 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.301904 | 6.44 |
| w32 | 3 | -0.081461 | -24.338 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.009867 | -0.965 |
| w23 | 8 | -0.062967 | -2.822 |
| w24 | 1 | 0.030432 | 21.137 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.042804 | -8.774 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.094992 | -11.644 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.019542 | -9.984 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.294591 | -9.792 |
| w18 | 6 | 0.068043 | 10.407 |
| w19 | 4 | -0.059233 | -9.5 |
| w20 | 5 | 0.048554 | 61.57 |
| w21 | 7 | -0.026846 | -5.246 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.097192 | -3.776 |
| w25 | 2 | -0.04592 | -7.186 |
| w26 | 2 | 0.092776 | 3.028 |
| w27 | 5 | -0.057431 | -30.291 |
| w28 | 3 | 0.035221 | 1.707 |
| w29 | 2 | -0.114272 | -10.125 |
| w30 | 8 | 0.047571 | -26.667 |
| w31 | 3 | 0.011351 | -23.453 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

26662 coin-days, 1475 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 411 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 26.9 % | 180 | 29.0 | 39.8 | 175 | 0.263 % |
| choppy | 22.7 % | 238 | 22.0 | 25.4 | 260 | -0.669 % |
| falling | 47.3 % | 200 | 61.0 | 63.1 | 971 | -0.211 % |
| unknown | 3.2 % | 12 | 84.0 | 70.7 | 69 | 0.972 % |

**Agitation**: false changes 24 of 339 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 42.5 % | 188 | 54.5 | 60.3 | 688 | -0.397 % |
| agitated | 27.2 % | 145 | 41.0 | 50.0 | 388 | -0.245 % |
| unknown | 30.3 % | 225 | 19.0 | 35.9 | 399 | 0.258 % |

**Regime**: false changes 56 of 610 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.5 % | 82 | 18.0 | 24.4 | 68 | -0.070 % |
| rising agitated | 11.1 % | 90 | 26.0 | 33.0 | 65 | 0.181 % |
| choppy calm | 9.7 % | 121 | 19.0 | 21.5 | 122 | -0.807 % |
| choppy agitated | 6.1 % | 86 | 19.0 | 19.0 | 79 | -0.882 % |
| falling calm | 25.3 % | 146 | 31.0 | 46.2 | 498 | -0.342 % |
| falling agitated | 9.9 % | 79 | 31.0 | 33.5 | 244 | -0.153 % |
| unknown | 30.3 % | 225 | 19.0 | 35.9 | 399 | 0.258 % |
