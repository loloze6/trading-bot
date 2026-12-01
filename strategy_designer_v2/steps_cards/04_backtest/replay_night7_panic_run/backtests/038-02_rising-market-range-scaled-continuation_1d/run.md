# Backtest of 038-02_rising-market-range-scaled-continuation_1d

- Plan: `../../../../03_test_plan/replay_night7_panic_run/plans/038-02_rising-market-range-scaled-continuation_1d.md`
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
| w4 | 33 | 0.107419 | 31.711 |
| w5 | 35 | 0.045887 | 4.983 |
| w6 | 23 | 0.013196 | 15.326 |
| w7 | 0 | None | 0.0 |
| w8 | 4 | -0.119382 | -3.65 |
| w9 | 6 | 0.068659 | 3.136 |
| w10 | 37 | -0.063616 | 10.319 |
| w11 | 59 | 0.029266 | 35.926 |
| w12 | 16 | -0.267878 | -19.256 |
| w13 | 10 | -0.055261 | -5.641 |
| w14 | 0 | None | 0.0 |
| w15 | 50 | 0.087123 | 53.74 |
| w16 | 4 | -0.097728 | -10.676 |
| w17 | 57 | 0.046569 | 74.892 |
| w18 | 4 | -0.004423 | -7.926 |
| w19 | 47 | 0.105662 | 68.073 |
| w20 | 22 | -0.077654 | -12.264 |
| w21 | 28 | 0.006241 | 19.836 |
| w22 | 26 | -0.098231 | -17.745 |
| w23 | 46 | -0.060319 | -11.11 |
| w24 | 21 | 0.162726 | 15.371 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.001737 | -0.24 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 33 | -0.043749 | 5.472 |
| w5 | 30 | -0.037322 | -5.777 |
| w6 | 18 | -0.061209 | -5.443 |
| w7 | 2 | 0.016129 | -0.299 |
| w8 | 1 | -0.016824 | -0.018 |
| w9 | 0 | None | 0.0 |
| w10 | 42 | 0.101238 | 70.013 |
| w11 | 50 | -0.017491 | 60.059 |
| w12 | 58 | -0.131841 | -11.891 |
| w13 | 22 | 0.048765 | 4.54 |
| w14 | 0 | None | 0.0 |
| w15 | 42 | 0.059246 | 22.531 |
| w16 | 4 | -0.192391 | -19.539 |
| w17 | 55 | 0.047376 | 25.865 |
| w18 | 26 | -0.006227 | 4.701 |
| w19 | 51 | 0.104803 | 51.518 |
| w20 | 16 | 0.094542 | 9.747 |
| w21 | 16 | -0.117987 | -3.428 |
| w22 | 13 | -0.06894 | -15.838 |
| w23 | 16 | -0.073342 | 2.356 |
| w24 | 24 | -0.045825 | -13.413 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 9 | -0.089807 | -4.113 |
| w4 | 46 | -0.063212 | -0.509 |
| w5 | 9 | -0.044772 | -11.997 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 13 | 0.002472 | 5.524 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.014428 | -1.626 |
| w11 | 51 | -0.069073 | 16.425 |
| w12 | 3 | -0.163115 | -6.289 |
| w13 | 18 | -0.03329 | -9.629 |
| w14 | 0 | None | 0.0 |
| w15 | 41 | 0.029205 | 1.182 |
| w16 | 3 | -0.062743 | -13.486 |
| w17 | 25 | 0.077045 | 18.769 |
| w18 | 6 | 0.003272 | 1.76 |
| w19 | 19 | -0.065503 | 2.552 |
| w20 | 11 | -0.108851 | -8.797 |
| w21 | 13 | 0.070532 | 16.376 |
| w22 | 23 | -0.035069 | -11.587 |
| w23 | 11 | -0.138722 | -20.428 |
| w24 | 14 | -0.128678 | -18.656 |

- XMRUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 15 | -0.107376 | -13.503 |
| w5 | 7 | -0.075686 | -3.159 |
| w6 | 23 | -0.135302 | -13.769 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 46 | -0.171612 | 5.831 |
| w11 | 51 | -0.063471 | 33.9 |
| w12 | 0 | None | 0.0 |
| w13 | 23 | -0.02045 | -5.807 |
| w14 | 0 | None | 0.0 |
| w15 | 42 | -0.002735 | 1.795 |
| w16 | 6 | -0.113093 | -16.604 |
| w17 | 65 | -0.17657 | 2.019 |
| w18 | 7 | -0.028071 | -3.287 |
| w19 | 1 | -0.095618 | -2.353 |
| w20 | 23 | -0.02354 | -1.581 |
| w21 | 18 | -0.053795 | -0.986 |
| w22 | 45 | -0.079785 | 7.828 |
| w23 | 40 | 0.041167 | -11.665 |
| w24 | 32 | -0.150018 | -4.635 |

- XRPUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.111154 | 0.0 |
| w4 | 12 | -0.098298 | -2.996 |
| w5 | 35 | -0.015937 | 13.601 |
| w6 | 20 | -0.178532 | -13.417 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.072052 | -2.252 |
| w11 | 27 | 0.075721 | 68.608 |
| w12 | 14 | -0.161331 | -7.181 |
| w13 | 14 | 0.021018 | -2.971 |
| w14 | 0 | None | 0.0 |
| w15 | 15 | -0.062455 | -6.95 |
| w16 | 1 | -0.079578 | -7.108 |
| w17 | 40 | 0.205552 | 137.204 |
| w18 | 13 | -0.135426 | -12.8 |
| w19 | 6 | -0.111944 | -2.019 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | 0.164845 | 20.391 |
| w22 | 29 | -0.123749 | -18.802 |
| w23 | 19 | -0.145197 | -9.121 |
| w24 | 15 | 0.021789 | -0.264 |

- ZECUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | -0.061069 | -3.111 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | -0.135586 | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 38 | -0.137477 | -4.108 |
| w11 | 44 | 0.056318 | 46.962 |
| w12 | 10 | 0.104201 | 11.722 |
| w13 | 11 | -0.071619 | -7.215 |
| w14 | 0 | None | 0.0 |
| w15 | 13 | 0.012959 | -3.299 |
| w16 | 7 | -0.124911 | -5.362 |
| w17 | 9 | -0.169052 | -14.155 |
| w18 | 7 | 0.035379 | 0.534 |
| w19 | 1 | -0.040027 | -3.467 |
| w20 | 9 | 0.190376 | 14.667 |
| w21 | 25 | 0.052584 | 24.661 |
| w22 | 5 | -0.019465 | -1.667 |
| w23 | 1 | -0.109548 | -2.682 |
| w24 | 53 | 0.087506 | 109.719 |


## The regime (common/regime.md, A regime's measures)

17524 coin-days, 3777 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 304 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.0 % | 136 | 35.0 | 46.4 | 3751 | 0.154 % |
| choppy | 26.0 % | 186 | 21.0 | 24.5 | 26 | 0.571 % |
| falling | 38.0 % | 126 | 35.0 | 52.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 22 of 259 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 134 | 63.0 | 59.8 | 1422 | 0.201 % |
| agitated | 33.9 % | 112 | 44.0 | 53.1 | 1593 | 0.120 % |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 762 | 0.151 % |

**Regime**: false changes 57 of 483 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 78 | 19.0 | 30.1 | 1413 | 0.199 % |
| rising agitated | 15.4 % | 73 | 27.0 | 37.0 | 1583 | 0.119 % |
| choppy calm | 11.3 % | 95 | 19.0 | 20.9 | 9 | 0.572 % |
| choppy agitated | 9.0 % | 80 | 19.5 | 19.6 | 10 | 0.206 % |
| falling calm | 21.1 % | 87 | 27.0 | 42.4 | 0 | - |
| falling agitated | 9.6 % | 57 | 29.0 | 29.4 | 0 | - |
| unknown | 20.3 % | 157 | 19.0 | 22.7 | 762 | 0.151 % |
