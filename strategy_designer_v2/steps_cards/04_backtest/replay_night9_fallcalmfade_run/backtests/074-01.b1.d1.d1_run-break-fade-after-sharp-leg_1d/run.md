# Backtest of 074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d

- Plan: `../../../../03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | -0.099305 | -6.699 |
| w2 | 8 | 0.110959 | 12.637 |
| w3 | 11 | -0.015544 | -1.706 |
| w4 | 1 | 0.006236 | -0.064 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | 0.034487 | 0.232 |
| w7 | 12 | 0.141895 | 13.653 |
| w8 | 4 | 0.016391 | -1.469 |
| w9 | 3 | 0.041827 | 1.231 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.030358 | -0.187 |
| w14 | 11 | 0.133083 | 29.527 |
| w15 | 0 | None | 0.0 |
| w16 | 5 | 0.003237 | 0.515 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | 0.100522 | 3.392 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.006787 | 0.029 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | -0.076027 | -2.91 |
| w2 | 10 | 0.18341 | 24.694 |
| w3 | 10 | 0.140876 | 9.403 |
| w4 | 1 | -0.02418 | -0.169 |
| w5 | 0 | None | 0.0 |
| w6 | 5 | 0.020553 | -1.088 |
| w7 | 9 | 0.25008 | 30.608 |
| w8 | 7 | 0.079531 | 1.028 |
| w9 | 8 | 0.220514 | 14.603 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 13 | 0.259848 | 46.887 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | -0.010654 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.002217 | -0.03 |
| w21 | 4 | -0.061011 | -7.249 |
| w22 | 5 | 0.027606 | 1.593 |
| w23 | 2 | -0.034201 | -1.162 |
| w24 | 2 | -0.020352 | -0.246 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | 0.086942 | 7.538 |
| w2 | 8 | 0.001237 | 2.211 |
| w3 | 6 | 0.092702 | 3.08 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 7 | -0.039783 | -3.261 |
| w7 | 9 | 0.254718 | 29.0 |
| w8 | 3 | 0.080378 | 1.198 |
| w9 | 10 | -0.019203 | -2.371 |
| w10 | 4 | -0.025829 | -2.599 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | -0.029907 | -0.652 |
| w13 | 0 | None | 0.0 |
| w14 | 11 | 0.218521 | 35.328 |
| w15 | 0 | None | 0.0 |
| w16 | 3 | -0.031871 | -0.983 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.065867 | -2.889 |
| w19 | 1 | 0.01967 | 0.776 |
| w20 | 4 | 0.173512 | 11.414 |
| w21 | 3 | -0.0257 | -4.471 |
| w22 | 3 | 0.067366 | 3.588 |
| w23 | 1 | -0.053296 | -0.932 |
| w24 | 3 | 0.036291 | 1.191 |

- XMRUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.10375 | 5.512 |
| w2 | 2 | -0.041011 | -2.539 |
| w3 | 6 | 0.082762 | 2.707 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.047277 | -3.769 |
| w7 | 9 | 0.28069 | 19.553 |
| w8 | 3 | 0.070543 | 0.954 |
| w9 | 8 | 0.08457 | 5.929 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.075431 | -3.792 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | 0.050183 | 7.606 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | -0.042552 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.012259 | -0.165 |
| w19 | 6 | -0.096392 | -8.151 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |

- XRPUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.048636 | 4.533 |
| w2 | 2 | -0.164954 | 17.205 |
| w3 | 0 | None | 0.0 |
| w4 | 2 | 0.037157 | 0.294 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 10 | 0.122685 | 13.324 |
| w8 | 8 | 0.065688 | 3.477 |
| w9 | 10 | 0.051464 | 6.168 |
| w10 | 8 | -0.002795 | -1.431 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | -0.070872 | -6.193 |
| w15 | 3 | 0.005767 | 0.083 |
| w16 | 3 | -0.026607 | -0.627 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.029046 | 0.482 |
| w19 | 2 | -0.013004 | -0.619 |
| w20 | 7 | 0.156332 | 14.693 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.028083 | 0.0 |
| w24 | 8 | -0.085777 | -3.136 |

- ZECUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | 0.022412 | 0.812 |
| w2 | 9 | 0.170817 | 12.117 |
| w3 | 12 | -0.01059 | -0.345 |
| w4 | 7 | 0.018848 | -0.446 |
| w5 | 9 | 0.021744 | 3.879 |
| w6 | 3 | -0.021929 | -1.622 |
| w7 | 10 | 0.045876 | 3.504 |
| w8 | 8 | -0.000681 | -0.126 |
| w9 | 11 | 0.035596 | 4.068 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | -0.052201 | -1.113 |
| w13 | 2 | -0.012088 | -0.483 |
| w14 | 13 | 0.120467 | 14.187 |
| w15 | 1 | 0.095846 | -0.109 |
| w16 | 0 | 0.002242 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.029558 | 0.921 |
| w19 | 2 | -0.036175 | -0.901 |
| w20 | 2 | 0.09095 | 1.446 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.03256 | 1.88 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

17524 coin-days, 488 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 304 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.0 % | 136 | 35.0 | 46.4 | 0 | - |
| choppy | 26.0 % | 186 | 21.0 | 24.5 | 0 | - |
| falling | 38.0 % | 126 | 35.0 | 52.8 | 488 | 0.736 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 22 of 259 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 134 | 63.0 | 59.8 | 287 | 0.928 % |
| agitated | 33.9 % | 112 | 44.0 | 53.1 | 112 | 0.027 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 89 | 1.011 % |

**Regime**: false changes 57 of 483 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 78 | 19.0 | 30.1 | 0 | - |
| rising agitated | 15.4 % | 73 | 27.0 | 37.0 | 0 | - |
| choppy calm | 11.3 % | 95 | 19.0 | 20.9 | 0 | - |
| choppy agitated | 9.0 % | 80 | 19.5 | 19.6 | 0 | - |
| falling calm | 21.1 % | 87 | 27.0 | 42.4 | 287 | 0.928 % |
| falling agitated | 9.6 % | 57 | 29.0 | 29.4 | 112 | 0.027 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 89 | 1.011 % |
