# Backtest of 103-01.g1.b2.d1_wide-down-day-lifts_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-01.g1.b2.d1_wide-down-day-lifts_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 11 | 0.129476 | 12.974 |
| w15 | 37 | 0.150763 | 38.97 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 33 | -0.142447 | -25.395 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 29 | 0.096444 | 11.233 |
| w23 | 20 | 0.295228 | 43.757 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.095813 | -14.34 |
| w27 | 9 | 0.146068 | 5.92 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.103725 | 5.719 |
| w30 | 33 | 0.136934 | 11.093 |
| w31 | 5 | -0.03173 | -7.943 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 50 | 0.195557 | -7.775 |
| w20 | 0 | None | 0.0 |
| w21 | 36 | -0.07536 | -5.641 |
| w22 | 41 | 0.078713 | -5.882 |
| w23 | 13 | 0.098911 | -2.255 |
| w24 | 12 | 0.016544 | 13.708 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | -0.051512 | -1.197 |
| w30 | 21 | 0.049243 | -26.001 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.094615 | -14.421 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | -0.001049 | -5.685 |
| w16 | 4 | 0.01237 | 5.337 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | 0.015217 | -0.344 |
| w19 | 36 | -0.046395 | -20.106 |
| w20 | 4 | 0.031225 | -4.631 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | 0.257577 | 9.767 |
| w25 | 6 | -0.07673 | -7.839 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | -0.057634 | 0.594 |
| w30 | 2 | -0.014205 | 4.207 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.102301 | 6.834 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.03843 | 13.507 |
| w30 | 10 | -0.02679 | -5.612 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.165126 | 17.03 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.061168 | 24.174 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.059682 | 15.024 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | 0.074294 | -14.154 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 24 | 0.034592 | 9.063 |
| w23 | 30 | -0.133323 | -18.478 |
| w24 | 13 | 0.060088 | 17.13 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.031931 | 15.217 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.129058 | -6.871 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.001089 | -3.546 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 20 | -0.003712 | -5.624 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.040597 | 3.549 |
| w11 | 11 | -0.046573 | -0.044 |
| w12 | 20 | -0.073451 | -17.768 |
| w13 | 12 | 0.081863 | 31.614 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 30 | -0.174479 | -26.517 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | 0.047841 | 0.099 |
| w24 | 10 | 0.064589 | 22.356 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.101393 | 1.842 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | 0.075985 | -5.469 |
| w24 | 8 | 0.021639 | 7.156 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.055547 | 11.447 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.028323 | -0.389 |
| w30 | 22 | -0.01136 | -15.295 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | 0.041181 | 11.374 |
| w14 | 7 | 0.180541 | 8.232 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.114415 | 4.577 |
| w18 | 47 | 0.04124 | 5.81 |
| w19 | 7 | 0.016536 | -2.996 |
| w21 | 0 | -0.203951 | 0.0 |
| w22 | 0 | 0.149924 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.00964 | 7.169 |
| w25 | 26 | 0.187554 | 22.711 |
| w26 | 5 | 0.052727 | 8.636 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.051294 | 11.749 |
| w30 | 14 | 0.031841 | 3.079 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.000774 | -2.728 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 15 | -0.07237 | -13.228 |
| w13 | 15 | 0.053779 | 8.441 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 33 | -0.019572 | -4.801 |
| w19 | 11 | -0.188832 | -17.535 |
| w20 | 2 | 0.064869 | 1.178 |
| w21 | 12 | 0.022502 | -0.427 |
| w22 | 42 | 0.115276 | 37.853 |
| w23 | 38 | -0.0385 | -32.652 |
| w24 | 19 | 0.019203 | 20.084 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 29 | 0.047782 | 15.717 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.152748 | -6.275 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | 0.039511 | -23.203 |
| w22 | 13 | -0.123784 | -7.168 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.163588 | 30.816 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.179882 | 30.74 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.031414 | 2.609 |
| w30 | 23 | 0.024256 | -12.526 |
| w31 | 0 | None | 0.0 |
| w32 | 28 | -0.105681 | -21.376 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 25 | 0.119435 | -15.533 |
| w24 | 21 | 0.123373 | 4.589 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.237274 | 41.734 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.066126 | 4.598 |
| w30 | 12 | -0.248473 | -8.789 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.110823 | -10.303 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 2227 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 45 | 0.194 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 2144 | 0.119 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 38 | -0.909 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 2199 | 0.098 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 28 | 0.504 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 45 | 0.194 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 2116 | 0.114 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 38 | -0.909 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 28 | 0.504 % |
