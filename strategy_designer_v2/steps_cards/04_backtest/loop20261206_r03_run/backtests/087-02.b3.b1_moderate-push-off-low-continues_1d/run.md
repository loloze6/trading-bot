# Backtest of 087-02.b3.b1_moderate-push-off-low-continues_1d

- Plan: `../../../../03_test_plan/loop20261206_r03_run/plans/087-02.b3.b1_moderate-push-off-low-continues_1d.md`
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
| w16 | 51 | 0.002015 | 47.231 |
| w17 | 6 | -0.26522 | -5.516 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 13 | -0.09798 | -0.17 |
| w24 | 11 | 0.132762 | 18.019 |
| w25 | 35 | 0.001106 | 33.338 |
| w26 | 19 | 0.14569 | 8.68 |
| w27 | 2 | -0.083456 | -1.628 |
| w28 | 19 | -0.044058 | -26.182 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.02618 | -1.813 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 44 | 0.100829 | 3.169 |
| w16 | 32 | -0.065722 | 16.227 |
| w17 | 1 | -0.034224 | -4.103 |
| w18 | 23 | 0.025036 | -11.283 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 49 | 0.053688 | 18.22 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.019645 | -10.718 |
| w28 | 13 | 0.050584 | -5.043 |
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
| w13 | 16 | -0.093241 | -18.643 |
| w14 | 9 | -0.158781 | -9.555 |
| w15 | 4 | -0.058407 | -1.711 |
| w16 | 40 | -0.028902 | 52.0 |
| w17 | 8 | -0.321038 | -18.38 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.041186 | -3.453 |
| w26 | 8 | 0.062078 | 10.981 |
| w27 | 7 | -0.080771 | -4.612 |
| w28 | 12 | 0.052755 | -5.63 |
| w29 | 0 | None | 0.0 |
| w30 | 27 | -0.119837 | 4.198 |
| w31 | 13 | 0.048396 | -5.618 |
| w32 | 3 | -0.094151 | -5.78 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 19 | 0.036396 | -11.501 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.151565 | -2.038 |
| w28 | 27 | 0.056799 | -3.56 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.084511 | -3.916 |
| w23 | 1 | -0.038563 | -2.053 |
| w24 | 0 | None | 0.0 |
| w25 | 46 | 0.112831 | 44.931 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.099814 | -1.35 |
| w28 | 15 | 0.083475 | -5.936 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 26 | 0.110571 | 4.026 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | -0.100255 | -5.581 |
| w22 | 6 | 0.043182 | 5.045 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 30 | -0.08195 | -0.52 |
| w26 | 18 | -0.086426 | -12.167 |
| w27 | 16 | -0.150348 | -6.021 |
| w28 | 22 | 0.078976 | -9.731 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 52 | 0.040664 | 27.881 |
| w26 | 16 | -0.175078 | -26.403 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.082978 | 1.39 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.050024 | -11.477 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.11003 | -1.275 |
| w28 | 19 | 0.027865 | -9.477 |
| w29 | 8 | -0.041649 | -2.942 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 12 | 0.01499 | 7.343 |
| w5 | 52 | 0.14546 | 89.473 |
| w6 | 18 | -0.035647 | -7.532 |
| w7 | 7 | -0.096196 | -9.715 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 20 | 0.026872 | 10.5 |
| w15 | 33 | -0.034872 | 31.591 |
| w16 | 55 | -0.056737 | 37.638 |
| w17 | 29 | -0.184641 | -22.656 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 42 | 0.065765 | 15.684 |
| w26 | 35 | -0.040188 | -11.412 |
| w27 | 1 | -0.049603 | -0.724 |
| w28 | 22 | 0.082597 | -13.979 |
| w29 | 8 | 0.022623 | 11.302 |
| w30 | 3 | -0.089476 | -4.962 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | -0.101091 | -11.0 |
| w23 | 3 | -0.087609 | -7.55 |
| w24 | 8 | 0.302961 | 5.75 |
| w25 | 47 | 0.046827 | 1.674 |
| w26 | 14 | 0.035461 | -3.235 |
| w27 | 1 | -0.083837 | -2.302 |
| w28 | 10 | 0.041498 | -8.545 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.14578 | 25.429 |
| w25 | 52 | -0.010124 | -2.047 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.103465 | -0.918 |
| w28 | 18 | -0.029154 | -16.207 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 19 | 0.001336 | 5.713 |
| w2 | 21 | -0.049534 | -2.667 |
| w3 | 5 | 0.128205 | 10.501 |
| w4 | 54 | 0.052035 | 33.751 |
| w5 | 62 | 0.062905 | 65.348 |
| w6 | 51 | 0.033201 | 37.632 |
| w7 | 18 | -0.044872 | -14.85 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 31 | 0.028068 | 17.623 |
| w12 | 9 | 0.037699 | -6.218 |
| w13 | 0 | None | 0.0 |
| w14 | 16 | -0.010992 | 1.636 |
| w15 | 0 | None | 0.0 |
| w16 | 47 | -0.010502 | 9.341 |
| w17 | 6 | -0.076282 | -3.959 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 59 | 0.030394 | 52.831 |
| w26 | 31 | -0.075969 | 2.243 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.016345 | 3.843 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25450 coin-days, 3141 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 362 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 164 | 36.0 | 50.1 | 3125 | 0.094 % |
| choppy | 20.7 % | 217 | 21.0 | 24.3 | 16 | 1.604 % |
| falling | 47.0 % | 190 | 64.5 | 63.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 370 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.1 % | 197 | 53.0 | 59.5 | 0 | - |
| agitated | 35.1 % | 166 | 47.0 | 53.7 | 3112 | 0.101 % |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 29 | 0.199 % |

**Regime**: false changes 60 of 651 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.1 % | 91 | 16.0 | 28.4 | 0 | - |
| rising agitated | 16.5 % | 102 | 30.0 | 41.1 | 3096 | 0.093 % |
| choppy calm | 10.4 % | 123 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.2 % | 85 | 19.0 | 18.6 | 16 | 1.604 % |
| falling calm | 25.5 % | 151 | 29.0 | 43.0 | 0 | - |
| falling agitated | 12.4 % | 92 | 31.5 | 34.3 | 0 | - |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 29 | 0.199 % |
