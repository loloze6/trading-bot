# Backtest of 045-01_rising-market-late-week-gain_1d

- Plan: `../../../../03_test_plan/replay_night7_panic_run/plans/045-01_rising-market-late-week-gain_1d.md`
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
| w4 | 18 | -0.110686 | -3.922 |
| w5 | 16 | -0.052138 | -6.935 |
| w6 | 10 | 0.009559 | 9.503 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | 0.00373 | 0.862 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | -0.00816 | 3.595 |
| w11 | 20 | 0.057334 | 15.726 |
| w12 | 12 | -0.105245 | -9.474 |
| w13 | 4 | 0.161507 | 5.654 |
| w14 | 0 | None | 0.0 |
| w15 | 17 | 0.143358 | 42.874 |
| w16 | 1 | -0.00106 | 0.524 |
| w17 | 15 | 0.019704 | 20.03 |
| w18 | 1 | 0.064414 | 0.644 |
| w19 | 18 | -0.17397 | -19.989 |
| w20 | 2 | -0.006569 | 0.369 |
| w21 | 8 | 0.027078 | 12.08 |
| w22 | 6 | 0.040763 | 0.972 |
| w23 | 21 | -0.109644 | -9.504 |
| w24 | 3 | -0.02549 | -1.777 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 19 | -0.073026 | -1.772 |
| w5 | 13 | -0.08099 | -8.248 |
| w6 | 9 | -0.023558 | 1.138 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | 0.025993 | 0.846 |
| w9 | 0 | None | 0.0 |
| w10 | 20 | 0.108469 | 34.453 |
| w11 | 21 | -0.001926 | 13.821 |
| w12 | 20 | -0.122065 | -15.744 |
| w13 | 7 | 0.128719 | 22.012 |
| w14 | 0 | None | 0.0 |
| w15 | 14 | 0.113133 | 17.013 |
| w16 | 3 | -0.013588 | 0.808 |
| w17 | 14 | 0.068876 | 19.793 |
| w18 | 12 | -0.019324 | 4.453 |
| w19 | 17 | -0.173438 | -20.758 |
| w20 | 8 | -0.002716 | -0.619 |
| w21 | 5 | 0.065885 | 9.648 |
| w22 | 3 | 0.099923 | 3.456 |
| w23 | 7 | 0.026734 | 10.837 |
| w24 | 4 | 0.037958 | 1.051 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 5 | -0.118851 | -7.798 |
| w4 | 13 | 0.006281 | 0.794 |
| w5 | 3 | -0.059523 | -1.076 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 6 | 0.026321 | 6.499 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.050196 | -3.508 |
| w11 | 22 | 0.142893 | 22.316 |
| w12 | 5 | -0.11643 | -10.563 |
| w13 | 4 | 0.18034 | 10.697 |
| w14 | 0 | None | 0.0 |
| w15 | 15 | 0.238383 | 20.048 |
| w16 | 3 | 0.031865 | 3.637 |
| w17 | 10 | 0.152962 | 30.686 |
| w18 | 3 | -0.053863 | -4.396 |
| w19 | 9 | -0.081679 | -10.532 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.014953 | 4.906 |
| w22 | 8 | 0.041558 | 1.068 |
| w23 | 4 | 0.002447 | 0.772 |
| w24 | 3 | 0.029971 | 1.763 |

- XMRUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | -0.069728 | -2.567 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 9 | 0.20971 | 27.796 |
| w5 | 7 | -0.063003 | -5.027 |
| w6 | 10 | 0.082873 | 8.058 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 12 | -0.011989 | 3.012 |
| w11 | 23 | 0.090537 | 30.797 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.087005 | 7.795 |
| w14 | 0 | None | 0.0 |
| w15 | 11 | 0.127154 | 11.859 |
| w16 | 4 | -0.028007 | -1.63 |
| w17 | 22 | -0.050403 | -2.246 |
| w18 | 2 | 0.059385 | 5.928 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | -0.060994 | -4.387 |
| w21 | 9 | -0.098573 | -9.037 |
| w22 | 15 | -0.020025 | 0.262 |
| w23 | 12 | 0.109465 | 16.935 |
| w24 | 14 | -0.001378 | -0.973 |

- XRPUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | 0.072796 | 0.0 |
| w4 | 4 | -0.007146 | 0.498 |
| w5 | 16 | -0.119219 | -9.837 |
| w6 | 12 | -0.02703 | -0.886 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.012677 | 2.142 |
| w11 | 14 | 0.005514 | 14.087 |
| w12 | 6 | -0.039182 | -5.159 |
| w13 | 6 | 0.051406 | 6.465 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.122837 | 10.247 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.154844 | 76.653 |
| w18 | 7 | -0.060459 | -2.956 |
| w19 | 2 | -0.046033 | -2.968 |
| w20 | 1 | 0.008391 | 0.343 |
| w21 | 5 | 0.174015 | 31.411 |
| w22 | 4 | 0.068519 | 4.159 |
| w23 | 10 | -0.075901 | -7.975 |
| w24 | 2 | 0.03788 | 0.377 |

- ZECUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | -0.034787 | -0.884 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.085313 | -3.404 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 19 | 0.062066 | 15.752 |
| w11 | 18 | 0.091386 | 24.242 |
| w12 | 5 | -0.130422 | -9.399 |
| w13 | 5 | 0.21319 | 16.135 |
| w14 | 0 | None | 0.0 |
| w15 | 8 | 0.133967 | 13.378 |
| w16 | 5 | -0.105748 | -9.384 |
| w17 | 3 | -0.101866 | -2.996 |
| w18 | 4 | -0.04811 | -5.079 |
| w19 | 2 | -0.212366 | -11.457 |
| w20 | 6 | 0.102311 | 13.822 |
| w21 | 13 | 0.081135 | 24.574 |
| w22 | 2 | -0.010167 | -0.458 |
| w23 | 2 | -0.119631 | -5.415 |
| w24 | 15 | 0.140216 | 53.142 |


## The regime (common/regime.md, A regime's measures)

17524 coin-days, 1374 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 304 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.0 % | 136 | 35.0 | 46.4 | 1374 | 0.388 % |
| choppy | 26.0 % | 186 | 21.0 | 24.5 | 0 | - |
| falling | 38.0 % | 126 | 35.0 | 52.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 22 of 259 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 134 | 63.0 | 59.8 | 540 | 0.419 % |
| agitated | 33.9 % | 112 | 44.0 | 53.1 | 554 | 0.253 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 280 | 0.596 % |

**Regime**: false changes 57 of 483 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 78 | 19.0 | 30.1 | 540 | 0.419 % |
| rising agitated | 15.4 % | 73 | 27.0 | 37.0 | 554 | 0.253 % |
| choppy calm | 11.3 % | 95 | 19.0 | 20.9 | 0 | - |
| choppy agitated | 9.0 % | 80 | 19.5 | 19.6 | 0 | - |
| falling calm | 21.1 % | 87 | 27.0 | 42.4 | 0 | - |
| falling agitated | 9.6 % | 57 | 29.0 | 29.4 | 0 | - |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 280 | 0.596 % |
