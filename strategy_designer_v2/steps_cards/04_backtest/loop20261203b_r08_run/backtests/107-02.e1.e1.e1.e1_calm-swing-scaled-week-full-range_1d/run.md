# Backtest of 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range_1d

- Plan: `../../../../03_test_plan/loop20261203b_r08_run/plans/107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH as XRPUSD, ATOMUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, LTCUSD, FILUSD, CRVUSD, TRXUSD, BCHUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.077866 | -10.618 |
| w15 | 9 | 0.178948 | 180.772 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.041792 | -0.031 |
| w18 | 9 | -0.122147 | -12.246 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.157828 | 0.0 |
| w22 | 0 | -0.127254 | 0.0 |
| w23 | 0 | 0.023306 | 0.0 |
| w24 | 10 | -0.185239 | -4.568 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.081202 | -10.236 |
| w30 | 14 | 0.069878 | -21.602 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | -0.094387 | -5.574 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.12811 | -9.569 |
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

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.042772 | -4.409 |
| w14 | 17 | -0.02129 | 55.137 |
| w15 | 5 | -0.157776 | -7.79 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.190223 | -24.286 |
| w23 | 6 | -0.07018 | -3.811 |
| w24 | 17 | -0.184802 | -10.055 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.170694 | 16.48 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.123678 | -9.032 |
| w25 | 7 | 0.025553 | 40.696 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.02993 | 1.355 |
| w30 | 8 | 0.007983 | -12.283 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | -0.196789 | 0.407 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.07402 | -6.271 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.048008 | -3.377 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.053558 | 18.781 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.02123 | -0.128 |
| w30 | 14 | 0.151916 | -6.849 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 5 | -0.038304 | 9.009 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.132126 | -5.86 |
| w14 | 5 | -0.067206 | -10.198 |
| w15 | 1 | -0.16343 | -15.605 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.10711 | -8.694 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.021417 | 0.658 |
| w22 | 19 | -0.042645 | -23.74 |
| w23 | 3 | -0.065546 | -16.97 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.103044 | -1.24 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.112434 | -5.003 |
| w30 | 7 | -0.049131 | -20.396 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.193796 | 14.415 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | -0.147912 | -7.067 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.243158 | -6.418 |
| w30 | 4 | -0.127742 | -8.139 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.033809 | -3.709 |
| w23 | 11 | -0.081491 | 3.133 |
| w24 | 35 | -0.137226 | 35.676 |
| w25 | 12 | -0.056988 | -7.027 |
| w26 | 8 | -0.038401 | -19.658 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.073616 | 47.132 |
| w30 | 18 | -0.024934 | -19.647 |
| w31 | 9 | -0.013949 | 3.455 |
| w32 | 34 | 0.083721 | 3.305 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 5 | -0.061883 | -13.271 |
| w15 | 1 | -0.181294 | -19.595 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.073856 | -16.185 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.017309 | 11.813 |
| w25 | 1 | -0.057994 | 0.475 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.015268 | -2.179 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | -0.155828 | -1.9 |
| w30 | 18 | -0.011204 | -17.399 |
| w31 | 0 | -0.034074 | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | -0.097736 | -2.328 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.006637 | -1.036 |
| w11 | 23 | 0.14498 | 46.712 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.094144 | -17.589 |
| w14 | 15 | 0.18521 | 62.578 |
| w15 | 6 | -0.119698 | -18.515 |
| w16 | 2 | 0.31812 | 14.189 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | -0.128292 | -6.982 |
| w19 | 4 | -0.063414 | -5.771 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.058043 | -6.045 |
| w23 | 17 | -0.058939 | -11.521 |
| w24 | 8 | 0.018536 | 7.831 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.088745 | -5.81 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22889 coin-days, 2344 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 356 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.8 % | 162 | 35.0 | 47.7 | 2194 | 0.014 % |
| choppy | 24.6 % | 214 | 22.0 | 26.3 | 150 | 0.074 % |
| falling | 41.7 % | 168 | 48.5 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 332 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 169 | 65.0 | 63.3 | 2198 | -0.007 % |
| agitated | 35.0 % | 156 | 41.0 | 51.4 | 0 | - |
| unknown | 18.2 % | 195 | 19.0 | 21.4 | 146 | 0.397 % |

**Regime**: false changes 65 of 625 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.3 % | 95 | 19.0 | 27.2 | 2073 | -0.012 % |
| rising agitated | 16.2 % | 98 | 27.5 | 37.9 | 0 | - |
| choppy calm | 12.5 % | 132 | 19.0 | 21.6 | 125 | 0.067 % |
| choppy agitated | 7.6 % | 85 | 19.0 | 20.4 | 0 | - |
| falling calm | 23.0 % | 126 | 29.0 | 41.7 | 0 | - |
| falling agitated | 11.2 % | 82 | 31.0 | 31.4 | 0 | - |
| unknown | 18.2 % | 195 | 19.0 | 21.4 | 146 | 0.397 % |
