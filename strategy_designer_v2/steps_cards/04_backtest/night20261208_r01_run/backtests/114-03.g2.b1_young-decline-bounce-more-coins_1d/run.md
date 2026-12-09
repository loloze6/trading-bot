# Backtest of 114-03.g2.b1_young-decline-bounce-more-coins_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-03.g2.b1_young-decline-bounce-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 10 | 0.061771 | 3.202 |
| w8 | 30 | 0.016993 | 4.017 |
| w9 | 28 | 0.025233 | 8.632 |
| w10 | 23 | 0.004511 | -1.088 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | -0.150578 | 2.393 |
| w13 | 17 | 0.005162 | 7.534 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.02143 | -0.788 |
| w18 | 0 | None | 0.0 |
| w19 | 35 | -0.05704 | -4.144 |
| w20 | 30 | 0.01412 | 9.778 |
| w21 | 33 | -0.059006 | -10.734 |
| w22 | 7 | 0.20664 | 18.616 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.126278 | -0.835 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.051491 | 6.143 |
| w28 | 3 | 0.128472 | 7.555 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.182415 | -7.122 |
| w31 | 33 | 0.034212 | 24.652 |
| w32 | 36 | 0.071639 | -11.114 |

- DOTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 23 | 0.108705 | 16.53 |
| w25 | 0 | None | 0.0 |
| w26 | 25 | -0.072879 | -0.91 |
| w27 | 24 | 0.055683 | -16.385 |
| w28 | 23 | -0.025558 | -14.016 |
| w29 | 40 | 0.025797 | 3.359 |
| w30 | 16 | -0.119132 | -6.879 |
| w31 | 35 | -0.085874 | 8.154 |
| w32 | 36 | -0.058344 | -22.005 |

- ZECUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 13 | 0.246835 | 26.283 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.06146 | 7.648 |
| w18 | 13 | 0.029579 | -1.166 |
| w19 | 20 | 0.016914 | 10.725 |
| w20 | 36 | -0.087551 | -9.455 |
| w21 | 30 | -0.078688 | 17.14 |
| w22 | 30 | -0.087062 | -5.223 |
| w23 | 29 | 0.007608 | 12.426 |
| w24 | 23 | 0.009748 | -10.046 |
| w25 | 10 | 0.118747 | 9.066 |
| w26 | 15 | 0.054253 | -8.305 |
| w27 | 0 | None | 0.0 |
| w28 | 19 | -0.110945 | -8.759 |
| w29 | 2 | 0.101537 | 2.115 |
| w30 | 0 | None | 0.0 |
| w31 | 9 | 0.057623 | 3.169 |
| w32 | 0 | None | 0.0 |

- INJUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 23 | 0.000918 | -14.254 |
| w28 | 26 | -0.003875 | -6.348 |
| w29 | 21 | -0.087696 | -2.484 |
| w30 | 19 | -0.150378 | -5.033 |
| w31 | 38 | 0.03333 | 11.559 |
| w32 | 3 | 0.093466 | 17.348 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 19 | -0.040252 | -6.677 |
| w27 | 21 | 0.055735 | -9.744 |
| w28 | 23 | 0.009894 | 2.0 |
| w29 | 41 | -0.061195 | 5.115 |
| w30 | 25 | -0.1866 | -9.13 |
| w31 | 34 | -0.042092 | 8.431 |
| w32 | 39 | -0.040066 | -7.77 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | 0.040058 | 5.74 |
| w23 | 16 | -0.020679 | -1.006 |
| w24 | 12 | 0.1535 | -10.807 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.006686 | -4.755 |
| w27 | 19 | 0.007957 | -7.505 |
| w28 | 9 | -0.05284 | -3.182 |
| w29 | 18 | 0.090897 | 28.085 |
| w30 | 17 | -0.082001 | 4.285 |
| w31 | 39 | -0.089156 | 9.633 |
| w32 | 29 | 0.113623 | -10.693 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | -0.112143 | -10.926 |
| w19 | 33 | -0.001844 | -6.917 |
| w20 | 39 | -0.07259 | -10.312 |
| w21 | 38 | -0.059137 | 4.51 |
| w22 | 14 | 0.073616 | -0.611 |
| w23 | 12 | 0.017642 | 4.239 |
| w24 | 10 | 0.019511 | 16.627 |
| w25 | 0 | None | 0.0 |
| w26 | 34 | -0.109455 | 1.982 |
| w27 | 25 | 0.047197 | -21.571 |
| w28 | 2 | 0.005827 | 1.321 |
| w29 | 20 | 0.125669 | 23.698 |
| w30 | 21 | -0.072093 | 9.289 |
| w31 | 35 | -0.111998 | 0.478 |
| w32 | 34 | -0.017613 | -34.355 |

- BCHUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | 0.015075 | 5.683 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.036431 | 0.869 |
| w18 | 20 | -0.008154 | -13.158 |
| w19 | 35 | -0.007624 | -3.443 |
| w20 | 37 | 0.050272 | 37.99 |
| w21 | 32 | -0.154797 | -9.634 |
| w22 | 4 | 0.126521 | -5.536 |
| w23 | 5 | 0.10998 | -20.928 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.101976 | -1.64 |
| w27 | 23 | -0.064717 | -18.669 |
| w28 | 15 | -0.021434 | -13.087 |
| w29 | 3 | 0.146174 | 1.275 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | -0.063649 | -1.058 |
| w32 | 31 | 0.154646 | 53.122 |

- LTCUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | 0.111869 | 4.565 |
| w8 | 27 | -0.065468 | -2.263 |
| w9 | 31 | -0.05902 | -20.997 |
| w10 | 12 | -0.007953 | -1.411 |
| w11 | 0 | None | 0.0 |
| w12 | 36 | -0.015433 | -9.922 |
| w13 | 19 | 0.0165 | -3.365 |
| w14 | 24 | -0.086345 | -8.732 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | 0.017714 | 0.339 |
| w18 | 9 | -0.010979 | -4.476 |
| w19 | 31 | -0.06134 | -16.994 |
| w20 | 33 | -0.055236 | 16.985 |
| w21 | 16 | -0.007148 | -4.515 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.000128 | 1.202 |
| w24 | 26 | -0.018594 | -10.217 |
| w25 | 9 | -0.010528 | -3.281 |
| w26 | 21 | -0.072252 | -6.248 |
| w27 | 13 | -0.000357 | -12.93 |
| w28 | 11 | 0.006979 | -2.59 |
| w29 | 15 | -0.001917 | 20.195 |
| w30 | 5 | -0.070375 | -2.305 |
| w31 | 29 | -0.048142 | 16.233 |
| w32 | 41 | 0.020441 | -15.439 |

- XMRUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.093924 | 6.747 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.03812 | 1.023 |
| w18 | 15 | 0.102278 | -2.721 |
| w19 | 16 | -0.001405 | 8.515 |
| w20 | 14 | -0.061371 | 3.427 |
| w21 | 28 | -0.147056 | -9.038 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.208655 | -10.607 |
| w24 | 13 | -0.088183 | 0.439 |
| w25 | 23 | -0.035309 | -0.515 |
| w26 | 5 | -0.072069 | 3.406 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | 0.010776 | 7.974 |
| w32 | 12 | -0.055305 | 1.24 |

- AVAXUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 23 | -0.089017 | -6.729 |
| w29 | 25 | -0.045132 | 4.291 |
| w30 | 15 | -0.110621 | -2.039 |
| w31 | 35 | -0.050638 | 11.373 |
| w32 | 36 | 0.005352 | -7.31 |

- TRXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.050513 | -9.071 |
| w31 | 24 | 0.099169 | 16.787 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21791 coin-days, 9321 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 51 of 330 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 156 | 36.0 | 49.4 | 0 | - |
| choppy | 23.2 % | 200 | 21.5 | 25.2 | 450 | -0.073 % |
| falling | 41.4 % | 153 | 49.0 | 59.0 | 8871 | 0.004 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 316 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 160 | 64.0 | 61.1 | 5100 | 0.008 % |
| agitated | 36.8 % | 147 | 45.0 | 54.5 | 2544 | -0.002 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 1677 | -0.017 % |

**Regime**: false changes 56 of 577 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.6 % | 88 | 19.5 | 28.7 | 0 | - |
| rising agitated | 17.7 % | 95 | 30.0 | 40.7 | 0 | - |
| choppy calm | 10.8 % | 108 | 19.0 | 21.9 | 271 | -0.047 % |
| choppy agitated | 7.7 % | 86 | 19.0 | 19.5 | 139 | -0.075 % |
| falling calm | 22.5 % | 111 | 28.0 | 44.1 | 4829 | 0.011 % |
| falling agitated | 11.3 % | 80 | 29.0 | 30.9 | 2405 | 0.002 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 1677 | -0.017 % |
