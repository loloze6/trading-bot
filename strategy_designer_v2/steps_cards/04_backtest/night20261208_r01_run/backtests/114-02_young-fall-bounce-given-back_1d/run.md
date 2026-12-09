# Backtest of 114-02_young-fall-bounce-given-back_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-02_young-fall-bounce-given-back_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.113761 | -24.966 |
| w8 | 22 | -0.075544 | 11.967 |
| w9 | 16 | 0.05871 | 20.062 |
| w10 | 10 | 0.03522 | -6.085 |
| w11 | 0 | None | 0.0 |
| w12 | 6 | -0.001301 | -11.635 |
| w13 | 17 | -0.044569 | -36.485 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.145744 | -21.984 |
| w18 | 0 | None | 0.0 |
| w19 | 19 | 0.102788 | -9.457 |
| w20 | 22 | -0.022396 | 27.562 |
| w21 | 19 | 0.137744 | 17.793 |
| w22 | 7 | -0.227777 | -24.156 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.057124 | -11.983 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.03233 | -9.423 |
| w28 | 4 | -0.171403 | -15.739 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.068637 | -0.978 |
| w31 | 24 | 0.062499 | -4.436 |
| w32 | 25 | -0.020769 | -2.659 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 11 | 0.122317 | 10.444 |
| w24 | 18 | 0.005568 | -37.875 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.022152 | 35.228 |
| w27 | 17 | -0.058496 | -34.186 |
| w28 | 13 | 0.010345 | 6.449 |
| w29 | 21 | -0.074283 | -11.956 |
| w30 | 6 | 0.160223 | 24.809 |
| w31 | 17 | 0.116826 | 25.706 |
| w32 | 26 | -0.02878 | 31.666 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 15 | 0.071668 | 24.634 |
| w13 | 10 | -0.241968 | -62.537 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.07757 | -25.708 |
| w18 | 5 | -0.084707 | -24.429 |
| w19 | 10 | -0.087737 | -43.635 |
| w20 | 20 | 0.000191 | 23.297 |
| w21 | 6 | 0.115795 | -0.148 |
| w22 | 4 | 0.094381 | 1.421 |
| w23 | 18 | 0.122158 | 12.424 |
| w24 | 13 | 0.058116 | -28.049 |
| w25 | 7 | -0.101749 | -17.904 |
| w26 | 8 | -0.09967 | -32.545 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.028605 | 4.613 |
| w29 | 6 | -0.002137 | -10.748 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.031821 | -31.024 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 20 | -0.02392 | 5.149 |
| w27 | 17 | -0.023467 | -23.466 |
| w28 | 13 | 0.049022 | 17.923 |
| w29 | 19 | 0.022079 | -7.513 |
| w30 | 7 | 0.05755 | 30.674 |
| w31 | 23 | 0.122215 | -2.629 |
| w32 | 6 | -0.079495 | -27.787 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.002096 | -41.348 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.075417 | -6.468 |
| w27 | 19 | -0.098687 | -38.734 |
| w28 | 14 | 0.057083 | 18.209 |
| w29 | 18 | 0.001754 | 3.265 |
| w30 | 9 | 0.166348 | 19.5 |
| w31 | 18 | 0.087446 | 13.998 |
| w32 | 20 | -0.138738 | 20.368 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | -0.163669 | -66.639 |
| w22 | 2 | -0.043656 | -12.952 |
| w23 | 14 | -0.054816 | 1.041 |
| w24 | 10 | -0.016857 | -25.54 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.154426 | -24.531 |
| w27 | 11 | 0.040294 | -26.219 |
| w28 | 6 | -0.014555 | 7.584 |
| w29 | 17 | -0.051222 | -21.787 |
| w30 | 6 | 0.046698 | 22.963 |
| w31 | 19 | 0.098799 | 9.537 |
| w32 | 18 | -0.234314 | -2.697 |

- ADAUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.107266 | -5.967 |
| w19 | 13 | -0.074686 | -9.347 |
| w20 | 25 | 0.116496 | 68.565 |
| w21 | 14 | 0.058617 | 11.658 |
| w22 | 23 | -0.17477 | -40.953 |
| w23 | 5 | -0.159409 | -8.957 |
| w24 | 21 | 0.005099 | -42.357 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.058312 | -3.647 |
| w27 | 16 | 0.078533 | -47.583 |
| w28 | 2 | -0.046973 | -3.89 |
| w29 | 8 | -0.111188 | -37.365 |
| w30 | 5 | 0.147188 | 32.86 |
| w31 | 21 | 0.125008 | 20.072 |
| w32 | 24 | -0.237979 | -6.817 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 14 | 0.112666 | -11.843 |
| w15 | 6 | -0.039876 | -8.405 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.08324 | -29.338 |
| w18 | 9 | -0.106753 | -5.211 |
| w19 | 25 | -0.052817 | 26.988 |
| w20 | 16 | 0.107288 | 3.271 |
| w21 | 16 | 0.150275 | 4.955 |
| w22 | 6 | -0.217078 | -19.255 |
| w23 | 6 | -0.058108 | -72.051 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.003396 | 6.0 |
| w27 | 17 | 0.076805 | -37.796 |
| w28 | 12 | -0.095463 | -17.391 |
| w29 | 3 | 0.072796 | -5.636 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.091358 | 6.86 |
| w32 | 19 | -0.175202 | -19.139 |

- LTCUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.128677 | -13.742 |
| w8 | 14 | -0.062061 | 30.128 |
| w9 | 24 | 0.08119 | 24.123 |
| w10 | 10 | 0.09823 | -6.519 |
| w11 | 0 | None | 0.0 |
| w12 | 19 | 0.027913 | 23.712 |
| w13 | 17 | -0.07237 | -45.786 |
| w14 | 20 | -0.001483 | -14.054 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.082569 | -16.321 |
| w18 | 11 | -0.092758 | -11.71 |
| w19 | 17 | 0.003747 | 15.445 |
| w20 | 14 | 0.088984 | 10.982 |
| w21 | 5 | 0.058723 | 0.939 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.070326 | 4.467 |
| w24 | 16 | 0.008924 | -22.397 |
| w25 | 3 | 0.048732 | 2.183 |
| w26 | 10 | -0.041182 | 19.802 |
| w27 | 15 | 0.037431 | -2.259 |
| w28 | 5 | -0.045086 | -9.47 |
| w29 | 11 | 0.008471 | -40.197 |
| w30 | 5 | 0.084675 | 9.26 |
| w31 | 18 | 0.092476 | 28.115 |
| w32 | 28 | -0.151912 | 4.884 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 9 | 0.07587 | 27.953 |
| w13 | 8 | -0.102897 | -25.901 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.073357 | -19.748 |
| w18 | 7 | -0.196179 | -30.516 |
| w19 | 9 | 0.122228 | -25.14 |
| w20 | 11 | -0.006813 | -8.831 |
| w21 | 10 | 0.290342 | 5.489 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.299288 | -32.643 |
| w24 | 10 | 0.017991 | -13.602 |
| w25 | 15 | -0.031812 | -1.722 |
| w26 | 7 | 0.090068 | -7.588 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.044392 | -20.581 |
| w32 | 13 | 0.01914 | -13.421 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 16 | 0.06461 | -32.677 |
| w28 | 12 | 0.029617 | 13.224 |
| w29 | 20 | -0.000841 | -0.398 |
| w30 | 9 | 0.063847 | 24.023 |
| w31 | 19 | 0.094518 | 16.335 |
| w32 | 21 | 0.015378 | 5.957 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 929 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | -0.175917 | -18.957 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.043342 | 6.487 |
| w31 | 12 | -0.099421 | -30.319 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23255 coin-days, 8209 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 349 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.9 % | 166 | 35.0 | 48.9 | 0 | - |
| choppy | 23.2 % | 212 | 21.0 | 25.5 | 572 | -0.353 % |
| falling | 41.9 % | 162 | 59.5 | 60.1 | 7637 | -0.087 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 345 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.3 % | 174 | 64.0 | 60.5 | 4460 | -0.205 % |
| agitated | 36.0 % | 157 | 44.0 | 53.4 | 2204 | -0.096 % |
| unknown | 18.7 % | 205 | 19.0 | 21.2 | 1545 | 0.167 % |

**Regime**: false changes 61 of 623 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.5 % | 93 | 19.0 | 28.7 | 0 | - |
| rising agitated | 17.4 % | 103 | 27.0 | 39.3 | 0 | - |
| choppy calm | 10.8 % | 117 | 19.0 | 21.4 | 378 | -0.605 % |
| choppy agitated | 7.8 % | 91 | 19.0 | 19.9 | 126 | 0.100 % |
| falling calm | 23.0 % | 122 | 28.0 | 43.9 | 4082 | -0.168 % |
| falling agitated | 10.9 % | 83 | 29.0 | 30.5 | 2078 | -0.108 % |
| unknown | 18.7 % | 205 | 19.0 | 21.2 | 1545 | 0.167 % |
