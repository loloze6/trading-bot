# Backtest of 134-02.b1_agitated-deep-fall-next-day-rise_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/134-02.b1_agitated-deep-fall-next-day-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.007696 | -1.175 |
| w12 | 0 | None | 0.0 |
| w13 | 18 | 0.050323 | -8.39 |
| w14 | 15 | 0.029793 | 10.807 |
| w15 | 11 | -0.158793 | -19.857 |
| w16 | 40 | -0.012052 | 32.253 |
| w17 | 35 | 0.10566 | 12.045 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.007888 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.129142 | -0.032 |
| w24 | 16 | -0.018467 | 4.771 |
| w25 | 12 | -0.185285 | -20.761 |
| w26 | 18 | 0.019855 | 3.818 |
| w27 | 31 | -0.109681 | 1.946 |
| w28 | 43 | 0.036466 | 1.58 |
| w29 | 14 | 0.053448 | 7.948 |
| w30 | 0 | None | 0.0 |
| w31 | 26 | 0.038382 | 0.582 |
| w32 | 1 | 0.007528 | 0.113 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 28 | 0.062602 | 7.485 |
| w16 | 31 | -0.065538 | 2.194 |
| w17 | 27 | 0.08107 | 21.209 |
| w18 | 29 | -0.030293 | -5.487 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.087446 | 4.465 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.050522 | -0.839 |
| w25 | 45 | -0.000384 | -18.775 |
| w26 | 21 | 0.052804 | -9.811 |
| w27 | 15 | -0.072087 | -7.114 |
| w28 | 45 | -0.023862 | -19.326 |
| w29 | 9 | -0.066234 | -8.787 |
| w30 | 12 | 0.007252 | -11.54 |
| w31 | 1 | 0.034568 | 1.157 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.018193 | -0.298 |
| w11 | 4 | 0.005859 | -0.701 |
| w12 | 0 | None | 0.0 |
| w13 | 35 | -0.114509 | -18.025 |
| w14 | 19 | 0.142088 | 29.571 |
| w15 | 22 | 0.110361 | 19.205 |
| w16 | 25 | -0.10765 | -3.447 |
| w17 | 36 | 0.185107 | 43.23 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 15 | 0.007348 | -2.536 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 38 | 0.01204 | -8.659 |
| w26 | 31 | -0.093639 | -7.943 |
| w27 | 33 | -0.123168 | -13.679 |
| w28 | 42 | -0.043377 | -18.825 |
| w29 | 12 | 0.020873 | 2.467 |
| w30 | 26 | -0.127818 | -1.928 |
| w31 | 50 | -0.181935 | -36.702 |
| w32 | 16 | 0.048411 | 10.894 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 30 | -0.019039 | -17.248 |
| w26 | 49 | 0.002558 | -20.164 |
| w27 | 11 | 0.05577 | 9.253 |
| w28 | 50 | 0.007676 | -18.322 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | 0.134364 | 9.41 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 25 | 0.053491 | 0.766 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | -0.091648 | -12.868 |
| w23 | 4 | 0.030387 | -0.151 |
| w24 | 10 | -0.038352 | -0.973 |
| w25 | 52 | 0.026416 | 7.321 |
| w26 | 29 | 0.123676 | 4.198 |
| w27 | 2 | -0.050735 | -1.825 |
| w28 | 34 | -0.047726 | -23.662 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 42 | 0.015 | -2.491 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 23 | 0.030946 | -7.114 |
| w21 | 18 | -0.005734 | 0.852 |
| w22 | 9 | 0.092186 | 13.366 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 24 | -0.078661 | -4.547 |
| w26 | 50 | -0.068091 | -30.221 |
| w27 | 22 | -0.110242 | -1.802 |
| w28 | 37 | -0.007612 | -12.268 |
| w29 | 3 | -0.149414 | -9.023 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 21 | 0.003041 | -2.342 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.008316 | 0.048 |
| w23 | 2 | -0.006277 | 0.449 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.05336 | -5.663 |
| w26 | 18 | -0.086083 | -11.035 |
| w27 | 24 | -0.048637 | -5.672 |
| w28 | 49 | 0.016793 | 6.011 |
| w29 | 7 | 0.026167 | 5.491 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 52 | 0.057346 | 30.647 |
| w26 | 22 | 0.030109 | -6.264 |
| w27 | 0 | None | 0.0 |
| w28 | 25 | 0.081936 | 0.164 |
| w29 | 13 | -0.034186 | -5.817 |
| w30 | 15 | -0.025435 | -6.69 |
| w31 | 1 | -0.011325 | -1.003 |
| w32 | 25 | 0.000782 | 15.626 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 36 | -0.013144 | 18.045 |
| w5 | 47 | -0.041678 | 25.134 |
| w6 | 26 | -0.086814 | -10.875 |
| w7 | 29 | -0.004993 | -0.545 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 44 | 0.022163 | 23.135 |
| w11 | 20 | -0.024765 | -5.484 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.054622 | 4.599 |
| w14 | 16 | 0.010309 | 9.314 |
| w15 | 31 | 0.163133 | 67.964 |
| w16 | 38 | -0.043545 | 3.118 |
| w17 | 44 | 0.162936 | 42.444 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 26 | -0.048203 | -15.845 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 15 | -0.150259 | -22.52 |
| w24 | 12 | 0.055428 | 4.036 |
| w25 | 9 | -0.055274 | -5.15 |
| w26 | 23 | 0.011765 | -9.737 |
| w27 | 20 | -0.080721 | -11.59 |
| w28 | 43 | -0.022866 | -12.938 |
| w29 | 12 | 0.063139 | 9.102 |
| w30 | 15 | -0.001103 | -4.953 |
| w31 | 1 | -0.00635 | -0.779 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 43 | 0.052394 | 1.966 |
| w21 | 6 | 0.081429 | 3.442 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | -0.047764 | -12.832 |
| w26 | 27 | 0.015156 | 4.456 |
| w27 | 45 | -0.121286 | -10.029 |
| w28 | 44 | 0.104455 | 5.642 |
| w29 | 8 | 0.137713 | 20.168 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.033098 | -1.802 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 40 | 0.19939 | 66.418 |
| w15 | 9 | 0.05149 | 7.648 |
| w16 | 39 | 0.048391 | 38.32 |
| w17 | 38 | 0.095441 | 40.012 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 28 | 0.142545 | 19.713 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 46 | 0.075084 | -2.974 |
| w26 | 19 | 0.031051 | -2.436 |
| w27 | 12 | -0.10634 | -7.298 |
| w28 | 45 | -0.018472 | -12.657 |
| w29 | 13 | 0.00382 | -0.055 |
| w30 | 3 | -0.002973 | -1.091 |
| w31 | 2 | -0.019403 | -1.172 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 20 | 0.08072 | 14.839 |
| w2 | 19 | -0.085461 | -7.663 |
| w3 | 2 | -0.019476 | 0.248 |
| w4 | 21 | -0.009683 | -3.626 |
| w5 | 36 | 0.062707 | 63.494 |
| w6 | 38 | -0.181993 | -16.568 |
| w7 | 43 | 0.065277 | 6.211 |
| w8 | 1 | 0.051129 | 0.496 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | 0.027832 | 4.583 |
| w11 | 25 | -0.170566 | -18.791 |
| w12 | 16 | -0.090453 | -17.809 |
| w13 | 9 | 0.054319 | 4.274 |
| w14 | 13 | 0.011562 | 9.969 |
| w15 | 0 | None | 0.0 |
| w16 | 38 | 0.026432 | 23.009 |
| w17 | 47 | 0.200393 | 44.835 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 23 | 0.054975 | -6.475 |
| w21 | 4 | 0.014322 | 0.097 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 41 | 0.024111 | 14.57 |
| w26 | 33 | -0.017462 | -10.41 |
| w27 | 20 | -0.020268 | 6.3 |
| w28 | 11 | 0.167907 | 17.218 |
| w29 | 9 | -0.045414 | -3.836 |
| w30 | 0 | None | 0.0 |
| w31 | 25 | 0.052349 | 5.51 |
| w32 | 2 | -0.012816 | -1.463 |


