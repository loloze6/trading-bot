# Backtest of 114-03.c1_steady-slide-keeps-falling_1d

- Plan: `../../../../03_test_plan/night20261208_r02_run/plans/114-03.c1_steady-slide-keeps-falling_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | 0.059939 | -6.382 |
| w2 | 5 | 0.107927 | 9.49 |
| w3 | 3 | -0.023211 | -8.396 |
| w4 | 12 | -0.070117 | -24.644 |
| w5 | 6 | -0.002759 | -24.744 |
| w6 | 2 | 0.00755 | -10.881 |
| w7 | 12 | -0.015451 | 7.162 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.031074 | -3.503 |
| w11 | 6 | -0.011842 | 0.204 |
| w12 | 6 | 0.076626 | 13.165 |
| w13 | 2 | -0.059079 | -1.765 |
| w14 | 4 | 0.000717 | 3.424 |
| w15 | 0 | None | 0.0 |
| w16 | 9 | -0.021411 | -19.973 |
| w17 | 5 | 0.083319 | 28.876 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | -0.093602 | -2.839 |
| w21 | 2 | -0.098989 | 0.422 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.071482 | -2.728 |
| w26 | 7 | 0.013761 | -0.914 |
| w27 | 5 | -0.056342 | -7.197 |
| w28 | 3 | -0.153006 | -9.331 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | -0.12107 | -19.256 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | -0.125098 | -4.717 |
| w16 | 7 | -0.018097 | -12.291 |
| w17 | 11 | -0.024583 | -23.681 |
| w18 | 6 | -0.002366 | 5.557 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.067106 | 14.355 |
| w26 | 8 | 0.018946 | 15.805 |
| w27 | 1 | 0.07672 | 2.995 |
| w28 | 9 | -0.239485 | -3.956 |
| w29 | 2 | -0.018676 | -5.27 |
| w30 | 3 | -0.004117 | 13.206 |
| w31 | 2 | -0.168486 | -10.424 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.000158 | -2.02 |
| w11 | 2 | -0.074044 | 1.778 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.130906 | -8.974 |
| w14 | 4 | -0.233543 | -9.677 |
| w15 | 6 | -0.147234 | -14.169 |
| w16 | 5 | 0.0636 | -23.69 |
| w17 | 7 | 0.015856 | 15.045 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.045464 | 14.625 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | -0.084749 | -11.323 |
| w26 | 15 | -0.051182 | -20.046 |
| w27 | 1 | None | -0.048 |
| w28 | 10 | -0.108457 | -3.732 |
| w29 | 11 | 0.071835 | 12.693 |
| w30 | 6 | -0.095614 | -25.963 |
| w31 | 9 | 0.000771 | -2.124 |
| w32 | 4 | -0.010477 | -4.943 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | -0.049518 | 3.275 |
| w21 | 1 | 0.005793 | 2.206 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.102343 | 20.856 |
| w26 | 9 | -0.051076 | -16.873 |
| w27 | 5 | -0.026186 | -14.173 |
| w28 | 9 | -0.09254 | 10.099 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.033753 | 1.586 |
| w32 | 2 | -0.010713 | 2.25 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.007918 | -13.965 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.052191 | -2.135 |
| w23 | 2 | 0.085597 | 5.471 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.112593 | 12.908 |
| w26 | 9 | -0.038044 | 12.07 |
| w27 | 1 | 0.067629 | 1.53 |
| w28 | 11 | -0.072067 | 5.187 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.127703 | -31.253 |
| w31 | 5 | 0.148082 | 13.725 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.059936 | -3.513 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | -0.01564 | 4.21 |
| w21 | 5 | -0.028387 | -0.579 |
| w22 | 4 | -0.108052 | -8.45 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.060939 | -11.184 |
| w26 | 12 | -0.157253 | 8.0 |
| w27 | 7 | 0.094513 | -5.548 |
| w28 | 4 | -0.099292 | -1.571 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 3 | -0.093936 | -8.871 |
| w21 | 2 | -0.067617 | 1.745 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.066466 | 12.125 |
| w26 | 8 | -0.091654 | -6.077 |
| w27 | 4 | 0.09077 | -2.155 |
| w28 | 6 | 0.075336 | 2.386 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.047994 | -1.999 |
| w11 | 1 | 0.092911 | 7.74 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.131928 | 4.003 |
| w14 | 4 | -0.091007 | -8.046 |
| w15 | 9 | -0.186964 | -22.393 |
| w16 | 6 | 0.036063 | -22.854 |
| w17 | 10 | -0.074008 | 2.965 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | -0.132316 | -3.509 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.073476 | 7.746 |
| w26 | 3 | 0.05341 | 3.002 |
| w27 | 5 | 0.032361 | -16.986 |
| w28 | 16 | -0.186963 | -13.595 |
| w29 | 2 | -0.032553 | -4.355 |
| w30 | 2 | 0.039734 | -10.515 |
| w31 | 6 | 0.07046 | 12.007 |
| w32 | 3 | -0.099003 | -4.303 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | -0.062553 | -2.182 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.038356 | -2.961 |
| w23 | 1 | 0.087848 | 1.403 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.07928 | 8.679 |
| w26 | 6 | 0.00421 | 8.989 |
| w27 | 1 | 0.089276 | 2.226 |
| w28 | 6 | 0.059548 | 21.929 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 1 | 0.030918 | 3.587 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.080079 | 9.345 |
| w14 | 1 | -0.021212 | -3.505 |
| w15 | 2 | 0.26436 | 16.192 |
| w16 | 8 | 0.04919 | -26.164 |
| w17 | 6 | -0.007635 | 11.128 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.044766 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.089657 | -0.016 |
| w24 | 5 | 0.003633 | -5.611 |
| w25 | 4 | 0.073585 | 11.186 |
| w26 | 12 | 0.023057 | 5.487 |
| w27 | 9 | 0.181556 | -7.573 |
| w28 | 10 | -0.160173 | -21.452 |
| w29 | 2 | -0.033845 | -0.261 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.1358 | -1.986 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | -0.059615 | 0.884 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.05982 | -0.802 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.05032 | 0.729 |
| w26 | 4 | 0.019123 | -6.385 |
| w27 | 3 | 0.01247 | -2.773 |
| w28 | 17 | -0.074068 | -8.111 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 11 | 0.038821 | -83.735 |
| w5 | 12 | -0.067403 | -35.65 |
| w6 | 1 | 0.020696 | -4.198 |
| w7 | 4 | 0.011575 | 6.335 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.1137 | -11.679 |
| w11 | 3 | 0.041975 | -8.597 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.07443 | -6.809 |
| w14 | 9 | -0.119093 | 0.565 |
| w15 | 4 | 0.006835 | -10.188 |
| w16 | 9 | -0.079164 | -25.233 |
| w17 | 13 | -0.063568 | -4.635 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.032025 | -4.299 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.114949 | 16.679 |
| w24 | 5 | -0.102129 | -7.645 |
| w25 | 3 | 0.077637 | 12.419 |
| w26 | 9 | -0.041666 | 8.114 |
| w27 | 3 | -0.014119 | -11.277 |
| w28 | 10 | -0.068356 | 0.851 |
| w29 | 2 | -0.038238 | -0.686 |
| w30 | 4 | -0.017515 | 3.76 |
| w31 | 3 | -0.018264 | 5.673 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

28858 coin-days, 6638 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 77 of 451 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.8 % | 201 | 34.0 | 47.1 | 2575 | 0.014 % |
| choppy | 24.3 % | 278 | 22.0 | 25.2 | 1637 | -0.104 % |
| falling | 42.9 % | 209 | 48.0 | 59.2 | 2426 | -0.111 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 37 of 422 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 230 | 63.5 | 61.2 | 0 | - |
| agitated | 33.3 % | 182 | 44.0 | 52.8 | 6302 | -0.059 % |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 336 | -0.089 % |

**Regime**: false changes 89 of 783 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.1 % | 113 | 20.0 | 28.4 | 0 | - |
| rising agitated | 16.0 % | 122 | 27.0 | 37.9 | 2484 | 0.020 % |
| choppy calm | 12.1 % | 164 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 7.5 % | 111 | 19.0 | 19.6 | 1576 | -0.105 % |
| falling calm | 25.6 % | 172 | 28.0 | 42.9 | 0 | - |
| falling agitated | 9.8 % | 91 | 26.0 | 30.9 | 2242 | -0.116 % |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 336 | -0.089 % |
