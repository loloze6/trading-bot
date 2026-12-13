# Backtest of 122-02_heavy-volume-multiday-rise-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/122-02_heavy-volume-multiday-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 14 | -0.117364 | -9.582 |
| w3 | 0 | None | 0.0 |
| w4 | 4 | -0.034935 | -0.294 |
| w5 | 29 | -0.001694 | 13.353 |
| w6 | 17 | 0.06726 | 12.271 |
| w7 | 7 | -0.027734 | 12.42 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.008518 | 3.54 |
| w11 | 19 | -0.001464 | 2.9 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | -0.112074 | -7.13 |
| w15 | 18 | -0.000401 | 30.252 |
| w16 | 19 | 0.005536 | 1.708 |
| w17 | 5 | 0.053772 | 0.528 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.016538 | 3.941 |
| w23 | 1 | -0.091566 | -3.796 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.108972 | -5.211 |
| w26 | 3 | -0.002367 | -0.467 |
| w27 | 8 | -0.070587 | 13.043 |
| w28 | 18 | -0.153498 | -16.166 |
| w29 | 4 | -0.046427 | -1.548 |
| w30 | 6 | -0.068832 | -7.005 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 21 | 0.044637 | 12.498 |
| w17 | 3 | 0.032367 | -4.7 |
| w18 | 6 | -0.070028 | -17.338 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.082475 | 15.153 |
| w25 | 14 | 0.140033 | 18.669 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.005614 | 3.381 |
| w28 | 5 | 0.074965 | 0.814 |
| w29 | 3 | -0.123189 | -4.78 |
| w30 | 2 | -0.053636 | -0.329 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 13 | -0.010908 | 4.365 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 10 | -0.110168 | -6.686 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.031583 | -1.018 |
| w14 | 32 | -0.021548 | 16.453 |
| w15 | 6 | -0.04485 | -1.038 |
| w16 | 14 | -0.147331 | -8.085 |
| w17 | 4 | -0.147014 | -34.435 |
| w18 | 3 | 0.013639 | 2.055 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.142539 | 8.442 |
| w27 | 26 | 0.072826 | 19.572 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | 0.143755 | 108.108 |
| w31 | 1 | -0.090955 | -1.164 |
| w32 | 15 | -0.02911 | 1.1 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.112448 | -2.582 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.1606 | -11.681 |
| w25 | 14 | 0.080088 | 12.913 |
| w26 | 0 | None | 0.0 |
| w27 | 21 | -0.046083 | 15.868 |
| w28 | 7 | -0.054775 | -9.423 |
| w29 | 17 | -0.146657 | -18.755 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.047499 | 11.625 |
| w25 | 11 | 0.113905 | 9.823 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | -0.003895 | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 9 | -0.00334 | 2.567 |
| w16 | 18 | 0.02295 | 110.276 |
| w17 | 10 | 0.038861 | 7.488 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.027945 | -6.729 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.001296 | -0.466 |
| w25 | 9 | 0.288156 | 97.344 |
| w26 | 3 | 0.008203 | -0.412 |
| w27 | 3 | 0.296811 | 74.329 |
| w28 | 5 | -0.101109 | -3.951 |
| w29 | 0 | -0.001365 | 0.0 |
| w30 | 3 | 0.006315 | -3.385 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.049761 | -5.477 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.055359 | -0.179 |
| w14 | 1 | -0.15539 | -1.514 |
| w15 | 8 | -0.148063 | -2.325 |
| w16 | 19 | 0.003358 | 23.454 |
| w17 | 3 | -0.044564 | -0.014 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.161991 | -5.649 |
| w23 | 3 | -0.094111 | -1.641 |
| w24 | 21 | -0.100209 | -13.798 |
| w25 | 17 | 0.147155 | 35.187 |
| w26 | 7 | 0.012522 | -1.265 |
| w27 | 6 | 0.006834 | -2.476 |
| w28 | 0 | -0.196753 | 0.0 |
| w29 | 13 | -0.125668 | -3.178 |
| w30 | 11 | -0.109209 | -10.27 |
| w31 | 7 | -0.018663 | -0.501 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 22 | -0.042013 | 17.442 |
| w7 | 3 | -0.138623 | -1.946 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.097917 | -4.141 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 27 | -0.057003 | 7.621 |
| w15 | 36 | -0.035035 | 14.114 |
| w16 | 23 | -0.002515 | 44.291 |
| w17 | 0 | -0.137365 | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.117553 | -6.188 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.060466 | -11.059 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.235845 | -14.329 |
| w27 | 1 | -0.02964 | -1.294 |
| w28 | 19 | 0.001254 | 18.233 |
| w29 | 10 | 0.064178 | 1.81 |
| w30 | 15 | -0.204343 | -19.384 |
| w31 | 2 | -0.02553 | -2.407 |
| w32 | 6 | 0.068021 | 13.999 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | -0.116991 | -23.045 |
| w14 | 9 | -0.052941 | 0.69 |
| w15 | 15 | -0.033206 | -4.424 |
| w16 | 20 | -0.029059 | 6.818 |
| w17 | 1 | -0.057683 | -3.555 |
| w18 | 14 | 0.012859 | -3.944 |
| w19 | 3 | -0.088627 | -0.87 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.097428 | -4.778 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.12837 | -6.782 |
| w25 | 15 | 0.178079 | 20.69 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.017346 | -1.622 |
| w28 | 2 | -0.196309 | -1.403 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 26 | -0.01995 | 16.1 |
| w17 | 1 | -0.115823 | -0.888 |
| w18 | 18 | -0.146041 | -10.893 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.010937 | -0.729 |
| w23 | 21 | -0.10321 | -19.822 |
| w24 | 29 | 0.074433 | 24.697 |
| w25 | 25 | 0.007197 | 2.383 |
| w26 | 13 | -0.168867 | -16.785 |
| w27 | 15 | -0.061414 | 60.351 |
| w28 | 18 | -0.038166 | -5.574 |
| w29 | 26 | 0.017504 | 23.455 |
| w30 | 3 | 0.102769 | 5.39 |
| w31 | 3 | 0.035328 | 1.432 |
| w32 | 21 | 0.080223 | 13.637 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 21 | -0.087277 | -26.966 |
| w3 | 6 | -0.010806 | -0.728 |
| w4 | 15 | 0.217886 | 103.433 |
| w5 | 16 | -0.063919 | 9.194 |
| w6 | 14 | 0.00489 | 11.137 |
| w7 | 8 | -0.058577 | -1.448 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 10 | 0.184223 | 38.024 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.116242 | -7.659 |
| w14 | 16 | 0.156711 | 49.334 |
| w15 | 20 | -0.0334 | 2.198 |
| w16 | 13 | 0.02925 | 37.685 |
| w17 | 10 | -0.110738 | -7.227 |
| w18 | 13 | -0.136126 | -18.285 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | 0.066588 | 12.942 |
| w23 | 10 | -0.035072 | -2.138 |
| w24 | 7 | -0.123259 | -2.486 |
| w25 | 22 | 0.074753 | 33.545 |
| w26 | 5 | 0.041693 | 3.36 |
| w27 | 6 | -0.022876 | -1.89 |
| w28 | 4 | -0.072765 | -13.306 |
| w29 | 10 | -0.021968 | 5.654 |
| w30 | 3 | -0.083474 | -0.138 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | -0.079826 | -4.799 |
| w23 | 0 | -0.112568 | 0.0 |
| w24 | 3 | -0.052828 | -1.141 |
| w25 | 14 | 0.007403 | -1.674 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.103201 | 0.0 |
| w28 | 11 | -0.06696 | -6.057 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.091072 | -2.656 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 3384 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 3370 | 0.212 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 14 | 0.412 % |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 1069 | 0.228 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 1221 | 0.152 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 1094 | 0.265 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 1066 | 0.228 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 1218 | 0.153 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 3 | 0.307 % |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 3 | -0.211 % |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 1094 | 0.265 % |
