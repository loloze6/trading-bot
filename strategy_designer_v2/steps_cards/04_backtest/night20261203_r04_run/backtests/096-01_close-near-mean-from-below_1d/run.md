# Backtest of 096-01_close-near-mean-from-below_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/096-01_close-near-mean-from-below_1d.md`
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
| w8 | 1 | -0.09526 | 1.901 |
| w9 | 3 | -0.02597 | 36.725 |
| w10 | 1 | -0.15442 | -15.426 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.155279 | -11.293 |
| w13 | 2 | -0.071846 | -13.783 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.058535 | 5.369 |
| w20 | 1 | 0.133581 | 8.772 |
| w21 | 2 | 0.02244 | 5.906 |
| w22 | 2 | -0.125421 | -14.697 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.049785 | -5.131 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.146947 | -5.534 |
| w31 | 1 | 0.156613 | 12.102 |
| w32 | 1 | -0.098652 | -8.771 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.107808 | -2.734 |
| w19 | 1 | None | 12.086 |
| w20 | 1 | 0.116348 | 7.364 |
| w21 | 1 | -0.004596 | 15.447 |
| w22 | 3 | -0.246935 | -23.204 |
| w23 | 2 | -0.131734 | -10.394 |
| w24 | 2 | 0.034246 | -17.157 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.04172 | 5.648 |
| w27 | 2 | 0.021856 | -6.788 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.127312 | -11.737 |
| w30 | 1 | 0.067816 | 11.17 |
| w31 | 2 | 0.054537 | 7.032 |
| w32 | 1 | -0.102455 | 3.338 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 1 | -0.032274 | 7.449 |
| w13 | 2 | -0.145227 | -16.404 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.114738 | -5.411 |
| w19 | 1 | -0.080116 | -5.087 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.029307 | -0.884 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.299288 | -11.474 |
| w24 | 1 | -0.059209 | -8.481 |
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
| w24 | 1 | -0.018113 | -10.233 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.01308 | 7.01 |
| w31 | 2 | 0.022542 | 8.472 |
| w32 | 1 | 0.035253 | -5.115 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 1 | 0.072598 | -13.854 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.026157 | 5.239 |
| w27 | 1 | 0.000988 | -8.452 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.067028 | 8.334 |
| w30 | 1 | 0.03701 | 8.932 |
| w31 | 1 | -0.030354 | 0.415 |
| w32 | 4 | 0.106334 | 9.387 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | -0.074952 | -12.266 |
| w22 | 1 | -0.069281 | -3.888 |
| w23 | 2 | -0.142449 | -6.75 |
| w24 | 4 | 0.027357 | -13.422 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.125529 | -11.568 |
| w30 | 1 | 0.040167 | 5.552 |
| w31 | 2 | None | 3.55 |
| w32 | 4 | -0.084961 | -0.108 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | 0.057505 | -12.343 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.029004 | 5.682 |
| w27 | 1 | -0.040321 | -11.948 |
| w28 | 2 | -0.117701 | -2.861 |
| w29 | 5 | -0.094786 | -8.239 |
| w30 | 2 | 0.017158 | 15.52 |
| w31 | 4 | 0.016848 | 7.377 |
| w32 | 5 | None | 3.694 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | -0.085989 | -14.205 |
| w14 | 2 | -0.103014 | -11.548 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.022496 | 9.022 |
| w21 | 0 | -0.192867 | 0.0 |
| w22 | 0 | -0.191967 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.10541 | -8.77 |
| w26 | 2 | -0.13353 | -10.807 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.037709 | -5.07 |
| w30 | 1 | 0.039877 | 5.493 |
| w31 | 1 | 0.337326 | 15.274 |
| w32 | 3 | -0.051562 | -9.007 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.189138 | -14.345 |
| w22 | 1 | 0.04887 | 3.227 |
| w23 | 2 | None | 24.793 |
| w24 | 3 | 0.096699 | -17.374 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.00341 | 3.776 |
| w27 | 1 | 0.12501 | -7.778 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.189607 | -18.764 |
| w30 | 1 | 0.057281 | 14.652 |
| w31 | 1 | -0.047204 | -0.877 |
| w32 | 2 | -0.09489 | -4.618 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 3 | 0.049246 | 2.592 |
| w27 | 1 | -0.007705 | -1.989 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.077403 | -6.004 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.02571 | 6.762 |
| w32 | 1 | -0.124383 | -11.093 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.084528 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.080036 | -3.101 |
| w8 | 2 | -0.044709 | 8.42 |
| w9 | 1 | -0.001195 | 16.145 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.104215 | 16.788 |
| w13 | 2 | -0.129281 | -19.634 |
| w14 | 1 | -0.09963 | -11.734 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.052719 | -4.054 |
| w19 | 2 | None | 9.484 |
| w20 | 2 | 0.095155 | 10.08 |
| w21 | 1 | -0.013392 | -6.019 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.132443 | -13.463 |
| w25 | 1 | 0.005256 | -0.838 |
| w26 | 1 | 0.07071 | 6.536 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.065086 | -7.015 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.038888 | 11.236 |
| w32 | 4 | -0.107303 | -4.557 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 2 | 0.017487 | 2.9 |
| w20 | 2 | 0.095715 | 15.036 |
| w21 | 3 | -0.064896 | -3.991 |
| w22 | 2 | -0.159642 | -7.624 |
| w23 | 2 | 0.027031 | 21.853 |
| w24 | 2 | 0.002133 | -16.198 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.054831 | 11.029 |
| w27 | 3 | 0.007563 | -1.351 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.097566 | -7.687 |
| w30 | 1 | 0.500668 | 5.898 |
| w31 | 2 | 0.066738 | 4.215 |
| w32 | 4 | -0.138399 | -8.997 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 5788 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 10 | -0.168 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 5778 | -0.022 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 5769 | -0.021 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 19 | -0.247 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 10 | -0.168 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 5759 | -0.021 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 19 | -0.247 % |
