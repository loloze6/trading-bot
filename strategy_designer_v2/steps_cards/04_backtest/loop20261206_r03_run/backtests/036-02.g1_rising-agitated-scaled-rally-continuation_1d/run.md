# Backtest of 036-02.g1_rising-agitated-scaled-rally-continuation_1d

- Plan: `../../../../03_test_plan/loop20261206_r03_run/plans/036-02.g1_rising-agitated-scaled-rally-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 35 | 0.024312 | 46.738 |
| w17 | 4 | -0.042158 | -4.954 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | -0.131256 | -9.787 |
| w24 | 8 | 0.079054 | 6.426 |
| w25 | 21 | 0.177193 | 80.854 |
| w26 | 13 | 0.029123 | 3.13 |
| w27 | 0 | -0.052137 | 0.0 |
| w28 | 13 | -0.048673 | -7.529 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.030065 | -2.718 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 25 | -0.049155 | -5.302 |
| w16 | 19 | -0.119718 | -4.105 |
| w17 | 3 | 0.01082 | 4.113 |
| w18 | 12 | -0.174538 | -22.667 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 25 | 0.007765 | -20.907 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.129742 | -2.503 |
| w28 | 9 | -0.053158 | -8.806 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.097525 | -0.116 |
| w14 | 7 | -0.219392 | -9.789 |
| w15 | 2 | -0.066596 | -3.335 |
| w16 | 33 | 0.04798 | 41.098 |
| w17 | 3 | 0.044929 | 3.56 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | -0.040027 | 0.0 |
| w26 | 5 | 0.201786 | 17.227 |
| w27 | 5 | 0.034701 | 3.366 |
| w28 | 5 | -0.017201 | -2.761 |
| w29 | 0 | None | 0.0 |
| w30 | 26 | -0.084909 | 6.267 |
| w31 | 6 | -0.092817 | -10.662 |
| w32 | 1 | -0.026887 | -0.843 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 23 | 0.015383 | -5.223 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.112902 | -0.26 |
| w28 | 17 | -0.051813 | -5.176 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.05416 | -2.08 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 23 | 0.140449 | 20.487 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.01543 | -0.062 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 14 | 0.010192 | 1.272 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.03753 | 0.132 |
| w22 | 4 | -0.081898 | 0.312 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 20 | -0.02877 | 4.463 |
| w26 | 10 | -0.044102 | -1.316 |
| w27 | 4 | -0.195636 | -0.68 |
| w28 | 10 | 0.10839 | 8.227 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 39 | 0.037396 | 19.233 |
| w26 | 7 | -0.042034 | -13.264 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.067019 | -5.288 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.072854 | -5.952 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.062791 | -2.863 |
| w28 | 7 | -0.146077 | -18.069 |
| w29 | 10 | -0.002917 | -1.584 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 3 | 0.175756 | 15.975 |
| w5 | 33 | 0.053383 | 61.997 |
| w6 | 9 | -0.103592 | -7.467 |
| w7 | 2 | -0.030777 | -1.273 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | -0.028544 | 0.734 |
| w15 | 22 | 0.001289 | 26.213 |
| w16 | 32 | -0.061145 | 29.017 |
| w17 | 19 | 0.023933 | 4.818 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 36 | 0.129087 | 64.793 |
| w26 | 12 | 0.123319 | 10.755 |
| w27 | 0 | -0.0265 | 0.0 |
| w28 | 11 | -0.061677 | -18.794 |
| w29 | 5 | -0.054409 | 5.447 |
| w30 | 1 | -0.208409 | -2.064 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.024003 | 1.612 |
| w23 | 0 | -0.099376 | 0.0 |
| w24 | 5 | -0.065993 | -8.017 |
| w25 | 27 | 0.122594 | 50.779 |
| w26 | 11 | 0.016626 | -6.104 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.077715 | 0.281 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.232103 | 39.024 |
| w25 | 32 | 0.077409 | 19.823 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.007289 | -8.163 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 19 | -0.185234 | -0.496 |
| w2 | 10 | 0.024807 | 1.41 |
| w3 | 4 | -0.003504 | 1.726 |
| w4 | 44 | 0.018753 | -8.501 |
| w5 | 46 | 0.09299 | 80.946 |
| w6 | 45 | 0.058424 | 67.459 |
| w7 | 7 | -0.023756 | -4.303 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 21 | -0.024248 | 2.038 |
| w12 | 4 | 0.06624 | 3.003 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | -0.117737 | -4.707 |
| w15 | 0 | None | 0.0 |
| w16 | 40 | -0.087479 | -3.501 |
| w17 | 3 | 0.012655 | -10.802 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 32 | 0.088277 | 71.755 |
| w26 | 17 | -0.093726 | -13.092 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.017536 | -1.092 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25450 coin-days, 2046 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 362 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 164 | 36.0 | 50.1 | 2036 | 0.240 % |
| choppy | 20.7 % | 217 | 21.0 | 24.3 | 10 | 0.100 % |
| falling | 47.0 % | 190 | 64.5 | 63.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 370 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.1 % | 197 | 53.0 | 59.5 | 0 | - |
| agitated | 35.1 % | 166 | 47.0 | 53.7 | 2032 | 0.233 % |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 14 | 1.246 % |

**Regime**: false changes 60 of 651 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.1 % | 91 | 16.0 | 28.4 | 0 | - |
| rising agitated | 16.5 % | 102 | 30.0 | 41.1 | 2022 | 0.233 % |
| choppy calm | 10.4 % | 123 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.2 % | 85 | 19.0 | 18.6 | 10 | 0.100 % |
| falling calm | 25.5 % | 151 | 29.0 | 43.0 | 0 | - |
| falling agitated | 12.4 % | 92 | 31.5 | 34.3 | 0 | - |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 14 | 1.246 % |
