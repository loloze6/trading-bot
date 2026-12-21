# Backtest of 133-02.c2_choppy-broad-rise-pulls-back_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-02.c2_choppy-broad-rise-pulls-back_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | 0.083631 | -0.074 |
| w8 | 4 | -0.021674 | 11.519 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.036247 | -5.002 |
| w11 | 1 | 0.045234 | 0.48 |
| w12 | 2 | -0.049922 | 0.736 |
| w13 | 5 | 0.136272 | -1.965 |
| w14 | 8 | 0.001101 | -11.643 |
| w15 | 18 | 0.029939 | -15.495 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.03504 | 8.728 |
| w18 | 26 | 0.179505 | 15.061 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.089038 | 19.548 |
| w22 | 7 | 0.095824 | -10.197 |
| w23 | 32 | -0.114351 | -20.501 |
| w24 | 7 | 0.138571 | 11.489 |
| w25 | 23 | -0.031142 | -12.735 |
| w26 | 4 | 0.000396 | -1.248 |
| w27 | 18 | 0.061579 | -8.628 |
| w28 | 5 | 0.018665 | 3.779 |
| w29 | 16 | 0.031437 | 0.523 |
| w30 | 13 | 0.084827 | 5.195 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.061239 | 8.225 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.047031 | -5.108 |
| w18 | 11 | 0.112765 | 15.519 |
| w19 | 3 | -0.021868 | 9.073 |
| w20 | 36 | 0.047205 | 19.017 |
| w21 | 3 | 0.146493 | -1.504 |
| w22 | 26 | 0.141973 | 6.342 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.010831 | -7.523 |
| w26 | 22 | -0.106493 | -38.666 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.04925 | 0.503 |
| w31 | 7 | 0.143595 | 3.284 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.027914 | -4.676 |
| w8 | 3 | 0.071705 | 14.105 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.062735 | 0.34 |
| w11 | 4 | -0.117767 | -17.056 |
| w12 | 4 | 0.039047 | 5.211 |
| w13 | 14 | -0.002297 | -23.164 |
| w14 | 8 | 0.094632 | -1.166 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | 0.028387 | -3.27 |
| w18 | 31 | 0.266073 | 57.108 |
| w19 | 16 | -0.054478 | 3.388 |
| w20 | 14 | 0.068474 | 9.226 |
| w21 | 4 | 0.046529 | 0.574 |
| w22 | 26 | -0.122524 | -25.73 |
| w23 | 24 | 0.073855 | 8.135 |
| w24 | 7 | 0.025401 | -17.077 |
| w25 | 11 | -0.037136 | -12.906 |
| w26 | 6 | 0.133506 | -7.616 |
| w27 | 29 | -0.031681 | -29.694 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.033163 | 8.169 |
| w30 | 16 | -0.066463 | -28.263 |
| w31 | 11 | 0.073334 | 0.061 |
| w32 | 24 | 0.047799 | 8.346 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.034672 | -15.424 |
| w23 | 20 | -0.021802 | -9.021 |
| w24 | 12 | 0.056065 | -20.738 |
| w25 | 9 | 0.015506 | 10.04 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.022232 | -4.263 |
| w28 | 4 | 0.283875 | 11.674 |
| w29 | 13 | 0.045696 | -3.322 |
| w30 | 5 | 0.097875 | 6.087 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.155193 | -15.726 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | 0.104274 | -4.814 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.04243 | -49.737 |
| w23 | 13 | 0.04548 | 11.941 |
| w24 | 7 | 0.002951 | -17.26 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.021714 | 6.898 |
| w27 | 13 | -0.114038 | -24.855 |
| w28 | 7 | 0.061516 | 10.652 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.026049 | 8.428 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 16 | 0.052721 | -31.185 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.075769 | -11.531 |
| w18 | 14 | -0.00669 | 13.027 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.296379 | -37.694 |
| w22 | 31 | -0.030088 | -23.923 |
| w23 | 11 | 0.085255 | 11.021 |
| w24 | 10 | 0.11649 | -3.75 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.089072 | 21.36 |
| w27 | 6 | 0.020376 | 3.168 |
| w28 | 4 | 0.206428 | 15.162 |
| w29 | 10 | 0.128712 | 6.324 |
| w30 | 5 | 0.096633 | 8.016 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.01895 | 5.645 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.029463 | 21.501 |
| w22 | 11 | -0.045172 | -54.41 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.090586 | -4.05 |
| w25 | 3 | 0.00606 | -3.79 |
| w26 | 2 | -0.019038 | 3.453 |
| w27 | 14 | 0.005476 | -10.908 |
| w28 | 13 | -0.082094 | 7.157 |
| w29 | 13 | 0.091558 | -0.242 |
| w30 | 7 | 0.0319 | 5.094 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.190075 | -32.977 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.199993 | -6.003 |
| w23 | 3 | 0.045225 | 2.13 |
| w24 | 8 | -0.012261 | -38.962 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.009716 | 4.535 |
| w27 | 9 | -0.026137 | -20.167 |
| w28 | 4 | 0.02048 | 2.527 |
| w29 | 15 | 0.111206 | 6.037 |
| w30 | 3 | 0.093711 | 12.337 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.020753 | -8.775 |
| w18 | 12 | 0.152873 | 9.612 |
| w19 | 9 | 0.001435 | 12.499 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.163044 | 1.111 |
| w23 | 16 | 0.041228 | 4.53 |
| w24 | 21 | -0.022958 | -6.882 |
| w25 | 16 | -0.008566 | -20.229 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.338203 | -51.014 |
| w28 | 17 | 0.068962 | 5.349 |
| w29 | 16 | 0.036296 | -3.696 |
| w30 | 7 | 0.042347 | 2.627 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.276629 | -38.791 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | 0.125227 | 23.645 |
| w19 | 4 | 0.050777 | 6.803 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.044438 | 22.038 |
| w22 | 26 | 0.027308 | -10.975 |
| w23 | 26 | -0.035974 | 11.632 |
| w24 | 18 | -0.112291 | -31.885 |
| w25 | 2 | 0.00635 | -3.841 |
| w26 | 15 | 0.091752 | -6.515 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.176449 | 7.649 |
| w29 | 20 | 0.062362 | -9.763 |
| w30 | 5 | 0.073857 | 11.577 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.316907 | -27.819 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | 0.085532 | 5.376 |
| w24 | 8 | 0.104547 | -3.402 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.028842 | -8.403 |
| w27 | 14 | 0.063641 | -16.192 |
| w28 | 11 | -0.025056 | 13.071 |
| w29 | 11 | 0.181124 | 14.781 |
| w30 | 18 | 0.056478 | 13.015 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.084624 | -31.746 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | -0.117105 | 4.885 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.021266 | 3.254 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | -0.008904 | 4.216 |
| w13 | 8 | 0.057587 | -13.46 |
| w14 | 9 | -0.023015 | -2.741 |
| w15 | 21 | 0.092376 | -4.494 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.055532 | 15.61 |
| w18 | 14 | 0.167007 | 46.164 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | 0.002237 | -21.208 |
| w23 | 18 | -0.245903 | -40.599 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.041947 | -12.656 |
| w26 | 15 | -0.063733 | -2.644 |
| w27 | 11 | -0.020197 | -12.474 |
| w28 | 8 | 0.020571 | 8.866 |
| w29 | 14 | 0.03581 | -8.873 |
| w30 | 14 | 0.037251 | -7.85 |
| w31 | 8 | -0.019869 | -4.551 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25689 coin-days, 4222 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 392 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.8 % | 174 | 35.0 | 46.9 | 117 | -0.195 % |
| choppy | 23.9 % | 236 | 23.0 | 26.1 | 3955 | -0.112 % |
| falling | 44.3 % | 193 | 58.0 | 58.9 | 150 | -0.019 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 356 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.3 % | 185 | 64.0 | 61.5 | 2123 | -0.190 % |
| agitated | 29.6 % | 157 | 40.0 | 48.4 | 933 | 0.039 % |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 1166 | -0.087 % |

**Regime**: false changes 58 of 644 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.9 % | 101 | 18.0 | 25.1 | 60 | -0.233 % |
| rising agitated | 13.3 % | 90 | 28.0 | 37.8 | 24 | -0.312 % |
| choppy calm | 11.7 % | 140 | 19.0 | 21.5 | 2008 | -0.193 % |
| choppy agitated | 5.6 % | 80 | 18.0 | 17.9 | 852 | 0.046 % |
| falling calm | 22.7 % | 134 | 29.5 | 43.5 | 55 | -0.001 % |
| falling agitated | 10.7 % | 85 | 29.0 | 32.4 | 57 | 0.086 % |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 1166 | -0.087 % |
