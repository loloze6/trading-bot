# Backtest of 133-02.c1_calm-broad-fall-continues_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-02.c1_calm-broad-fall-continues_1d.md`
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
| w7 | 2 | -0.050823 | -1.361 |
| w8 | 32 | 0.07049 | 33.922 |
| w9 | 19 | 0.073381 | 39.225 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 27 | 0.015931 | 26.284 |
| w13 | 13 | -0.004843 | -30.408 |
| w14 | 14 | 0.007693 | -15.85 |
| w15 | 1 | 0.312569 | 13.644 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 38 | -0.058363 | -19.688 |
| w19 | 35 | 0.210928 | 27.976 |
| w20 | 7 | 0.09545 | 30.93 |
| w21 | 34 | -0.110572 | -41.647 |
| w22 | 23 | 0.01387 | -8.098 |
| w23 | 25 | -0.037923 | -16.599 |
| w24 | 19 | -0.070574 | -20.73 |
| w25 | 21 | -0.155045 | -34.808 |
| w26 | 10 | 0.189848 | 14.351 |
| w27 | 8 | 0.012809 | -6.022 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.118199 | -18.879 |
| w30 | 12 | -0.032142 | 19.009 |
| w31 | 30 | -0.184766 | -18.827 |
| w32 | 50 | -0.007319 | -16.494 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 32 | -0.079803 | -21.478 |
| w19 | 36 | 0.194943 | 12.081 |
| w20 | 6 | -0.085769 | 1.93 |
| w21 | 41 | -0.055634 | -14.159 |
| w22 | 19 | -0.064514 | -22.996 |
| w23 | 27 | -0.001667 | -6.281 |
| w24 | 27 | -0.090839 | -32.12 |
| w25 | 13 | 0.04673 | 18.059 |
| w26 | 12 | 0.078865 | -11.744 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.085153 | -30.258 |
| w30 | 41 | -0.026399 | -0.113 |
| w31 | 27 | 0.035634 | -11.07 |
| w32 | 30 | 0.031397 | -11.424 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 22 | 0.071165 | 17.732 |
| w9 | 21 | 0.054803 | 45.191 |
| w10 | 8 | 0.075845 | -4.023 |
| w11 | 18 | -0.016907 | -20.348 |
| w12 | 21 | -0.021555 | 16.344 |
| w13 | 10 | 0.028146 | -21.589 |
| w14 | 17 | -0.248876 | -24.775 |
| w15 | 9 | 0.088398 | -6.745 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | -0.152868 | -11.182 |
| w19 | 23 | 0.142303 | 18.236 |
| w20 | 2 | 0.03308 | -2.026 |
| w21 | 36 | 0.032978 | -14.644 |
| w22 | 37 | -0.214608 | -19.216 |
| w23 | 43 | 0.011384 | 14.925 |
| w24 | 30 | -0.088313 | -36.699 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.006938 | -33.049 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.034012 | -23.003 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.308758 | 18.903 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 32 | -0.062995 | -38.157 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.056859 | -31.555 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | 0.024648 | -8.667 |
| w30 | 15 | 0.018067 | 7.673 |
| w31 | 38 | -0.069245 | -10.614 |
| w32 | 34 | 0.114217 | 3.595 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.077396 | 30.637 |
| w21 | 39 | 0.054647 | 17.742 |
| w22 | 4 | -0.02227 | -7.202 |
| w23 | 37 | 0.037459 | 1.842 |
| w24 | 24 | -0.058293 | -26.718 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.093447 | 17.784 |
| w27 | 20 | 0.013858 | -35.358 |
| w28 | 2 | -0.117405 | -7.674 |
| w29 | 22 | -0.102261 | -20.116 |
| w30 | 54 | -0.08658 | 9.88 |
| w31 | 31 | -0.031628 | -2.15 |
| w32 | 40 | 0.086712 | 6.796 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | -0.02043 | 5.156 |
| w18 | 32 | -0.139897 | 7.216 |
| w19 | 38 | 0.026057 | 6.11 |
| w20 | 6 | 0.222213 | 27.763 |
| w21 | 12 | -0.011286 | -5.9 |
| w22 | 18 | 0.032571 | 9.694 |
| w23 | 44 | 0.095704 | 11.944 |
| w24 | 37 | -0.089306 | -35.183 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.000772 | -7.232 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | -0.089476 | -14.264 |
| w30 | 30 | 0.015929 | 16.574 |
| w31 | 33 | -0.064114 | 4.975 |
| w32 | 45 | 0.024519 | -7.544 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.050992 | -39.123 |
| w23 | 35 | 0.030518 | 10.493 |
| w24 | 25 | -0.036588 | -31.585 |
| w25 | 2 | -0.068822 | -11.222 |
| w26 | 5 | 0.043407 | 1.065 |
| w27 | 23 | 0.051332 | -15.072 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.129712 | -19.373 |
| w30 | 14 | 0.039524 | 16.196 |
| w31 | 29 | -0.023938 | -19.909 |
| w32 | 12 | -0.083407 | -25.502 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 52 | -0.014659 | 39.231 |
| w24 | 20 | 0.076694 | -35.651 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.085215 | 13.191 |
| w27 | 25 | -0.042077 | -43.81 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.14505 | -27.843 |
| w30 | 13 | 0.030059 | -6.922 |
| w31 | 35 | -0.150048 | -7.555 |
| w32 | 46 | 0.019883 | -10.35 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 14 | 0.201741 | 24.998 |
| w21 | 21 | 0.036856 | 16.489 |
| w22 | 21 | -0.074305 | -11.911 |
| w23 | 49 | -0.058781 | 21.739 |
| w24 | 28 | -0.016123 | -28.404 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.011759 | -29.528 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | -0.155116 | -5.264 |
| w30 | 22 | 0.162477 | 23.419 |
| w31 | 38 | -0.054022 | 12.015 |
| w32 | 37 | 0.118827 | 0.995 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 29 | 0.049826 | 33.365 |
| w22 | 31 | 0.002023 | -4.221 |
| w23 | 47 | 0.014315 | 7.13 |
| w24 | 23 | -0.140883 | -55.375 |
| w25 | 2 | -0.394295 | -24.203 |
| w26 | 1 | 0.037534 | 3.465 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.020041 | -16.544 |
| w30 | 44 | -0.115536 | 30.287 |
| w31 | 21 | -0.044061 | -9.183 |
| w32 | 31 | -0.053634 | -40.91 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.138537 | 22.867 |
| w27 | 32 | 0.127006 | -5.881 |
| w28 | 1 | 0.079361 | 5.075 |
| w29 | 14 | -0.041335 | 2.096 |
| w30 | 25 | -0.055667 | -35.513 |
| w31 | 14 | -0.154986 | -19.24 |
| w32 | 8 | 0.003772 | -30.965 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | 0.085131 | 0.585 |
| w11 | 17 | -0.092397 | -26.412 |
| w12 | 29 | -0.034387 | 6.315 |
| w13 | 8 | -0.116787 | -49.586 |
| w14 | 14 | 0.000312 | -6.296 |
| w15 | 14 | 0.096573 | 10.222 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 34 | -0.041919 | 2.774 |
| w19 | 37 | 0.122575 | 28.96 |
| w20 | 6 | 0.14429 | 25.255 |
| w21 | 9 | -0.055525 | 8.404 |
| w22 | 28 | 0.015989 | 2.874 |
| w23 | 20 | 0.014265 | 2.355 |
| w24 | 9 | -0.023571 | -5.791 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.125611 | 6.413 |
| w27 | 11 | -0.045869 | -24.805 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.099543 | -34.803 |
| w30 | 32 | 0.054422 | 7.267 |
| w31 | 1 | 0.044501 | 5.343 |
| w32 | 11 | 0.141284 | 43.384 |


## The regime (common/regime.md, A regime's measures)

22894 coin-days, 7211 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 44 of 348 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.9 % | 156 | 35.0 | 46.8 | 1476 | 0.133 % |
| choppy | 24.1 % | 211 | 23.0 | 26.2 | 1785 | -0.261 % |
| falling | 44.0 % | 169 | 60.0 | 59.6 | 3950 | -0.041 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 338 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.7 % | 179 | 64.0 | 62.3 | 7087 | -0.056 % |
| agitated | 32.6 % | 150 | 40.0 | 49.7 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 124 | -0.287 % |

**Regime**: false changes 55 of 618 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 98 | 18.0 | 25.4 | 1448 | 0.141 % |
| rising agitated | 14.7 % | 88 | 29.0 | 38.3 | 0 | - |
| choppy calm | 12.9 % | 138 | 19.0 | 21.4 | 1736 | -0.253 % |
| choppy agitated | 6.0 % | 75 | 19.0 | 18.3 | 0 | - |
| falling calm | 24.9 % | 129 | 30.0 | 44.2 | 3903 | -0.042 % |
| falling agitated | 11.9 % | 81 | 31.0 | 33.5 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 124 | -0.287 % |
