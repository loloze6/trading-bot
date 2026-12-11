# Backtest of 096-02.c2.g2_calm-uptrend-wide-day-decline_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/096-02.c2.g2_calm-uptrend-wide-day-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.040209 | -12.864 |
| w2 | 19 | -0.1225 | -88.945 |
| w3 | 14 | -0.078491 | -83.931 |
| w4 | 5 | 0.167007 | 15.774 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.070786 | 1.944 |
| w11 | 10 | -0.150981 | -56.546 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.090149 | 30.184 |
| w14 | 7 | -0.056148 | -43.087 |
| w15 | 31 | 0.051891 | -89.309 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | 0.108247 | 31.798 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.04366 | -48.174 |
| w23 | 11 | 0.028229 | -2.753 |
| w24 | 9 | -0.101384 | -37.045 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.084466 | 1.332 |
| w28 | 14 | 0.049396 | 8.61 |
| w29 | 1 | 0.033775 | -9.702 |
| w30 | 10 | 0.012704 | 0.705 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.044795 | 38.982 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.114864 | 10.4 |
| w23 | 7 | 0.037176 | 52.275 |
| w24 | 12 | -0.279372 | -63.461 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.04062 | 1.778 |
| w30 | 6 | -0.028379 | 25.65 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 6 | 0.112922 | 0.038 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.128071 | 63.385 |
| w14 | 11 | -0.041712 | -58.687 |
| w15 | 14 | 0.017457 | -24.527 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.049447 | 4.664 |
| w20 | 2 | 0.098493 | 13.594 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.030418 | 41.831 |
| w23 | 5 | 0.02557 | 29.305 |
| w24 | 3 | 0.063111 | 4.853 |
| w25 | 3 | 0.126759 | 9.941 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.149252 | 16.11 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.235234 | -35.131 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | -0.031101 | -8.678 |
| w25 | 5 | -0.20109 | -6.408 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.034993 | 0.236 |
| w30 | 5 | -0.057605 | 15.282 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.017584 | 17.407 |
| w24 | 4 | -0.220224 | -13.367 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.207165 | 6.694 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.011541 | 2.095 |
| w18 | 4 | 0.051864 | 10.84 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.055857 | 10.363 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.033463 | -0.22 |
| w25 | 3 | 0.141708 | 5.51 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.00841 | 0.261 |
| w30 | 8 | -0.007412 | 17.412 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.111886 | 29.27 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.030333 | 9.103 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 10 | -0.094048 | -23.759 |
| w23 | 9 | -0.093434 | 1.57 |
| w24 | 29 | -0.230392 | -96.084 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.071122 | 22.025 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.030712 | 9.721 |
| w30 | 6 | -0.003898 | 5.105 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.121362 | 13.42 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | 0.048002 | 4.089 |
| w11 | 7 | -0.115704 | -15.808 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.006479 | 8.858 |
| w14 | 5 | 0.049681 | 10.832 |
| w15 | 1 | 0.376231 | 22.635 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | 0.175915 | 9.23 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.096467 | -23.099 |
| w25 | 2 | 0.131785 | 1.191 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.102749 | -2.009 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.056839 | -11.761 |
| w30 | 12 | 0.097001 | 0.194 |
| w31 | 1 | 0.069266 | 17.319 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 15 | -0.139358 | -84.252 |
| w5 | 0 | None | 0.0 |
| w6 | 15 | -0.22709 | -91.297 |
| w7 | 8 | 0.036466 | -9.867 |
| w8 | 2 | 0.042284 | 3.733 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.064023 | 3.805 |
| w11 | 14 | -0.061649 | -51.509 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.114106 | 71.644 |
| w14 | 10 | -0.229013 | -71.28 |
| w15 | 5 | 0.129438 | -2.29 |
| w16 | 5 | -0.401388 | -36.111 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.139224 | -22.035 |
| w19 | 8 | 0.136216 | 18.61 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.076093 | -29.908 |
| w23 | 8 | 0.070027 | 14.618 |
| w24 | 6 | -0.041723 | -16.144 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.091736 | 3.027 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.025878 | 7.861 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.084206 | 1.065 |
| w23 | 7 | 0.099313 | -7.899 |
| w24 | 18 | -0.174137 | -70.466 |
| w25 | 16 | 0.150918 | 25.681 |
| w26 | 7 | 0.122224 | -6.664 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.007613 | -45.536 |
| w30 | 12 | 0.052095 | 15.471 |
| w31 | 6 | 0.023914 | -3.929 |
| w32 | 3 | -0.049315 | -2.843 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 5 | 0.068101 | 10.649 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.025857 | 2.906 |
| w15 | 14 | -0.1222 | -22.213 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.021883 | -0.033 |
| w18 | 15 | 0.127119 | 21.902 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.031793 | 0.0 |
| w22 | 0 | 0.119727 | 0.0 |
| w23 | 0 | -0.061992 | 0.0 |
| w24 | 4 | 0.058296 | 12.684 |
| w25 | 3 | 0.041775 | 10.889 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.011976 | 4.941 |
| w30 | 5 | -0.003957 | 20.638 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 4785 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 4212 | -0.308 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 573 | 0.054 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 4289 | -0.299 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 496 | 0.034 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 3808 | -0.339 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 481 | 0.017 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 496 | 0.034 % |
