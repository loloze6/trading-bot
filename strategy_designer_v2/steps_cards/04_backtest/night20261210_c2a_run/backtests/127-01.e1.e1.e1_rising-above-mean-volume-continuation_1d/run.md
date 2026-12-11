# Backtest of 127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.018986 | 0.0 |
| w2 | 25 | -0.011515 | -0.881 |
| w3 | 0 | None | 0.0 |
| w4 | 7 | 0.011532 | 3.984 |
| w5 | 56 | 0.078551 | 41.032 |
| w6 | 52 | 0.177051 | 87.702 |
| w7 | 15 | -0.005983 | -2.443 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 22 | -0.006624 | 5.271 |
| w11 | 35 | 0.07675 | 7.071 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.086708 | -5.78 |
| w14 | 6 | -0.056898 | -2.915 |
| w15 | 30 | 0.080783 | 18.653 |
| w16 | 47 | -0.05323 | 6.412 |
| w17 | 13 | 0.095171 | 10.702 |
| w18 | 1 | -0.084871 | -4.278 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.109226 | -8.111 |
| w22 | 45 | 0.03684 | 7.047 |
| w23 | 2 | -0.110718 | -3.56 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.13032 | -10.023 |
| w26 | 14 | -0.064927 | -9.455 |
| w27 | 11 | 0.05276 | 8.716 |
| w28 | 27 | -0.072306 | -12.968 |
| w29 | 8 | -0.061071 | -4.81 |
| w30 | 11 | -0.13958 | -22.614 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 43 | 0.005529 | 21.904 |
| w17 | 9 | -0.045498 | -3.771 |
| w18 | 21 | -0.128822 | -13.128 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 25 | 0.166041 | 30.098 |
| w25 | 29 | 0.153407 | 32.891 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.004266 | 0.51 |
| w28 | 19 | 0.002418 | -6.428 |
| w29 | 2 | -0.112349 | -5.195 |
| w30 | 7 | -0.084499 | -5.987 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 27 | -0.003515 | 11.508 |
| w7 | 8 | -0.07604 | -7.516 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 17 | 0.008449 | 2.929 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.047265 | -1.6 |
| w14 | 48 | -0.027246 | 8.492 |
| w15 | 7 | -0.154628 | -20.229 |
| w16 | 53 | -0.083237 | 11.656 |
| w17 | 10 | 0.127583 | 10.992 |
| w18 | 10 | 0.119588 | 16.749 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.048542 | -7.479 |
| w25 | 2 | -0.033816 | -2.605 |
| w26 | 16 | 0.054304 | 11.777 |
| w27 | 41 | -0.022068 | 17.779 |
| w28 | 4 | -0.160019 | -4.265 |
| w29 | 1 | -0.075551 | -2.777 |
| w30 | 51 | 0.256288 | 159.965 |
| w31 | 7 | -0.083555 | -8.915 |
| w32 | 21 | -0.012967 | 9.004 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.183539 | -16.665 |
| w23 | 0 | None | 0.0 |
| w24 | 26 | -0.110669 | -6.539 |
| w25 | 31 | 0.103657 | 17.64 |
| w26 | 0 | None | 0.0 |
| w27 | 60 | -0.157701 | 11.5 |
| w28 | 12 | -0.123131 | -12.974 |
| w29 | 37 | -0.102639 | -5.773 |
| w30 | 7 | -0.09583 | -10.991 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.032716 | -2.592 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.001163 | 7.609 |
| w25 | 27 | 0.149882 | 24.46 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.002181 | -0.003 |
| w28 | 8 | -0.134626 | -5.999 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 9 | 0.152921 | 19.199 |
| w16 | 41 | 0.019116 | 238.617 |
| w17 | 20 | 0.020774 | 3.02 |
| w18 | 2 | -0.060697 | -3.743 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.049659 | -0.827 |
| w22 | 8 | -0.065394 | -3.846 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.092658 | 7.698 |
| w25 | 31 | 0.159822 | 72.96 |
| w26 | 12 | -0.023839 | -3.318 |
| w27 | 17 | 0.264082 | 57.785 |
| w28 | 9 | -0.031203 | -6.43 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | -0.118782 | -22.902 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 33 | -0.013604 | -1.917 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.00776 | 0.446 |
| w14 | 3 | -0.1284 | -5.929 |
| w15 | 14 | -0.005252 | -10.269 |
| w16 | 49 | -0.057594 | 29.129 |
| w17 | 10 | 0.085811 | 9.791 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | -0.130537 | -13.859 |
| w23 | 7 | -0.126105 | -10.259 |
| w24 | 53 | -0.083886 | -6.609 |
| w25 | 36 | 0.090223 | 47.023 |
| w26 | 11 | -0.00209 | -1.239 |
| w27 | 8 | 0.070257 | 6.629 |
| w28 | 6 | -0.159645 | -12.096 |
| w29 | 30 | -0.120281 | -1.75 |
| w30 | 39 | -0.069318 | -9.69 |
| w31 | 12 | 0.010643 | -2.467 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 39 | 0.071657 | 53.189 |
| w7 | 28 | -0.145256 | -16.118 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 29 | -0.046086 | -6.995 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.027066 | -6.874 |
| w14 | 52 | -0.097757 | 11.236 |
| w15 | 71 | -0.089206 | 1.912 |
| w16 | 52 | -0.014382 | 37.706 |
| w17 | 10 | -0.051262 | -5.107 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | 0.04877 | -3.111 |
| w23 | 3 | -0.055125 | -2.535 |
| w24 | 31 | -0.0914 | -10.193 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | -0.07132 | -7.9 |
| w27 | 12 | -0.071826 | -5.915 |
| w28 | 54 | -0.037696 | 13.143 |
| w29 | 31 | -0.011345 | 5.064 |
| w30 | 37 | -0.144367 | -6.319 |
| w31 | 5 | 0.012063 | 8.097 |
| w32 | 5 | 0.127992 | 21.264 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 23 | 0.002956 | -13.12 |
| w14 | 19 | 0.046722 | 19.578 |
| w15 | 39 | -0.049314 | -8.554 |
| w16 | 54 | -0.002886 | 31.537 |
| w17 | 10 | -0.006168 | -5.267 |
| w18 | 25 | -0.039807 | -1.794 |
| w19 | 7 | -0.034685 | -1.542 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.112056 | -5.793 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.021298 | 5.488 |
| w25 | 26 | 0.086937 | 13.536 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.156781 | -3.682 |
| w28 | 6 | -0.197109 | -11.641 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 55 | 0.003879 | 72.095 |
| w17 | 7 | -0.120529 | -4.012 |
| w18 | 34 | -0.096522 | -8.088 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.045753 | -16.162 |
| w21 | 0 | None | 0.0 |
| w22 | 24 | -0.0486 | -0.107 |
| w23 | 65 | -0.006128 | -2.37 |
| w24 | 72 | 0.07763 | 49.895 |
| w25 | 48 | 0.021202 | 6.481 |
| w26 | 26 | -0.136431 | -20.102 |
| w27 | 52 | 0.102681 | 125.806 |
| w28 | 52 | -0.222111 | -16.032 |
| w29 | 67 | -0.075917 | 21.007 |
| w30 | 16 | -0.065147 | -17.503 |
| w31 | 16 | 0.000738 | 3.682 |
| w32 | 61 | 0.100849 | 7.832 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 42 | -0.083781 | -4.219 |
| w3 | 22 | 0.132544 | 5.458 |
| w4 | 30 | 0.243823 | 159.528 |
| w5 | 52 | 0.099958 | 82.738 |
| w6 | 51 | 0.049484 | 59.587 |
| w7 | 13 | -0.069986 | -1.665 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.045083 | -1.811 |
| w11 | 30 | 0.131698 | 38.776 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.116089 | -11.312 |
| w14 | 51 | 0.07114 | 60.267 |
| w15 | 54 | 0.020343 | 29.026 |
| w16 | 55 | 0.048212 | 79.857 |
| w17 | 23 | -0.003675 | 2.563 |
| w18 | 46 | -0.052913 | -12.806 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 42 | -0.025027 | 12.151 |
| w23 | 30 | -0.138887 | -16.881 |
| w24 | 26 | -0.15754 | 2.953 |
| w25 | 39 | 0.062475 | 28.68 |
| w26 | 12 | 0.071494 | 16.386 |
| w27 | 13 | -0.06229 | 0.893 |
| w28 | 7 | -0.176864 | -17.088 |
| w29 | 20 | -0.054366 | 7.574 |
| w30 | 16 | -0.117264 | -11.313 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 27 | -0.24148 | -16.954 |
| w23 | 6 | -0.050977 | -7.203 |
| w24 | 10 | -0.059395 | -0.46 |
| w25 | 35 | -0.020282 | -22.451 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.137828 | -2.403 |
| w28 | 22 | -0.062444 | -8.607 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.130037 | -13.798 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 6360 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 6348 | 0.198 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 12 | -0.702 % |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 1942 | 0.187 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 2576 | 0.189 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 1842 | 0.218 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 1940 | 0.186 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 2571 | 0.189 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 2 | 0.997 % |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 5 | 0.119 % |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 1842 | 0.218 % |
