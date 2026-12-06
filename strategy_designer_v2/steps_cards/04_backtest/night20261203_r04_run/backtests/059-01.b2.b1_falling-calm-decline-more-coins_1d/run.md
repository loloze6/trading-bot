# Backtest of 059-01.b2.b1_falling-calm-decline-more-coins_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/059-01.b2.b1_falling-calm-decline-more-coins_1d.md`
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
| w8 | 36 | -0.046867 | -4.669 |
| w9 | 35 | 0.0595 | 55.159 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | -0.29638 | -35.622 |
| w13 | 4 | -0.091558 | -2.887 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 35 | -0.108841 | -7.724 |
| w20 | 9 | 0.104862 | 22.842 |
| w21 | 15 | -0.006217 | 10.558 |
| w22 | 4 | -0.013791 | -0.778 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.189557 | -8.536 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.192623 | -13.761 |
| w31 | 10 | 0.155227 | 27.599 |
| w32 | 16 | -0.085261 | -19.554 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 8 | -0.153156 | -9.818 |
| w19 | 44 | -0.095082 | 0.958 |
| w20 | 5 | 0.013258 | 4.506 |
| w21 | 37 | -0.032603 | 17.284 |
| w22 | 5 | -0.140324 | -5.929 |
| w23 | 10 | 0.071265 | 4.029 |
| w24 | 13 | 3e-05 | -13.944 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.052623 | 10.011 |
| w27 | 16 | -0.069 | -42.874 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.000599 | -1.03 |
| w30 | 18 | 0.0002 | 12.841 |
| w31 | 24 | 0.046865 | 16.372 |
| w32 | 32 | 0.097674 | 6.653 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 31 | -0.073734 | -6.744 |
| w13 | 2 | -0.10895 | -8.336 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | 0.00161 | 1.774 |
| w19 | 18 | -0.056248 | -8.582 |
| w20 | 0 | None | 0.0 |
| w21 | 22 | -0.065744 | -11.908 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.120682 | -26.406 |
| w24 | 11 | -0.052026 | -7.351 |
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
| w24 | 11 | 0.009556 | -8.324 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | -0.113572 | -3.072 |
| w31 | 26 | 0.058514 | 16.291 |
| w32 | 23 | 0.096375 | 3.53 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 21 | -0.001577 | -22.739 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.006859 | 2.896 |
| w27 | 24 | -0.107804 | -29.723 |
| w28 | 0 | None | 0.0 |
| w29 | 49 | -0.085554 | -5.791 |
| w30 | 16 | -0.038355 | -10.007 |
| w31 | 0 | -0.279015 | 0.0 |
| w32 | 32 | -0.049933 | -11.626 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | 0.019752 | -1.724 |
| w22 | 0 | -0.056147 | 0.0 |
| w23 | 21 | -0.110718 | 3.571 |
| w24 | 29 | -0.000141 | -15.816 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.039302 | -5.296 |
| w30 | 15 | -0.006537 | 7.989 |
| w31 | 37 | 0.032839 | 7.772 |
| w32 | 44 | 0.008577 | -0.365 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 27 | 0.024662 | -13.933 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.055128 | 10.61 |
| w27 | 29 | -0.086648 | -20.432 |
| w28 | 2 | -0.125914 | -7.881 |
| w29 | 20 | -0.108922 | -6.119 |
| w30 | 43 | -0.070128 | 8.861 |
| w31 | 37 | -0.028157 | -0.692 |
| w32 | 52 | -0.043195 | -8.461 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | -0.109675 | 0.0 |
| w14 | 6 | -0.084412 | -10.651 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 31 | 0.008509 | 17.09 |
| w21 | 0 | -0.056326 | 0.0 |
| w22 | 0 | -0.052306 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.024992 | -2.73 |
| w26 | 7 | 0.014674 | 5.12 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.07905 | -6.89 |
| w30 | 16 | -0.03741 | 1.642 |
| w31 | 6 | 0.352876 | 45.78 |
| w32 | 38 | -0.008054 | -16.291 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 16 | -0.065621 | -16.003 |
| w22 | 20 | -0.095764 | -6.297 |
| w23 | 45 | -0.076563 | 26.142 |
| w24 | 21 | 0.014896 | -18.155 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.03782 | 7.324 |
| w27 | 24 | -0.000917 | -26.099 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.072856 | -10.943 |
| w30 | 35 | -0.080732 | 7.852 |
| w31 | 41 | -0.089773 | -25.159 |
| w32 | 19 | -0.200766 | -35.811 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 7 | 0.015839 | -1.428 |
| w27 | 19 | -0.125784 | -21.459 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.104035 | -5.646 |
| w30 | 0 | None | 0.0 |
| w31 | 35 | 0.073817 | 8.24 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.101513 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 34 | -0.038035 | 15.588 |
| w9 | 45 | -0.064621 | 3.166 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 32 | -0.00783 | 0.881 |
| w13 | 0 | -0.090547 | 0.0 |
| w14 | 8 | -0.082803 | -18.115 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.097347 | -5.067 |
| w19 | 48 | -0.151457 | -7.633 |
| w20 | 13 | -0.001721 | 11.856 |
| w21 | 27 | -0.011042 | -4.119 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.083795 | -14.78 |
| w25 | 12 | -0.029544 | -7.682 |
| w26 | 7 | 0.178123 | 5.853 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.036826 | -3.514 |
| w30 | 0 | None | 0.0 |
| w31 | 33 | 0.076135 | 24.168 |
| w32 | 35 | 0.077146 | 15.716 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | 0.097787 | 17.803 |
| w20 | 33 | 0.042359 | 20.187 |
| w21 | 24 | -0.008781 | -2.577 |
| w22 | 2 | -0.053563 | -2.354 |
| w23 | 42 | -0.005727 | 36.671 |
| w24 | 26 | 0.012951 | -16.364 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.047317 | 17.238 |
| w27 | 9 | -0.009823 | -9.163 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.069837 | -6.424 |
| w30 | 0 | None | 0.0 |
| w31 | 26 | -0.001423 | -1.944 |
| w32 | 25 | -0.005702 | -4.704 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 3897 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 22 | -1.445 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 3875 | -0.025 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 3839 | -0.034 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 58 | 0.011 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 21 | -1.524 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 3818 | -0.026 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 58 | 0.011 % |
