# Backtest of 103-04_wide-day-low-close-rise_1d

- Plan: `../../../../03_test_plan/loop20261203b_r03_run/plans/103-04_wide-day-low-close-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | -0.358 | -14.216 |
| w16 | 16 | 0.061408 | 41.802 |
| w17 | 6 | 0.177807 | -5.078 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.178291 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.002934 | -0.131 |
| w27 | 6 | -0.10604 | -9.971 |
| w28 | 18 | 0.089563 | -7.634 |
| w29 | 9 | 0.118313 | 0.205 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | -0.007726 | 4.289 |
| w23 | 1 | 0.090884 | 4.788 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.104438 | -14.832 |
| w26 | 4 | -0.16936 | -12.784 |
| w27 | 9 | -0.005463 | 5.609 |
| w28 | 22 | 0.077885 | 28.945 |
| w29 | 4 | 0.073842 | 11.558 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | 0.043789 | 0.614 |
| w15 | 15 | 0.042612 | -5.814 |
| w16 | 23 | 0.284724 | 53.295 |
| w17 | 5 | 0.060102 | -32.086 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.039826 | 3.885 |
| w27 | 0 | None | 0.0 |
| w28 | 20 | 0.053731 | 21.821 |
| w29 | 13 | 0.029455 | -13.899 |
| w30 | 15 | -0.174464 | -5.31 |
| w31 | 5 | -0.102849 | 24.201 |
| w32 | 2 | -0.01748 | 5.589 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.007065 | -0.759 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.054531 | 3.257 |
| w25 | 16 | 0.021988 | 4.634 |
| w26 | 3 | -0.031282 | -0.905 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.009612 | -9.549 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | 0.022926 | -1.507 |
| w22 | 4 | 0.212424 | 4.301 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.124005 | -2.975 |
| w26 | 11 | 0.033162 | -8.896 |
| w27 | 6 | -0.136698 | -2.084 |
| w28 | 5 | -0.007295 | -15.008 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.214596 | -8.565 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.026554 | -12.761 |
| w29 | 8 | -0.044727 | -5.171 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | 0.064004 | 0.076 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.028248 | 3.905 |
| w28 | 9 | -0.014664 | -14.74 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.390341 | -18.814 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.041527 | 19.504 |
| w28 | 10 | 0.144515 | -4.071 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.079872 | 36.566 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | -0.03757 | -4.349 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | -0.000892 | 5.013 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.126558 | 3.181 |
| w28 | 7 | -0.049592 | -1.55 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | 0.164275 | 4.171 |
| w15 | 11 | 0.068589 | 16.784 |
| w16 | 14 | -0.034983 | 11.025 |
| w17 | 13 | 0.075285 | -11.957 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | 0.088562 | -5.221 |
| w26 | 13 | -0.090355 | -6.643 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.014378 | -5.643 |
| w29 | 3 | -0.099349 | 4.264 |
| w30 | 4 | -0.219698 | -7.882 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

19604 coin-days, 1352 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 45 of 301 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 132 | 35.5 | 47.9 | 1291 | 0.035 % |
| choppy | 23.7 % | 183 | 21.0 | 25.4 | 61 | 0.425 % |
| falling | 44.0 % | 147 | 61.0 | 58.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 282 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 147 | 67.0 | 65.0 | 0 | - |
| agitated | 32.8 % | 127 | 41.0 | 50.6 | 1335 | 0.045 % |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 17 | 0.625 % |

**Regime**: false changes 61 of 534 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.2 % | 80 | 22.0 | 30.0 | 0 | - |
| rising agitated | 14.5 % | 75 | 27.0 | 37.9 | 1274 | 0.027 % |
| choppy calm | 12.3 % | 109 | 19.0 | 22.1 | 0 | - |
| choppy agitated | 7.4 % | 73 | 19.0 | 19.8 | 61 | 0.425 % |
| falling calm | 24.2 % | 117 | 30.0 | 40.6 | 0 | - |
| falling agitated | 10.9 % | 72 | 22.5 | 29.7 | 0 | - |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 17 | 0.625 % |
