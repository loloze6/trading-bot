# Backtest of 103-03_aged-agitation-decline-rise_1d

- Plan: `../../../../03_test_plan/loop20261203b_r04_run/plans/103-03_aged-agitation-decline-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | -0.048247 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.045707 | -1.081 |
| w32 | 1 | 0.036138 | 2.677 |

- ALGOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 2 | -0.05697 | -8.938 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.120048 | 5.207 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.036824 | -0.169 |
| w26 | 3 | 0.078516 | 12.217 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.090599 | 2.481 |
| w29 | 1 | 0.10523 | 13.424 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.191189 | 36.678 |
| w32 | 0 | None | 0.0 |

- INJUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1822 days asked).
- GRTUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 3 | 0.076393 | 1.199 |
| w29 | 2 | -0.103738 | -3.078 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 6 | 0.127944 | 9.725 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.002412 | -1.037 |
| w26 | 1 | 0.064913 | 5.792 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.10823 | 31.954 |
| w32 | 3 | 0.014317 | 2.935 |

- BCHUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.001853 | -4.256 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.000697 | -0.163 |
| w27 | 5 | -0.055213 | -2.63 |
| w28 | 5 | 0.087732 | 5.301 |
| w29 | 1 | 0.145655 | 9.376 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.01973 | -3.218 |
| w32 | 6 | 0.147377 | 19.031 |

- DOTUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 5 | -0.047578 | -10.333 |
| w31 | 7 | 0.017014 | -3.418 |
| w32 | 1 | 0.153145 | 8.282 |

- TRXUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.020849 | -7.609 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.034076 | 4.129 |
| w29 | 2 | 0.137723 | 18.984 |
| w30 | 1 | -0.087965 | -0.948 |
| w31 | 1 | 0.099971 | 1.235 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | 0.039378 | 6.264 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.028249 | 2.761 |
| w14 | 5 | -0.039937 | 4.062 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.096702 | 35.109 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.10351 | 3.754 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.019335 | -4.019 |
| w24 | 2 | -0.01645 | 2.191 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.001717 | -0.473 |
| w27 | 3 | -0.072021 | -1.598 |
| w28 | 1 | 0.010868 | -1.874 |
| w29 | 1 | 0.110144 | 12.728 |
| w30 | 2 | 0.000845 | -1.38 |
| w31 | 1 | 0.043843 | 0.601 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

12296 coin-days, 1358 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 34 of 208 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.0 % | 93 | 31.0 | 38.3 | 0 | - |
| choppy | 27.2 % | 123 | 22.0 | 27.2 | 3 | -0.395 % |
| falling | 43.8 % | 93 | 48.0 | 57.9 | 1355 | 0.150 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 19 of 195 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.9 % | 96 | 64.0 | 60.1 | 0 | - |
| agitated | 33.5 % | 89 | 37.0 | 46.2 | 1351 | 0.150 % |
| unknown | 19.6 % | 111 | 19.0 | 21.7 | 7 | -0.019 % |

**Regime**: false changes 37 of 352 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.7 % | 53 | 18.0 | 24.9 | 0 | - |
| rising agitated | 13.5 % | 51 | 28.0 | 32.6 | 0 | - |
| choppy calm | 13.1 % | 73 | 19.0 | 22.0 | 0 | - |
| choppy agitated | 8.2 % | 49 | 20.0 | 20.7 | 3 | -0.395 % |
| falling calm | 23.1 % | 65 | 28.0 | 43.7 | 0 | - |
| falling agitated | 11.7 % | 51 | 30.0 | 28.2 | 1348 | 0.151 % |
| unknown | 19.6 % | 111 | 19.0 | 21.7 | 7 | -0.019 % |
