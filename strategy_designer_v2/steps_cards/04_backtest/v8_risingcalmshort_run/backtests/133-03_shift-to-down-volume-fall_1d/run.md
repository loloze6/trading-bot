# Backtest of 133-03_shift-to-down-volume-fall_1d

- Plan: `../../../../03_test_plan/v8_risingcalmshort_run/plans/133-03_shift-to-down-volume-fall_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, XMRUSD, FILUSD, ADAUSD, BTCUSD, TRXUSD, NEARUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 6 | 0.133882 | 6.64 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 15 | -0.105223 | -8.472 |
| w15 | 17 | 0.028674 | 4.091 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.068071 | -3.946 |
| w18 | 19 | 0.021705 | 10.185 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.009152 | 0.0 |
| w22 | 0 | 0.048859 | 0.0 |
| w23 | 0 | -0.092511 | 0.0 |
| w24 | 25 | -0.053788 | -6.163 |
| w25 | 3 | 0.110431 | 11.12 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.046285 | 5.643 |
| w30 | 8 | -0.036703 | -1.067 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | 0.122758 | 11.793 |
| w16 | 5 | -0.138468 | -12.43 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.294148 | -21.215 |
| w19 | 12 | -0.016495 | 1.654 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | 0.061068 | -7.067 |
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

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 19 | 0.244112 | 32.419 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 25 | -0.115942 | -23.215 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.359999 | -25.944 |
| w19 | 4 | -0.009318 | 1.459 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.163065 | 11.07 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.044905 | -1.639 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.04393 | -0.245 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 13 | -0.018048 | -6.157 |
| w25 | 1 | -0.041023 | -3.099 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.037132 | 1.407 |
| w30 | 12 | -0.116091 | -5.448 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.032835 | -1.884 |
| w24 | 1 | 0.024783 | -0.964 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.313605 | 1.553 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | 0.005954 | 0.737 |
| w18 | 6 | 0.044816 | 1.796 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.009751 | -1.175 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.013433 | -5.831 |
| w25 | 1 | 0.120596 | 7.759 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.004121 | -0.343 |
| w30 | 15 | 0.011979 | 1.77 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 23 | 0.133008 | 16.244 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.084272 | 10.728 |
| w14 | 23 | -0.072552 | -16.801 |
| w15 | 23 | -0.007589 | -6.465 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.0579 | 4.0 |
| w20 | 1 | 0.098493 | 1.686 |
| w21 | 0 | None | 0.0 |
| w22 | 25 | 0.000788 | -7.879 |
| w23 | 14 | -0.018466 | -0.73 |
| w24 | 20 | 0.018956 | -4.78 |
| w25 | 1 | 0.107196 | 17.971 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.125775 | 19.07 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.132512 | -18.656 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.022077 | -4.599 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 28 | -0.0774 | 2.384 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.087696 | 5.984 |
| w23 | 20 | -0.073588 | -2.723 |
| w24 | 7 | 0.019206 | -5.628 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.02576 | 1.088 |
| w30 | 15 | -0.041018 | -1.305 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 13 | -0.077601 | -9.049 |
| w2 | 28 | -0.00924 | -14.929 |
| w3 | 28 | -0.083524 | -22.381 |
| w4 | 7 | 0.061283 | 0.774 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.028031 | -0.386 |
| w11 | 3 | -0.126 | -5.422 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.017409 | 4.857 |
| w14 | 27 | -0.046174 | -13.826 |
| w15 | 44 | 0.012879 | -25.034 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 29 | -0.00015 | -1.186 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 39 | 0.153074 | 1.943 |
| w23 | 49 | -0.024917 | 0.289 |
| w24 | 18 | 0.002003 | -9.591 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.033251 | -14.628 |
| w28 | 10 | 0.013796 | 0.968 |
| w29 | 33 | 0.00622 | -3.863 |
| w30 | 18 | 0.023512 | 8.927 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 36 | -0.085087 | -7.519 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.053671 | 5.528 |
| w23 | 29 | -0.050729 | -7.375 |
| w24 | 57 | -0.045406 | -26.535 |
| w25 | 20 | 0.092427 | 12.147 |
| w26 | 11 | 0.113411 | 9.297 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.022121 | -21.953 |
| w30 | 26 | -0.125199 | -11.126 |
| w31 | 11 | -0.022155 | -2.329 |
| w32 | 50 | 0.107225 | -0.976 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.140862 | 10.233 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.089717 | 4.164 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

26180 coin-days, 1555 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 71 of 400 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.8 % | 182 | 35.5 | 48.5 | 1544 | -0.088 % |
| choppy | 23.2 % | 246 | 21.5 | 24.7 | 11 | -0.696 % |
| falling | 43.0 % | 187 | 57.0 | 60.3 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 379 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 206 | 62.5 | 61.0 | 1548 | -0.091 % |
| agitated | 33.6 % | 165 | 45.0 | 53.3 | 0 | - |
| unknown | 18.4 % | 223 | 19.0 | 21.6 | 7 | -0.411 % |

**Regime**: false changes 75 of 696 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.2 % | 96 | 22.0 | 30.6 | 1537 | -0.087 % |
| rising agitated | 16.9 % | 111 | 30.0 | 39.9 | 0 | - |
| choppy calm | 11.4 % | 140 | 19.0 | 21.4 | 11 | -0.696 % |
| choppy agitated | 7.3 % | 105 | 19.0 | 18.3 | 0 | - |
| falling calm | 25.3 % | 156 | 28.0 | 42.5 | 0 | - |
| falling agitated | 9.3 % | 80 | 25.5 | 30.6 | 0 | - |
| unknown | 18.4 % | 223 | 19.0 | 21.6 | 7 | -0.411 % |
