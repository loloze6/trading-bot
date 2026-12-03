# Backtest of 075-02_falling-calm-down-stretch-falls_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/075-02_falling-calm-down-stretch-falls_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 22 | -0.065605 | 1.242 |
| w9 | 17 | 0.010935 | 27.635 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 11 | -0.419246 | -31.956 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 17 | -0.090446 | -1.078 |
| w20 | 7 | 0.108505 | 24.947 |
| w21 | 1 | 0.079201 | 15.355 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.24763 | -13.735 |
| w31 | 3 | 0.069009 | 41.116 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.244585 | -19.299 |
| w19 | 26 | -0.124056 | -9.722 |
| w20 | 2 | -0.042669 | 15.349 |
| w21 | 14 | -0.066085 | 13.328 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.047286 | 8.269 |
| w24 | 7 | -0.024979 | -36.163 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.021335 | -0.437 |
| w27 | 13 | -0.03468 | -56.64 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.066832 | -16.014 |
| w30 | 15 | -0.037642 | 18.805 |
| w31 | 9 | 0.067628 | 22.122 |
| w32 | 18 | 0.118082 | 10.279 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 11 | -0.004289 | 9.808 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.029666 | 3.78 |
| w19 | 10 | -0.045627 | -10.441 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.009792 | 5.788 |
| w22 | 0 | None | 0.0 |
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

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | -0.026758 | -24.216 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.121994 | 6.194 |
| w31 | 11 | 0.003587 | 13.469 |
| w32 | 11 | 0.142271 | -21.183 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.03731 | -6.419 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.063807 | -1.798 |
| w27 | 14 | -0.03955 | -37.006 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.10089 | -14.313 |
| w30 | 2 | -0.009814 | -5.467 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.107816 | -15.639 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | -0.094653 | 4.329 |
| w24 | 9 | 0.004004 | -4.452 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.019665 | -3.314 |
| w30 | 10 | -0.109446 | 5.315 |
| w31 | 5 | 0.074908 | 25.62 |
| w32 | 24 | -0.022853 | 9.706 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 16 | 0.025523 | -43.469 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.061494 | -0.638 |
| w27 | 13 | -0.02968 | -24.792 |
| w28 | 2 | -0.120992 | -1.847 |
| w29 | 11 | -0.048652 | -10.045 |
| w30 | 27 | -0.109829 | 18.923 |
| w31 | 15 | 0.019113 | 8.436 |
| w32 | 31 | 0.039112 | 6.278 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 7 | -0.006204 | -21.403 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 15 | 0.011836 | -3.022 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.027221 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.05179 | -9.685 |
| w26 | 6 | -0.033159 | -44.633 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.093844 | -9.149 |
| w30 | 8 | 0.054297 | -0.219 |
| w31 | 4 | 0.330712 | 29.999 |
| w32 | 20 | 0.023125 | -11.558 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | -0.036668 | -7.435 |
| w22 | 6 | 0.028788 | 5.095 |
| w23 | 30 | -0.059917 | 22.729 |
| w24 | 12 | -0.0198 | -23.98 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.026339 | 0.252 |
| w27 | 21 | 0.003466 | -34.53 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.070362 | -9.381 |
| w30 | 16 | -0.132011 | 12.234 |
| w31 | 17 | -0.111236 | -27.605 |
| w32 | 6 | -0.004212 | -13.808 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 7 | 0.011986 | -5.473 |
| w27 | 12 | -0.142736 | -41.23 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | 0.07397 | 12.353 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.052767 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 23 | -0.014402 | 9.471 |
| w9 | 17 | -0.039141 | 1.213 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 18 | -0.028767 | 1.835 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.00294 | -10.474 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.030523 | -11.767 |
| w19 | 28 | -0.154333 | -21.566 |
| w20 | 7 | 0.028877 | 16.422 |
| w21 | 6 | -0.054545 | -13.964 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.200588 | -29.847 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.258925 | 6.623 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.097927 | -3.69 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.095796 | 18.828 |
| w32 | 20 | 0.120455 | -12.879 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.131647 | 20.169 |
| w20 | 20 | 0.085918 | 32.346 |
| w21 | 9 | -0.037908 | -11.023 |
| w22 | 0 | None | 0.0 |
| w23 | 22 | -0.01617 | 39.067 |
| w24 | 15 | -0.005506 | -26.574 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.018539 | -2.229 |
| w27 | 6 | 0.000571 | -1.754 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.074737 | -5.754 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | 0.011108 | -7.846 |
| w32 | 10 | 0.014908 | 10.886 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 3033 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 40 | -1.931 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 2993 | -0.047 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 2891 | -0.094 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 142 | 0.376 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 34 | -2.583 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 2857 | -0.064 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 142 | 0.376 % |
