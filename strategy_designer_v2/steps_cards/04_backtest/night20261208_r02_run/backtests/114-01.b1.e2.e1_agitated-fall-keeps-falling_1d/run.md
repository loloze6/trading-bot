# Backtest of 114-01.b1.e2.e1_agitated-fall-keeps-falling_1d

- Plan: `../../../../03_test_plan/night20261208_r02_run/plans/114-01.b1.e2.e1_agitated-fall-keeps-falling_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.052576 | -2.039 |
| w2 | 9 | 0.040765 | 1.833 |
| w3 | 0 | -0.023211 | 0.0 |
| w4 | 14 | -0.149722 | -33.793 |
| w5 | 5 | -0.124799 | -22.798 |
| w6 | 6 | -0.101419 | -15.149 |
| w7 | 14 | -0.058586 | -8.549 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.034518 | -5.131 |
| w11 | 5 | -0.01451 | 0.309 |
| w12 | 8 | 0.053527 | 14.176 |
| w13 | 4 | -0.064365 | -6.672 |
| w14 | 2 | -0.034939 | 0.023 |
| w15 | 0 | None | 0.0 |
| w16 | 4 | -0.11149 | -4.895 |
| w17 | 13 | 0.08916 | 15.526 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | -0.102464 | -12.614 |
| w21 | 8 | -0.138308 | -1.552 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.005434 | -39.116 |
| w26 | 16 | 0.042298 | -17.832 |
| w27 | 9 | -0.007659 | -12.215 |
| w28 | 5 | -0.128946 | -14.329 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.070226 | -8.597 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 9 | -0.11163 | -4.498 |
| w16 | 0 | -0.027152 | 0.0 |
| w17 | 8 | -0.031473 | -7.798 |
| w18 | 10 | 0.021252 | -8.482 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | 0.054084 | -3.244 |
| w26 | 8 | 0.0237 | 21.019 |
| w27 | 2 | 0.044549 | 0.813 |
| w28 | 10 | -0.212417 | 7.739 |
| w29 | 3 | 0.017274 | 1.269 |
| w30 | 7 | -0.011189 | 11.962 |
| w31 | 2 | -0.15139 | -0.794 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -1e-05 | -4.237 |
| w11 | 3 | -0.111535 | 9.368 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.127457 | -15.246 |
| w14 | 0 | -0.129415 | 0.0 |
| w15 | 3 | -0.104142 | -10.693 |
| w16 | 10 | -0.031091 | -48.036 |
| w17 | 6 | -0.116117 | -6.291 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | -0.042988 | -5.665 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | -0.210698 | 2.084 |
| w26 | 8 | -0.158612 | -18.413 |
| w27 | 1 | None | -0.024 |
| w28 | 12 | -0.115926 | -4.189 |
| w29 | 17 | 0.01299 | 5.725 |
| w30 | 5 | -0.098374 | -11.576 |
| w31 | 8 | -0.049395 | -11.015 |
| w32 | 3 | -0.017359 | -10.764 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 13 | -0.124723 | -17.751 |
| w21 | 5 | 0.000694 | 5.031 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | 0.040851 | 6.602 |
| w26 | 17 | -0.049265 | -27.502 |
| w27 | 8 | -0.019758 | -15.129 |
| w28 | 12 | -0.156204 | 22.883 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.043987 | 12.277 |
| w32 | 2 | -0.010713 | 2.853 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | -0.003319 | 10.149 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.076165 | 2.312 |
| w23 | 8 | 0.062045 | 6.157 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | 0.05426 | -32.031 |
| w26 | 11 | -0.000259 | 5.11 |
| w27 | 1 | 0.063228 | 1.076 |
| w28 | 13 | -0.186837 | 11.025 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.18189 | -57.333 |
| w31 | 6 | 0.195699 | 9.018 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | 0.035836 | -15.888 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | -0.061253 | 7.767 |
| w21 | 4 | -0.047366 | 3.829 |
| w22 | 6 | -0.091442 | -10.628 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.086391 | -29.537 |
| w26 | 18 | -0.066627 | 2.79 |
| w27 | 7 | 0.018641 | -16.467 |
| w28 | 13 | -0.072548 | 12.055 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | -0.120127 | -12.769 |
| w21 | 4 | -0.074462 | 2.246 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.070827 | -12.067 |
| w26 | 14 | -0.092257 | -0.695 |
| w27 | 6 | 0.042355 | -5.339 |
| w28 | 11 | -0.014115 | -7.213 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.047344 | -1.334 |
| w11 | 1 | 0.080563 | 15.373 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.057784 | 0.16 |
| w14 | 0 | -0.071415 | 0.0 |
| w15 | 10 | -0.156473 | -18.852 |
| w16 | 2 | 0.047844 | -4.261 |
| w17 | 8 | -0.085146 | -7.756 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | -0.107378 | 6.015 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.068045 | -15.712 |
| w26 | 4 | 0.010475 | -6.765 |
| w27 | 6 | 0.038387 | -7.312 |
| w28 | 9 | -0.100199 | 6.719 |
| w29 | 6 | 0.002239 | -16.779 |
| w30 | 3 | 0.031531 | -1.982 |
| w31 | 19 | -0.022981 | -23.053 |
| w32 | 3 | -0.033781 | -2.657 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | -0.086067 | 5.708 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.037258 | 0.287 |
| w23 | 6 | 0.114935 | 0.75 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | 0.046616 | -37.095 |
| w26 | 14 | 0.021986 | 7.443 |
| w27 | 2 | 0.087414 | 1.49 |
| w28 | 12 | -0.03906 | 42.385 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.021991 | 11.555 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.026143 | -2.008 |
| w14 | 4 | -0.068262 | 4.007 |
| w15 | 5 | 0.145952 | 7.498 |
| w16 | 9 | 0.012623 | -19.827 |
| w17 | 12 | -0.009851 | -12.152 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.013742 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.072489 | -0.011 |
| w24 | 5 | 0.029607 | -3.582 |
| w25 | 5 | 0.034793 | 10.651 |
| w26 | 8 | 0.033253 | 5.334 |
| w27 | 15 | 0.139227 | -67.282 |
| w28 | 8 | -0.190273 | 1.061 |
| w29 | 2 | -0.033845 | -0.036 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.128106 | -3.707 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | -0.095713 | -5.731 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.064013 | -0.31 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.030634 | -1.162 |
| w26 | 14 | 0.002703 | -20.973 |
| w27 | 5 | 0.013894 | -2.973 |
| w28 | 14 | -0.185985 | -16.167 |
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
| w4 | 7 | 0.002521 | -84.314 |
| w5 | 4 | -0.007966 | -7.642 |
| w6 | 6 | 0.006198 | -3.711 |
| w7 | 8 | -0.061271 | 2.461 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.002886 | -12.693 |
| w11 | 4 | 0.01971 | 1.926 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.05416 | -3.791 |
| w14 | 3 | -0.16478 | 0.162 |
| w15 | 6 | 0.008831 | -15.127 |
| w16 | 4 | -0.003172 | -9.424 |
| w17 | 10 | -0.051845 | -0.092 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | -0.079259 | 3.963 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | 0.078546 | 19.131 |
| w24 | 5 | 0.007407 | -5.758 |
| w25 | 6 | 0.067035 | 2.076 |
| w26 | 14 | 0.00081 | 11.699 |
| w27 | 6 | -0.046299 | -3.522 |
| w28 | 15 | -0.027716 | 7.538 |
| w29 | 0 | -0.038238 | 0.0 |
| w30 | 6 | -0.023516 | 4.497 |
| w31 | 4 | -0.026655 | 5.261 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

28858 coin-days, 8168 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 77 of 451 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.8 % | 201 | 34.0 | 47.1 | 2863 | -0.048 % |
| choppy | 24.3 % | 278 | 22.0 | 25.2 | 2092 | -0.115 % |
| falling | 42.9 % | 209 | 48.0 | 59.2 | 3213 | -0.089 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 37 of 422 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 230 | 63.5 | 61.2 | 125 | -0.117 % |
| agitated | 33.3 % | 182 | 44.0 | 52.8 | 6862 | -0.074 % |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 1181 | -0.119 % |

**Regime**: false changes 89 of 783 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.1 % | 113 | 20.0 | 28.4 | 23 | -0.256 % |
| rising agitated | 16.0 % | 122 | 27.0 | 37.9 | 2569 | -0.044 % |
| choppy calm | 12.1 % | 164 | 19.0 | 21.2 | 20 | -0.105 % |
| choppy agitated | 7.5 % | 111 | 19.0 | 19.6 | 1782 | -0.028 % |
| falling calm | 25.6 % | 172 | 28.0 | 42.9 | 82 | -0.081 % |
| falling agitated | 9.8 % | 91 | 26.0 | 30.9 | 2511 | -0.137 % |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 1181 | -0.119 % |
