# Backtest of 133-02.c1.c1_falling-calm-broad-fall-continues_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-02.c1.c1_falling-calm-broad-fall-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 11 | 0.031771 | 22.942 |
| w9 | 14 | 0.07593 | 34.789 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | 0.013783 | 36.843 |
| w13 | 8 | -0.066961 | -32.251 |
| w14 | 6 | 0.048593 | -7.079 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.056804 | -15.697 |
| w19 | 28 | 0.164956 | 8.7 |
| w20 | 6 | 0.079512 | 25.534 |
| w21 | 11 | -0.037191 | -7.852 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.171927 | -23.343 |
| w25 | 7 | -0.041397 | -4.947 |
| w26 | 9 | 0.231677 | 11.971 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.084901 | -14.161 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | -0.159006 | 10.807 |
| w32 | 30 | -0.029683 | -9.468 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 27 | 0.157453 | 8.784 |
| w20 | 0 | None | 0.0 |
| w21 | 25 | -0.007256 | 12.748 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.013008 | -2.457 |
| w31 | 8 | -0.056768 | -17.109 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 14 | 0.050775 | 6.288 |
| w9 | 13 | 0.058095 | 38.802 |
| w10 | 4 | -0.066245 | -23.538 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | -0.106271 | 4.699 |
| w13 | 4 | -0.082902 | -23.586 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.109842 | -12.057 |
| w19 | 13 | -0.007317 | -9.227 |
| w20 | 0 | None | 0.0 |
| w21 | 16 | 0.056205 | -4.408 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.031359 | -10.763 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 21 | 0.041432 | -24.352 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.00925 | -28.417 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.019324 | -11.105 |
| w30 | 0 | None | 0.0 |
| w31 | 22 | -0.046227 | 17.282 |
| w32 | 18 | 0.09876 | -2.155 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 3 | 0.05945 | 25.735 |
| w21 | 24 | 0.065639 | 16.316 |
| w22 | 4 | -0.049833 | -10.917 |
| w23 | 9 | 0.054206 | 13.952 |
| w24 | 20 | 0.072532 | -25.979 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.09232 | 11.482 |
| w27 | 19 | 0.051071 | -28.368 |
| w28 | 2 | -0.117124 | -1.645 |
| w29 | 20 | -0.11684 | -5.905 |
| w30 | 21 | -0.066301 | 34.456 |
| w31 | 19 | 0.005049 | 9.385 |
| w32 | 27 | 0.094716 | -15.268 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.166348 | 0.375 |
| w19 | 29 | 0.042981 | 9.423 |
| w20 | 4 | 0.221453 | 21.94 |
| w21 | 9 | 0.002753 | -56.731 |
| w22 | 4 | -0.035308 | -18.809 |
| w23 | 17 | -0.008642 | -18.022 |
| w24 | 22 | 0.059458 | -24.248 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.103335 | -15.902 |
| w30 | 8 | -6.5e-05 | 11.025 |
| w31 | 16 | -0.044798 | 10.675 |
| w32 | 23 | -0.0323 | -3.789 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.028742 | 1.19 |
| w27 | 12 | 0.035463 | -25.694 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.067934 | -11.401 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | 0.005567 | -5.847 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 20 | -0.00705 | 37.154 |
| w24 | 18 | 0.128354 | -7.39 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.080972 | 10.191 |
| w27 | 22 | 0.006437 | -33.315 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.100565 | -15.722 |
| w30 | 0 | None | 0.0 |
| w31 | 25 | -0.134738 | 5.523 |
| w32 | 25 | -0.016586 | 18.471 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.199908 | 44.858 |
| w21 | 20 | 0.026672 | 6.073 |
| w22 | 0 | None | 0.0 |
| w23 | 13 | -0.046319 | 26.928 |
| w24 | 16 | 0.074751 | -6.927 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.011759 | -21.264 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.058244 | -23.125 |
| w30 | 7 | 0.057995 | 2.49 |
| w31 | 19 | -0.044329 | 29.282 |
| w32 | 21 | 0.08206 | -23.488 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 15 | -0.029789 | 10.646 |
| w22 | 0 | None | 0.0 |
| w23 | 10 | -0.053733 | 0.299 |
| w24 | 8 | 0.06416 | -30.27 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.065131 | 6.408 |
| w31 | 14 | -0.020366 | 10.743 |
| w32 | 21 | -0.086823 | -41.473 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.122427 | 9.016 |
| w27 | 21 | 0.051334 | -24.725 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.113528 | -18.234 |
| w31 | 11 | -0.178595 | -23.858 |
| w32 | 0 | -0.005188 | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 14 | -0.155699 | -10.839 |
| w13 | 4 | -0.149596 | -33.169 |
| w14 | 6 | 0.032319 | -6.778 |
| w15 | 4 | 0.023413 | -3.939 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.167984 | -18.53 |
| w19 | 26 | 0.088554 | 4.822 |
| w20 | 4 | 0.129819 | 22.218 |
| w21 | 6 | -0.0267 | 6.393 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.021091 | -32.792 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.01109 | -22.812 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.082452 | 61.802 |


## The regime (common/regime.md, A regime's measures)

22894 coin-days, 5287 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 44 of 348 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.9 % | 156 | 35.0 | 46.8 | 0 | - |
| choppy | 24.1 % | 211 | 23.0 | 26.2 | 172 | -0.517 % |
| falling | 44.0 % | 169 | 60.0 | 59.6 | 5115 | -0.019 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 338 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.7 % | 179 | 64.0 | 62.3 | 5131 | -0.041 % |
| agitated | 32.6 % | 150 | 40.0 | 49.7 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 156 | 0.184 % |

**Regime**: false changes 55 of 618 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 98 | 18.0 | 25.4 | 0 | - |
| rising agitated | 14.7 % | 88 | 29.0 | 38.3 | 0 | - |
| choppy calm | 12.9 % | 138 | 19.0 | 21.4 | 156 | -0.601 % |
| choppy agitated | 6.0 % | 75 | 19.0 | 18.3 | 0 | - |
| falling calm | 24.9 % | 129 | 30.0 | 44.2 | 4975 | -0.024 % |
| falling agitated | 11.9 % | 81 | 31.0 | 33.5 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 156 | 0.184 % |
