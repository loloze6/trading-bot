# Backtest of 114-03.g2.b2_young-decline-bounce-five-days_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-03.g2.b2_young-decline-bounce-five-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | 0.079647 | 12.37 |
| w8 | 29 | 0.041881 | -5.104 |
| w9 | 19 | -0.073148 | -19.863 |
| w10 | 8 | -0.081865 | -2.051 |
| w11 | 0 | None | 0.0 |
| w12 | 14 | 0.044193 | -0.835 |
| w13 | 8 | 0.038494 | 41.357 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.036881 | 15.677 |
| w18 | 0 | None | 0.0 |
| w19 | 21 | 0.018909 | -23.947 |
| w20 | 30 | -0.082921 | -13.687 |
| w21 | 15 | -0.123187 | -6.342 |
| w22 | 8 | 0.238688 | 25.599 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.154248 | -5.507 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.03233 | 9.284 |
| w28 | 1 | 0.149463 | 13.662 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.044738 | -11.488 |
| w31 | 42 | -0.06187 | -9.35 |
| w32 | 22 | -0.098155 | -4.335 |

- DOTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 13 | 0.056516 | 27.68 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.113571 | -22.647 |
| w27 | 23 | -0.002941 | 1.691 |
| w28 | 8 | -0.010141 | -13.238 |
| w29 | 22 | 0.041207 | -8.067 |
| w30 | 8 | -0.146281 | -32.958 |
| w31 | 21 | -0.065601 | -12.821 |
| w32 | 20 | -0.12556 | -18.9 |

- ZECUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.208172 | 108.406 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.094361 | 29.954 |
| w18 | 10 | 0.057146 | 26.687 |
| w19 | 9 | 0.124647 | 29.473 |
| w20 | 28 | -0.079478 | -19.703 |
| w21 | 12 | -0.082322 | 0.758 |
| w22 | 14 | -0.130385 | -2.378 |
| w23 | 11 | 0.049041 | 2.274 |
| w24 | 21 | 0.032196 | 4.065 |
| w25 | 7 | 0.103096 | -5.942 |
| w26 | 8 | 0.012293 | 25.049 |
| w27 | 0 | None | 0.0 |
| w28 | 20 | -0.024059 | -11.667 |
| w29 | 12 | 0.17652 | 19.277 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.124837 | 27.888 |
| w32 | 0 | None | 0.0 |

- INJUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 14 | 0.042635 | 19.274 |
| w28 | 11 | 0.048041 | -1.583 |
| w29 | 22 | -0.056591 | -16.06 |
| w30 | 5 | -0.123698 | -30.899 |
| w31 | 32 | -0.019558 | -9.59 |
| w32 | 6 | 0.106621 | 31.295 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.020595 | 1.911 |
| w27 | 18 | 0.051542 | -5.154 |
| w28 | 4 | 0.094417 | 11.781 |
| w29 | 22 | -0.036732 | -18.078 |
| w30 | 16 | -0.195396 | -41.437 |
| w31 | 26 | -0.016777 | -19.241 |
| w32 | 19 | -0.028866 | -16.616 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | 0.047219 | 7.483 |
| w23 | 24 | 0.01283 | 10.897 |
| w24 | 17 | 0.066529 | 11.431 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.022738 | 12.422 |
| w27 | 15 | -0.026033 | 25.474 |
| w28 | 7 | -0.035683 | -14.038 |
| w29 | 17 | 0.120264 | 24.53 |
| w30 | 5 | 0.001555 | -8.045 |
| w31 | 30 | -0.128044 | -21.027 |
| w32 | 18 | 0.197328 | 10.007 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.049261 | -9.365 |
| w19 | 14 | 0.05484 | -8.008 |
| w20 | 26 | -0.036266 | -20.718 |
| w21 | 18 | -0.057142 | -7.084 |
| w22 | 17 | 0.124328 | 26.999 |
| w23 | 10 | 0.054308 | 32.62 |
| w24 | 15 | -0.016343 | 24.424 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.084065 | -22.04 |
| w27 | 18 | -0.099524 | 8.892 |
| w28 | 5 | 0.017648 | 4.242 |
| w29 | 10 | 0.142127 | 16.985 |
| w30 | 7 | -0.078499 | -17.277 |
| w31 | 17 | -0.089869 | -20.461 |
| w32 | 18 | -0.104127 | -17.24 |

- BCHUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 8 | 0.020767 | 9.855 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.061843 | 29.543 |
| w18 | 16 | 0.140344 | 13.421 |
| w19 | 25 | 0.076356 | -8.804 |
| w20 | 12 | 0.027376 | -0.199 |
| w21 | 9 | -0.130023 | -0.933 |
| w22 | 3 | 0.247183 | 8.21 |
| w23 | 4 | 0.096985 | 76.635 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.124911 | -7.136 |
| w27 | 12 | -0.078734 | 35.588 |
| w28 | 5 | 0.046182 | 5.097 |
| w29 | 4 | 0.142729 | 11.509 |
| w30 | 0 | None | 0.0 |
| w31 | 16 | -0.020359 | -13.099 |
| w32 | 22 | 0.040383 | -15.613 |

- LTCUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | 0.099254 | 12.731 |
| w8 | 18 | -0.017171 | -16.906 |
| w9 | 23 | -0.10624 | -28.026 |
| w10 | 13 | -0.037258 | -3.669 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | 0.044432 | -9.16 |
| w13 | 20 | 0.024791 | 34.783 |
| w14 | 21 | -0.077934 | 0.204 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.079476 | 22.601 |
| w18 | 5 | 0.010736 | 1.022 |
| w19 | 23 | -0.039787 | -17.576 |
| w20 | 17 | -0.012482 | -8.073 |
| w21 | 7 | 0.000652 | -0.002 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.014178 | -5.177 |
| w24 | 17 | -0.000383 | 7.354 |
| w25 | 7 | 0.023546 | -3.57 |
| w26 | 9 | -0.012944 | -34.487 |
| w27 | 21 | -0.032754 | -2.394 |
| w28 | 3 | 0.062849 | 11.162 |
| w29 | 10 | 0.028168 | 12.542 |
| w30 | 4 | -0.049247 | -12.917 |
| w31 | 31 | -0.094117 | -15.92 |
| w32 | 33 | -0.060026 | -17.066 |

- XMRUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.145266 | 53.03 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.060177 | 9.928 |
| w18 | 2 | 0.152034 | 20.956 |
| w19 | 13 | 0.009063 | 5.369 |
| w20 | 18 | 0.0122 | 6.053 |
| w21 | 20 | -0.28127 | -9.108 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.27187 | 29.858 |
| w24 | 17 | -0.034953 | 9.969 |
| w25 | 11 | 0.005915 | -12.722 |
| w26 | 14 | -0.023675 | 5.078 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | 0.058951 | 15.787 |
| w32 | 12 | -0.054252 | 6.5 |

- AVAXUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 6 | 0.023224 | -7.994 |
| w29 | 19 | 0.013064 | -9.477 |
| w30 | 6 | -0.103827 | -20.823 |
| w31 | 35 | -0.056929 | -20.169 |
| w32 | 26 | -0.008216 | -3.688 |

- TRXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | -0.054585 | -10.501 |
| w31 | 12 | 0.145486 | 36.473 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21791 coin-days, 4966 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 51 of 330 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 156 | 36.0 | 49.4 | 0 | - |
| choppy | 23.2 % | 200 | 21.5 | 25.2 | 147 | 0.281 % |
| falling | 41.4 % | 153 | 49.0 | 59.0 | 4819 | 0.053 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 316 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 160 | 64.0 | 61.1 | 2553 | 0.163 % |
| agitated | 36.8 % | 147 | 45.0 | 54.5 | 1535 | 0.068 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 878 | -0.256 % |

**Regime**: false changes 56 of 577 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.6 % | 88 | 19.5 | 28.7 | 0 | - |
| rising agitated | 17.7 % | 95 | 30.0 | 40.7 | 0 | - |
| choppy calm | 10.8 % | 108 | 19.0 | 21.9 | 104 | 0.566 % |
| choppy agitated | 7.7 % | 86 | 19.0 | 19.5 | 29 | -0.613 % |
| falling calm | 22.5 % | 111 | 28.0 | 44.1 | 2449 | 0.146 % |
| falling agitated | 11.3 % | 80 | 29.0 | 30.9 | 1506 | 0.082 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 878 | -0.256 % |
