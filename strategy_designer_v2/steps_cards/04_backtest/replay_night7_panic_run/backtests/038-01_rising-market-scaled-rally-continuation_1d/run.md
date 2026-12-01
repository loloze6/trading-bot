# Backtest of 038-01_rising-market-scaled-rally-continuation_1d

- Plan: `../../../../03_test_plan/replay_night7_panic_run/plans/038-01_rising-market-scaled-rally-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 34 | 0.113171 | 34.193 |
| w5 | 34 | 0.035656 | 5.636 |
| w6 | 26 | 0.013861 | 14.836 |
| w7 | 0 | None | 0.0 |
| w8 | 4 | -0.122027 | -3.774 |
| w9 | 7 | 0.067275 | 2.994 |
| w10 | 38 | -0.067141 | 10.318 |
| w11 | 56 | 0.026028 | 35.992 |
| w12 | 16 | -0.271066 | -19.754 |
| w13 | 10 | -0.06484 | -6.153 |
| w14 | 0 | None | 0.0 |
| w15 | 47 | 0.100928 | 67.055 |
| w16 | 4 | -0.098754 | -11.434 |
| w17 | 58 | 0.041335 | 73.217 |
| w18 | 4 | -0.005124 | -7.022 |
| w19 | 51 | 0.102261 | 68.621 |
| w20 | 22 | -0.078836 | -11.246 |
| w21 | 28 | -0.027398 | 15.134 |
| w22 | 27 | -0.089838 | -16.525 |
| w23 | 46 | -0.046257 | -9.764 |
| w24 | 19 | 0.164777 | 14.522 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.002518 | -0.241 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 33 | -0.041793 | 5.487 |
| w5 | 28 | -0.045453 | -6.98 |
| w6 | 18 | -0.088117 | -8.594 |
| w7 | 2 | 0.016129 | -0.254 |
| w8 | 1 | -0.016824 | -0.02 |
| w9 | 0 | None | 0.0 |
| w10 | 41 | 0.092913 | 70.928 |
| w11 | 51 | -0.032126 | 55.856 |
| w12 | 58 | -0.131989 | -12.204 |
| w13 | 24 | 0.037597 | 4.961 |
| w14 | 0 | None | 0.0 |
| w15 | 42 | 0.06315 | 24.882 |
| w16 | 6 | -0.192146 | -20.868 |
| w17 | 52 | 0.044334 | 25.811 |
| w18 | 26 | -0.013323 | 3.073 |
| w19 | 50 | 0.115175 | 53.733 |
| w20 | 16 | 0.090227 | 8.824 |
| w21 | 16 | -0.125422 | -4.362 |
| w22 | 14 | -0.064303 | -16.716 |
| w23 | 16 | -0.060538 | 2.714 |
| w24 | 23 | -0.044555 | -12.555 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 10 | -0.083557 | -4.878 |
| w4 | 47 | -0.049749 | 0.286 |
| w5 | 9 | -0.042584 | -11.847 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 13 | -0.004647 | 5.14 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.021765 | -2.405 |
| w11 | 53 | -0.070319 | 16.576 |
| w12 | 3 | -0.161616 | -5.71 |
| w13 | 18 | -0.038392 | -10.279 |
| w14 | 0 | None | 0.0 |
| w15 | 43 | 0.04422 | 3.711 |
| w16 | 3 | -0.058647 | -13.204 |
| w17 | 26 | 0.071258 | 16.451 |
| w18 | 6 | 0.003137 | 1.538 |
| w19 | 19 | -0.06086 | 2.947 |
| w20 | 12 | -0.10481 | -8.647 |
| w21 | 13 | 0.065322 | 16.199 |
| w22 | 22 | -0.031789 | -11.645 |
| w23 | 10 | -0.131338 | -19.543 |
| w24 | 14 | -0.131805 | -18.522 |

- XMRUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 14 | -0.102142 | -13.486 |
| w5 | 6 | -0.077183 | -3.52 |
| w6 | 24 | -0.134913 | -14.298 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 43 | -0.151476 | 10.137 |
| w11 | 57 | -0.065852 | 34.219 |
| w12 | 0 | None | 0.0 |
| w13 | 25 | -0.046715 | -10.319 |
| w14 | 0 | None | 0.0 |
| w15 | 41 | 0.005125 | 2.518 |
| w16 | 6 | -0.112259 | -16.681 |
| w17 | 66 | -0.16872 | 4.285 |
| w18 | 7 | -0.025208 | -3.699 |
| w19 | 1 | -0.096657 | -2.408 |
| w20 | 22 | -0.02357 | -0.825 |
| w21 | 14 | -0.05325 | -1.618 |
| w22 | 46 | -0.080432 | 8.77 |
| w23 | 41 | 0.058852 | -9.507 |
| w24 | 32 | -0.148566 | -4.877 |

- XRPUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.112254 | 0.0 |
| w4 | 7 | -0.07401 | -2.117 |
| w5 | 33 | -0.0217 | 13.079 |
| w6 | 18 | -0.17731 | -14.889 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.072613 | -3.042 |
| w11 | 27 | 0.070444 | 65.652 |
| w12 | 16 | -0.176829 | -7.278 |
| w13 | 16 | 0.040315 | -2.744 |
| w14 | 0 | None | 0.0 |
| w15 | 14 | -0.045613 | -7.709 |
| w16 | 1 | -0.079578 | -9.023 |
| w17 | 38 | 0.203236 | 129.312 |
| w18 | 13 | -0.132835 | -15.061 |
| w19 | 6 | -0.117266 | -2.105 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.15026 | 21.502 |
| w22 | 30 | -0.110259 | -16.343 |
| w23 | 18 | -0.137446 | -8.434 |
| w24 | 15 | 0.024728 | 0.262 |

- ZECUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | -0.055587 | -3.496 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | -0.135586 | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 38 | -0.129286 | -3.477 |
| w11 | 46 | 0.052552 | 46.537 |
| w12 | 14 | 0.060951 | 7.195 |
| w13 | 11 | -0.08162 | -9.153 |
| w14 | 0 | None | 0.0 |
| w15 | 13 | 0.004595 | -4.108 |
| w16 | 7 | -0.145609 | -7.897 |
| w17 | 9 | -0.168258 | -14.804 |
| w18 | 6 | 0.031744 | 0.634 |
| w19 | 1 | -0.040027 | -4.916 |
| w20 | 9 | 0.187805 | 15.278 |
| w21 | 25 | 0.053127 | 23.509 |
| w22 | 6 | -0.019505 | -1.794 |
| w23 | 1 | -0.109399 | -2.247 |
| w24 | 54 | 0.083827 | 102.177 |


## The regime (common/regime.md, A regime's measures)

17524 coin-days, 3798 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 304 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.0 % | 136 | 35.0 | 46.4 | 3772 | 0.149 % |
| choppy | 26.0 % | 186 | 21.0 | 24.5 | 26 | 0.589 % |
| falling | 38.0 % | 126 | 35.0 | 52.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 22 of 259 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 134 | 63.0 | 59.8 | 1437 | 0.202 % |
| agitated | 33.9 % | 112 | 44.0 | 53.1 | 1605 | 0.113 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 756 | 0.139 % |

**Regime**: false changes 57 of 483 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 78 | 19.0 | 30.1 | 1428 | 0.200 % |
| rising agitated | 15.4 % | 73 | 27.0 | 37.0 | 1595 | 0.113 % |
| choppy calm | 11.3 % | 95 | 19.0 | 20.9 | 9 | 0.603 % |
| choppy agitated | 9.0 % | 80 | 19.5 | 19.6 | 10 | 0.232 % |
| falling calm | 21.1 % | 87 | 27.0 | 42.4 | 0 | - |
| falling agitated | 9.6 % | 57 | 29.0 | 29.4 | 0 | - |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 756 | 0.139 % |
