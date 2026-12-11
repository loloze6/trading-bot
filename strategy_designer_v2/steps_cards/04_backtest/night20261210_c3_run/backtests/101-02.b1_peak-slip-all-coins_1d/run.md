# Backtest of 101-02.b1_peak-slip-all-coins_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/101-02.b1_peak-slip-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | -0.051857 | -11.897 |
| w2 | 14 | 0.059208 | -49.249 |
| w3 | 17 | -0.133924 | -70.457 |
| w4 | 1 | 0.250575 | 16.717 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.011966 | -3.887 |
| w11 | 6 | -0.165073 | -46.132 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.065201 | 25.311 |
| w14 | 11 | -0.03245 | -36.927 |
| w15 | 19 | 0.103772 | -76.367 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | 0.120885 | 47.134 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | -0.010061 | -19.653 |
| w23 | 35 | 0.014118 | -14.794 |
| w24 | 8 | -0.205665 | -35.179 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.054572 | -1.103 |
| w28 | 12 | -0.132896 | -6.652 |
| w29 | 5 | 0.038445 | -12.304 |
| w30 | 11 | -0.048632 | -1.412 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.054801 | 32.872 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.066325 | 4.548 |
| w23 | 13 | 0.014238 | 33.626 |
| w24 | 8 | -0.207911 | -74.68 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.031309 | 2.266 |
| w30 | 8 | -0.078458 | 15.422 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 12 | 0.072401 | -7.572 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.117784 | 26.961 |
| w14 | 8 | -0.156727 | -58.185 |
| w15 | 7 | -0.036788 | -20.167 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.062871 | 4.664 |
| w20 | 2 | 0.098493 | 10.48 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.041329 | 15.742 |
| w23 | 8 | 0.012018 | 13.949 |
| w24 | 4 | -0.07017 | 1.519 |
| w25 | 1 | 0.1145 | 13.792 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.150713 | 11.805 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.04918 | 1.027 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | -0.076746 | -14.055 |
| w25 | 0 | -0.112366 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.048923 | 2.851 |
| w30 | 7 | -0.116704 | 8.793 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.010967 | 1.325 |
| w24 | 5 | -0.195139 | -16.037 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.278677 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.001458 | 0.961 |
| w18 | 4 | 0.052112 | 17.745 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.091018 | 17.525 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.001553 | -18.269 |
| w25 | 3 | 0.138796 | 9.296 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.012726 | 0.724 |
| w30 | 8 | -0.090475 | 3.061 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.160417 | 15.607 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.008198 | 12.211 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 10 | 0.053527 | -38.333 |
| w23 | 20 | -0.06774 | -9.267 |
| w24 | 17 | 0.063569 | -81.071 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.147769 | 18.723 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.068055 | 6.812 |
| w30 | 8 | -0.031806 | 14.406 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.133789 | 20.765 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 3 | 0.041961 | 1.799 |
| w11 | 14 | -0.032926 | -17.662 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.127755 | 0.0 |
| w14 | 3 | 0.037854 | 6.024 |
| w15 | 1 | 0.378333 | 28.362 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | 0.108895 | 8.008 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.104462 | -24.903 |
| w25 | 0 | 0.121717 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.047956 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.049447 | -13.853 |
| w30 | 13 | 0.055115 | -9.779 |
| w31 | 1 | 0.139309 | 6.084 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 14 | 0.077319 | -89.317 |
| w5 | 0 | None | 0.0 |
| w6 | 13 | -0.140168 | -79.724 |
| w7 | 4 | 0.114046 | -0.672 |
| w8 | 2 | 0.059953 | 2.036 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.033191 | 1.412 |
| w11 | 23 | 0.021007 | -62.431 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.039678 | 52.302 |
| w14 | 14 | -0.050626 | -69.869 |
| w15 | 4 | 0.139167 | -4.722 |
| w16 | 3 | -0.074436 | -14.648 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.062614 | -4.456 |
| w19 | 5 | 0.096754 | 36.143 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.032356 | -37.699 |
| w23 | 27 | -0.024216 | 1.944 |
| w24 | 6 | -0.103326 | -28.229 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.058768 | -1.716 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.01533 | -10.819 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.11823 | 1.325 |
| w23 | 11 | 0.040476 | 1.231 |
| w24 | 17 | -0.093021 | -46.789 |
| w25 | 19 | 0.143317 | 0.997 |
| w26 | 9 | 0.169178 | -17.195 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.029824 | -28.396 |
| w30 | 10 | -0.027301 | 20.278 |
| w31 | 7 | 0.036601 | -4.749 |
| w32 | 17 | 0.101765 | -10.301 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.078516 | -0.435 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | 0.030931 | 2.336 |
| w15 | 19 | 0.047795 | -79.389 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.048877 | -3.424 |
| w18 | 9 | 0.131997 | 34.026 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.040573 | 0.0 |
| w22 | 0 | 0.035953 | 0.0 |
| w23 | 0 | -0.133476 | 0.0 |
| w24 | 10 | 0.051579 | 10.676 |
| w25 | 4 | 0.031436 | 15.448 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.045762 | 7.126 |
| w30 | 6 | -0.007792 | 8.837 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 4652 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 4016 | -0.255 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 636 | 0.005 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 4160 | -0.220 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 492 | -0.215 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 3638 | -0.258 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 522 | 0.045 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 492 | -0.215 % |
