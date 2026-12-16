# Backtest of 107-02.e2.e1.e1.e1_calm-twenty-day-straightness_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e1.e1.e1_calm-twenty-day-straightness_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 10 | -0.141529 | -6.178 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.036742 | -1.443 |
| w15 | 8 | 0.241457 | 109.199 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.013189 | 0.95 |
| w18 | 12 | -0.204249 | -9.116 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.102495 | 0.0 |
| w22 | 0 | -0.008756 | 0.0 |
| w23 | 0 | -0.005666 | 0.0 |
| w24 | 14 | -0.213733 | -17.031 |
| w25 | 1 | -0.017001 | -1.778 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.133467 | -9.726 |
| w30 | 6 | -0.138132 | -6.715 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 3 | 0.053803 | 14.268 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.025629 | 8.139 |
| w19 | 6 | -0.03014 | -3.127 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.125465 | -1.394 |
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

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 20 | -0.017482 | -1.451 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 15 | 0.070455 | 35.293 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.228888 | 3.94 |
| w19 | 1 | -0.052761 | -0.736 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.123275 | -2.458 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | 0.078037 | 82.589 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.132159 | 48.198 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.095949 | -4.713 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.045133 | -2.461 |
| w30 | 2 | -0.15888 | -4.835 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.03818 | 5.399 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.222041 | -5.637 |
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
| w17 | 4 | -0.052422 | -3.746 |
| w18 | 2 | -0.119089 | -1.543 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.048008 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.02038 | 3.095 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.001365 | -0.242 |
| w30 | 11 | -0.051135 | -7.929 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 11 | 0.139696 | 95.149 |
| w5 | 0 | None | 0.0 |
| w6 | 18 | 0.103306 | 64.687 |
| w7 | 8 | 0.018481 | 8.629 |
| w8 | 1 | -0.0329 | 0.212 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.070892 | -5.35 |
| w11 | 27 | 0.03705 | 11.85 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.123083 | -9.456 |
| w14 | 15 | 0.161338 | 76.016 |
| w15 | 5 | -0.025094 | -7.9 |
| w16 | 2 | 0.338488 | 45.399 |
| w17 | 0 | None | 0.0 |
| w18 | 26 | 0.049859 | 3.425 |
| w19 | 1 | -0.037432 | -1.791 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | -0.123523 | -4.217 |
| w23 | 21 | -0.16915 | -17.14 |
| w24 | 11 | -0.061038 | 0.852 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.13343 | -6.975 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 20 | 0.034595 | 11.018 |
| w2 | 16 | 0.135372 | 68.921 |
| w3 | 39 | 0.054892 | 92.184 |
| w4 | 2 | -0.092796 | -22.881 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.051212 | -2.421 |
| w11 | 10 | 0.130468 | 32.305 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.096052 | -5.473 |
| w14 | 14 | 0.106261 | 38.267 |
| w15 | 27 | 0.059954 | 91.477 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.107065 | -9.666 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 31 | -0.214775 | -15.134 |
| w23 | 7 | 0.043891 | 1.302 |
| w24 | 15 | -0.049973 | 7.566 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | -0.081629 | -1.27 |
| w28 | 7 | 0.053602 | 1.566 |
| w29 | 15 | 0.006455 | 1.275 |
| w30 | 22 | -0.099521 | -11.33 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.028057 | -1.707 |
| w11 | 10 | -0.039495 | -6.486 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.005949 | 2.936 |
| w14 | 2 | -0.054189 | -4.291 |
| w15 | 1 | -0.181294 | -2.742 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.130765 | -14.169 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.18583 | -12.309 |
| w25 | 1 | -0.109819 | -10.334 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.028216 | 6.356 |
| w28 | 0 | None | 0.0 |
| w29 | 36 | -0.093642 | -7.918 |
| w30 | 14 | -0.095739 | -11.165 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.019488 | 3.311 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.024813 | -0.62 |
| w30 | 10 | 0.072437 | 5.403 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | -0.185309 | -11.148 |
| w25 | 3 | 0.198205 | 7.244 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.0309 | -0.738 |
| w30 | 4 | -0.167568 | -7.613 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | -0.185949 | -2.771 |
| w23 | 19 | 0.032919 | 3.707 |
| w24 | 21 | 0.176177 | 238.423 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.052001 | -4.686 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.089843 | -4.391 |
| w30 | 5 | -0.110164 | -11.897 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.154005 | -11.361 |


## The regime (common/regime.md, A regime's measures)

26908 coin-days, 2179 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 398 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 185 | 35.0 | 48.2 | 2152 | 0.305 % |
| choppy | 21.8 % | 240 | 20.0 | 24.5 | 27 | 0.192 % |
| falling | 45.0 % | 194 | 63.0 | 62.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 399 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.6 % | 206 | 57.0 | 60.9 | 2126 | 0.299 % |
| agitated | 34.3 % | 179 | 45.0 | 51.6 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 53 | 0.482 % |

**Regime**: false changes 66 of 705 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 109 | 20.0 | 29.4 | 2101 | 0.301 % |
| rising agitated | 15.2 % | 107 | 28.0 | 38.3 | 0 | - |
| choppy calm | 10.7 % | 136 | 19.0 | 21.2 | 25 | 0.173 % |
| choppy agitated | 6.7 % | 92 | 19.0 | 19.5 | 0 | - |
| falling calm | 24.0 % | 149 | 28.0 | 43.3 | 0 | - |
| falling agitated | 12.4 % | 98 | 31.0 | 34.2 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 53 | 0.482 % |
