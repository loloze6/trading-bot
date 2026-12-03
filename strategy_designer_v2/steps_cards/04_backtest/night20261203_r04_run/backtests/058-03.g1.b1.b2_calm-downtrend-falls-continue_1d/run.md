# Backtest of 058-03.g1.b1.b2_calm-downtrend-falls-continue_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/058-03.g1.b1.b2_calm-downtrend-falls-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 33 | 0.053321 | 10.719 |
| w9 | 33 | 0.091259 | 74.47 |
| w10 | 6 | -0.02746 | -3.639 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | -0.388075 | -31.687 |
| w13 | 10 | -0.045684 | -5.453 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 41 | -0.063074 | -1.214 |
| w20 | 7 | 0.115886 | 23.133 |
| w21 | 21 | -0.012595 | 6.405 |
| w22 | 0 | 0.006236 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.016831 | -3.47 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.247851 | -11.574 |
| w31 | 10 | 0.096669 | 25.276 |
| w32 | 12 | -0.018287 | -2.789 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.173235 | -10.666 |
| w19 | 51 | 0.005467 | 13.84 |
| w20 | 5 | -0.068948 | -1.966 |
| w21 | 53 | -0.057492 | 5.036 |
| w22 | 7 | -0.172574 | -11.66 |
| w23 | 18 | -0.058404 | -9.874 |
| w24 | 16 | 0.078813 | -2.082 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.055852 | 7.979 |
| w27 | 14 | -0.011477 | -20.047 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.044745 | -4.816 |
| w30 | 22 | -0.035557 | 3.528 |
| w31 | 18 | -0.050614 | -3.267 |
| w32 | 49 | 0.227312 | 60.836 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 37 | -0.048171 | 2.27 |
| w13 | 2 | -0.116852 | -2.562 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | 0.018268 | 1.83 |
| w19 | 18 | -0.003838 | 2.317 |
| w20 | 0 | None | 0.0 |
| w21 | 19 | -0.035455 | -5.398 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.141903 | -13.002 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | -0.038936 | -9.608 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.107161 | -8.055 |
| w31 | 31 | -0.044629 | -5.444 |
| w32 | 27 | 0.128113 | 3.521 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 26 | 0.010921 | -14.837 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.047537 | 5.048 |
| w27 | 27 | -0.055936 | -19.464 |
| w28 | 0 | None | 0.0 |
| w29 | 48 | -0.145118 | -18.923 |
| w30 | 14 | 0.011865 | 13.566 |
| w31 | 9 | -0.037125 | -0.789 |
| w32 | 43 | -0.019624 | -31.389 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | 0.018654 | -0.217 |
| w22 | 5 | -0.071618 | -1.732 |
| w23 | 26 | -0.098703 | -13.065 |
| w24 | 22 | -0.005378 | -8.952 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.045236 | -3.354 |
| w30 | 24 | -0.114931 | -6.085 |
| w31 | 44 | -0.080604 | -13.737 |
| w32 | 51 | 0.06403 | 7.616 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 23 | 0.011631 | -19.284 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.075244 | 11.053 |
| w27 | 26 | -0.043813 | -11.634 |
| w28 | 4 | -0.156187 | -4.749 |
| w29 | 27 | -0.108661 | -17.739 |
| w30 | 54 | -0.171831 | -6.719 |
| w31 | 46 | -0.08682 | -13.528 |
| w32 | 58 | 0.207533 | 32.443 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | -0.033695 | -10.492 |
| w14 | 8 | -0.016106 | -3.31 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 44 | 0.033157 | 24.242 |
| w21 | 0 | -0.146067 | 0.0 |
| w22 | 0 | -0.013186 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.03874 | -3.85 |
| w26 | 4 | 0.006714 | -1.06 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.051716 | -6.185 |
| w30 | 13 | -0.072137 | 0.61 |
| w31 | 3 | 0.332405 | 46.845 |
| w32 | 47 | 0.092291 | 5.127 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 23 | -0.052933 | -7.656 |
| w22 | 22 | -0.045887 | -3.998 |
| w23 | 51 | -0.025148 | 19.938 |
| w24 | 28 | 0.02148 | -17.873 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.049659 | 2.743 |
| w27 | 30 | 0.009589 | -21.165 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.090818 | -8.109 |
| w30 | 42 | -0.110838 | -5.982 |
| w31 | 42 | -0.061094 | -13.111 |
| w32 | 16 | -0.001167 | 4.476 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 6 | 0.062609 | 10.114 |
| w27 | 17 | -0.089901 | -17.416 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.06265 | -5.476 |
| w30 | 0 | None | 0.0 |
| w31 | 36 | 0.02215 | -5.783 |
| w32 | 2 | -0.080579 | -0.603 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.194735 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 44 | 0.017481 | 22.893 |
| w9 | 47 | 0.108064 | 41.973 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 41 | 0.064357 | 15.709 |
| w13 | 9 | -0.05358 | -8.75 |
| w14 | 6 | 0.009539 | -1.199 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.044525 | -7.19 |
| w19 | 47 | 0.061723 | 27.061 |
| w20 | 10 | 0.052522 | 20.605 |
| w21 | 22 | -0.029141 | -8.527 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.077289 | -9.058 |
| w25 | 5 | -0.042347 | -5.052 |
| w26 | 9 | 0.217729 | 19.557 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.071567 | -6.164 |
| w30 | 0 | None | 0.0 |
| w31 | 38 | -0.070371 | -5.392 |
| w32 | 44 | 0.136474 | 36.816 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | 0.10844 | 13.034 |
| w20 | 40 | -0.009112 | -3.085 |
| w21 | 23 | -0.044316 | -10.626 |
| w22 | 3 | -0.031023 | -1.406 |
| w23 | 52 | -0.043263 | 6.127 |
| w24 | 25 | -0.00131 | -16.428 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.051908 | 13.935 |
| w27 | 9 | 0.035744 | -0.709 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.119999 | -7.838 |
| w30 | 1 | 0.500668 | 3.96 |
| w31 | 34 | 0.093158 | 3.989 |
| w32 | 32 | -0.080515 | -10.814 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 3456 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 4 | -0.712 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 3452 | 0.023 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 3427 | 0.022 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 29 | 0.051 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 4 | -0.712 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 3423 | 0.022 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 29 | 0.051 % |
