# Backtest of 103-02.b1.d2_sharp-fall-after-slide-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r07_run/plans/103-02.b1.d2_sharp-fall-after-slide-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, TRXUSD, INJUSD, ETHUSD, XMRUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 7 | -0.030288 | -0.4 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.186033 | 8.139 |
| w11 | 4 | 0.019447 | 1.098 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.061191 | 4.269 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.05313 | 1.588 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | -0.171282 | -16.636 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.005798 | -3.163 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.126765 | 6.982 |
| w29 | 5 | -0.051191 | -4.007 |
| w30 | 3 | -0.00299 | -0.344 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.164857 | 9.918 |
| w26 | 6 | 0.26186 | 13.677 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.004948 | -2.165 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.068864 | -6.972 |
| w14 | 4 | 0.182054 | 13.06 |
| w15 | 10 | 0.035299 | 1.407 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.174448 | 16.047 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.048719 | 1.996 |
| w26 | 6 | -0.052899 | -4.389 |
| w27 | 9 | -0.026581 | -0.873 |
| w28 | 8 | -0.076321 | -8.303 |
| w29 | 2 | 0.037477 | 1.813 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.011096 | -2.056 |
| w32 | 2 | 0.106686 | 4.643 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.117552 | 6.215 |
| w26 | 12 | -0.050413 | -2.286 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.119685 | 9.671 |
| w29 | 1 | -0.020657 | -0.197 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.074272 | 2.959 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | -0.140463 | -16.737 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.062079 | 4.594 |
| w22 | 2 | 0.070732 | 1.155 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.020684 | -8.952 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | -0.099133 | -18.487 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | -0.003612 | -0.033 |
| w16 | 5 | 0.030134 | 4.822 |
| w17 | 3 | 0.045859 | 1.934 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.032893 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.029431 | 0.723 |
| w25 | 7 | -0.115386 | -9.213 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.044699 | 5.438 |
| w28 | 4 | 0.183577 | 10.221 |
| w29 | 3 | -0.036892 | -1.57 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.1191 | -11.135 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.074815 | -9.021 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.053726 | 2.799 |
| w26 | 5 | -0.015548 | -0.397 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | -0.106566 | -14.708 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 1 | -0.045078 | -0.542 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.029532 | 2.631 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.000421 | -14.82 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.091837 | 7.664 |
| w29 | 5 | -0.037865 | -0.403 |
| w30 | 9 | 0.032799 | 0.407 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.205237 | 8.984 |
| w14 | 3 | 0.180455 | 5.64 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.277157 | 31.715 |
| w18 | 0 | 0.008212 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.116912 | -13.263 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.061685 | 2.616 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.028522 | 2.424 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | 0.159222 | 13.578 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23131 coin-days, 454 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 60 of 376 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.0 % | 165 | 34.0 | 46.3 | 0 | - |
| choppy | 25.4 % | 230 | 22.0 | 25.6 | 454 | 0.150 % |
| falling | 41.5 % | 171 | 49.0 | 56.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 35 of 347 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.4 % | 176 | 64.0 | 61.0 | 0 | - |
| agitated | 34.9 % | 156 | 40.5 | 51.7 | 454 | 0.150 % |
| unknown | 18.7 % | 205 | 19.0 | 21.1 | 0 | - |

**Regime**: false changes 77 of 647 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 93 | 19.0 | 26.8 | 0 | - |
| rising agitated | 16.0 % | 102 | 26.5 | 36.4 | 0 | - |
| choppy calm | 12.2 % | 133 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.4 % | 92 | 20.0 | 21.2 | 454 | 0.150 % |
| falling calm | 23.5 % | 128 | 30.5 | 42.4 | 0 | - |
| falling agitated | 10.4 % | 84 | 27.0 | 28.7 | 0 | - |
| unknown | 18.7 % | 205 | 19.0 | 21.1 | 0 | - |
