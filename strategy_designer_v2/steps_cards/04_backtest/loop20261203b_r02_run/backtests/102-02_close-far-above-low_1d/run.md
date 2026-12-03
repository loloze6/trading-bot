# Backtest of 102-02_close-far-above-low_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/102-02_close-far-above-low_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 9 | -0.103879 | 1.688 |
| w15 | 16 | 0.067768 | 6.855 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | -0.14986 | -45.644 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.09401 | 25.863 |
| w23 | 16 | -0.085801 | 20.942 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.064078 | 19.766 |
| w27 | 3 | 0.013484 | 9.11 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.028636 | 5.304 |
| w30 | 20 | -0.090391 | -1.082 |
| w31 | 5 | -0.363894 | -10.559 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 25 | 0.039506 | -6.191 |
| w20 | 0 | None | 0.0 |
| w21 | 18 | 0.016009 | -21.856 |
| w22 | 22 | 0.056002 | 33.932 |
| w23 | 5 | -0.031642 | -8.562 |
| w24 | 15 | -0.103047 | -5.541 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.032555 | -9.424 |
| w30 | 17 | -0.006323 | -26.947 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.118785 | -0.397 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | -0.080354 | -0.43 |
| w16 | 4 | 0.154724 | 18.419 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | 0.009212 | -10.247 |
| w19 | 22 | -0.117023 | -12.712 |
| w20 | 1 | -0.084902 | -4.979 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.042732 | -7.868 |
| w25 | 4 | 0.129523 | -9.922 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.077725 | -8.601 |
| w30 | 4 | -0.003477 | 1.427 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.042517 | 13.793 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.003253 | 1.552 |
| w30 | 8 | 0.064451 | -15.472 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.057945 | 22.086 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | -0.065748 | 21.359 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.122358 | 25.442 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.022183 | -10.637 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.620212 | 34.654 |
| w22 | 20 | -0.059431 | -11.032 |
| w23 | 19 | -0.073271 | -17.364 |
| w24 | 13 | -0.01178 | 11.586 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.111644 | 22.08 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.085196 | -7.846 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.115427 | -10.743 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 9 | 0.099139 | -6.867 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.06308 | 0.726 |
| w11 | 4 | 0.009016 | 1.065 |
| w12 | 11 | -0.069381 | -3.445 |
| w13 | 10 | 0.041468 | 21.767 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 11 | -0.059329 | -19.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.01561 | 1.161 |
| w24 | 9 | -0.101944 | -4.088 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.073725 | 7.533 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 7 | -0.146075 | -10.788 |
| w24 | 10 | -0.004946 | -7.418 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.044092 | 28.655 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.142833 | -17.111 |
| w30 | 12 | 0.075961 | -14.051 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | 0.080771 | 12.138 |
| w14 | 5 | 0.207392 | 39.129 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.079959 | -4.16 |
| w18 | 32 | 0.089391 | 2.831 |
| w19 | 5 | 0.044449 | -2.682 |
| w21 | 0 | 0.077871 | 0.0 |
| w22 | 0 | -0.120543 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.224657 | 32.446 |
| w25 | 19 | -0.002868 | -9.279 |
| w26 | 5 | 0.013157 | -6.273 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.120008 | 18.623 |
| w30 | 10 | 0.082818 | 12.09 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.099616 | -4.059 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 10 | -0.008753 | -12.386 |
| w13 | 15 | 0.011125 | 14.153 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | -0.031754 | -34.002 |
| w19 | 8 | -0.028751 | -11.62 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.027386 | -2.535 |
| w22 | 34 | 0.094442 | 25.467 |
| w23 | 38 | -0.089995 | -30.365 |
| w24 | 16 | 0.043315 | 14.276 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.067783 | 21.978 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.336474 | -29.49 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.040196 | 0.576 |
| w22 | 3 | -0.054761 | -7.864 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.057376 | 12.329 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.06211 | 8.224 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.09571 | -10.997 |
| w30 | 13 | 0.027362 | -19.318 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | 0.02858 | -12.917 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 16 | -0.059259 | -30.133 |
| w24 | 19 | -0.113636 | 5.157 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.28414 | 49.06 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.077082 | 0.185 |
| w30 | 5 | -0.088493 | -8.826 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.101511 | 2.046 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 1943 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 45 | -0.653 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 1874 | 0.089 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 24 | -1.334 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 1915 | 0.042 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 28 | 0.835 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 45 | -0.653 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 1847 | 0.078 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 23 | -1.423 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 28 | 0.835 % |
