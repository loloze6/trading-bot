# Backtest of 133-03.b1.b2.g1_calm-broken-low-continuation_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-03.b1.b2.g1_calm-broken-low-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.026067 | 0.0 |
| w2 | 0 | 0.019052 | 0.0 |
| w3 | 0 | -0.232874 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.093779 | -14.115 |
| w7 | 4 | -0.119201 | -0.692 |
| w8 | 26 | -0.131976 | 38.913 |
| w9 | 25 | -0.021258 | 24.455 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 29 | -0.001274 | 13.922 |
| w13 | 12 | -0.036579 | -6.536 |
| w14 | 8 | -0.154226 | -23.066 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | 0.037855 | 19.123 |
| w19 | 22 | -0.038504 | 0.198 |
| w20 | 10 | 0.152621 | 40.102 |
| w21 | 16 | -0.138662 | -45.05 |
| w22 | 25 | -0.066039 | -18.299 |
| w23 | 14 | -0.145759 | -22.91 |
| w24 | 6 | -0.179264 | -12.649 |
| w25 | 16 | -0.069539 | -33.195 |
| w26 | 16 | 0.045431 | 2.37 |
| w27 | 0 | -0.142025 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.062179 | -10.667 |
| w30 | 14 | -0.158338 | -9.246 |
| w31 | 15 | 0.051398 | 33.323 |
| w32 | 21 | 0.007785 | 11.057 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | -0.13718 | -16.483 |
| w19 | 21 | 0.00536 | 60.266 |
| w20 | 8 | -0.03442 | 8.999 |
| w21 | 10 | -0.061366 | -4.498 |
| w22 | 21 | -0.054385 | 4.302 |
| w23 | 28 | -0.055747 | 33.406 |
| w24 | 24 | 0.07474 | -29.493 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.054768 | 9.259 |
| w27 | 20 | 0.021023 | -48.779 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.126504 | -27.698 |
| w30 | 31 | -0.067487 | 45.751 |
| w31 | 21 | 0.077747 | 17.469 |
| w32 | 18 | 0.010809 | 0.134 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 24 | -0.185735 | -15.015 |
| w9 | 36 | 0.012593 | 49.366 |
| w10 | 3 | -0.014693 | -2.778 |
| w11 | 9 | -0.111503 | -29.037 |
| w12 | 31 | -0.06169 | 11.262 |
| w13 | 8 | -0.117278 | -22.505 |
| w14 | 8 | -0.014592 | -8.729 |
| w15 | 4 | -0.129608 | -23.4 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.07948 | 6.912 |
| w19 | 25 | -0.034901 | 2.337 |
| w20 | 2 | -0.061489 | 3.72 |
| w21 | 15 | -0.061336 | -6.379 |
| w22 | 17 | -0.060167 | -9.857 |
| w23 | 22 | -0.05455 | 9.177 |
| w24 | 16 | -0.044918 | -18.375 |
| w25 | 3 | 0.141815 | 6.59 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.059646 | -41.825 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.197222 | -14.279 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | 0.145571 | 43.792 |
| w21 | 7 | -0.053372 | 20.958 |
| w22 | 17 | -0.047182 | -17.002 |
| w23 | 36 | -0.157089 | 29.707 |
| w24 | 9 | -0.044119 | -15.933 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.093819 | -43.53 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.039511 | -16.927 |
| w30 | 18 | 0.06415 | 17.957 |
| w31 | 25 | 0.018737 | 25.173 |
| w32 | 23 | -0.023367 | -30.932 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 3 | 0.1875 | 33.653 |
| w21 | 22 | -0.081725 | 27.728 |
| w22 | 10 | -0.097669 | -21.293 |
| w23 | 22 | 0.037626 | 22.443 |
| w24 | 16 | 0.114826 | -25.342 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.108692 | 1.34 |
| w27 | 18 | -0.02083 | -29.778 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.174173 | 0.382 |
| w30 | 11 | 0.021986 | 21.723 |
| w31 | 3 | -0.095858 | -9.812 |
| w32 | 20 | 0.027892 | -1.515 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.020119 | 0.307 |
| w18 | 28 | -0.159497 | -3.062 |
| w19 | 24 | 0.040939 | 18.559 |
| w20 | 5 | 0.258355 | 18.515 |
| w21 | 7 | -0.047442 | -53.139 |
| w22 | 18 | -0.025276 | -27.414 |
| w23 | 34 | -0.129756 | -14.975 |
| w24 | 11 | -0.050798 | -35.949 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.254306 | -29.947 |
| w30 | 17 | 0.000431 | 10.712 |
| w31 | 33 | -0.018012 | 1.319 |
| w32 | 18 | 0.027665 | 2.088 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 5 | -0.085136 | -18.532 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.091575 | -2.929 |
| w7 | 13 | -0.04548 | -3.257 |
| w8 | 27 | -0.028668 | 27.423 |
| w9 | 6 | 0.109442 | 31.557 |
| w10 | 4 | -0.018315 | -2.701 |
| w11 | 21 | 0.096869 | -21.196 |
| w12 | 19 | -0.085621 | 22.045 |
| w13 | 8 | -0.060883 | -24.349 |
| w14 | 2 | -0.005851 | -7.464 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | -0.176222 | -5.756 |
| w19 | 19 | 0.016972 | 6.064 |
| w20 | 8 | 0.117803 | 66.364 |
| w21 | 1 | 0.023073 | 6.243 |
| w22 | 7 | -0.074157 | -26.039 |
| w23 | 24 | -0.14125 | -7.934 |
| w24 | 11 | 0.094074 | -5.627 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.03464 | -7.558 |
| w31 | 13 | 0.283476 | 24.693 |
| w32 | 21 | -0.019091 | -10.878 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 28 | -0.218389 | -5.659 |
| w11 | 9 | -0.10218 | -57.435 |
| w12 | 21 | -0.066436 | 4.343 |
| w13 | 7 | -0.114643 | -27.83 |
| w14 | 6 | -0.152053 | -15.269 |
| w15 | 14 | 0.034088 | -0.645 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | -0.083991 | -7.508 |
| w19 | 28 | -0.073794 | 6.64 |
| w21 | 0 | 0.249323 | 0.0 |
| w22 | 0 | -0.034933 | 0.0 |
| w23 | 0 | -0.006271 | 0.0 |
| w24 | 13 | -0.155365 | -7.366 |
| w25 | 18 | -0.048077 | -12.899 |
| w26 | 4 | -0.064945 | -21.345 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.203588 | -36.536 |
| w30 | 37 | -0.05858 | 8.291 |
| w31 | 6 | 0.331251 | 26.242 |
| w32 | 29 | 0.017006 | -18.216 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.175378 | -35.817 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.059981 | -6.768 |
| w19 | 29 | 0.043426 | 23.235 |
| w20 | 15 | 0.127027 | 49.115 |
| w21 | 16 | 0.000945 | 1.12 |
| w22 | 22 | -0.030481 | -15.266 |
| w23 | 44 | -0.110984 | 36.206 |
| w24 | 20 | 0.030956 | -26.32 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.045541 | 14.424 |
| w27 | 7 | 0.033836 | -2.345 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.183058 | -39.06 |
| w30 | 5 | 0.096058 | 36.381 |
| w31 | 21 | 0.002826 | -1.185 |
| w32 | 30 | -0.032059 | -4.805 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.110848 | 15.812 |
| w21 | 16 | -0.026747 | 13.793 |
| w22 | 9 | -0.071994 | -17.819 |
| w23 | 24 | -0.084618 | 3.922 |
| w24 | 15 | 0.010553 | -25.745 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.020197 | 7.649 |
| w27 | 10 | -0.065254 | -20.727 |
| w28 | 2 | -0.166951 | -0.173 |
| w29 | 20 | -0.101528 | -12.69 |
| w30 | 24 | -0.007188 | 39.63 |
| w31 | 18 | -0.101491 | -3.586 |
| w32 | 28 | 0.00579 | 21.157 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 14 | 0.060214 | -33.749 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.077682 | -0.823 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.133638 | -40.433 |
| w30 | 10 | -0.040643 | 11.389 |
| w31 | 21 | 0.117044 | 33.505 |
| w32 | 13 | 0.025808 | -6.82 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 35 | -0.089991 | 20.782 |
| w24 | 18 | 0.098234 | -27.483 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.036571 | 11.355 |
| w27 | 17 | -0.018133 | -26.03 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.197878 | -38.101 |
| w30 | 5 | 0.159421 | 23.658 |
| w31 | 33 | -0.033804 | 4.179 |
| w32 | 18 | 0.105172 | 25.442 |


## The regime (common/regime.md, A regime's measures)

26178 coin-days, 9801 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 385 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.1 % | 166 | 35.0 | 45.9 | 1085 | -0.026 % |
| choppy | 23.0 % | 234 | 22.0 | 25.7 | 1960 | -0.085 % |
| falling | 47.9 % | 200 | 64.0 | 62.7 | 6756 | -0.001 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 373 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 206 | 64.5 | 62.0 | 9486 | -0.019 % |
| agitated | 33.3 % | 168 | 43.0 | 52.0 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 315 | -0.055 % |

**Regime**: false changes 65 of 679 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 96 | 16.0 | 23.7 | 1048 | -0.016 % |
| rising agitated | 15.2 % | 103 | 28.0 | 38.6 | 0 | - |
| choppy calm | 12.1 % | 145 | 19.0 | 21.8 | 1853 | -0.090 % |
| choppy agitated | 6.5 % | 84 | 19.0 | 20.2 | 0 | - |
| falling calm | 28.0 % | 163 | 31.0 | 45.0 | 6585 | 0.001 % |
| falling agitated | 11.7 % | 89 | 33.0 | 34.3 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 315 | -0.055 % |
