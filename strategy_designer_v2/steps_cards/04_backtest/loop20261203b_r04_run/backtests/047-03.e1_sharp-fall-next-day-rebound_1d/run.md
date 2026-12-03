# Backtest of 047-03.e1_sharp-fall-next-day-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r04_run/plans/047-03.e1_sharp-fall-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.108196 | 9.806 |
| w14 | 15 | 0.066848 | 11.72 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.015454 | 0.861 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.03256 | 4.145 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 19 | 0.002981 | -3.205 |
| w32 | 0 | 0.007528 | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | -0.035499 | -5.509 |
| w22 | 6 | -0.032646 | -5.209 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.08106 | -19.791 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.125041 | 10.231 |
| w29 | 11 | -0.094229 | -12.811 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.110863 | 5.289 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.078502 | 11.789 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | 0.045998 | 2.34 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.11702 | 9.848 |
| w26 | 6 | 0.017319 | 1.162 |
| w27 | 0 | None | 0.0 |
| w28 | 22 | -0.071202 | -16.715 |
| w29 | 2 | -0.021298 | -0.377 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | -0.071709 | -6.984 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 11 | 0.038863 | 2.588 |
| w27 | 4 | 0.111271 | 7.145 |
| w28 | 22 | 0.107358 | 6.533 |
| w29 | 11 | -0.058814 | -8.509 |
| w30 | 31 | 0.019981 | -9.526 |
| w31 | 1 | -0.02806 | -1.402 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.095361 | -9.144 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.059662 | 0.72 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.030665 | -3.34 |
| w27 | 7 | 0.003732 | 6.32 |
| w28 | 15 | 0.055199 | 2.509 |
| w29 | 4 | -0.116957 | -5.466 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.059627 | 1.937 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.046161 | 4.913 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 17 | 0.190468 | 21.486 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 24 | 0.066411 | 2.691 |
| w26 | 8 | 0.123898 | 9.427 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.086188 | 9.518 |
| w32 | 10 | 0.006769 | 2.121 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 9 | 0.087134 | 5.849 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | 0.070864 | 15.502 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 29 | -0.049454 | -24.453 |
| w21 | 19 | 0.086559 | 1.87 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.014156 | -1.074 |
| w27 | 12 | -0.08108 | -9.497 |
| w28 | 12 | 0.112276 | 9.227 |
| w29 | 4 | -0.049208 | -1.523 |
| w30 | 0 | None | 0.0 |
| w31 | 16 | 0.040835 | -4.301 |
| w32 | 26 | 0.030629 | -4.112 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.064113 | -6.76 |
| w27 | 0 | None | 0.0 |
| w28 | 25 | 0.061525 | -1.62 |
| w29 | 0 | None | 0.0 |
| w30 | 23 | -0.067903 | -17.561 |
| w31 | 19 | 0.006733 | -5.748 |
| w32 | 1 | 0.05687 | 0.615 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 23 | 0.121035 | 14.349 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.034881 | 0.048 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.021704 | -0.017 |
| w29 | 3 | 0.003864 | 0.223 |
| w30 | 3 | 0.002241 | -0.895 |
| w31 | 1 | -0.026319 | -1.627 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 12 | -0.013226 | 2.02 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.04586 | 3.643 |
| w14 | 16 | 0.062392 | 10.443 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.09054 | 18.465 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 22 | -0.060492 | -14.499 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.000913 | -1.137 |
| w24 | 6 | 0.047186 | 3.512 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.059562 | -3.933 |
| w27 | 12 | -0.104672 | -13.016 |
| w28 | 11 | 0.018799 | -1.027 |
| w29 | 4 | 0.189879 | 13.983 |
| w30 | 15 | 0.066854 | 2.518 |
| w31 | 1 | -0.00635 | -0.779 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22645 coin-days, 878 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 365 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.3 % | 163 | 32.0 | 43.5 | 0 | - |
| choppy | 25.8 % | 221 | 22.0 | 26.4 | 0 | - |
| falling | 42.9 % | 167 | 50.0 | 58.2 | 878 | 0.077 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 341 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.4 % | 173 | 64.0 | 60.7 | 0 | - |
| agitated | 35.0 % | 154 | 40.0 | 51.5 | 878 | 0.077 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 0 | - |

**Regime**: false changes 63 of 631 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 90 | 18.5 | 24.5 | 0 | - |
| rising agitated | 15.9 % | 100 | 27.0 | 35.9 | 0 | - |
| choppy calm | 12.2 % | 131 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.4 % | 89 | 20.0 | 21.3 | 0 | - |
| falling calm | 24.4 % | 127 | 29.0 | 43.5 | 0 | - |
| falling agitated | 10.7 % | 80 | 31.0 | 30.4 | 878 | 0.077 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 0 | - |
