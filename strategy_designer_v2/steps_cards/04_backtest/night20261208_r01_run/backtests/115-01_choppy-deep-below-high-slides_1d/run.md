# Backtest of 115-01_choppy-deep-below-high-slides_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/115-01_choppy-deep-below-high-slides_1d.md`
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
| w7 | 11 | -0.203815 | -19.588 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.072552 | -2.677 |
| w11 | 0 | None | 0.0 |
| w12 | 16 | -0.080181 | -3.827 |
| w13 | 7 | 0.086365 | 42.958 |
| w14 | 0 | -0.131114 | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.0386 | -5.752 |
| w18 | 10 | -0.087205 | -19.671 |
| w19 | 1 | -0.010458 | 0.08 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.050979 | 0.0 |
| w23 | 4 | -0.043779 | -4.704 |
| w24 | 8 | 0.024618 | -1.899 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.132304 | -21.369 |
| w27 | 10 | -0.054809 | -8.633 |
| w28 | 11 | -0.128383 | -10.285 |
| w29 | 0 | -0.069607 | 0.0 |
| w30 | 19 | 0.113317 | 20.71 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.043353 | -0.33 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.042057 | -6.945 |
| w18 | 22 | -0.078707 | -11.866 |
| w19 | 5 | 0.062074 | 0.62 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.000959 | -7.286 |
| w23 | 7 | -0.021586 | 2.059 |
| w24 | 7 | -0.116634 | -13.71 |
| w25 | 6 | -0.062363 | -6.167 |
| w26 | 6 | -0.112388 | 2.144 |
| w27 | 4 | -0.140579 | -29.823 |
| w28 | 8 | -0.025181 | 0.301 |
| w29 | 3 | -0.08735 | 0.227 |
| w30 | 15 | -0.056811 | -3.226 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 16 | -0.178215 | -18.667 |
| w7 | 14 | -0.251134 | -17.688 |
| w8 | 7 | -0.01268 | 7.03 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | 0.042213 | 4.234 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.086506 | 2.12 |
| w14 | 0 | -0.187821 | 0.0 |
| w15 | 21 | -0.216096 | -27.252 |
| w16 | 10 | -0.014304 | -19.769 |
| w17 | 9 | -0.089302 | -12.591 |
| w18 | 14 | 0.048996 | -25.019 |
| w19 | 19 | 0.050797 | 9.841 |
| w20 | 6 | -0.040681 | 5.143 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.132706 | -3.539 |
| w25 | 15 | 0.042768 | 12.438 |
| w26 | 6 | 0.084552 | 5.202 |
| w27 | 9 | 0.003959 | -12.389 |
| w28 | 8 | 0.004857 | 4.645 |
| w29 | 17 | 0.00384 | -0.227 |
| w30 | 0 | -0.022637 | 0.0 |
| w31 | 10 | -0.080859 | -17.85 |
| w32 | 18 | -0.077303 | -28.69 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.075973 | 14.282 |
| w22 | 0 | -0.226788 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.003859 | -3.606 |
| w25 | 6 | -0.006267 | -2.311 |
| w26 | 2 | -0.051238 | -0.239 |
| w27 | 6 | 0.047411 | -1.112 |
| w28 | 14 | -0.13509 | 0.119 |
| w29 | 11 | -0.174532 | -5.119 |
| w30 | 14 | -0.057992 | 4.445 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.23145 | -22.656 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.016429 | 0.834 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.029427 | -1.394 |
| w23 | 9 | -0.043853 | -0.831 |
| w24 | 8 | 0.024805 | -4.495 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.012569 | 8.094 |
| w27 | 2 | -0.187584 | -8.046 |
| w28 | 7 | 0.043489 | 5.242 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.094521 | 5.863 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | 0.079468 | 8.885 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.063195 | -2.982 |
| w18 | 11 | -0.06203 | 0.273 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.039368 | 7.452 |
| w22 | 18 | -0.017913 | -4.788 |
| w23 | 14 | 0.060628 | 10.545 |
| w24 | 6 | 0.022626 | -15.725 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.019658 | -3.816 |
| w27 | 7 | -0.053765 | -53.4 |
| w28 | 8 | -0.096997 | 2.015 |
| w29 | 13 | -0.077844 | -6.726 |
| w30 | 10 | -0.053783 | 0.465 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.012244 | -0.323 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.097312 | 14.037 |
| w14 | 0 | -0.0536 | 0.0 |
| w15 | 6 | -0.146361 | -18.572 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.064718 | -3.009 |
| w18 | 9 | 0.089573 | 26.493 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | 0.122398 | 9.498 |
| w23 | 7 | 0.022036 | 8.46 |
| w24 | 3 | -0.084299 | -9.709 |
| w25 | 6 | -0.062637 | -5.489 |
| w26 | 3 | -0.024111 | 0.608 |
| w27 | 2 | -0.037372 | -6.6 |
| w28 | 11 | -0.153278 | -20.651 |
| w29 | 12 | -0.032912 | -6.852 |
| w30 | 10 | -0.06893 | -1.174 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.017214 | -0.758 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 10 | -0.09771 | -4.314 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.066189 | -1.56 |
| w11 | 1 | 0.034446 | -0.006 |
| w12 | 5 | -0.050329 | -7.201 |
| w13 | 8 | 0.019816 | -5.333 |
| w14 | 5 | -0.16247 | -0.805 |
| w15 | 16 | 1.1e-05 | -11.254 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.048818 | -4.548 |
| w18 | 12 | 0.191396 | 50.55 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.209622 | -14.961 |
| w23 | 14 | -0.034739 | -2.672 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.00408 | -10.332 |
| w26 | 19 | -0.131371 | -17.989 |
| w27 | 6 | -0.1844 | -23.111 |
| w28 | 5 | 0.039588 | 3.716 |
| w29 | 15 | -0.126043 | -21.523 |
| w30 | 15 | -0.153594 | -22.944 |
| w31 | 14 | -0.024676 | 3.756 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | -0.109396 | 5.466 |
| w2 | 10 | -0.095691 | -7.709 |
| w3 | 12 | -0.057057 | -5.218 |
| w4 | 16 | 0.036289 | -30.601 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 9 | -0.035826 | -0.533 |
| w8 | 4 | 0.057519 | 1.243 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.087414 | -4.293 |
| w11 | 3 | 0.045982 | 3.455 |
| w12 | 2 | -0.049922 | -1.087 |
| w13 | 8 | 0.08166 | 29.414 |
| w14 | 6 | -0.116214 | -12.62 |
| w15 | 6 | 0.076797 | 2.222 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.033863 | -0.651 |
| w18 | 6 | 0.057707 | 14.329 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.191088 | -23.01 |
| w22 | 8 | -0.209413 | -24.746 |
| w23 | 32 | -0.1438 | -18.672 |
| w24 | 10 | -0.031235 | -4.742 |
| w25 | 16 | -0.088819 | -20.158 |
| w26 | 6 | -0.074251 | 5.558 |
| w27 | 15 | -0.09997 | -45.89 |
| w28 | 6 | -0.026101 | 1.409 |
| w29 | 9 | -0.065096 | -9.656 |
| w30 | 19 | -0.117485 | -12.164 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.028898 | 1.895 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 11 | 0.020792 | 4.412 |
| w8 | 3 | 0.046873 | 4.131 |
| w9 | 0 | None | 0.0 |
| w10 | 8 | -0.083582 | -0.271 |
| w11 | 11 | -0.098211 | -35.063 |
| w12 | 8 | -0.033006 | 0.553 |
| w13 | 6 | 0.026362 | 3.86 |
| w14 | 2 | -0.124045 | -1.126 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.112841 | -17.419 |
| w18 | 13 | 0.02781 | 25.001 |
| w19 | 10 | 0.080779 | 8.826 |
| w20 | 17 | 0.002859 | -1.879 |
| w21 | 0 | -0.052873 | 0.0 |
| w22 | 13 | -0.049138 | -14.837 |
| w23 | 29 | 0.03162 | 11.868 |
| w24 | 6 | -0.007486 | 6.516 |
| w25 | 13 | -0.105707 | -22.569 |
| w26 | 4 | -0.23745 | -1.898 |
| w27 | 25 | -0.17622 | -36.222 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.077961 | -18.625 |
| w30 | 9 | -0.161881 | -17.385 |
| w31 | 4 | -0.065318 | -8.831 |
| w32 | 12 | -0.078412 | 4.46 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.037532 | -17.244 |
| w23 | 7 | -0.00657 | 4.519 |
| w24 | 8 | -0.169517 | -23.647 |
| w25 | 1 | None | -0.075 |
| w26 | 7 | -0.073551 | 1.35 |
| w27 | 3 | -0.102313 | -10.824 |
| w28 | 6 | 0.00906 | 3.875 |
| w29 | 6 | -0.20834 | -4.949 |
| w30 | 1 | -0.004791 | 6.308 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.196919 | -1.887 |
| w18 | 18 | -0.074326 | -11.457 |
| w19 | 1 | -0.004104 | 2.305 |
| w20 | 17 | -0.140499 | -15.57 |
| w21 | 7 | 0.067745 | -1.607 |
| w22 | 10 | -0.214572 | -35.646 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.060519 | -3.44 |
| w26 | 24 | -0.089162 | -25.808 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.035517 | 1.778 |
| w31 | 6 | 0.1264 | 10.993 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31043 coin-days, 5514 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 68 of 462 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.6 % | 217 | 35.0 | 49.5 | 309 | -0.213 % |
| choppy | 22.8 % | 282 | 21.5 | 25.0 | 4796 | -0.142 % |
| falling | 42.6 % | 218 | 57.5 | 60.7 | 409 | 0.055 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 439 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 229 | 61.0 | 60.6 | 2434 | -0.101 % |
| agitated | 31.5 % | 190 | 43.0 | 51.5 | 1618 | -0.147 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 1462 | -0.164 % |

**Regime**: false changes 76 of 783 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.0 % | 116 | 20.0 | 29.4 | 169 | -0.116 % |
| rising agitated | 15.3 % | 121 | 28.0 | 39.3 | 49 | 0.087 % |
| choppy calm | 10.5 % | 156 | 19.0 | 21.0 | 2085 | -0.115 % |
| choppy agitated | 6.7 % | 109 | 19.0 | 19.1 | 1444 | -0.168 % |
| falling calm | 23.2 % | 163 | 28.0 | 44.2 | 180 | 0.077 % |
| falling agitated | 9.5 % | 98 | 28.5 | 30.2 | 125 | 0.003 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 1462 | -0.164 % |
