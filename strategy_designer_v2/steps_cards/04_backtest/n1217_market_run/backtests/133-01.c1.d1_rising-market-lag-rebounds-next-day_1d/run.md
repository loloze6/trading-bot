# Backtest of 133-01.c1.d1_rising-market-lag-rebounds-next-day_1d

- Plan: `../../../../03_test_plan/n1217_market_run/plans/133-01.c1.d1_rising-market-lag-rebounds-next-day_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.083833 | 3.614 |
| w11 | 41 | 0.167614 | 14.67 |
| w12 | 0 | None | 0.0 |
| w13 | 15 | -0.092941 | -7.245 |
| w14 | 8 | -0.045328 | -4.285 |
| w15 | 9 | -0.082635 | -12.786 |
| w16 | 59 | 0.146972 | 52.715 |
| w17 | 10 | -0.046419 | -4.187 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 29 | -0.135643 | -18.865 |
| w23 | 22 | -0.032604 | 3.963 |
| w24 | 62 | -0.133349 | -23.989 |
| w25 | 46 | 0.098477 | 21.912 |
| w26 | 19 | -0.012745 | -6.46 |
| w27 | 19 | 0.170446 | 16.218 |
| w28 | 13 | 0.083304 | 5.335 |
| w29 | 28 | -0.024749 | -1.898 |
| w30 | 30 | -0.038045 | -6.909 |
| w31 | 11 | 0.045573 | -0.221 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 29 | -0.067775 | -17.947 |
| w14 | 15 | 0.202505 | 35.572 |
| w15 | 55 | 0.000481 | -9.852 |
| w16 | 59 | 0.03302 | 23.724 |
| w17 | 9 | 0.19302 | 15.809 |
| w18 | 47 | 0.172495 | 26.825 |
| w19 | 11 | 0.104637 | 4.453 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | 0.133023 | 14.695 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.025535 | 5.569 |
| w25 | 44 | 0.031909 | -6.259 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.112733 | -6.227 |
| w28 | 13 | 0.066575 | 1.102 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 42 | 0.200505 | 53.448 |
| w7 | 19 | -0.017703 | -2.596 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 18 | 0.022995 | 0.578 |
| w12 | 0 | None | 0.0 |
| w13 | 16 | -0.079635 | -3.684 |
| w14 | 55 | -0.054026 | 1.274 |
| w15 | 19 | -0.097468 | -10.977 |
| w16 | 45 | 0.096812 | 33.374 |
| w17 | 11 | 0.010425 | -3.135 |
| w18 | 19 | 0.017938 | 1.616 |
| w19 | 5 | -0.136014 | -3.532 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.165958 | -11.42 |
| w25 | 6 | -0.219454 | -13.15 |
| w26 | 14 | -0.09363 | -4.983 |
| w27 | 33 | 0.004145 | 8.863 |
| w28 | 16 | -0.078261 | -4.244 |
| w29 | 3 | -0.084083 | -2.971 |
| w30 | 36 | -0.085778 | 4.714 |
| w31 | 19 | -0.042903 | -6.096 |
| w32 | 29 | -0.049269 | 9.138 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.014708 | 0.631 |
| w18 | 36 | -0.064554 | -4.075 |
| w19 | 12 | -0.263562 | -12.716 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | -0.110104 | -8.257 |
| w23 | 4 | 0.030473 | -0.239 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | 0.067855 | 4.666 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.0446 | -0.092 |
| w28 | 14 | -0.189987 | -12.191 |
| w29 | 28 | 0.034028 | 1.297 |
| w30 | 13 | -0.01657 | -4.725 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.012912 | -0.253 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.071201 | -2.418 |
| w23 | 3 | -0.072936 | -2.181 |
| w24 | 17 | -0.061468 | -3.382 |
| w25 | 53 | 0.065692 | 3.32 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.128945 | -5.067 |
| w28 | 10 | -0.126585 | -8.112 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 24 | -0.143016 | -9.274 |
| w16 | 55 | -0.012904 | 38.725 |
| w17 | 47 | -0.046738 | -5.825 |
| w18 | 7 | -0.167211 | -8.626 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.107334 | -2.817 |
| w22 | 18 | -0.08287 | -7.554 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | 0.099801 | 9.02 |
| w25 | 60 | 0.034674 | 16.425 |
| w26 | 22 | 0.024975 | -0.294 |
| w27 | 22 | 0.077766 | 17.149 |
| w28 | 24 | 0.011331 | -5.24 |
| w29 | 0 | 0.013441 | 0.0 |
| w30 | 17 | -0.109902 | -14.472 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.076812 | -4.624 |
| w23 | 2 | -0.063565 | -0.878 |
| w24 | 14 | -0.029231 | 3.493 |
| w25 | 67 | 0.01339 | -1.613 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.064404 | 11.313 |
| w28 | 14 | -0.043682 | -4.649 |
| w29 | 3 | 0.024119 | 0.486 |
| w30 | 17 | -0.00593 | -4.288 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.034387 | 0.0 |
| w2 | 31 | -0.192989 | -26.443 |
| w3 | 0 | None | 0.0 |
| w4 | 7 | 0.039044 | 3.808 |
| w5 | 53 | 0.072222 | 32.624 |
| w6 | 63 | -0.032096 | 14.661 |
| w7 | 28 | -0.030161 | -5.086 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 25 | 0.028198 | 8.569 |
| w11 | 48 | -0.048659 | -10.911 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.006064 | 0.736 |
| w14 | 8 | 0.033524 | 1.754 |
| w15 | 26 | -0.022844 | -0.232 |
| w16 | 59 | -0.00027 | 15.932 |
| w17 | 12 | -0.092885 | -10.065 |
| w18 | 9 | -0.081495 | -8.335 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.143351 | -6.123 |
| w22 | 40 | -0.101831 | -14.444 |
| w23 | 6 | -0.103067 | -8.61 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | 0.038028 | 4.377 |
| w26 | 23 | -0.048229 | -3.379 |
| w27 | 15 | 0.091488 | 12.724 |
| w28 | 27 | -0.113558 | -14.237 |
| w29 | 13 | -0.099982 | -7.692 |
| w30 | 16 | 0.051845 | 1.646 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.010449 | -2.89 |
| w18 | 26 | -0.004149 | -3.639 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.139399 | -5.564 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | 0.035998 | 8.012 |
| w25 | 55 | 0.082023 | 1.36 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.163928 | -9.59 |
| w28 | 14 | -0.038189 | -3.518 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 54 | 0.07299 | 53.946 |
| w17 | 21 | -0.003773 | -0.556 |
| w18 | 34 | -0.023312 | -10.147 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | 0.021933 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.02998 | -1.763 |
| w23 | 43 | -0.155934 | -19.712 |
| w24 | 51 | -0.051341 | 5.091 |
| w25 | 47 | -0.10998 | -17.882 |
| w26 | 21 | -0.228747 | -23.006 |
| w27 | 58 | -0.047329 | 26.563 |
| w28 | 47 | -0.040747 | -13.813 |
| w29 | 49 | 0.149497 | 35.198 |
| w30 | 24 | -0.046813 | -12.551 |
| w31 | 11 | 0.068702 | 3.748 |
| w32 | 46 | 0.084722 | -2.399 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 38 | 0.066082 | 13.252 |
| w23 | 4 | -0.02514 | -1.497 |
| w24 | 24 | 0.113011 | 14.432 |
| w25 | 39 | -0.206074 | -35.524 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.086237 | -4.356 |
| w28 | 24 | -0.141993 | -17.545 |
| w29 | 3 | -0.011958 | -0.282 |
| w30 | 14 | 0.029931 | -1.732 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.013596 | -0.415 |
| w14 | 53 | 0.046526 | 20.56 |
| w15 | 37 | 0.082118 | 13.592 |
| w16 | 55 | 0.049 | 37.15 |
| w17 | 39 | -0.094547 | -7.792 |
| w18 | 42 | -0.045618 | -14.513 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.103527 | -4.562 |
| w23 | 15 | -0.047615 | -11.911 |
| w24 | 17 | -0.027719 | 3.941 |
| w25 | 51 | 0.29404 | 41.296 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | -0.089499 | -2.712 |
| w28 | 25 | -0.060834 | -12.55 |
| w29 | 3 | -0.071421 | -1.563 |
| w30 | 20 | -0.107201 | -18.687 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

28001 coin-days, 4177 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 431 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.8 % | 190 | 31.0 | 42.4 | 4177 | 0.052 % |
| choppy | 23.5 % | 257 | 22.0 | 25.6 | 0 | - |
| falling | 47.8 % | 214 | 62.0 | 62.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 377 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.3 % | 205 | 60.0 | 61.9 | 1085 | -0.087 % |
| agitated | 30.0 % | 163 | 44.0 | 51.6 | 1936 | 0.038 % |
| unknown | 24.6 % | 239 | 19.0 | 28.8 | 1156 | 0.205 % |

**Regime**: false changes 61 of 682 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.8 % | 90 | 18.0 | 24.4 | 1085 | -0.087 % |
| rising agitated | 13.2 % | 102 | 27.0 | 36.1 | 1936 | 0.038 % |
| choppy calm | 11.0 % | 141 | 19.0 | 21.9 | 0 | - |
| choppy agitated | 6.3 % | 88 | 19.0 | 20.1 | 0 | - |
| falling calm | 26.5 % | 162 | 30.5 | 45.8 | 0 | - |
| falling agitated | 10.6 % | 90 | 31.0 | 32.9 | 0 | - |
| unknown | 24.6 % | 239 | 19.0 | 28.8 | 1156 | 0.205 % |
