# Backtest of 135-02_choppy-calm-range-widening-falls_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/135-02_choppy-calm-range-widening-falls_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.062931 | 0.0 |
| w2 | 0 | -0.027276 | 0.0 |
| w3 | 1 | 0.084058 | -0.11 |
| w4 | 2 | 0.105994 | 11.5 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 15 | -0.052962 | 11.136 |
| w14 | 8 | 0.005893 | -4.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | 0.073721 | 17.531 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | -0.020893 | -2.214 |
| w22 | 7 | -0.174321 | -28.762 |
| w23 | 8 | -0.284759 | -27.395 |
| w24 | 3 | 0.06473 | -0.478 |
| w25 | 9 | -0.075846 | -30.631 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.11304 | -32.273 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.030035 | -0.106 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.08504 | 9.755 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | -0.137378 | -32.194 |
| w19 | 10 | -0.026219 | 1.899 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | 0.153344 | 31.501 |
| w22 | 2 | -0.121203 | 1.435 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.022832 | -17.707 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.173552 | -39.843 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.014903 | -1.108 |
| w30 | 7 | -0.023677 | -0.405 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | 0.251944 | 39.193 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.031638 | 1.414 |
| w11 | 7 | -0.100133 | -10.172 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.040709 | -2.75 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | 0.042311 | 10.512 |
| w19 | 10 | 0.052771 | 11.893 |
| w20 | 2 | -0.155232 | 8.977 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.112911 | -14.098 |
| w23 | 27 | -0.043703 | -17.255 |
| w24 | 10 | -0.025117 | -10.466 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 19 | -0.138617 | -29.026 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.1636 | 11.535 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.024954 | -1.54 |
| w23 | 5 | -0.073484 | -9.268 |
| w24 | 17 | 0.112618 | 12.742 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.226812 | -52.287 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.030203 | -1.763 |
| w30 | 6 | 0.206319 | -1.333 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.106498 | -31.507 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.044576 | -13.988 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.010872 | -27.542 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.139421 | -40.996 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.118237 | 13.708 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.058818 | 7.524 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.620212 | -31.65 |
| w22 | 19 | 0.046913 | 0.769 |
| w23 | 7 | 0.060977 | 8.268 |
| w24 | 16 | 0.013249 | -17.908 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.083219 | -13.003 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.082913 | 11.325 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.09062 | 13.162 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 4 | 0.133986 | 5.873 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | -0.06688 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.092475 | 1.505 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | -0.055753 | -8.134 |
| w13 | 9 | -0.050979 | -9.19 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 10 | -0.032529 | -3.878 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.006634 | -1.26 |
| w24 | 15 | 0.083161 | -7.371 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.012588 | -0.062 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 8 | -0.05665 | -5.875 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.012698 | 2.563 |
| w14 | 6 | -0.103749 | -20.385 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.024477 | -0.924 |
| w18 | 9 | -0.015081 | -1.836 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.043959 | 0.0 |
| w22 | 0 | -0.025504 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.005973 | -6.058 |
| w25 | 10 | -0.161607 | -24.344 |
| w26 | 7 | -0.030818 | -7.549 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.065154 | -14.25 |
| w30 | 15 | -0.041355 | -0.368 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.052618 | 5.848 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.187472 | -10.032 |
| w16 | 2 | 0.062912 | -0.29 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.069433 | -7.205 |
| w19 | 12 | -0.043024 | -9.051 |
| w20 | 0 | None | 0.0 |
| w21 | 15 | -0.010597 | 2.617 |
| w22 | 14 | 0.080642 | 1.117 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.004397 | -12.734 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.071342 | 3.819 |
| w30 | 2 | -0.033416 | -1.401 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.037382 | 9.658 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.006156 | -2.192 |
| w23 | 7 | 0.059156 | -2.891 |
| w24 | 6 | -0.056759 | -34.741 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.171263 | -33.926 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | -0.095246 | -34.11 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.105424 | 5.972 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.077344 | 8.96 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.157714 | -57.803 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.119775 | -29.719 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.073547 | 2.513 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

26178 coin-days, 2097 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 385 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.1 % | 166 | 35.0 | 45.9 | 138 | 0.156 % |
| choppy | 23.0 % | 234 | 22.0 | 25.7 | 1869 | -0.317 % |
| falling | 47.9 % | 200 | 64.0 | 62.7 | 90 | -0.235 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 373 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 206 | 64.5 | 62.0 | 1981 | -0.301 % |
| agitated | 33.3 % | 168 | 43.0 | 52.0 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 116 | 0.037 % |

**Regime**: false changes 65 of 679 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 96 | 16.0 | 23.7 | 133 | 0.164 % |
| rising agitated | 15.2 % | 103 | 28.0 | 38.6 | 0 | - |
| choppy calm | 12.1 % | 145 | 19.0 | 21.8 | 1759 | -0.340 % |
| choppy agitated | 6.5 % | 84 | 19.0 | 20.2 | 0 | - |
| falling calm | 28.0 % | 163 | 31.0 | 45.0 | 89 | -0.237 % |
| falling agitated | 11.7 % | 89 | 33.0 | 34.3 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 116 | 0.037 % |
