# Backtest of 114-03_sharp-break-young-rebound_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-03_sharp-break-young-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | 0.038452 | 5.463 |
| w8 | 10 | 0.031401 | 2.532 |
| w9 | 12 | -0.018358 | 41.811 |
| w10 | 7 | 0.030241 | -13.664 |
| w11 | 0 | None | 0.0 |
| w12 | 6 | 0.042555 | 7.976 |
| w13 | 8 | -0.072656 | -8.312 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.044142 | -5.344 |
| w18 | 0 | None | 0.0 |
| w19 | 15 | -0.004158 | 9.822 |
| w20 | 12 | 0.040409 | 26.822 |
| w21 | 10 | 0.102701 | 8.75 |
| w22 | 3 | -0.134166 | -12.134 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.024298 | -3.014 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.01476 | 0.0 |
| w28 | 2 | -0.167539 | -1.508 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.159241 | 4.078 |
| w31 | 12 | -0.056504 | 4.283 |
| w32 | 10 | -0.020269 | -4.432 |

- DOTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | 0.06525 | 3.537 |
| w22 | 6 | -0.158591 | 5.882 |
| w23 | 9 | 0.054092 | 1.661 |
| w24 | 10 | 0.048781 | -17.208 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.145882 | 4.688 |
| w27 | 14 | 0.027944 | -40.524 |
| w28 | 6 | 0.090132 | 1.14 |
| w29 | 6 | -0.055308 | -4.764 |
| w30 | 5 | 0.147216 | -2.206 |
| w31 | 9 | 0.14984 | 14.376 |
| w32 | 8 | -0.037647 | 5.47 |

- ZECUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 16 | -0.013918 | 25.487 |
| w10 | 9 | 0.067744 | -10.128 |
| w11 | 5 | -0.00054 | -13.021 |
| w12 | 11 | 0.140894 | 16.206 |
| w13 | 3 | -0.213202 | -29.961 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.122326 | -8.196 |
| w18 | 5 | -0.073724 | -2.604 |
| w19 | 10 | -0.10289 | -9.515 |
| w20 | 8 | 0.024122 | 10.067 |
| w21 | 17 | 0.154027 | 19.344 |
| w22 | 12 | 0.023022 | 5.932 |
| w23 | 10 | 0.107519 | 14.464 |
| w24 | 4 | -0.018045 | -4.927 |
| w25 | 5 | -0.059024 | -10.453 |
| w26 | 8 | -0.089089 | 21.253 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | -0.018824 | -4.294 |
| w29 | 7 | -0.122774 | -15.539 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.214561 | -3.284 |
| w32 | 0 | None | 0.0 |

- INJUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | 0.218867 | 13.917 |
| w27 | 8 | 0.033134 | -14.54 |
| w28 | 6 | -0.009537 | -10.514 |
| w29 | 6 | -0.014493 | -4.767 |
| w30 | 3 | 0.05644 | -4.918 |
| w31 | 13 | 0.05298 | 6.012 |
| w32 | 2 | -0.124383 | -20.661 |

- GRTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.068787 | -6.083 |
| w23 | 4 | 0.058608 | -4.049 |
| w24 | 12 | 0.01348 | -26.566 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.078237 | 5.583 |
| w27 | 10 | -0.008731 | -19.572 |
| w28 | 12 | -0.038253 | -11.529 |
| w29 | 12 | 0.058587 | 3.967 |
| w30 | 12 | 0.021831 | -5.623 |
| w31 | 13 | 0.168785 | 13.111 |
| w32 | 12 | -0.016672 | 7.835 |

- DOGEUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 13 | 0.040464 | 3.464 |
| w20 | 9 | 0.050667 | 18.81 |
| w21 | 5 | -0.041533 | -7.061 |
| w22 | 2 | 0.062369 | 2.992 |
| w23 | 7 | -0.128832 | -12.99 |
| w24 | 7 | -0.038093 | -23.547 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.104377 | 10.443 |
| w27 | 4 | 0.056471 | -3.628 |
| w28 | 6 | -0.015401 | -1.142 |
| w29 | 11 | -0.064918 | -12.171 |
| w30 | 7 | 0.080943 | -4.626 |
| w31 | 14 | 0.093548 | 4.8 |
| w32 | 13 | -0.084871 | 1.57 |

- ADAUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.150436 | 5.251 |
| w19 | 11 | -0.008129 | 4.959 |
| w20 | 11 | 0.13641 | 11.737 |
| w21 | 12 | 0.171396 | 16.745 |
| w22 | 7 | -0.070033 | 4.358 |
| w23 | 7 | -0.009409 | 7.807 |
| w24 | 7 | 0.04222 | -30.117 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.197759 | 11.922 |
| w27 | 8 | 0.136928 | 6.3 |
| w28 | 3 | 0.041141 | 0.64 |
| w29 | 8 | -0.145137 | -2.722 |
| w30 | 5 | 0.036786 | -2.074 |
| w31 | 17 | 0.132489 | 13.663 |
| w32 | 8 | -0.117389 | -8.972 |

- BCHUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 9 | 0.012949 | 12.882 |
| w13 | 7 | -0.142402 | -23.268 |
| w14 | 13 | 0.022472 | -16.815 |
| w15 | 5 | -0.06795 | -0.901 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.10079 | -6.57 |
| w18 | 10 | -0.015337 | 0.408 |
| w19 | 9 | -0.055222 | 7.662 |
| w20 | 13 | 0.011997 | 6.467 |
| w21 | 6 | 0.119957 | 2.946 |
| w22 | 5 | -0.108115 | 7.563 |
| w23 | 5 | 0.003127 | 83.566 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.024479 | -1.417 |
| w27 | 7 | 0.034923 | -3.864 |
| w28 | 5 | 0.008021 | 0.284 |
| w29 | 2 | -0.146446 | -4.183 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | 0.054845 | -0.045 |
| w32 | 8 | -0.190666 | -19.01 |

- LTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 8 | 0.089115 | -13.089 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.069216 | 1.215 |
| w8 | 11 | 0.10704 | 2.42 |
| w9 | 13 | -0.013598 | 21.512 |
| w10 | 4 | 0.025166 | -7.031 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | 0.095382 | 13.435 |
| w13 | 6 | -0.105836 | -21.061 |
| w14 | 9 | 0.080951 | -19.004 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.07729 | -6.209 |
| w18 | 7 | -0.141919 | 5.215 |
| w19 | 12 | 0.017577 | 5.324 |
| w20 | 11 | 0.042464 | 11.991 |
| w21 | 3 | 0.003833 | -4.594 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.006364 | -1.25 |
| w24 | 9 | -0.05215 | -16.044 |
| w25 | 4 | -0.003838 | 0.456 |
| w26 | 4 | 0.156542 | 2.396 |
| w27 | 7 | 0.02822 | -11.969 |
| w28 | 4 | -0.014845 | -1.128 |
| w29 | 9 | -0.094718 | -8.389 |
| w30 | 5 | 0.109185 | -0.843 |
| w31 | 17 | -0.005323 | 20.685 |
| w32 | 12 | -0.119343 | -0.207 |

- XMRUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 9 | -0.022842 | -12.281 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | 0.082827 | 12.554 |
| w13 | 7 | -0.113951 | -11.767 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.046851 | 2.222 |
| w18 | 6 | 0.021839 | 1.991 |
| w19 | 9 | -0.075311 | -9.911 |
| w20 | 5 | -0.057989 | -4.762 |
| w21 | 13 | 0.139185 | 7.451 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.149323 | 21.292 |
| w24 | 8 | -0.05162 | -9.386 |
| w25 | 17 | 0.082963 | 1.945 |
| w26 | 1 | -0.047881 | -11.934 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.024273 | 0.571 |
| w32 | 9 | -0.01851 | -4.131 |

- AVAXUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.105659 | 5.718 |
| w27 | 10 | 0.033554 | -20.025 |
| w28 | 5 | -0.035082 | -9.056 |
| w29 | 7 | -0.02373 | -7.693 |
| w30 | 7 | 0.012931 | -3.624 |
| w31 | 13 | 0.036128 | 11.095 |
| w32 | 10 | -0.048332 | 18.18 |

- TRXUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 17 | -0.042894 | -1.687 |
| w20 | 6 | -0.247241 | -4.114 |
| w21 | 14 | 0.040307 | 9.616 |
| w22 | 4 | -0.09003 | -13.519 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.072728 | -2.348 |
| w31 | 11 | -0.084248 | -3.342 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

26416 coin-days, 11674 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 394 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.0 % | 185 | 36.0 | 50.0 | 0 | - |
| choppy | 23.2 % | 242 | 21.0 | 25.3 | 927 | -0.050 % |
| falling | 41.8 % | 184 | 58.0 | 60.1 | 10747 | -0.002 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 35 of 389 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 201 | 64.0 | 61.4 | 6845 | -0.014 % |
| agitated | 34.6 % | 173 | 45.0 | 52.9 | 2767 | -0.048 % |
| unknown | 18.7 % | 232 | 19.0 | 21.2 | 2062 | 0.079 % |

**Regime**: false changes 70 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.6 % | 103 | 20.0 | 29.8 | 0 | - |
| rising agitated | 17.1 % | 113 | 28.0 | 39.9 | 0 | - |
| choppy calm | 11.1 % | 140 | 19.0 | 21.0 | 648 | -0.103 % |
| choppy agitated | 7.4 % | 99 | 19.0 | 19.7 | 181 | -0.084 % |
| falling calm | 24.0 % | 142 | 28.0 | 44.6 | 6197 | -0.005 % |
| falling agitated | 10.2 % | 89 | 29.0 | 30.2 | 2586 | -0.045 % |
| unknown | 18.7 % | 232 | 19.0 | 21.2 | 2062 | 0.079 % |
