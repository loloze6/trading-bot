# Backtest of 133-06.b2.b1.b3.d3_agitated-crash-laggard-hold_1d

- Plan: `../../../../03_test_plan/n1218_strongweak_run/plans/133-06.b2.b1.b3.d3_agitated-crash-laggard-hold_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP as LTCUSD, ADAUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, TRXUSD, LDOUSD, ATOMUSD, DOTUSD, FILUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 5 | 0.015199 | 16.191 |
| w5 | 17 | 0.014211 | 10.289 |
| w6 | 9 | 0.12843 | 18.04 |
| w7 | 7 | -0.082404 | -5.974 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.053691 | 6.997 |
| w11 | 2 | 0.017811 | 0.88 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.021065 | -0.553 |
| w14 | 1 | -0.039698 | 1.296 |
| w15 | 7 | -0.081517 | -12.613 |
| w16 | 11 | -0.036287 | 2.552 |
| w17 | 9 | 0.222627 | -0.829 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | -0.112738 | 16.132 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.027812 | 0.385 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.21469 | -7.013 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.150429 | -1.068 |
| w28 | 9 | -0.098878 | 0.822 |
| w29 | 2 | 0.038238 | 4.468 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 6 | 0.092473 | 5.329 |
| w15 | 0 | None | 0.0 |
| w16 | 6 | 0.177232 | 28.509 |
| w17 | 8 | -0.025677 | 4.983 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.016561 | 3.047 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.11412 | -16.833 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.107366 | -0.011 |
| w28 | 14 | 0.036533 | -6.218 |
| w29 | 2 | -0.00502 | 1.423 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.003795 | -2.871 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.16988 | 9.707 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.17242 | 4.08 |
| w16 | 8 | 0.024397 | 8.057 |
| w17 | 15 | 0.329588 | -7.693 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.203219 | -20.605 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | None | -0.192 |
| w26 | 1 | 0.038746 | 12.547 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.206652 | -0.686 |
| w29 | 2 | -0.047883 | 5.288 |
| w30 | 2 | -0.058354 | -0.632 |
| w31 | 4 | 0.179874 | 7.177 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.038112 | -1.84 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.043141 | -3.702 |
| w26 | 1 | -0.091338 | -5.77 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.136102 | -16.384 |
| w29 | 5 | 0.064385 | 17.711 |
| w30 | 7 | 0.044179 | -1.305 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | -0.082275 | 11.654 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.031032 | -5.653 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.001393 | 6.99 |
| w25 | 12 | 0.10225 | 2.601 |
| w26 | 3 | -0.100429 | 0.897 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.115774 | -17.593 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | 0.210041 | 20.441 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | -0.076546 | 2.351 |
| w21 | 4 | 0.009276 | 0.094 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.12017 | 6.767 |
| w26 | 10 | -0.06068 | -3.234 |
| w27 | 3 | -0.150464 | -5.974 |
| w28 | 9 | 0.02075 | -0.605 |
| w29 | 2 | -0.013794 | 0.529 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.246247 | -4.685 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.01681 | 3.759 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.081072 | -14.486 |
| w26 | 5 | -0.023168 | -15.481 |
| w27 | 2 | 0.087703 | 0.328 |
| w28 | 16 | -0.099388 | -14.092 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.022221 | -1.718 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.03093 | 4.161 |
| w16 | 9 | -0.071456 | -2.664 |
| w17 | 16 | 0.106856 | 32.756 |
| w18 | 11 | -0.011949 | -2.834 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.007434 | -9.511 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.159813 | -7.351 |
| w28 | 5 | -0.045893 | -5.302 |
| w29 | 2 | -0.04448 | -0.619 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.012882 | 12.233 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.002325 | -21.321 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.06736 | -6.301 |
| w28 | 10 | -0.070945 | -9.262 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.035779 | 6.498 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 3 | -0.029461 | -6.592 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.016949 | -1.95 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.033189 | 9.421 |
| w26 | 4 | -0.018312 | 4.558 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | -0.232393 | -14.582 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.024786 | 31.524 |
| w31 | 2 | -0.033243 | -10.593 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.104958 | 3.749 |
| w14 | 1 | -0.072575 | 1.246 |
| w15 | 2 | 0.319003 | 5.703 |
| w16 | 11 | -0.018631 | 11.364 |
| w17 | 10 | 0.167358 | 11.351 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.005544 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.130684 | 3.086 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.075234 | -2.818 |
| w28 | 9 | 0.050338 | 5.597 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25203 coin-days, 965 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 54 of 371 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.5 % | 165 | 35.0 | 46.6 | 512 | 0.007 % |
| choppy | 23.4 % | 228 | 22.0 | 25.9 | 181 | -0.039 % |
| falling | 46.0 % | 185 | 63.0 | 62.7 | 272 | 0.509 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 368 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.9 % | 201 | 67.0 | 62.6 | 0 | - |
| agitated | 31.6 % | 160 | 40.0 | 49.8 | 960 | 0.132 % |
| unknown | 18.5 % | 214 | 19.0 | 21.8 | 5 | 1.516 % |

**Regime**: false changes 65 of 667 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 93 | 20.0 | 26.7 | 0 | - |
| rising agitated | 15.0 % | 100 | 27.0 | 37.9 | 511 | -0.004 % |
| choppy calm | 12.6 % | 146 | 19.0 | 21.7 | 0 | - |
| choppy agitated | 6.4 % | 81 | 19.0 | 19.9 | 180 | -0.046 % |
| falling calm | 27.5 % | 160 | 29.5 | 43.3 | 0 | - |
| falling agitated | 10.1 % | 80 | 30.0 | 31.9 | 269 | 0.512 % |
| unknown | 18.5 % | 214 | 19.0 | 21.8 | 5 | 1.516 % |
