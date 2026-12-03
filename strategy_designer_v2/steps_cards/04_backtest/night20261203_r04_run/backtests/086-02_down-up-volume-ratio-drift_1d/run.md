# Backtest of 086-02_down-up-volume-ratio-drift_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/086-02_down-up-volume-ratio-drift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 48 | -0.113069 | -10.101 |
| w9 | 30 | 0.081831 | 63.972 |
| w10 | 6 | -0.058578 | -5.742 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | -0.558696 | -34.046 |
| w13 | 3 | 0.009964 | -2.683 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 23 | -0.022022 | 3.926 |
| w20 | 2 | -0.074443 | -0.127 |
| w21 | 6 | -0.054832 | 6.155 |
| w22 | 5 | 0.000772 | -1.891 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.077467 | -6.605 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.134409 | -3.557 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.028523 | -2.343 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.169529 | -14.064 |
| w19 | 39 | -0.134297 | -4.743 |
| w20 | 0 | None | 0.0 |
| w21 | 37 | -0.064876 | 4.73 |
| w22 | 4 | -0.07144 | -2.706 |
| w23 | 7 | -0.046479 | -5.465 |
| w24 | 15 | -0.036566 | -34.399 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.182861 | -9.158 |
| w27 | 9 | 0.029971 | -11.002 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.143886 | -27.041 |
| w30 | 14 | 0.059373 | 20.541 |
| w31 | 14 | 0.046286 | 9.73 |
| w32 | 20 | 0.020992 | -1.07 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 16 | 0.095487 | 19.796 |
| w13 | 2 | -0.118637 | -7.679 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.025814 | 2.929 |
| w19 | 17 | -0.176593 | -22.03 |
| w20 | 0 | None | 0.0 |
| w21 | 22 | 0.042715 | 5.635 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.313969 | -16.157 |
| w24 | 12 | -0.052539 | -8.488 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | 0.035991 | -0.418 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | -0.031404 | 4.459 |
| w31 | 19 | 0.009686 | 6.619 |
| w32 | 14 | 0.031687 | -16.944 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 31 | 0.055468 | -22.162 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.150336 | -15.792 |
| w27 | 5 | -0.09296 | -7.292 |
| w28 | 0 | None | 0.0 |
| w29 | 35 | -0.027808 | 2.392 |
| w30 | 9 | 0.082386 | 10.456 |
| w31 | 0 | -0.441629 | 0.0 |
| w32 | 21 | -0.070629 | -14.164 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | -0.006727 | -49.596 |
| w22 | 7 | -0.119796 | -10.721 |
| w23 | 16 | -0.081303 | -9.277 |
| w24 | 21 | -0.02653 | -21.504 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.098755 | -16.703 |
| w30 | 4 | -0.112215 | -2.62 |
| w31 | 11 | -0.077339 | 3.194 |
| w32 | 12 | 0.134601 | 17.95 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 15 | 0.057097 | -26.383 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.109118 | -6.861 |
| w27 | 14 | -0.011384 | -9.782 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.029306 | 6.361 |
| w30 | 20 | -0.004624 | 25.464 |
| w31 | 19 | 0.027394 | 4.26 |
| w32 | 26 | -0.15401 | -11.347 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | -0.092426 | -21.457 |
| w14 | 5 | -0.022627 | -3.157 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 32 | -0.013002 | 10.968 |
| w21 | 0 | -0.102221 | 0.0 |
| w22 | 0 | -0.160577 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.039249 | -1.321 |
| w26 | 10 | -0.101239 | -14.937 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.015895 | -0.536 |
| w30 | 9 | -0.042546 | -4.588 |
| w31 | 1 | 0.013658 | 9.104 |
| w32 | 37 | 0.061393 | -2.315 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | -0.102531 | -18.231 |
| w22 | 6 | 0.019158 | 0.773 |
| w23 | 37 | -0.114613 | -4.326 |
| w24 | 24 | 0.115746 | -8.791 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.17464 | -21.471 |
| w27 | 4 | -0.02151 | -1.093 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.16563 | -25.112 |
| w30 | 11 | 0.011925 | 5.787 |
| w31 | 21 | 0.051049 | 5.835 |
| w32 | 6 | -0.238055 | -8.69 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 4 | -0.171506 | -17.263 |
| w27 | 9 | -0.002328 | -2.397 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.014893 | -0.425 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | -0.072822 | -12.773 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.042786 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | -0.080036 | 0.0 |
| w8 | 10 | -0.127065 | -8.552 |
| w9 | 18 | 0.088602 | 40.582 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 38 | -0.148821 | -18.432 |
| w13 | 3 | -0.006553 | -9.065 |
| w14 | 7 | -0.104946 | -26.525 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.090001 | -3.339 |
| w19 | 37 | -0.195919 | -15.95 |
| w20 | 14 | 0.022854 | 15.559 |
| w21 | 16 | 0.015225 | -3.905 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | -0.04299 | -11.082 |
| w25 | 5 | -0.02443 | -5.506 |
| w26 | 12 | -0.069444 | -4.946 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.010451 | -2.619 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | 0.020732 | 6.356 |
| w32 | 32 | 0.048164 | 13.656 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 12 | 0.052718 | 15.838 |
| w20 | 37 | 0.007359 | -1.066 |
| w21 | 20 | -0.035247 | -5.685 |
| w22 | 3 | -0.108351 | -4.999 |
| w23 | 31 | -0.038699 | 18.091 |
| w24 | 27 | 0.0236 | -29.732 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.178272 | -16.744 |
| w27 | 11 | 0.019905 | -0.202 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.027744 | -3.856 |
| w30 | 0 | None | 0.0 |
| w31 | 18 | -0.061284 | -11.938 |
| w32 | 8 | -0.022574 | -0.905 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 3318 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 54 | -1.404 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 3264 | -0.117 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 3273 | -0.145 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 45 | 0.361 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 54 | -1.404 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 3219 | -0.124 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 45 | 0.361 % |
