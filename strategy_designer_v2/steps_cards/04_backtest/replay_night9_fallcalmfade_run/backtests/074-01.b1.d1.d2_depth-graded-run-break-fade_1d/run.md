# Backtest of 074-01.b1.d1.d2_depth-graded-run-break-fade_1d

- Plan: `../../../../03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.d1.d2_depth-graded-run-break-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | -0.098393 | -9.556 |
| w2 | 12 | 0.066217 | 10.736 |
| w3 | 19 | -0.108342 | -11.7 |
| w4 | 1 | 0.006236 | -0.178 |
| w5 | 0 | None | 0.0 |
| w6 | 5 | 0.061964 | 1.167 |
| w7 | 16 | 0.112158 | 14.28 |
| w8 | 9 | 0.058363 | -1.142 |
| w9 | 6 | -0.041706 | -1.856 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.038097 | -1.355 |
| w14 | 16 | 0.070309 | 24.756 |
| w15 | 0 | None | 0.0 |
| w16 | 8 | 0.027579 | 3.593 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | 0.081142 | 4.744 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.0729 | -1.629 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.053473 | -2.414 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | -0.024844 | -1.598 |
| w2 | 15 | 0.146586 | 25.45 |
| w3 | 18 | 0.086071 | 8.75 |
| w4 | 1 | -0.02418 | -0.255 |
| w5 | 0 | None | 0.0 |
| w6 | 7 | -0.005526 | -5.039 |
| w7 | 12 | 0.239901 | 35.204 |
| w8 | 11 | 0.116179 | 3.812 |
| w9 | 15 | 0.135905 | 15.816 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.112332 | -3.103 |
| w14 | 20 | 0.212668 | 49.989 |
| w15 | 0 | None | 0.0 |
| w16 | 4 | 0.041163 | 2.127 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.002217 | -0.048 |
| w21 | 6 | -0.060772 | -11.094 |
| w22 | 9 | 0.138241 | 12.138 |
| w23 | 4 | 0.001066 | -1.266 |
| w24 | 4 | -0.011528 | -0.082 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 15 | 0.109436 | 12.433 |
| w2 | 15 | -0.02851 | -0.21 |
| w3 | 9 | 0.05877 | 0.703 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 14 | 0.019924 | -2.673 |
| w7 | 15 | 0.185576 | 25.463 |
| w8 | 3 | 0.080358 | 2.169 |
| w9 | 14 | -0.069966 | -7.985 |
| w10 | 10 | 0.081925 | 5.082 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.036088 | -1.676 |
| w13 | 0 | None | 0.0 |
| w14 | 18 | 0.227713 | 46.441 |
| w15 | 0 | None | 0.0 |
| w16 | 8 | 0.005501 | -0.662 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.070837 | -5.037 |
| w19 | 2 | 0.010825 | 0.077 |
| w20 | 5 | 0.137763 | 10.348 |
| w21 | 5 | -0.050453 | -8.828 |
| w22 | 3 | 0.058715 | 3.479 |
| w23 | 8 | -0.008954 | -3.264 |
| w24 | 6 | -0.010845 | -0.32 |

- XMRUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | 0.092548 | 5.527 |
| w2 | 6 | -0.008242 | -2.098 |
| w3 | 10 | 0.111539 | 6.963 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.058845 | -5.507 |
| w7 | 12 | 0.295236 | 30.82 |
| w8 | 7 | 0.022697 | -1.875 |
| w9 | 13 | -0.031167 | -1.838 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.086071 | -5.187 |
| w13 | 1 | -0.16931 | -4.095 |
| w14 | 15 | 0.070563 | 12.274 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.018042 | -0.663 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.033299 | -2.007 |
| w19 | 8 | -0.10192 | -12.131 |
| w20 | 1 | -0.008578 | -0.433 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |

- XRPUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | 0.044413 | 4.966 |
| w2 | 2 | -0.14756 | 16.86 |
| w3 | 0 | -0.004545 | 0.0 |
| w4 | 2 | 0.035604 | 0.575 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 11 | 0.119468 | 17.228 |
| w8 | 19 | 0.15361 | 13.176 |
| w9 | 16 | 0.044899 | 6.508 |
| w10 | 11 | 0.017687 | -1.759 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.106632 | -3.256 |
| w14 | 10 | -0.052197 | -8.967 |
| w15 | 8 | 0.004076 | -0.003 |
| w16 | 8 | 0.004364 | -0.251 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.042623 | 2.065 |
| w19 | 2 | -0.011886 | -0.771 |
| w20 | 9 | 0.162437 | 19.172 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.03817 | -2.5 |
| w24 | 10 | -0.058181 | -3.286 |

- ZECUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | 0.030215 | 1.965 |
| w2 | 11 | 0.121462 | 10.27 |
| w3 | 19 | 0.011886 | 3.923 |
| w4 | 15 | 0.093846 | 7.018 |
| w5 | 13 | -0.033313 | -1.776 |
| w6 | 6 | -0.04848 | -5.481 |
| w7 | 16 | 0.086946 | 10.488 |
| w8 | 18 | 0.072463 | 3.686 |
| w9 | 18 | 0.01622 | 3.367 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.02389 | -1.635 |
| w13 | 3 | -0.053371 | -3.058 |
| w14 | 18 | 0.136029 | 23.048 |
| w15 | 4 | 0.071217 | 3.057 |
| w16 | 3 | 0.00836 | -0.462 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.037647 | 1.456 |
| w19 | 5 | -0.018568 | -1.466 |
| w20 | 6 | 0.064577 | 2.592 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.046529 | 3.715 |
| w23 | 2 | -0.030236 | -1.187 |
| w24 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

17524 coin-days, 812 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 304 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.0 % | 136 | 35.0 | 46.4 | 0 | - |
| choppy | 26.0 % | 186 | 21.0 | 24.5 | 0 | - |
| falling | 38.0 % | 126 | 35.0 | 52.8 | 812 | 0.496 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 22 of 259 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 134 | 63.0 | 59.8 | 474 | 0.647 % |
| agitated | 33.9 % | 112 | 44.0 | 53.1 | 185 | -0.033 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 153 | 0.668 % |

**Regime**: false changes 57 of 483 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 78 | 19.0 | 30.1 | 0 | - |
| rising agitated | 15.4 % | 73 | 27.0 | 37.0 | 0 | - |
| choppy calm | 11.3 % | 95 | 19.0 | 20.9 | 0 | - |
| choppy agitated | 9.0 % | 80 | 19.5 | 19.6 | 0 | - |
| falling calm | 21.1 % | 87 | 27.0 | 42.4 | 474 | 0.647 % |
| falling agitated | 9.6 % | 57 | 29.0 | 29.4 | 185 | -0.033 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 153 | 0.668 % |
