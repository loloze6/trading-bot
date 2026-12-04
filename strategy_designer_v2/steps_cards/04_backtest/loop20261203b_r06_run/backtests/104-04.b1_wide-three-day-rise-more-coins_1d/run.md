# Backtest of 104-04.b1_wide-three-day-rise-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261203b_r06_run/plans/104-04.b1_wide-three-day-rise-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, ADAUSD, XRPUSD, ZECUSD, INJUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 7 | 0.018296 | 1.985 |
| w5 | 43 | -0.019126 | 51.39 |
| w6 | 12 | -0.127923 | -9.482 |
| w7 | 20 | -0.077499 | -6.093 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | -0.00193 | 4.202 |
| w11 | 5 | -0.101265 | -13.6 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 19 | 0.12721 | 39.696 |
| w16 | 36 | -0.083218 | 26.847 |
| w17 | 7 | -0.009203 | 4.182 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.027605 | -0.409 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.042254 | -1.795 |
| w26 | 13 | -0.106352 | -4.074 |
| w27 | 5 | -0.108956 | -8.977 |
| w28 | 16 | -0.084633 | -13.585 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 34 | 0.064594 | 19.688 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.155647 | -4.671 |
| w28 | 16 | -0.015412 | -7.282 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.078777 | -1.101 |
| w15 | 17 | -0.211681 | -12.673 |
| w16 | 38 | 0.023063 | 45.186 |
| w17 | 8 | -0.025317 | -5.466 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | -0.114291 | -11.843 |
| w27 | 4 | -0.007278 | -1.679 |
| w28 | 23 | -0.191251 | -6.512 |
| w29 | 13 | -0.094335 | -18.791 |
| w30 | 21 | -0.034707 | 1.614 |
| w31 | 7 | 0.106079 | 10.425 |
| w32 | 3 | -0.028777 | 9.504 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.013595 | -7.341 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.063805 | 0.307 |
| w28 | 11 | -0.063296 | -11.088 |
| w29 | 9 | 0.013401 | -0.481 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | -0.025153 | 1.809 |
| w25 | 26 | 0.174017 | 48.913 |
| w26 | 12 | -0.05414 | -3.212 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.016223 | -0.735 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | -0.061867 | -1.908 |
| w22 | 4 | 0.025207 | 2.281 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | -0.001769 | 10.212 |
| w26 | 11 | -0.0328 | -4.777 |
| w27 | 7 | -0.080777 | -3.446 |
| w28 | 17 | 0.056877 | -1.904 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | -0.043245 | -0.386 |
| w23 | 6 | -0.00298 | 2.125 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.113739 | -9.311 |
| w26 | 4 | -0.121409 | -11.002 |
| w27 | 28 | -0.023903 | 31.293 |
| w28 | 29 | -0.196168 | -8.035 |
| w29 | 10 | 0.09848 | 13.421 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 35 | 0.115939 | 6.943 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.09984 | -1.937 |
| w28 | 18 | 0.044694 | -8.978 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | -0.010498 | -4.443 |
| w16 | 23 | -0.009042 | 51.004 |
| w17 | 9 | -0.164073 | -7.87 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.056576 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.025532 | -0.969 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.222976 | -1.408 |
| w28 | 23 | -0.107714 | -17.951 |
| w29 | 7 | -0.029996 | -1.147 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 9 | -0.108078 | -5.67 |
| w14 | 7 | -0.144801 | -2.158 |
| w15 | 3 | -0.090627 | -3.49 |
| w16 | 35 | 0.062817 | 34.822 |
| w17 | 6 | -0.02854 | -5.536 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.040027 | -8.281 |
| w26 | 8 | 0.163419 | 13.562 |
| w27 | 8 | -0.03647 | -11.435 |
| w28 | 9 | 0.002222 | -7.064 |
| w29 | 0 | None | 0.0 |
| w30 | 23 | -0.103895 | 9.119 |
| w31 | 7 | -0.1261 | -15.299 |
| w32 | 3 | -0.111714 | -3.888 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.029289 | -1.146 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.029975 | -8.854 |
| w26 | 0 | None | 0.0 |
| w27 | 37 | 0.064319 | 32.262 |
| w28 | 18 | -0.072776 | -5.848 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21427 coin-days, 2587 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 356 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.4 % | 157 | 31.0 | 42.8 | 2546 | 0.059 % |
| choppy | 26.3 % | 216 | 22.0 | 26.0 | 41 | 0.105 % |
| falling | 42.4 % | 159 | 49.0 | 57.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 322 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 165 | 64.0 | 61.3 | 0 | - |
| agitated | 34.4 % | 141 | 40.0 | 52.2 | 2548 | 0.058 % |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 39 | 0.149 % |

**Regime**: false changes 69 of 605 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 87 | 19.0 | 24.7 | 0 | - |
| rising agitated | 15.7 % | 95 | 26.0 | 35.4 | 2507 | 0.057 % |
| choppy calm | 12.1 % | 123 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.8 % | 89 | 20.0 | 21.2 | 41 | 0.105 % |
| falling calm | 25.1 % | 121 | 31.0 | 44.4 | 0 | - |
| falling agitated | 9.9 % | 74 | 24.0 | 28.5 | 0 | - |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 39 | 0.149 % |
