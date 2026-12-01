# Backtest of 032-02.b1_choppy-downside-break-one-day-rebound_1d

- Plan: `../../../../03_test_plan/replay_night7_rangefail_run/plans/032-02.b1_choppy-downside-break-one-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | -0.006255 | -0.163 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 1 | -0.10104 | -1.894 |
| w6 | 1 | 0.09751 | 0.618 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 2 | -0.09874 | -0.839 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | 0.181686 | 0.0 |
| w13 | 1 | 0.159761 | 0.807 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 4 | 0.255438 | 10.685 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.213145 | 4.228 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.001512 | -0.188 |
| w21 | 0 | -0.002471 | 0.0 |
| w22 | 1 | 0.031521 | 0.276 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.056002 | 0.342 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.131959 | -2.938 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 1 | -0.053364 | -1.159 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | 0.203703 | 0.391 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.027993 | 0.296 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.009321 | 0.129 |
| w16 | 1 | 0.310162 | 7.977 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | 0.065104 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.158578 | -5.461 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.01986 | 0.0 |
| w23 | 0 | -0.084234 | 0.0 |
| w24 | 1 | 0.108684 | 1.545 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | -0.053688 | -1.178 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.113494 | 0.738 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | -0.047333 | -0.595 |
| w13 | 1 | 0.00872 | 0.198 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.040508 | -0.344 |
| w16 | 3 | 0.33996 | 7.605 |
| w17 | 2 | 0.096654 | 1.542 |
| w18 | 2 | -0.022638 | -0.148 |
| w19 | 1 | 0.035557 | 0.49 |
| w20 | 1 | 0.082847 | 0.384 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.068086 | 0.261 |
| w23 | 1 | 0.038238 | 0.285 |
| w24 | 1 | -0.099137 | -0.508 |

- XMRUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 3 | -0.225678 | -4.111 |
| w3 | 0 | None | 0.0 |
| w4 | 1 | 0.14296 | 0.879 |
| w5 | 3 | 0.199343 | 4.131 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.018822 | 0.014 |
| w8 | 0 | 0.000335 | 0.0 |
| w9 | 1 | -0.006875 | 0.367 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | 0.130773 | 0.005 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.015228 | 0.352 |
| w16 | 3 | 0.202184 | 5.644 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.490087 | 10.971 |
| w19 | 3 | 0.466891 | 24.546 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.028957 | -0.127 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.151326 | 3.293 |
| w24 | 0 | None | 0.0 |

- XRPUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.01842 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.073549 | 0.0 |
| w4 | 0 | 0.019295 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | 0.043222 | 0.0 |
| w7 | 1 | 0.078909 | 0.052 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | -0.000122 | -0.559 |
| w13 | 0 | -0.000366 | 0.0 |
| w14 | 1 | 0.108745 | 0.535 |
| w15 | 1 | 0.094847 | 0.322 |
| w16 | 3 | 0.268096 | 9.971 |
| w17 | 1 | 0.319003 | 3.417 |
| w18 | 1 | 0.025607 | 0.255 |
| w19 | 0 | -0.307497 | 0.0 |
| w20 | 1 | 0.090563 | 0.429 |
| w21 | 1 | 0.016162 | 0.37 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.033845 | 0.168 |
| w24 | 1 | 0.020424 | 0.284 |

- ZECUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | -0.136367 | -2.05 |
| w2 | 1 | 0.038155 | 0.04 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | 0.116354 | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | -0.049074 | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | 0.13587 | 0.0 |
| w13 | 0 | -0.014672 | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.11974 | 1.123 |
| w16 | 1 | 0.086889 | 1.129 |
| w17 | 1 | 0.199059 | 2.304 |
| w18 | 1 | 0.053871 | 0.24 |
| w19 | 3 | -0.002776 | -0.097 |
| w20 | 1 | -0.099977 | -0.377 |
| w21 | 0 | -0.04744 | 0.0 |
| w22 | 1 | 0.083118 | 0.99 |
| w23 | 0 | -0.000418 | 0.0 |
| w24 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

17524 coin-days, 115 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 304 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.0 % | 136 | 35.0 | 46.4 | 0 | - |
| choppy | 26.0 % | 186 | 21.0 | 24.5 | 115 | 0.762 % |
| falling | 38.0 % | 126 | 35.0 | 52.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 22 of 259 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 134 | 63.0 | 59.8 | 41 | 0.057 % |
| agitated | 33.9 % | 112 | 44.0 | 53.1 | 39 | 1.205 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 35 | 1.092 % |

**Regime**: false changes 57 of 483 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 78 | 19.0 | 30.1 | 0 | - |
| rising agitated | 15.4 % | 73 | 27.0 | 37.0 | 0 | - |
| choppy calm | 11.3 % | 95 | 19.0 | 20.9 | 41 | 0.057 % |
| choppy agitated | 9.0 % | 80 | 19.5 | 19.6 | 39 | 1.205 % |
| falling calm | 21.1 % | 87 | 27.0 | 42.4 | 0 | - |
| falling agitated | 9.6 % | 57 | 29.0 | 29.4 | 0 | - |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 35 | 1.092 % |
