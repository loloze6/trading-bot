# Backtest of 127-01.e1.e1_stretched-heavy-volume-next-day_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/127-01.e1.e1_stretched-heavy-volume-next-day_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.028409 | 0.0 |
| w2 | 13 | -0.004798 | -0.464 |
| w3 | 0 | None | 0.0 |
| w4 | 5 | -0.010972 | 0.761 |
| w5 | 28 | -0.006044 | 9.8 |
| w6 | 26 | 0.179206 | 84.753 |
| w7 | 7 | -0.024345 | -2.07 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.010206 | 1.594 |
| w11 | 16 | 0.055575 | 5.077 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | -0.021947 | -0.727 |
| w15 | 20 | 0.006094 | 10.749 |
| w16 | 23 | 0.031619 | 13.774 |
| w17 | 4 | 0.09971 | 11.285 |
| w18 | 1 | -0.005247 | -0.043 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.059437 | -0.015 |
| w22 | 11 | -0.017475 | -1.231 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.127253 | -6.169 |
| w26 | 3 | -0.068761 | -3.98 |
| w27 | 1 | 0.101435 | 11.992 |
| w28 | 18 | -0.045308 | -5.835 |
| w29 | 5 | -0.087846 | -5.429 |
| w30 | 7 | -0.227855 | -28.414 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 24 | 0.097978 | 39.896 |
| w17 | 2 | 0.06866 | 2.8 |
| w18 | 10 | -0.131018 | -11.938 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.153763 | 28.249 |
| w25 | 18 | 0.107086 | 16.673 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.002495 | 2.399 |
| w28 | 7 | -0.082377 | -3.288 |
| w29 | 2 | -0.156931 | -1.931 |
| w30 | 2 | -0.122771 | -3.098 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 13 | -0.058669 | -11.589 |
| w7 | 3 | -0.024778 | -1.15 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.008775 | -2.127 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 18 | -0.046519 | -0.599 |
| w15 | 5 | -0.092351 | -5.084 |
| w16 | 16 | 0.005478 | 16.686 |
| w17 | 5 | 0.086279 | 5.32 |
| w18 | 8 | -0.062202 | -4.384 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.048542 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.033287 | 3.049 |
| w27 | 24 | 0.011748 | 10.591 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 31 | 0.12995 | 100.126 |
| w31 | 2 | 0.006342 | -0.126 |
| w32 | 8 | 0.104937 | 33.505 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.03487 | 0.408 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.143299 | -7.785 |
| w25 | 20 | 0.054968 | 6.824 |
| w26 | 0 | None | 0.0 |
| w27 | 30 | -0.110636 | -8.405 |
| w28 | 4 | -0.062442 | -2.361 |
| w29 | 19 | -0.108634 | -9.018 |
| w30 | 1 | -0.042886 | -0.467 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.00653 | 0.033 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.175262 | -8.81 |
| w25 | 14 | 0.119143 | 19.663 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.004853 | 0.0 |
| w28 | 1 | 0.033977 | 0.632 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.036075 | 2.947 |
| w16 | 26 | 0.061699 | 217.86 |
| w17 | 8 | 0.003899 | 5.701 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.086494 | -4.054 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.14143 | 11.039 |
| w25 | 15 | 0.193961 | 82.893 |
| w26 | 5 | 0.028533 | 1.026 |
| w27 | 7 | 0.332339 | 74.522 |
| w28 | 6 | -0.086548 | -5.773 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.025256 | -1.408 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.099994 | -13.713 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.005158 | -0.087 |
| w14 | 2 | -0.142758 | -2.671 |
| w15 | 7 | -0.018625 | -2.148 |
| w16 | 23 | 0.070408 | 33.067 |
| w17 | 4 | 0.02727 | 1.319 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.14766 | -12.587 |
| w23 | 3 | -0.097546 | -2.698 |
| w24 | 18 | -0.105292 | -14.47 |
| w25 | 19 | 0.108369 | 57.147 |
| w26 | 7 | 0.025404 | 0.253 |
| w27 | 2 | 0.132557 | 11.222 |
| w28 | 2 | -0.144725 | -3.931 |
| w29 | 22 | -0.155507 | -18.018 |
| w30 | 16 | -0.148586 | -16.84 |
| w31 | 6 | -0.023594 | -4.198 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 20 | 0.086817 | 43.431 |
| w7 | 7 | -0.039757 | -2.223 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 14 | -0.028054 | -3.755 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.065767 | 0.0 |
| w14 | 20 | -0.087121 | -7.99 |
| w15 | 42 | -0.111542 | -10.143 |
| w16 | 20 | 0.010487 | 26.718 |
| w17 | 2 | -0.01666 | -0.241 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.128769 | 12.396 |
| w23 | 1 | -0.045219 | -0.485 |
| w24 | 10 | -0.060368 | -3.613 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.057613 | -5.274 |
| w27 | 5 | -0.123614 | -8.571 |
| w28 | 19 | 0.027063 | 6.932 |
| w29 | 14 | 0.055221 | 7.679 |
| w30 | 21 | -0.123199 | -13.836 |
| w31 | 5 | -0.053949 | -8.502 |
| w32 | 4 | 0.083306 | 14.006 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | -0.000906 | -3.765 |
| w14 | 11 | -0.008116 | 3.48 |
| w15 | 18 | -0.020279 | -5.999 |
| w16 | 20 | 0.039788 | 21.455 |
| w17 | 4 | 0.093164 | 7.891 |
| w18 | 17 | -0.213649 | -18.211 |
| w19 | 1 | 0.078896 | 1.209 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.136884 | -4.23 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.174573 | -6.783 |
| w25 | 21 | 0.068586 | 5.016 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.169288 | -2.225 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 39 | -0.003633 | 35.865 |
| w17 | 2 | -0.021076 | -0.675 |
| w18 | 18 | -0.239496 | -27.213 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.045753 | -0.613 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.114838 | -9.947 |
| w23 | 25 | 0.038545 | 4.457 |
| w24 | 26 | 0.102602 | 31.298 |
| w25 | 17 | 0.05247 | 8.633 |
| w26 | 15 | -0.129539 | -8.443 |
| w27 | 24 | 0.089783 | 116.258 |
| w28 | 17 | -0.091012 | -11.268 |
| w29 | 20 | -0.085136 | -7.297 |
| w30 | 4 | -0.151724 | -3.854 |
| w31 | 4 | 0.047949 | 2.679 |
| w32 | 17 | 0.083049 | 4.728 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 19 | -0.082409 | -10.145 |
| w3 | 9 | 0.110814 | 5.529 |
| w4 | 19 | 0.254735 | 131.683 |
| w5 | 19 | 0.060246 | 36.162 |
| w6 | 19 | 0.049755 | 30.217 |
| w7 | 7 | -0.008812 | -1.241 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 12 | 0.066228 | 15.382 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.100226 | -6.441 |
| w14 | 17 | 0.20091 | 79.56 |
| w15 | 19 | 0.010608 | 12.873 |
| w16 | 29 | 0.028898 | 31.077 |
| w17 | 8 | 0.020237 | 4.105 |
| w18 | 16 | -0.111674 | -10.965 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.062592 | 9.869 |
| w23 | 13 | -0.207837 | -20.678 |
| w24 | 10 | -0.104428 | -5.113 |
| w25 | 16 | 0.078055 | 28.935 |
| w26 | 3 | 0.037017 | 2.936 |
| w27 | 9 | -0.054887 | -2.602 |
| w28 | 1 | -0.136764 | -0.999 |
| w29 | 14 | -0.059395 | 1.205 |
| w30 | 6 | -0.117685 | -6.388 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | -0.109407 | -6.978 |
| w23 | 5 | -0.078351 | -4.735 |
| w24 | 8 | -0.125289 | -7.608 |
| w25 | 23 | 0.019844 | -3.959 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | -0.217504 | -12.165 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.115214 | -3.061 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 2396 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 2396 | 0.445 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 0 | - |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 698 | 0.363 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 939 | 0.487 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 759 | 0.469 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 698 | 0.363 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 939 | 0.487 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 0 | - |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 759 | 0.469 % |
