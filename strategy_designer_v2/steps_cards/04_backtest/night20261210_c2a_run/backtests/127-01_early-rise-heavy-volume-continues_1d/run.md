# Backtest of 127-01_early-rise-heavy-volume-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/127-01_early-rise-heavy-volume-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.028409 | 0.0 |
| w2 | 25 | -0.116171 | -16.222 |
| w3 | 0 | None | 0.0 |
| w4 | 5 | 0.045444 | 3.283 |
| w5 | 31 | 0.127089 | 63.142 |
| w6 | 32 | 0.112321 | 59.401 |
| w7 | 17 | -0.035445 | -20.779 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 8 | -0.053178 | -6.123 |
| w11 | 22 | 0.057185 | 8.608 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.023005 | 5.736 |
| w14 | 8 | 0.021253 | 4.675 |
| w15 | 24 | 0.022046 | 25.568 |
| w16 | 31 | -0.106593 | 22.768 |
| w17 | 7 | 0.085776 | 3.872 |
| w18 | 8 | 0.000125 | -14.652 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.056537 | -7.063 |
| w22 | 29 | -0.072846 | -0.324 |
| w23 | 3 | -0.010525 | -17.071 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.003927 | 5.227 |
| w26 | 11 | -0.063673 | -5.949 |
| w27 | 5 | 0.106719 | 2.911 |
| w28 | 24 | -0.107905 | -6.511 |
| w29 | 7 | 0.031163 | -0.694 |
| w30 | 13 | -0.080573 | -10.456 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | -0.08838 | 5.755 |
| w16 | 31 | -0.059339 | 12.309 |
| w17 | 7 | 0.195682 | -1.957 |
| w18 | 18 | -0.044835 | 2.489 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.224635 | 21.467 |
| w25 | 24 | 0.039704 | 3.942 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.004822 | -0.863 |
| w28 | 17 | 0.078242 | -6.503 |
| w29 | 2 | -0.06188 | -6.674 |
| w30 | 5 | -0.020147 | 2.769 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 22 | 0.055712 | 29.079 |
| w7 | 10 | -0.001612 | -5.736 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.039677 | 0.514 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.04189 | -26.248 |
| w14 | 24 | 0.013526 | 10.757 |
| w15 | 9 | -0.162843 | -16.042 |
| w16 | 29 | -0.088404 | 16.563 |
| w17 | 9 | 0.176097 | 6.016 |
| w18 | 11 | 0.086527 | 8.643 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.169587 | -8.243 |
| w25 | 2 | -0.180965 | 3.613 |
| w26 | 11 | -0.010853 | 10.022 |
| w27 | 28 | 0.134256 | 49.224 |
| w28 | 6 | 0.086671 | 0.806 |
| w29 | 0 | None | 0.0 |
| w30 | 31 | 0.206028 | 114.356 |
| w31 | 10 | -0.026845 | -23.73 |
| w32 | 13 | -0.096526 | 4.802 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.086854 | -8.47 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.042248 | -1.659 |
| w25 | 29 | 0.030184 | -3.671 |
| w26 | 0 | None | 0.0 |
| w27 | 36 | 0.00806 | 65.442 |
| w28 | 10 | 0.085175 | -17.112 |
| w29 | 16 | -0.066751 | -12.795 |
| w30 | 5 | 0.028399 | -2.539 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.116753 | 1.057 |
| w23 | 2 | 0.03926 | -2.457 |
| w24 | 7 | 0.025462 | 25.183 |
| w25 | 19 | 0.092713 | 8.244 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.168952 | -10.241 |
| w28 | 8 | -0.035911 | -9.07 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 11 | 0.097356 | 14.243 |
| w16 | 22 | 0.045427 | 160.141 |
| w17 | 10 | 0.185896 | 19.656 |
| w18 | 2 | -0.000426 | -1.032 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.014331 | -5.164 |
| w22 | 7 | -0.039336 | -3.342 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.087592 | 6.21 |
| w25 | 28 | 0.074633 | 44.58 |
| w26 | 11 | 0.077934 | -1.033 |
| w27 | 10 | 0.241632 | 44.712 |
| w28 | 15 | -0.013631 | -9.578 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | -0.068225 | -18.856 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 21 | 0.01742 | -8.877 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.041325 | -8.494 |
| w14 | 5 | -0.0885 | -5.867 |
| w15 | 8 | -0.046571 | -3.576 |
| w16 | 31 | -0.119118 | 30.936 |
| w17 | 7 | 0.046652 | -12.992 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | -0.058716 | -19.521 |
| w23 | 8 | -0.012357 | 0.254 |
| w24 | 39 | 0.034937 | 13.561 |
| w25 | 22 | 0.097996 | 40.285 |
| w26 | 15 | 0.054812 | -18.271 |
| w27 | 3 | 0.022025 | 1.979 |
| w28 | 7 | -0.070232 | -3.906 |
| w29 | 22 | -0.034627 | 1.773 |
| w30 | 18 | 0.030708 | -8.244 |
| w31 | 11 | 0.002218 | -6.736 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 28 | 0.117477 | 43.264 |
| w7 | 19 | 0.022533 | -14.434 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 28 | -0.049331 | -14.117 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.021653 | -28.964 |
| w14 | 24 | -1.2e-05 | 16.84 |
| w15 | 45 | -0.049229 | 13.029 |
| w16 | 35 | 0.026006 | 66.206 |
| w17 | 8 | 0.047518 | -24.181 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.004986 | -3.718 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.084021 | -18.257 |
| w23 | 10 | -0.050169 | -3.739 |
| w24 | 18 | -0.101227 | -3.394 |
| w25 | 2 | -0.144092 | -24.848 |
| w26 | 24 | 0.071377 | -2.204 |
| w27 | 11 | -0.19984 | -14.188 |
| w28 | 32 | 0.04291 | 23.738 |
| w29 | 22 | -0.046702 | -24.553 |
| w30 | 19 | -0.049104 | 12.658 |
| w31 | 11 | -0.073174 | 1.807 |
| w32 | 3 | 0.09454 | 14.76 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 13 | -0.040745 | -12.877 |
| w14 | 11 | 0.097088 | 26.298 |
| w15 | 28 | -0.066358 | 8.851 |
| w16 | 28 | -0.039964 | 46.216 |
| w17 | 8 | 0.183688 | -4.238 |
| w18 | 28 | -0.014329 | 6.766 |
| w19 | 5 | 0.045617 | -6.341 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.048707 | -8.725 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.027837 | 11.451 |
| w25 | 26 | 0.097243 | 15.515 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.166465 | -10.588 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 43 | -0.000197 | 100.454 |
| w17 | 5 | 0.16795 | -4.25 |
| w18 | 27 | 0.033535 | 5.335 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.164762 | -16.004 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | 0.039121 | 0.494 |
| w23 | 44 | -0.092809 | -2.768 |
| w24 | 42 | 0.205952 | 85.404 |
| w25 | 30 | 0.013074 | -1.213 |
| w26 | 17 | -0.090027 | -10.333 |
| w27 | 27 | 0.105318 | 78.542 |
| w28 | 29 | 0.111492 | 10.837 |
| w29 | 37 | -0.021766 | 31.695 |
| w30 | 15 | 0.099299 | 2.682 |
| w31 | 6 | 0.021264 | 8.822 |
| w32 | 27 | -0.079671 | -18.534 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 30 | -0.040841 | 12.695 |
| w3 | 16 | 0.066944 | -1.62 |
| w4 | 16 | 0.281096 | 112.48 |
| w5 | 37 | 0.024015 | 63.036 |
| w6 | 34 | 0.056044 | 39.253 |
| w7 | 19 | -0.058229 | -10.208 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.111476 | -5.515 |
| w11 | 17 | 0.05086 | 0.042 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.289767 | -33.745 |
| w14 | 38 | 0.173112 | 61.975 |
| w15 | 44 | 0.033903 | 33.077 |
| w16 | 36 | 0.055081 | 65.577 |
| w17 | 18 | 0.171142 | -17.988 |
| w18 | 42 | 0.088647 | -10.795 |
| w19 | 1 | -0.084318 | -8.27 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 29 | 0.205012 | 22.57 |
| w23 | 23 | -0.029748 | -26.906 |
| w24 | 13 | -0.019605 | 4.785 |
| w25 | 32 | 0.107647 | 10.893 |
| w26 | 18 | 0.050765 | 17.659 |
| w27 | 12 | -0.097495 | -4.964 |
| w28 | 6 | 0.005255 | -12.453 |
| w29 | 13 | -0.029837 | 26.344 |
| w30 | 13 | -0.144152 | -17.667 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 28 | 0.037503 | -3.977 |
| w23 | 5 | 0.024548 | -11.289 |
| w24 | 6 | 0.061722 | 6.126 |
| w25 | 23 | -0.03065 | -15.884 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.030955 | 7.042 |
| w28 | 17 | 0.029127 | -3.723 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.04964 | 9.851 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 7167 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 6943 | 0.146 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 224 | 0.577 % |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 2222 | 0.127 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 2804 | 0.153 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 2141 | 0.201 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 2156 | 0.107 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 2720 | 0.135 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 66 | 0.770 % |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 84 | 0.770 % |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 2141 | 0.201 % |
