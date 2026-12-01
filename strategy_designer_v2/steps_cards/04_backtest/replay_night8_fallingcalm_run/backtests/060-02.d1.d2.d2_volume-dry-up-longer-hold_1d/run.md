# Backtest of 060-02.d1.d2.d2_volume-dry-up-longer-hold_1d

- Plan: `../../../../03_test_plan/replay_night8_fallingcalm_run/plans/060-02.d1.d2.d2_volume-dry-up-longer-hold_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | 0.154402 | -1.202 |
| w2 | 13 | 0.071684 | 15.905 |
| w3 | 12 | 0.045373 | 4.921 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 11 | 0.113893 | 40.138 |
| w8 | 4 | 0.058359 | -0.294 |
| w9 | 4 | 0.060982 | 19.721 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.093658 | 6.17 |
| w14 | 9 | 0.032843 | 17.749 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.026149 | 6.678 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.027318 | -19.322 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.203582 | 4.396 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | 0.124343 | 12.893 |
| w2 | 14 | 0.040029 | -14.607 |
| w3 | 9 | 0.032405 | 14.478 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 11 | 0.165008 | 44.965 |
| w8 | 8 | -0.010822 | -8.051 |
| w9 | 10 | 0.036486 | 9.539 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.182225 | 36.16 |
| w14 | 11 | 0.055025 | 41.64 |
| w15 | 0 | None | 0.0 |
| w16 | 4 | 0.000688 | 0.608 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.104648 | -2.038 |
| w21 | 2 | 0.041393 | 4.434 |
| w22 | 9 | 0.02946 | -13.185 |
| w23 | 3 | -0.134262 | -24.311 |
| w24 | 5 | 0.08694 | 0.271 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | -0.017687 | -4.811 |
| w2 | 13 | -0.012513 | -18.061 |
| w3 | 5 | 0.121672 | -1.177 |
| w4 | 0 | None | 0.0 |
| w5 | 3 | 0.008194 | 4.272 |
| w6 | 3 | 0.008849 | -2.582 |
| w7 | 14 | 0.130032 | 39.676 |
| w8 | 2 | 0.053401 | -4.772 |
| w9 | 15 | -0.124149 | 25.202 |
| w10 | 4 | -0.068524 | 0.972 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.083987 | 15.237 |
| w13 | 2 | 0.035926 | -4.017 |
| w14 | 12 | 0.126833 | 26.855 |
| w15 | 0 | None | 0.0 |
| w16 | 7 | -0.065796 | -38.907 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.038487 | -15.143 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | 0.095078 | -0.573 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.062775 | -14.775 |
| w23 | 2 | -0.138082 | -1.178 |
| w24 | 3 | 0.02212 | -1.396 |

- XMRUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | -0.240815 | -26.614 |
| w2 | 4 | -0.088898 | -7.122 |
| w3 | 9 | 0.077287 | 7.35 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | 0.042477 | 0.0 |
| w6 | 2 | 0.162793 | 2.014 |
| w7 | 12 | 0.219525 | 37.374 |
| w8 | 5 | 0.064678 | -1.636 |
| w9 | 11 | -0.127104 | -1.436 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | 0.060245 | 6.649 |
| w13 | 4 | -0.092296 | -10.001 |
| w14 | 14 | 0.039572 | 13.701 |
| w15 | 0 | None | 0.0 |
| w16 | 6 | 0.037889 | 37.203 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.019148 | -12.959 |
| w19 | 6 | 0.037459 | 5.491 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |

- XRPUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | 0.089736 | -3.388 |
| w2 | 5 | -0.016288 | 12.868 |
| w3 | 0 | 0.003223 | 0.0 |
| w4 | 3 | 0.014728 | -11.415 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | -0.046247 | 21.37 |
| w8 | 7 | 0.022731 | 5.328 |
| w9 | 9 | 0.015764 | 11.583 |
| w10 | 4 | 0.005998 | -4.905 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.167522 | -14.885 |
| w14 | 9 | -0.033864 | 59.975 |
| w15 | 9 | -0.023438 | -7.698 |
| w16 | 7 | 0.041568 | -9.537 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.034716 | -19.081 |
| w19 | 2 | -0.026312 | -1.679 |
| w20 | 10 | 0.048942 | 28.867 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.02011 | 9.542 |

- ZECUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | -0.252604 | -26.258 |
| w2 | 10 | -0.014999 | -30.936 |
| w3 | 17 | -0.02914 | 18.047 |
| w4 | 7 | -0.087775 | -19.663 |
| w5 | 14 | 0.128694 | 72.568 |
| w6 | 2 | -0.021926 | -2.98 |
| w7 | 9 | -0.064448 | -33.527 |
| w8 | 7 | -0.052803 | -4.736 |
| w9 | 12 | -0.182138 | -10.14 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.0343 | 19.354 |
| w13 | 3 | 0.104439 | -1.856 |
| w14 | 14 | -0.024552 | -9.749 |
| w15 | 6 | -0.044315 | 22.716 |
| w16 | 7 | 0.041172 | 108.415 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.013149 | -6.123 |
| w19 | 4 | -0.020087 | -1.594 |
| w20 | 7 | 0.059358 | -15.044 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.063684 | 17.984 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

17524 coin-days, 4535 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 304 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.0 % | 136 | 35.0 | 46.4 | 0 | - |
| choppy | 26.0 % | 186 | 21.0 | 24.5 | 234 | -0.153 % |
| falling | 38.0 % | 126 | 35.0 | 52.8 | 4301 | 0.099 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 22 of 259 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 134 | 63.0 | 59.8 | 2483 | 0.174 % |
| agitated | 33.9 % | 112 | 44.0 | 53.1 | 1119 | -0.030 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 933 | -0.007 % |

**Regime**: false changes 57 of 483 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 78 | 19.0 | 30.1 | 0 | - |
| rising agitated | 15.4 % | 73 | 27.0 | 37.0 | 0 | - |
| choppy calm | 11.3 % | 95 | 19.0 | 20.9 | 122 | 0.106 % |
| choppy agitated | 9.0 % | 80 | 19.5 | 19.6 | 71 | -0.366 % |
| falling calm | 21.1 % | 87 | 27.0 | 42.4 | 2361 | 0.177 % |
| falling agitated | 9.6 % | 57 | 29.0 | 29.4 | 1048 | -0.007 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 933 | -0.007 % |