## The regime (common/regime.md, A regime's measures)

27029 coin-days, 4051 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 67 of 414 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.1 % | 188 | 38.0 | 49.1 | 2162 | 0.045 % |
| choppy | 23.3 % | 252 | 22.0 | 25.0 | 828 | 0.206 % |
| falling | 42.6 % | 196 | 47.5 | 58.7 | 1061 | 0.159 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 36 of 388 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.7 % | 210 | 65.5 | 62.7 | 0 | - |
| agitated | 33.2 % | 170 | 41.0 | 52.9 | 4051 | 0.108 % |
| unknown | 18.0 % | 230 | 19.0 | 21.2 | 0 | - |

**Regime**: false changes 77 of 717 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.3 % | 104 | 20.0 | 29.4 | 0 | - |
| rising agitated | 17.2 % | 112 | 30.0 | 41.5 | 2162 | 0.045 % |
| choppy calm | 11.9 % | 152 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 6.9 % | 94 | 19.0 | 19.9 | 828 | 0.206 % |
| falling calm | 25.4 % | 163 | 28.0 | 42.2 | 0 | - |
| falling agitated | 9.1 % | 84 | 23.5 | 29.4 | 1061 | 0.159 % |
| unknown | 18.0 % | 230 | 19.0 | 21.2 | 0 | - |
