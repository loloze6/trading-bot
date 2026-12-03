# Backtest of 039-01.b1_choppy-calm-swing-continuation_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/039-01.b1_choppy-calm-swing-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 7 | 0.018031 | 1.075 |
| w15 | 31 | -0.006882 | -33.118 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 0.041997 | -2.815 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.015527 | 4.221 |
| w23 | 16 | 0.104949 | 31.463 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.028211 | 8.96 |
| w27 | 7 | 0.072908 | 14.58 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.066319 | 9.398 |
| w30 | 33 | -0.159776 | -32.312 |
| w31 | 5 | 0.133084 | 16.432 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 30 | -0.095133 | -17.317 |
| w20 | 0 | None | 0.0 |
| w21 | 42 | -0.138532 | -27.833 |
| w22 | 42 | 0.009603 | 4.697 |
| w23 | 15 | -0.025098 | 2.829 |
| w24 | 6 | -0.024126 | 3.407 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.107449 | -23.541 |
| w30 | 18 | -0.092069 | -3.858 |
| w31 | 0 | None | 0.0 |
| w32 | 25 | -0.102033 | -16.696 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 8 | -0.04431 | -6.145 |
| w16 | 5 | -0.087041 | -13.269 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | -0.005133 | -2.254 |
| w19 | 35 | 0.097479 | 18.065 |
| w20 | 6 | 0.130547 | 6.514 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 22 | -0.035881 | -11.858 |
| w25 | 5 | 0.024741 | 5.738 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | -0.073178 | -24.058 |
| w30 | 6 | 0.019543 | 11.102 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.065409 | 8.503 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.066591 | -2.647 |
| w30 | 9 | 0.016756 | 4.859 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.097468 | 24.389 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.052423 | 33.589 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.148723 | 38.829 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | -0.114059 | -12.707 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 55.497 |
| w22 | 31 | -0.049457 | -6.192 |
| w23 | 24 | 0.033484 | -4.89 |
| w24 | 14 | -0.046981 | -0.609 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.104637 | 29.141 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.088607 | -9.507 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.10054 | -11.702 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 11 | 0.051747 | 5.309 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.080189 | -7.979 |
| w11 | 10 | 0.054778 | 2.415 |
| w12 | 11 | -0.179258 | -19.685 |
| w13 | 5 | 0.108361 | 53.124 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 17 | 0.071598 | 20.979 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.017786 | -0.948 |
| w24 | 8 | 0.049517 | 21.595 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.076442 | 11.793 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 6 | 0.008495 | 4.791 |
| w24 | 9 | -0.047342 | 0.934 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.06035 | 14.88 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.09616 | -5.907 |
| w30 | 17 | -0.02549 | 0.775 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | 0.054945 | 9.861 |
| w14 | 2 | 0.20571 | 54.61 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.000855 | -1.365 |
| w18 | 39 | -0.078004 | -19.205 |
| w19 | 8 | -0.10113 | -8.794 |
| w21 | 0 | -0.012882 | 0.0 |
| w22 | 0 | -0.023971 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.136415 | 28.867 |
| w25 | 26 | 0.058662 | 19.963 |
| w26 | 4 | 0.037769 | 8.651 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.150639 | 42.566 |
| w30 | 22 | -0.130622 | -11.158 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.055034 | -6.03 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 13 | -0.060745 | -10.243 |
| w13 | 19 | -0.006744 | 8.577 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 40 | -0.01058 | -8.09 |
| w19 | 16 | -0.164346 | -16.738 |
| w20 | 2 | -0.14843 | -1.369 |
| w21 | 13 | -0.029707 | -4.991 |
| w22 | 43 | 0.024845 | 5.258 |
| w23 | 47 | 0.018628 | 14.117 |
| w24 | 23 | -0.038577 | 3.322 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 41 | 0.011055 | -28.99 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.098902 | 8.603 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.254838 | -36.918 |
| w22 | 8 | 0.055163 | 3.222 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.037021 | 8.61 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.18062 | 47.262 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.080332 | -10.655 |
| w30 | 21 | -0.134821 | -3.749 |
| w31 | 0 | None | 0.0 |
| w32 | 32 | -0.078097 | -16.138 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 22 | -0.039603 | 0.579 |
| w24 | 23 | -0.263472 | -22.469 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.226024 | 78.47 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.122717 | 28.395 |
| w30 | 10 | 0.089825 | -17.242 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.100385 | 30.092 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 2841 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 61 | -0.134 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 2694 | 0.131 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 86 | 0.205 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 2792 | 0.135 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 49 | -0.313 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 61 | -0.134 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 2647 | 0.138 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 84 | 0.258 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 49 | -0.313 % |
