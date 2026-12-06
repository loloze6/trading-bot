# Backtest of 100-03_post-rebound-weeks-slide_1d

- Plan: `../../../../03_test_plan/night20261203_r03_run/plans/100-03_post-rebound-weeks-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM as BTCUSD, TRXUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AAVEUSD, INJUSD, ADAUSD, ETHUSD, ZECUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 13 | -0.103866 | -72.135 |
| w4 | 4 | 0.004436 | 7.886 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.018222 | -2.917 |
| w11 | 4 | -0.203176 | -10.939 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.037521 | 25.769 |
| w14 | 5 | -0.122999 | -39.569 |
| w15 | 17 | 0.015636 | -92.196 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.016692 | 45.563 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.091246 | -52.943 |
| w23 | 12 | 0.089543 | -0.209 |
| w24 | 8 | -0.002272 | -34.99 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.126506 | 3.22 |
| w28 | 7 | 0.024244 | 1.985 |
| w29 | 2 | -0.068867 | -12.827 |
| w30 | 5 | 0.171648 | 11.385 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | 0.052095 | 11.542 |
| w23 | 5 | -0.072532 | -1.11 |
| w24 | 7 | -0.09826 | -63.499 |
| w25 | 7 | 0.115713 | 8.684 |
| w26 | 6 | 0.143404 | -36.013 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.038535 | -42.194 |
| w30 | 5 | -0.022163 | 25.56 |
| w31 | 3 | -0.03128 | -3.708 |
| w32 | 5 | -0.023361 | 11.212 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.041034 | 57.986 |
| w14 | 4 | -0.155105 | -65.171 |
| w15 | 7 | 0.014813 | -15.959 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.039754 | 4.664 |
| w20 | 2 | 0.098493 | 4.768 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.043034 | 34.369 |
| w23 | 5 | 0.017694 | 23.929 |
| w24 | 3 | -0.138848 | 0.863 |
| w25 | 1 | 0.060367 | 2.173 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.152272 | 4.695 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.085215 | -3.969 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 2 | -0.000746 | 7.975 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.070273 | 7.823 |
| w30 | 4 | -0.023239 | 0.655 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.273332 | -11.868 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | -0.021621 | -38.543 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.077036 | 15.925 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.033006 | -21.305 |
| w25 | 0 | 0.096984 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.039505 | 1.63 |
| w30 | 4 | 0.274177 | 13.37 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | -0.12076 | -14.191 |
| w25 | 5 | -0.392923 | -31.499 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.053567 | -20.615 |
| w30 | 2 | 0.227737 | 22.07 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.096717 | 22.765 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.054657 | 6.707 |
| w30 | 4 | 0.115289 | 20.255 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.122325 | 7.063 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | 0.064992 | 46.289 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.057722 | 5.547 |
| w23 | 7 | -0.03291 | 40.245 |
| w24 | 7 | 0.105831 | -53.589 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.025301 | 3.967 |
| w30 | 4 | 0.192054 | 25.082 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | 0.097736 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.034602 | -1.138 |
| w11 | 10 | -0.032636 | -53.702 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.064098 | 49.23 |
| w14 | 9 | -0.13336 | -72.167 |
| w15 | 6 | 0.164756 | -10.066 |
| w16 | 2 | -0.394338 | -7.451 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | 0.034874 | -9.139 |
| w19 | 1 | 0.090688 | 7.216 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.020659 | -41.192 |
| w23 | 4 | 0.061455 | 20.078 |
| w24 | 7 | -0.083368 | -24.992 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.161391 | -2.649 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 8 | -0.059433 | -42.404 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.412806 | -5.765 |
| w19 | 3 | 0.154425 | 3.343 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.074402 | 17.414 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | 0.039933 | -99.477 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.076758 | -4.796 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | -0.095668 | 12.799 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.223744 | 14.273 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22404 coin-days, 3634 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 346 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.0 % | 154 | 36.5 | 51.0 | 3087 | -0.263 % |
| choppy | 23.2 % | 214 | 21.0 | 24.3 | 547 | -0.000 % |
| falling | 41.7 % | 162 | 56.0 | 57.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 325 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.5 % | 165 | 64.0 | 63.1 | 3196 | -0.220 % |
| agitated | 34.8 % | 145 | 45.0 | 53.8 | 0 | - |
| unknown | 18.8 % | 199 | 19.0 | 21.1 | 438 | -0.247 % |

**Regime**: false changes 71 of 604 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.2 % | 88 | 22.5 | 33.6 | 2765 | -0.252 % |
| rising agitated | 15.8 % | 90 | 27.0 | 39.4 | 0 | - |
| choppy calm | 11.1 % | 114 | 19.0 | 21.8 | 431 | -0.014 % |
| choppy agitated | 7.9 % | 92 | 19.0 | 19.3 | 0 | - |
| falling calm | 22.2 % | 120 | 28.5 | 41.4 | 0 | - |
| falling agitated | 11.0 % | 85 | 22.0 | 29.1 | 0 | - |
| unknown | 18.8 % | 199 | 19.0 | 21.1 | 438 | -0.247 % |
