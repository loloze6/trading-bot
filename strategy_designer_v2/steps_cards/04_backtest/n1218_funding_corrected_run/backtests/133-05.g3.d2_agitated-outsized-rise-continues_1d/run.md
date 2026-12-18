# Backtest of 133-05.g3.d2_agitated-outsized-rise-continues_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d2_agitated-outsized-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 31 | -0.011562 | 102.841 |
| w5 | 40 | -0.038078 | 56.147 |
| w6 | 15 | -0.098338 | -12.78 |
| w7 | 25 | -0.152602 | -17.101 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 39 | -0.077851 | 30.915 |
| w11 | 11 | -0.137689 | -23.193 |
| w12 | 0 | None | 0.0 |
| w13 | 13 | -0.032417 | -2.001 |
| w14 | 13 | -0.103243 | -3.732 |
| w15 | 40 | 0.111399 | 80.955 |
| w16 | 29 | 0.045667 | 85.647 |
| w17 | 33 | -0.07882 | 7.616 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 19 | -0.042039 | 15.166 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | -0.08156 | -18.96 |
| w24 | 9 | 0.008118 | 4.835 |
| w25 | 8 | -0.166174 | -9.795 |
| w26 | 21 | -0.013343 | -17.887 |
| w27 | 25 | -0.103526 | -17.079 |
| w28 | 40 | 0.04312 | -23.129 |
| w29 | 11 | -0.019174 | 2.135 |
| w30 | 12 | 0.022185 | -8.734 |
| w31 | 4 | 0.079037 | 3.249 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 18 | 0.023804 | 6.531 |
| w21 | 10 | -0.069767 | -13.882 |
| w22 | 16 | 0.172051 | 37.261 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.093617 | -0.887 |
| w25 | 36 | 0.045154 | -1.29 |
| w26 | 23 | -0.13197 | -23.668 |
| w27 | 7 | -0.043582 | -4.243 |
| w28 | 46 | 0.035225 | -23.546 |
| w29 | 8 | -0.036271 | -2.308 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 13 | -0.055144 | 6.783 |
| w11 | 2 | -0.074872 | -2.059 |
| w12 | 0 | None | 0.0 |
| w13 | 17 | -0.056711 | 2.763 |
| w14 | 12 | -0.053158 | -2.016 |
| w15 | 21 | -0.111096 | -1.883 |
| w16 | 27 | -0.029611 | 88.552 |
| w17 | 36 | -0.017697 | -0.789 |
| w18 | 2 | -0.000944 | 3.364 |
| w19 | 1 | -0.004387 | -1.233 |
| w20 | 23 | 0.005544 | 13.322 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 33 | -0.022296 | -22.067 |
| w26 | 41 | -0.113996 | 9.753 |
| w27 | 8 | -0.021501 | -0.085 |
| w28 | 35 | -0.099979 | -1.448 |
| w29 | 26 | -0.01634 | -34.813 |
| w30 | 26 | -0.003364 | 14.622 |
| w31 | 37 | 0.038153 | 30.037 |
| w32 | 19 | -0.050149 | 56.721 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 23 | 0.074582 | -0.848 |
| w26 | 35 | -0.064349 | -21.932 |
| w27 | 13 | -0.034062 | 8.526 |
| w28 | 39 | -0.017325 | -27.617 |
| w29 | 2 | 0.006991 | -3.282 |
| w30 | 6 | -0.095526 | -12.111 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 19 | 0.016395 | 34.197 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.11459 | -2.562 |
| w23 | 4 | -0.075298 | -3.733 |
| w24 | 0 | None | 0.0 |
| w25 | 35 | 0.028191 | 19.057 |
| w26 | 23 | -0.160268 | -27.909 |
| w27 | 1 | -0.098953 | -1.513 |
| w28 | 37 | -0.038822 | -35.307 |
| w29 | 1 | -0.026367 | -4.631 |
| w30 | 19 | 0.291683 | 11.707 |
| w31 | 10 | -0.015412 | -20.985 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 23 | 0.048238 | 3.195 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 24 | -0.035878 | 6.958 |
| w21 | 11 | -0.059589 | 2.283 |
| w22 | 12 | 0.05982 | 19.931 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | -0.046835 | 11.47 |
| w26 | 37 | -0.05261 | -32.661 |
| w27 | 19 | -0.157656 | 6.618 |
| w28 | 29 | 0.065908 | -10.361 |
| w29 | 2 | -0.002691 | -3.69 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 30 | -0.14874 | 52.869 |
| w26 | 17 | -0.122379 | -17.621 |
| w27 | 0 | None | 0.0 |
| w28 | 22 | -0.051218 | -14.341 |
| w29 | 9 | 0.044002 | 5.531 |
| w30 | 10 | 0.023274 | -10.928 |
| w31 | 5 | 0.061449 | 5.88 |
| w32 | 20 | -0.085005 | 3.929 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.113481 | 46.165 |
| w25 | 34 | -0.035214 | 2.667 |
| w26 | 12 | -0.034025 | -15.695 |
| w27 | 1 | -0.103733 | -1.02 |
| w28 | 43 | -0.101182 | -40.228 |
| w29 | 14 | -0.022575 | -0.918 |
| w30 | 19 | 0.022884 | -24.898 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 24 | -0.167545 | 37.188 |
| w15 | 15 | 0.11093 | 14.547 |
| w16 | 40 | -0.029935 | 58.522 |
| w17 | 32 | -0.048917 | 82.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 26 | -0.005004 | 4.597 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 38 | -0.030394 | -6.278 |
| w26 | 18 | -0.022559 | -18.998 |
| w27 | 10 | -0.061165 | -6.389 |
| w28 | 36 | 0.101896 | 1.092 |
| w29 | 9 | -0.10598 | 0.689 |
| w30 | 2 | 0.006268 | -8.392 |
| w31 | 4 | 0.170694 | 10.919 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 19 | -0.066083 | -1.348 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.031866 | 0.522 |
| w23 | 4 | 0.008662 | 8.115 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.069325 | -5.955 |
| w26 | 20 | 0.021592 | -9.484 |
| w27 | 24 | 0.194561 | 97.078 |
| w28 | 42 | -0.076912 | -1.334 |
| w29 | 7 | 0.011003 | 12.875 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 27 | 0.035531 | 1.923 |
| w16 | 18 | -0.126866 | -1.916 |
| w17 | 27 | 0.076758 | 33.685 |
| w18 | 17 | -0.047058 | -10.557 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.006587 | 3.776 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 33 | -0.047993 | -4.183 |
| w26 | 17 | -0.034272 | -27.341 |
| w27 | 8 | -0.046736 | -8.185 |
| w28 | 40 | -0.062511 | -37.878 |
| w29 | 9 | 0.14104 | 9.29 |
| w30 | 11 | 0.042263 | -20.816 |
| w31 | 6 | 0.140586 | 21.887 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.036156 | -1.232 |
| w11 | 4 | -0.141667 | -17.343 |
| w12 | 0 | None | 0.0 |
| w13 | 30 | -0.093367 | -12.465 |
| w14 | 17 | -0.123972 | 2.403 |
| w15 | 28 | 0.045883 | 24.795 |
| w16 | 35 | 0.016724 | 59.83 |
| w17 | 35 | -0.13976 | 0.644 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | 0.047213 | 1.386 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 25 | 0.04533 | 24.883 |
| w26 | 26 | 0.052653 | 4.802 |
| w27 | 25 | -0.024491 | 8.028 |
| w28 | 31 | -0.012111 | -26.247 |
| w29 | 13 | 0.240621 | 28.516 |
| w30 | 23 | 0.00523 | 32.086 |
| w31 | 35 | 0.16773 | -4.617 |
| w32 | 8 | -0.069664 | 6.648 |


## The regime (common/regime.md, A regime's measures)

24963 coin-days, 7801 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 388 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 164 | 34.0 | 45.3 | 3699 | 0.102 % |
| choppy | 24.3 % | 239 | 22.0 | 25.4 | 1689 | 0.082 % |
| falling | 45.9 % | 190 | 61.0 | 60.4 | 2413 | 0.047 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 358 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.5 % | 195 | 65.0 | 62.1 | 0 | - |
| agitated | 33.2 % | 157 | 44.0 | 52.7 | 7582 | 0.073 % |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 219 | 0.353 % |

**Regime**: false changes 66 of 661 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.5 % | 83 | 18.0 | 25.5 | 0 | - |
| rising agitated | 15.8 % | 103 | 30.0 | 38.3 | 3628 | 0.100 % |
| choppy calm | 12.2 % | 143 | 19.0 | 21.4 | 0 | - |
| choppy agitated | 7.3 % | 94 | 19.0 | 19.3 | 1634 | 0.095 % |
| falling calm | 27.8 % | 150 | 33.0 | 46.3 | 0 | - |
| falling agitated | 10.1 % | 82 | 31.0 | 30.8 | 2320 | 0.015 % |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 219 | 0.353 % |
