# Backtest of 098-02.g1.g1.g1.b1.g1_thin-volume-high-close-fade_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1.b1.g1_thin-volume-high-close-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 13 | -0.024363 | -4.636 |
| w2 | 19 | -0.031436 | -19.223 |
| w3 | 36 | 0.106792 | -4.841 |
| w4 | 2 | 0.233067 | 8.707 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.050029 | -3.571 |
| w11 | 3 | -0.026449 | -2.93 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.008881 | -3.76 |
| w14 | 24 | 0.021745 | -10.587 |
| w15 | 43 | 0.074313 | -20.621 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | 0.004235 | 2.24 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | 0.009365 | -5.14 |
| w23 | 39 | -0.00582 | -2.882 |
| w24 | 13 | -0.040719 | -6.39 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.171242 | 9.569 |
| w28 | 8 | -0.080568 | 2.825 |
| w29 | 17 | -0.03338 | -7.784 |
| w30 | 11 | -0.124805 | -7.482 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | -0.047558 | 0.324 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.139433 | 5.835 |
| w23 | 11 | -0.068485 | -5.941 |
| w24 | 6 | 0.108671 | 2.009 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.048176 | 0.326 |
| w30 | 11 | -0.094343 | -0.537 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 21 | 0.031713 | -2.714 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.206216 | 10.723 |
| w14 | 21 | -0.016177 | -9.899 |
| w15 | 7 | 0.037171 | -1.802 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.017358 | 1.082 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.266898 | 20.593 |
| w23 | 8 | -0.059513 | -2.39 |
| w24 | 23 | 0.156375 | 6.256 |
| w25 | 0 | 0.017154 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.083131 | 4.176 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.189852 | -16.827 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.166193 | 3.776 |
| w25 | 1 | 0.025209 | -0.968 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.060163 | 1.103 |
| w30 | 10 | 0.012401 | 2.274 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.101275 | -2.994 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.313605 | 6.53 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.060063 | 4.073 |
| w18 | 3 | 0.008738 | 3.34 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.023297 | 1.369 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.102741 | 0.376 |
| w25 | 1 | 0.02157 | 4.702 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.059419 | 0.39 |
| w30 | 9 | -0.031899 | 0.485 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.177955 | 9.434 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.039808 | 9.143 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | 0.145761 | 5.026 |
| w23 | 20 | -0.055073 | -0.25 |
| w24 | 22 | 0.091744 | -10.283 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.15447 | 8.488 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.104336 | 3.726 |
| w30 | 8 | -0.054723 | -1.74 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.047681 | 1.021 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | 0.028057 | 1.059 |
| w11 | 18 | 0.09143 | 5.462 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.048012 | -3.044 |
| w14 | 8 | 0.119938 | 4.269 |
| w15 | 1 | 0.181294 | 6.972 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | 0.054893 | 2.948 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | -0.017647 | -18.29 |
| w25 | 1 | 0.057994 | 1.899 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.082982 | 2.175 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.014435 | -7.781 |
| w30 | 18 | 0.077241 | 10.328 |
| w31 | 1 | 0.034074 | 3.558 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 1 | 0.049579 | 0.205 |
| w5 | 0 | None | 0.0 |
| w6 | 23 | -0.075797 | -15.774 |
| w7 | 9 | -0.129131 | -6.596 |
| w8 | 1 | 0.097736 | 0.526 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.040965 | 2.855 |
| w11 | 33 | 0.060021 | 2.166 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.025095 | 0.195 |
| w14 | 17 | 0.068573 | -3.163 |
| w15 | 3 | 0.043978 | -0.991 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 43 | 0.032776 | -0.58 |
| w19 | 2 | -0.023413 | 0.019 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | 0.152653 | 12.439 |
| w23 | 30 | -0.0337 | -2.497 |
| w24 | 10 | 0.015195 | -2.072 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.045771 | -0.734 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 25 | 0.00149 | 7.109 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.042926 | 4.143 |
| w23 | 24 | 0.06573 | -3.052 |
| w24 | 42 | 0.115889 | -7.068 |
| w25 | 10 | 0.080396 | 22.048 |
| w26 | 9 | -0.003831 | 6.284 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.017252 | -12.881 |
| w30 | 16 | -0.039651 | 1.565 |
| w31 | 9 | 0.057155 | -0.814 |
| w32 | 45 | -0.021288 | -11.552 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 8 | -0.047982 | -0.573 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.048207 | -0.403 |
| w15 | 15 | 0.045617 | 0.697 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.041792 | -1.948 |
| w18 | 13 | 0.128038 | 24.847 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.027519 | 0.0 |
| w22 | 0 | 0.038941 | 0.0 |
| w23 | 0 | -0.159741 | 0.0 |
| w24 | 19 | 0.03396 | 2.4 |
| w25 | 1 | 0.019312 | 3.947 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.04131 | -1.741 |
| w30 | 8 | -0.031818 | 7.622 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 1733 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 1724 | 0.029 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 9 | -0.224 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 1726 | 0.028 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 7 | -0.043 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 1717 | 0.030 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 9 | -0.224 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 7 | -0.043 % |
