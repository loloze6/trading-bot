# Backtest of 127-01.e1_stretched-heavy-volume-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/127-01.e1_stretched-heavy-volume-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 13 | 0.009916 | 6.858 |
| w3 | 0 | None | 0.0 |
| w4 | 5 | -0.047815 | 2.676 |
| w5 | 14 | 0.039399 | 12.047 |
| w6 | 17 | 0.163325 | 124.812 |
| w7 | 3 | 0.007888 | -0.542 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.006408 | 2.202 |
| w11 | 13 | 0.00455 | 9.033 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.082682 | -4.882 |
| w15 | 17 | -0.001747 | 29.807 |
| w16 | 21 | 0.025687 | 7.694 |
| w17 | 3 | 0.114585 | 2.301 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.035366 | 10.207 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.205078 | -10.519 |
| w26 | 4 | -0.070694 | -3.465 |
| w27 | 5 | 0.091184 | 9.638 |
| w28 | 4 | -0.051607 | -6.361 |
| w29 | 2 | -0.124853 | -6.525 |
| w30 | 5 | -0.27187 | -29.14 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 12 | 0.033014 | 13.925 |
| w17 | 2 | 0.028774 | -0.882 |
| w18 | 2 | -0.111809 | -11.032 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.133388 | 18.526 |
| w25 | 21 | 0.126413 | 32.501 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.00119 | -2.254 |
| w28 | 6 | -0.13349 | -7.148 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 15 | -0.083208 | -4.634 |
| w7 | 1 | -0.10006 | -1.583 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | -0.026831 | 1.927 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 14 | -0.041023 | -4.006 |
| w15 | 1 | -0.034765 | -5.386 |
| w16 | 21 | -0.028352 | 11.931 |
| w17 | 2 | 0.05769 | 3.795 |
| w18 | 2 | -0.109179 | 2.498 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.063857 | 6.835 |
| w27 | 14 | 0.036519 | 5.77 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 27 | 0.197806 | 134.325 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.13547 | 35.031 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.121554 | -7.805 |
| w25 | 15 | 0.037047 | -3.123 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | -0.045077 | 4.108 |
| w28 | 1 | -0.099114 | -4.771 |
| w29 | 12 | -0.105312 | -8.952 |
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
| w22 | 3 | -0.012153 | -1.629 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.270505 | -12.06 |
| w25 | 13 | 0.126216 | 33.984 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.04139 | 6.927 |
| w16 | 10 | 0.068914 | 215.215 |
| w17 | 7 | 0.014435 | 6.718 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.145185 | -1.938 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.118484 | 10.362 |
| w25 | 14 | 0.224737 | 74.383 |
| w26 | 2 | 0.004272 | -2.04 |
| w27 | 8 | 0.321677 | 67.107 |
| w28 | 2 | -0.156029 | -6.373 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.049087 | -7.678 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | -0.097281 | -8.775 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.005158 | -0.082 |
| w14 | 0 | None | 0.0 |
| w15 | 8 | -0.068479 | -10.137 |
| w16 | 23 | 0.007635 | 46.099 |
| w17 | 1 | -0.032873 | -1.67 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.165525 | -17.877 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.135628 | -9.404 |
| w25 | 16 | 0.133798 | 67.006 |
| w26 | 3 | 0.03529 | 0.568 |
| w27 | 2 | 0.135338 | 9.76 |
| w28 | 1 | -0.095999 | -8.768 |
| w29 | 11 | -0.151858 | -6.478 |
| w30 | 4 | -0.189233 | -13.475 |
| w31 | 2 | -0.061292 | -3.696 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 16 | 0.086347 | 38.874 |
| w7 | 2 | 0.063347 | 2.916 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | 0.022976 | -0.198 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | -0.100609 | 1.949 |
| w15 | 22 | -0.079581 | -3.656 |
| w16 | 25 | -0.011621 | 37.443 |
| w17 | 2 | 0.053538 | -1.622 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.112066 | -7.431 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.033673 | -2.044 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.110094 | -5.415 |
| w27 | 2 | -0.032722 | -5.862 |
| w28 | 8 | 0.088688 | 6.937 |
| w29 | 10 | 0.08207 | 6.773 |
| w30 | 15 | -0.221727 | -12.833 |
| w31 | 3 | -0.094665 | -11.472 |
| w32 | 5 | 0.091015 | 26.027 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | 0.021482 | -9.219 |
| w14 | 10 | -0.01279 | 19.76 |
| w15 | 3 | -0.117451 | -10.279 |
| w16 | 14 | 0.038989 | 20.007 |
| w17 | 2 | 0.027262 | -6.53 |
| w18 | 11 | -0.273502 | -17.783 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.047802 | -1.358 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.17673 | -12.149 |
| w25 | 16 | 0.072947 | 7.25 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 17 | 0.039774 | 27.802 |
| w17 | 1 | -0.033816 | -1.422 |
| w18 | 9 | -0.254258 | -18.02 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.075021 | 5.632 |
| w23 | 18 | 0.066901 | -12.961 |
| w24 | 19 | 0.125492 | 38.98 |
| w25 | 16 | -0.008078 | -0.514 |
| w26 | 12 | -0.102576 | -6.111 |
| w27 | 21 | 0.075026 | 39.503 |
| w28 | 2 | -0.010584 | 2.122 |
| w29 | 27 | -0.110032 | -5.166 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.061799 | 3.022 |
| w32 | 13 | 0.091336 | -2.17 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 12 | -0.072152 | -5.406 |
| w3 | 6 | 0.030233 | 0.567 |
| w4 | 11 | 0.25643 | 151.826 |
| w5 | 23 | 0.034564 | 41.274 |
| w6 | 12 | 0.068651 | 30.569 |
| w7 | 6 | -0.004845 | -0.082 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 6 | 0.024189 | 11.299 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.107942 | -4.443 |
| w14 | 14 | 0.170873 | 61.32 |
| w15 | 19 | 0.030044 | 17.364 |
| w16 | 24 | 0.024026 | 43.76 |
| w17 | 9 | 0.048611 | 6.875 |
| w18 | 12 | -0.103519 | 0.947 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.061097 | 4.601 |
| w23 | 14 | -0.190574 | -17.941 |
| w24 | 4 | -0.023444 | 5.191 |
| w25 | 13 | 0.094494 | 21.325 |
| w26 | 4 | 0.034404 | 0.823 |
| w27 | 3 | -0.028911 | 6.718 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.039212 | 3.955 |
| w30 | 2 | -0.129727 | -8.032 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | -0.069334 | -6.921 |
| w23 | 1 | -0.112568 | -7.168 |
| w24 | 4 | -0.112913 | 0.366 |
| w25 | 10 | -0.024268 | -11.755 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.162683 | -13.792 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 2246 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 2244 | 0.499 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 2 | 0.736 % |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 675 | 0.468 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 854 | 0.563 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 717 | 0.452 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 675 | 0.468 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 854 | 0.563 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 0 | - |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 717 | 0.452 % |
