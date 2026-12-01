# Backtest of 033-03.b2_rising-market-range-top-continuation_1d

- Plan: `../../../../03_test_plan/replay_night7_rangefail_run/plans/033-03.b2_rising-market-range-top-continuation_1d.md`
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
| w4 | 43 | -0.07845 | -13.422 |
| w5 | 54 | -0.003366 | 13.328 |
| w6 | 26 | -0.155454 | 7.556 |
| w7 | 0 | None | 0.0 |
| w8 | 4 | -0.045589 | -3.88 |
| w9 | 14 | 0.133472 | -3.745 |
| w10 | 59 | -0.034875 | 2.395 |
| w11 | 63 | -0.021997 | 7.482 |
| w12 | 25 | 0.0046 | -1.645 |
| w13 | 18 | 0.0973 | -3.954 |
| w14 | 0 | None | 0.0 |
| w15 | 66 | 0.063548 | 37.347 |
| w16 | 3 | 0.026722 | -5.322 |
| w17 | 57 | 0.128643 | 90.385 |
| w18 | 7 | 0.082911 | 5.734 |
| w19 | 53 | 0.022518 | 26.455 |
| w20 | 41 | 0.011044 | 5.157 |
| w21 | 27 | 0.054885 | 15.271 |
| w22 | 34 | -0.095604 | -17.39 |
| w23 | 62 | 0.000978 | -12.334 |
| w24 | 31 | -0.027355 | -8.129 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | 0.096722 | 14.912 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 42 | -0.088853 | -12.095 |
| w5 | 59 | -0.091641 | -3.089 |
| w6 | 19 | -0.157528 | 1.113 |
| w7 | 1 | 0.055958 | -0.195 |
| w8 | 4 | -0.01011 | -4.896 |
| w9 | 0 | None | 0.0 |
| w10 | 62 | -0.014141 | 20.037 |
| w11 | 53 | -0.052438 | 41.316 |
| w12 | 73 | -0.087803 | -11.251 |
| w13 | 31 | 0.123389 | 43.357 |
| w14 | 0 | None | 0.0 |
| w15 | 52 | 0.1378 | 31.343 |
| w16 | 11 | 0.133644 | 7.898 |
| w17 | 65 | -0.014801 | -4.771 |
| w18 | 36 | -0.0039 | 10.364 |
| w19 | 65 | 0.033304 | -8.825 |
| w20 | 37 | 0.037566 | -15.299 |
| w21 | 18 | -0.018573 | -2.973 |
| w22 | 20 | -0.140594 | -7.391 |
| w23 | 15 | -0.10322 | 3.399 |
| w24 | 45 | -0.105625 | -10.339 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 13 | 0.017006 | 0.058 |
| w4 | 50 | 0.065452 | 13.468 |
| w5 | 11 | 0.030208 | 4.586 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 19 | 0.024066 | 8.631 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | -0.101851 | -5.989 |
| w11 | 62 | -0.024631 | 3.863 |
| w12 | 9 | 0.081984 | 8.126 |
| w13 | 43 | -0.015701 | 1.158 |
| w14 | 0 | None | 0.0 |
| w15 | 55 | 0.080903 | 22.479 |
| w16 | 4 | 0.050637 | -7.047 |
| w17 | 25 | 0.031766 | 5.712 |
| w18 | 14 | 0.092131 | -1.611 |
| w19 | 21 | -0.124391 | -28.43 |
| w20 | 26 | -0.053245 | -0.697 |
| w21 | 15 | 0.016808 | 3.627 |
| w22 | 41 | -0.094228 | -20.881 |
| w23 | 14 | -0.05628 | -4.609 |
| w24 | 27 | -0.152571 | -33.094 |

- XMRUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.070935 | 3.389 |
| w2 | 2 | 0.098493 | -1.861 |
| w3 | 0 | None | 0.0 |
| w4 | 36 | -0.048056 | -14.418 |
| w5 | 19 | -0.060132 | -1.861 |
| w6 | 34 | -0.17536 | -24.409 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 51 | -0.090229 | 4.964 |
| w11 | 64 | -0.014191 | 14.007 |
| w12 | 0 | None | 0.0 |
| w13 | 38 | -0.059261 | -0.355 |
| w14 | 0 | None | 0.0 |
| w15 | 52 | -0.046157 | -1.636 |
| w16 | 11 | 0.0881 | 20.04 |
| w17 | 64 | -0.075918 | 9.119 |
| w18 | 18 | 0.092675 | 12.957 |
| w19 | 3 | 0.134518 | 14.109 |
| w20 | 49 | -0.059703 | -18.714 |
| w21 | 23 | -0.024816 | 0.566 |
| w22 | 66 | -0.078969 | -6.433 |
| w23 | 38 | 0.147267 | 64.759 |
| w24 | 42 | -0.182868 | -29.617 |

- XRPUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.074526 | 0.0 |
| w4 | 12 | -0.024994 | -8.16 |
| w5 | 61 | -0.025857 | -40.75 |
| w6 | 26 | -0.09625 | -8.617 |
| w7 | 1 | 0.011921 | 2.395 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | -0.007344 | -1.758 |
| w11 | 37 | 0.033844 | 20.924 |
| w12 | 22 | 0.040599 | 2.106 |
| w13 | 36 | 0.006815 | 5.827 |
| w14 | 0 | None | 0.0 |
| w15 | 20 | -0.045222 | 0.69 |
| w16 | 3 | 0.138733 | 13.665 |
| w17 | 55 | 0.159245 | 73.556 |
| w18 | 24 | -0.065708 | -10.659 |
| w19 | 12 | -0.053486 | -6.188 |
| w20 | 2 | -0.002741 | -0.047 |
| w21 | 18 | 0.159496 | 26.573 |
| w22 | 50 | -0.115444 | -15.62 |
| w23 | 32 | -0.152332 | -25.601 |
| w24 | 28 | -0.048912 | -14.819 |

- ZECUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | 0.110629 | 7.61 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 7 | 0.144962 | -1.882 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 52 | -0.090217 | 3.251 |
| w11 | 47 | -0.006733 | -9.008 |
| w12 | 19 | -0.015491 | -20.709 |
| w13 | 20 | 0.06074 | 8.373 |
| w14 | 0 | None | 0.0 |
| w15 | 18 | 0.105723 | 20.417 |
| w16 | 18 | 0.062644 | 17.089 |
| w17 | 17 | 0.0426 | -10.522 |
| w18 | 12 | 0.051299 | -8.434 |
| w19 | 5 | 0.052324 | -17.022 |
| w20 | 11 | 0.066307 | 7.946 |
| w21 | 39 | -0.023749 | 11.565 |
| w22 | 12 | 0.014214 | 4.138 |
| w23 | 1 | 0.112595 | -3.107 |
| w24 | 49 | 0.117306 | 171.633 |


## The regime (common/regime.md, A regime's measures)

17524 coin-days, 6435 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 304 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.0 % | 136 | 35.0 | 46.4 | 6223 | 0.077 % |
| choppy | 26.0 % | 186 | 21.0 | 24.5 | 212 | -0.178 % |
| falling | 38.0 % | 126 | 35.0 | 52.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 22 of 259 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 134 | 63.0 | 59.8 | 2365 | 0.100 % |
| agitated | 33.9 % | 112 | 44.0 | 53.1 | 2757 | 0.026 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 1313 | 0.100 % |

**Regime**: false changes 57 of 483 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 78 | 19.0 | 30.1 | 2298 | 0.110 % |
| rising agitated | 15.4 % | 73 | 27.0 | 37.0 | 2671 | 0.038 % |
| choppy calm | 11.3 % | 95 | 19.0 | 20.9 | 67 | -0.256 % |
| choppy agitated | 9.0 % | 80 | 19.5 | 19.6 | 86 | -0.338 % |
| falling calm | 21.1 % | 87 | 27.0 | 42.4 | 0 | - |
| falling agitated | 9.6 % | 57 | 29.0 | 29.4 | 0 | - |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 1313 | 0.100 % |
