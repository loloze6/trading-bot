# Backtest of 126-02_calm-uptrend-repeated-heavy-up-days_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/126-02_calm-uptrend-repeated-heavy-up-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.009962 | 0.0 |
| w2 | 0 | -0.036283 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | 0.015074 | 3.85 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.129097 | -5.519 |
| w14 | 3 | -0.031293 | -1.12 |
| w15 | 1 | -0.316931 | -5.914 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.146084 | -5.785 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.04615 | 1.918 |
| w22 | 8 | -0.062102 | -1.911 |
| w23 | 2 | -0.164666 | -9.346 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.103044 | -4.276 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.085773 | -3.21 |
| w30 | 3 | 0.026009 | -1.779 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.056437 | -1.035 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.167061 | 13.218 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.115167 | -3.402 |
| w30 | 3 | 0.020789 | -3.013 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 9 | -0.017265 | -1.338 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 8 | 0.05122 | 11.422 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.339016 | 11.955 |
| w19 | 1 | -0.107311 | -2.711 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.151473 | -4.82 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.133386 | 49.432 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.044888 | 17.258 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.122544 | -6.53 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.061525 | 1.699 |
| w25 | 3 | 0.151068 | 15.278 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.103117 | 1.757 |
| w30 | 3 | -0.015505 | -7.432 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.042412 | 3.781 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.033896 | -2.228 |
| w18 | 1 | -0.089455 | -3.039 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.088914 | -2.706 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.033317 | 5.582 |
| w25 | 1 | -0.127703 | -3.458 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.027571 | -0.447 |
| w30 | 4 | 0.011359 | -0.892 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.069003 | -1.226 |
| w11 | 6 | 0.079725 | 3.16 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.038248 | 2.68 |
| w14 | 1 | -0.104424 | -3.631 |
| w15 | 1 | -0.376231 | -6.064 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.196231 | -8.738 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.001594 | 4.991 |
| w25 | 1 | -0.125523 | -3.688 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.037483 | 1.993 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.071267 | 3.09 |
| w30 | 10 | -0.118886 | -9.096 |
| w31 | 1 | -0.139309 | -4.47 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | -0.042304 | -2.619 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.122878 | -5.891 |
| w14 | 11 | 0.061095 | 19.229 |
| w15 | 2 | -0.074921 | -1.144 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.062871 | -1.219 |
| w20 | 2 | -0.098493 | 0.52 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.161701 | -12.974 |
| w23 | 3 | -0.050099 | -3.677 |
| w24 | 7 | -0.118303 | -2.702 |
| w25 | 1 | -0.1145 | -5.862 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.152196 | -6.16 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.243767 | 14.33 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | -0.139612 | -1.095 |
| w16 | 3 | 0.052767 | 7.198 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.095933 | 7.096 |
| w19 | 1 | -0.07009 | -4.189 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.102118 | -4.027 |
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

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 16 | -0.063947 | -7.644 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.112112 | -3.435 |
| w23 | 10 | -0.038343 | 1.836 |
| w24 | 19 | -0.035444 | 29.249 |
| w25 | 6 | -0.124376 | -9.851 |
| w26 | 7 | -0.096758 | -5.075 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.007115 | 16.651 |
| w30 | 5 | -0.066575 | -8.265 |
| w31 | 9 | -0.011819 | 1.623 |
| w32 | 24 | 0.011269 | 3.574 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 6 | 0.16795 | 46.694 |
| w5 | 0 | None | 0.0 |
| w6 | 8 | 0.16952 | 36.622 |
| w7 | 5 | 0.030916 | 3.92 |
| w8 | 1 | -0.057945 | 0.271 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.051313 | -1.35 |
| w11 | 3 | 0.127692 | 15.641 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.080996 | -3.555 |
| w14 | 5 | 0.169059 | 39.042 |
| w15 | 4 | -0.100995 | -4.382 |
| w16 | 2 | 0.318524 | 21.283 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | 0.038843 | 0.597 |
| w19 | 1 | -0.095085 | -2.535 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.030869 | 8.0 |
| w23 | 8 | 0.056731 | -0.845 |
| w24 | 1 | 0.02069 | 4.772 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.004836 | -1.982 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 3 | -0.042924 | 1.646 |
| w25 | 5 | 0.207462 | 3.197 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.048923 | -0.786 |
| w30 | 3 | -0.023215 | -5.168 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

28369 coin-days, 2938 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 65 of 443 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.4 % | 190 | 35.0 | 48.3 | 2906 | 0.065 % |
| choppy | 24.1 % | 272 | 22.0 | 25.2 | 32 | 0.192 % |
| falling | 43.5 % | 214 | 49.5 | 57.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 422 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.4 % | 220 | 62.5 | 61.1 | 2895 | 0.066 % |
| agitated | 33.8 % | 185 | 44.0 | 51.9 | 0 | - |
| unknown | 18.8 % | 250 | 19.0 | 21.3 | 43 | 0.103 % |

**Regime**: false changes 77 of 769 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.6 % | 110 | 18.0 | 27.3 | 2873 | 0.065 % |
| rising agitated | 15.2 % | 116 | 27.0 | 37.3 | 0 | - |
| choppy calm | 12.4 % | 166 | 19.0 | 21.2 | 22 | 0.214 % |
| choppy agitated | 7.1 % | 101 | 19.0 | 19.8 | 0 | - |
| falling calm | 24.5 % | 158 | 30.5 | 43.9 | 0 | - |
| falling agitated | 11.5 % | 101 | 31.0 | 32.4 | 0 | - |
| unknown | 18.8 % | 250 | 19.0 | 21.3 | 43 | 0.103 % |
