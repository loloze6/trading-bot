# Backtest of 101-01.b2_deep-slip-ten-day-decline_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/101-01.b2_deep-slip-ten-day-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | -0.051857 | -10.35 |
| w2 | 15 | 0.059208 | -21.708 |
| w3 | 25 | -0.133924 | -51.261 |
| w4 | 1 | 0.250575 | 27.455 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.011966 | -3.887 |
| w11 | 7 | -0.165073 | -48.111 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.065201 | 19.279 |
| w14 | 15 | -0.03245 | -18.07 |
| w15 | 24 | 0.103772 | -40.658 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | 0.120885 | 26.396 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.010061 | -21.854 |
| w23 | 36 | 0.014118 | 11.171 |
| w24 | 13 | -0.205665 | -28.403 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.054572 | -1.88 |
| w28 | 15 | -0.132896 | -5.113 |
| w29 | 18 | 0.038445 | -6.216 |
| w30 | 15 | -0.048632 | -22.523 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 28 | -0.054801 | 17.553 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.066325 | 4.548 |
| w23 | 14 | 0.014238 | 44.594 |
| w24 | 10 | -0.207911 | -48.269 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.031309 | 2.266 |
| w30 | 17 | -0.078458 | 6.617 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 21 | 0.072401 | 2.287 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.117784 | 21.783 |
| w14 | 13 | -0.156727 | -46.144 |
| w15 | 8 | -0.036788 | -11.023 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.062871 | 4.664 |
| w20 | 2 | 0.098493 | 21.416 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.041329 | 6.441 |
| w23 | 6 | 0.012018 | 5.547 |
| w24 | 18 | -0.07017 | -9.624 |
| w25 | 1 | 0.1145 | 19.234 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.150713 | 18.188 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.04918 | -3.872 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | -0.076746 | -8.575 |
| w25 | 0 | -0.112366 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.048923 | 2.851 |
| w30 | 16 | -0.116704 | -8.557 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.010967 | 11.464 |
| w24 | 4 | -0.195139 | -8.617 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.278677 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.001458 | 0.961 |
| w18 | 5 | 0.052112 | 7.632 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.091018 | 16.214 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.001553 | -7.697 |
| w25 | 3 | 0.138796 | 9.997 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.012726 | 0.724 |
| w30 | 15 | -0.090475 | -8.096 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.160417 | 15.776 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.008198 | 3.562 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 11 | 0.053527 | -17.92 |
| w23 | 27 | -0.06774 | -3.871 |
| w24 | 30 | 0.063569 | -60.157 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.147769 | 15.025 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.068055 | 6.812 |
| w30 | 13 | -0.031806 | -9.463 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.133789 | 20.765 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 3 | 0.041961 | 1.799 |
| w11 | 18 | -0.032926 | -11.162 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.127755 | 0.0 |
| w14 | 3 | 0.037854 | 6.024 |
| w15 | 1 | 0.378333 | 23.811 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.108895 | 9.137 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.104462 | -32.347 |
| w25 | 0 | 0.121717 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.047956 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.049447 | -18.869 |
| w30 | 21 | 0.055115 | 2.248 |
| w31 | 1 | 0.139309 | 15.447 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 19 | 0.077319 | -80.465 |
| w5 | 0 | None | 0.0 |
| w6 | 17 | -0.140168 | -61.95 |
| w7 | 6 | 0.114046 | -5.13 |
| w8 | 2 | 0.059953 | 2.135 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.033191 | 1.412 |
| w11 | 35 | 0.021007 | -39.259 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.039678 | 4.552 |
| w14 | 16 | -0.050626 | -46.087 |
| w15 | 5 | 0.139167 | -12.591 |
| w16 | 3 | -0.074436 | -14.226 |
| w17 | 0 | None | 0.0 |
| w18 | 32 | -0.062614 | -15.447 |
| w19 | 6 | 0.096754 | 11.825 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.032356 | -20.418 |
| w23 | 37 | -0.024216 | 12.507 |
| w24 | 12 | -0.103326 | -15.886 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.058768 | -9.668 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 16 | -0.01533 | 2.131 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.11823 | 9.245 |
| w23 | 16 | 0.040476 | -0.076 |
| w24 | 43 | -0.093021 | -54.451 |
| w25 | 16 | 0.143317 | 9.543 |
| w26 | 8 | 0.169178 | 1.583 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.029824 | -20.949 |
| w30 | 20 | -0.027301 | 10.79 |
| w31 | 9 | 0.036601 | -4.767 |
| w32 | 39 | 0.101765 | -16.13 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.078516 | -1.828 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | 0.030931 | 2.336 |
| w15 | 20 | 0.047795 | -34.967 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.048877 | -3.424 |
| w18 | 7 | 0.131997 | 23.69 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.040573 | 0.0 |
| w22 | 0 | 0.035953 | 0.0 |
| w23 | 0 | -0.133476 | 0.0 |
| w24 | 16 | 0.051579 | 4.552 |
| w25 | 4 | 0.031436 | 2.907 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.045762 | -1.091 |
| w30 | 16 | -0.007792 | 7.892 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 3914 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 3658 | -0.173 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 256 | 0.073 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 3730 | -0.143 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 184 | -0.436 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 3512 | -0.152 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 218 | 0.008 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 184 | -0.436 % |
