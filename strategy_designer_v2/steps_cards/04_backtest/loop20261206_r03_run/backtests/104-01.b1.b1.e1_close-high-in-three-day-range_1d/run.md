# Backtest of 104-01.b1.b1.e1_close-high-in-three-day-range_1d

- Plan: `../../../../03_test_plan/loop20261206_r03_run/plans/104-01.b1.b1.e1_close-high-in-three-day-range_1d.md`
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
| w16 | 48 | -0.014229 | 33.73 |
| w17 | 7 | -0.180459 | -9.887 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 17 | -0.152802 | -16.008 |
| w24 | 12 | 0.184764 | 10.98 |
| w25 | 38 | 0.129519 | 50.847 |
| w26 | 15 | 0.0582 | 6.944 |
| w27 | 1 | -0.070032 | -0.545 |
| w28 | 13 | -0.068494 | -22.633 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.043475 | -2.37 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 33 | -0.075403 | -10.529 |
| w16 | 26 | -0.187125 | 8.146 |
| w17 | 3 | 0.00369 | 5.696 |
| w18 | 23 | -0.1153 | -17.26 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 45 | -0.003352 | -18.903 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.104123 | -10.146 |
| w28 | 10 | 0.055177 | 0.024 |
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
| w13 | 14 | -0.109498 | -20.752 |
| w14 | 11 | -0.178617 | -10.865 |
| w15 | 1 | -0.150458 | 0.412 |
| w16 | 45 | 0.086451 | 72.814 |
| w17 | 5 | -0.00514 | -0.992 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.058401 | -6.69 |
| w26 | 9 | 0.147112 | 9.309 |
| w27 | 8 | -0.098178 | -5.732 |
| w28 | 9 | -0.023204 | -5.16 |
| w29 | 0 | None | 0.0 |
| w30 | 26 | -0.005271 | 13.897 |
| w31 | 8 | -0.06726 | -8.914 |
| w32 | 3 | -0.132644 | -4.855 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 18 | 0.056007 | 0.967 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.163513 | -1.342 |
| w28 | 18 | 0.108039 | 12.947 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.073479 | -1.834 |
| w23 | 2 | -0.098699 | -3.353 |
| w24 | 0 | None | 0.0 |
| w25 | 42 | 0.132883 | 15.192 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.098953 | -1.116 |
| w28 | 11 | 0.131935 | 7.935 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 24 | 0.075068 | 4.473 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.058267 | -5.416 |
| w22 | 5 | -0.100259 | -0.548 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 30 | 0.013794 | 3.068 |
| w26 | 14 | -0.0327 | -9.674 |
| w27 | 11 | -0.16146 | -9.858 |
| w28 | 16 | 0.150153 | 5.27 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 55 | -0.005814 | 25.074 |
| w26 | 16 | -0.057119 | -11.129 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.045165 | -0.702 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.022695 | -15.333 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.071829 | -4.254 |
| w28 | 13 | 0.012086 | -8.62 |
| w29 | 11 | -0.008275 | -0.304 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 13 | 0.098031 | 18.162 |
| w5 | 55 | 0.180087 | 108.826 |
| w6 | 21 | -0.119946 | -10.625 |
| w7 | 5 | -0.041049 | -6.445 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 25 | -0.097522 | 3.975 |
| w15 | 34 | -0.020099 | 22.353 |
| w16 | 47 | -0.105193 | 24.972 |
| w17 | 27 | -0.098672 | 4.921 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 51 | 0.096317 | 28.889 |
| w26 | 25 | 0.013598 | 10.528 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | -0.020156 | -14.871 |
| w29 | 7 | -0.059502 | 6.29 |
| w30 | 4 | -0.17106 | -14.304 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 25 | -0.03591 | -6.04 |
| w23 | 2 | -0.12748 | -6.475 |
| w24 | 10 | -0.042718 | -2.205 |
| w25 | 58 | 0.057556 | 18.501 |
| w26 | 18 | 0.044936 | -7.284 |
| w27 | 0 | -0.078961 | 0.0 |
| w28 | 11 | 0.113455 | 5.621 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.143641 | 28.948 |
| w25 | 50 | -0.014143 | -7.532 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | 0.079581 | -6.83 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 20 | -0.118847 | 0.124 |
| w2 | 15 | -0.025959 | -0.138 |
| w3 | 6 | 0.107979 | 14.548 |
| w4 | 54 | -0.017759 | 0.578 |
| w5 | 68 | 0.016162 | 95.774 |
| w6 | 62 | 0.104704 | 82.388 |
| w7 | 14 | -0.010003 | -11.184 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 34 | 0.071715 | 22.5 |
| w12 | 9 | 0.069857 | 1.618 |
| w13 | 0 | None | 0.0 |
| w14 | 9 | -0.131929 | -3.108 |
| w15 | 0 | None | 0.0 |
| w16 | 51 | -0.052919 | 3.116 |
| w17 | 5 | -0.053054 | -11.096 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 64 | 0.128614 | 52.903 |
| w26 | 18 | -0.101906 | -9.495 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.046915 | -1.477 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25450 coin-days, 2828 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 362 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 164 | 36.0 | 50.1 | 2812 | 0.144 % |
| choppy | 20.7 % | 217 | 21.0 | 24.3 | 16 | 0.808 % |
| falling | 47.0 % | 190 | 64.5 | 63.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 370 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.1 % | 197 | 53.0 | 59.5 | 0 | - |
| agitated | 35.1 % | 166 | 47.0 | 53.7 | 2812 | 0.141 % |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 16 | 1.257 % |

**Regime**: false changes 60 of 651 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.1 % | 91 | 16.0 | 28.4 | 0 | - |
| rising agitated | 16.5 % | 102 | 30.0 | 41.1 | 2796 | 0.137 % |
| choppy calm | 10.4 % | 123 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.2 % | 85 | 19.0 | 18.6 | 16 | 0.808 % |
| falling calm | 25.5 % | 151 | 29.0 | 43.0 | 0 | - |
| falling agitated | 12.4 % | 92 | 31.5 | 34.3 | 0 | - |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 16 | 1.257 % |
