# Backtest of 133-01.b2_tested-low-more-coins_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-01.b2_tested-low-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 25 | -0.113874 | -34.828 |
| w2 | 12 | -0.018166 | -13.531 |
| w3 | 21 | -0.278136 | -53.787 |
| w4 | 23 | 0.001028 | -37.783 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.002075 | -1.394 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | 0.16535 | 20.106 |
| w9 | 4 | 0.034004 | 17.732 |
| w10 | 0 | None | 0.0 |
| w11 | 2 | 0.003147 | 10.734 |
| w12 | 3 | -0.06464 | -3.753 |
| w13 | 3 | -0.051916 | -18.134 |
| w14 | 7 | -0.016906 | -9.467 |
| w15 | 3 | -0.205854 | -23.321 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.122928 | 10.617 |
| w19 | 10 | 0.050015 | 1.468 |
| w20 | 2 | -0.035155 | -1.084 |
| w21 | 12 | 0.050304 | 8.71 |
| w22 | 5 | 0.045924 | -4.641 |
| w23 | 14 | -0.3089 | -38.191 |
| w24 | 11 | -0.051696 | -11.759 |
| w25 | 11 | -0.009342 | -20.697 |
| w26 | 5 | 0.060674 | 16.221 |
| w27 | 6 | 0.018792 | -17.634 |
| w28 | 1 | 0.283519 | 9.793 |
| w29 | 5 | 0.020128 | -5.342 |
| w30 | 3 | -0.042108 | 3.943 |
| w31 | 13 | -0.074351 | -12.478 |
| w32 | 4 | 0.033431 | -5.918 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.072369 | 17.543 |
| w19 | 4 | 0.106273 | 27.77 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | -0.07049 | -29.419 |
| w22 | 1 | 0.082875 | 12.735 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.045459 | -20.461 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.02685 | -26.025 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.037261 | -23.307 |
| w30 | 4 | 0.046712 | 32.605 |
| w31 | 8 | -0.179278 | -24.66 |
| w32 | 2 | 0.003186 | 0.648 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 5 | -0.048384 | -14.332 |
| w7 | 0 | None | 0.0 |
| w8 | 2 | -0.023539 | 0.523 |
| w9 | 4 | 0.051 | 9.877 |
| w10 | 3 | -0.063665 | -6.572 |
| w11 | 5 | -0.00255 | 6.716 |
| w12 | 6 | -0.060531 | -5.969 |
| w13 | 3 | -0.166445 | -30.775 |
| w14 | 7 | -0.093081 | -22.621 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.07501 | -12.074 |
| w19 | 1 | 0.031413 | 6.155 |
| w20 | 0 | None | 0.0 |
| w21 | 16 | -0.019955 | -10.316 |
| w22 | 7 | -0.004906 | -8.479 |
| w23 | 15 | -0.002621 | 9.912 |
| w24 | 3 | 0.019987 | -0.839 |
| w25 | 6 | 0.146764 | 77.856 |
| w26 | 3 | 0.047861 | -7.386 |
| w27 | 2 | 0.171299 | 1.147 |
| w28 | 2 | -0.151231 | -2.574 |
| w29 | 14 | -0.033691 | 14.364 |
| w30 | 0 | -0.005261 | 0.0 |
| w31 | 3 | -0.010515 | -6.97 |
| w32 | 7 | 0.05745 | 16.126 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | 0.060744 | -3.153 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.077605 | -6.258 |
| w23 | 6 | -0.049567 | 40.508 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.1369 | 4.395 |
| w26 | 5 | 0.000694 | -3.469 |
| w27 | 4 | 0.035521 | -1.279 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.039922 | 0.834 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.10916 | 20.886 |
| w32 | 12 | 0.088296 | 23.311 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | 0.050928 | 6.661 |
| w18 | 8 | -0.011592 | 8.777 |
| w19 | 3 | 0.013797 | 21.608 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.016761 | 34.434 |
| w22 | 4 | 0.042566 | -5.373 |
| w23 | 3 | 0.040016 | 12.605 |
| w24 | 8 | 0.021341 | -48.266 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.015411 | -32.428 |
| w28 | 1 | 0.078031 | 0.764 |
| w29 | 13 | 0.127369 | 8.827 |
| w30 | 9 | 0.09098 | 10.377 |
| w31 | 6 | -0.006878 | 14.763 |
| w32 | 9 | 0.025316 | -13.31 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | 0.058335 | -2.987 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.006841 | 3.714 |
| w19 | 4 | -0.024023 | -7.048 |
| w20 | 3 | 0.065095 | 23.523 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.025148 | -3.165 |
| w23 | 15 | 0.07135 | 12.606 |
| w24 | 7 | 0.058026 | 2.901 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.02548 | 7.056 |
| w27 | 6 | 0.075326 | -16.94 |
| w28 | 1 | 0.221742 | 15.646 |
| w29 | 5 | -0.025488 | -6.742 |
| w30 | 4 | 0.035901 | 5.659 |
| w31 | 8 | -0.110245 | -18.383 |
| w32 | 11 | 0.089867 | 12.001 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 6 | -0.061864 | -4.397 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.017918 | 0.631 |
| w11 | 0 | None | 0.0 |
| w12 | 11 | 0.138838 | 13.368 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | 0.007457 | -6.613 |
| w15 | 2 | -0.120609 | -8.904 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.081707 | 4.882 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.031531 | 11.232 |
| w22 | 4 | -0.020167 | -17.889 |
| w23 | 29 | -0.00136 | -9.762 |
| w24 | 16 | 0.095683 | -3.116 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.007504 | -2.733 |
| w27 | 4 | -0.105313 | -34.665 |
| w28 | 5 | 0.043732 | 10.661 |
| w29 | 2 | 0.0911 | -8.308 |
| w30 | 1 | 0.283292 | 11.862 |
| w31 | 5 | -0.011234 | 21.323 |
| w32 | 7 | 0.095915 | -40.234 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 180 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 2 | 0.072721 | 27.616 |
| w9 | 2 | -0.067767 | -1.672 |
| w10 | 12 | 0.071664 | 2.05 |
| w11 | 8 | 0.017453 | 18.217 |
| w12 | 1 | 0.094939 | 13.662 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | 0.019612 | -7.004 |
| w15 | 3 | -0.016874 | -11.176 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.055428 | -1.491 |
| w18 | 12 | -0.053015 | 3.208 |
| w19 | 11 | 0.103656 | 12.343 |
| w21 | 2 | 0.122426 | 7.75 |
| w22 | 16 | -0.015531 | -53.571 |
| w23 | 5 | 0.014035 | 1.257 |
| w24 | 6 | 0.000602 | -8.507 |
| w25 | 1 | 0.014175 | 0.932 |
| w26 | 4 | -0.0977 | -2.06 |
| w27 | 9 | 0.101297 | 11.821 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.095448 | -4.384 |
| w30 | 1 | 0.060515 | 2.395 |
| w31 | 4 | 0.003027 | 11.365 |
| w32 | 12 | 0.104171 | 36.762 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | 0.038801 | 5.983 |
| w14 | 8 | 0.023246 | -3.593 |
| w15 | 6 | -0.046786 | -11.236 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | -0.040364 | 1.536 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.097191 | 6.302 |
| w22 | 4 | -0.045937 | -10.059 |
| w23 | 18 | 0.021107 | 17.949 |
| w24 | 3 | 0.080345 | 7.785 |
| w25 | 5 | 0.076911 | 22.996 |
| w26 | 1 | 0.106163 | 4.152 |
| w27 | 1 | 0.038969 | 0.652 |
| w28 | 6 | -0.166824 | -8.613 |
| w29 | 24 | -0.072307 | -38.913 |
| w30 | 10 | 0.158397 | 21.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.068882 | 13.335 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.10078 | -9.694 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.067584 | 10.198 |
| w22 | 3 | 0.074805 | 3.617 |
| w23 | 3 | 0.047299 | 17.224 |
| w24 | 4 | 0.108406 | 13.157 |
| w25 | 2 | -0.025543 | -5.54 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.138759 | 22.405 |
| w29 | 5 | -0.081692 | -2.794 |
| w30 | 6 | -0.083894 | -11.841 |
| w31 | 5 | -0.014234 | 2.84 |
| w32 | 10 | 0.003586 | -13.086 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | 0.078458 | 5.507 |
| w23 | 8 | 0.053223 | 25.757 |
| w24 | 9 | -0.043919 | -38.325 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.087967 | -12.479 |
| w28 | 1 | 0.169724 | 15.206 |
| w29 | 1 | 0.096093 | 4.266 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.023846 | -1.095 |
| w23 | 11 | -0.040388 | 55.24 |
| w24 | 1 | 0.051067 | -0.323 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.052992 | 15.588 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.081875 | 3.223 |
| w30 | 1 | 0.060432 | 6.54 |
| w31 | 1 | None | -0.028 |
| w32 | 30 | -0.055986 | -34.949 |


## The regime (common/regime.md, A regime's measures)

29336 coin-days, 3000 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 444 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 190 | 35.0 | 46.0 | 535 | 0.214 % |
| choppy | 23.5 % | 268 | 22.0 | 25.7 | 720 | 0.022 % |
| falling | 46.7 % | 226 | 61.0 | 60.6 | 1745 | -0.084 % |
| unknown | 0.1 % | 1 | 21.0 | 21.0 | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 215 | 63.0 | 60.9 | 1904 | -0.104 % |
| agitated | 30.2 % | 172 | 41.5 | 51.6 | 535 | 0.146 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 561 | 0.185 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.9 % | 99 | 16.0 | 23.5 | 268 | 0.135 % |
| rising agitated | 13.6 % | 104 | 28.0 | 38.4 | 141 | 0.339 % |
| choppy calm | 10.9 % | 146 | 19.0 | 21.9 | 430 | -0.205 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 161 | 0.301 % |
| falling calm | 25.8 % | 170 | 31.0 | 44.5 | 1206 | -0.121 % |
| falling agitated | 10.6 % | 91 | 33.0 | 34.2 | 233 | -0.079 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 561 | 0.185 % |
