# Backtest of 106-01.b2.g2.d2.d1_outsized-fall-short-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r07_run/plans/106-01.b2.g2.d2.d1_outsized-fall-short-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, TRXUSD, INJUSD, ETHUSD, XMRUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 37 | -0.042491 | 18.126 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 15 | 0.13675 | 9.657 |
| w11 | 6 | 0.019507 | -1.064 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 22 | 0.076226 | 24.55 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.077665 | 3.242 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 14 | -0.19808 | -22.416 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.005475 | -6.288 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.064622 | -3.784 |
| w29 | 15 | 0.031999 | -0.54 |
| w30 | 1 | -0.00598 | -2.505 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.135733 | 5.022 |
| w26 | 14 | 0.204362 | 3.972 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | -0.035747 | 0.608 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 19 | -0.002652 | 0.773 |
| w14 | 13 | 0.103034 | 13.222 |
| w15 | 30 | 0.111705 | 37.826 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | 0.156891 | 15.611 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 32 | 0.102281 | 11.868 |
| w26 | 14 | -0.020957 | -10.449 |
| w27 | 20 | -0.033619 | 12.427 |
| w28 | 13 | 0.003488 | -9.051 |
| w29 | 16 | 0.053205 | 20.651 |
| w30 | 0 | None | 0.0 |
| w31 | 26 | -0.020723 | -7.122 |
| w32 | 12 | 0.193773 | 14.453 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.134123 | 2.21 |
| w26 | 24 | -0.058534 | -7.013 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.144758 | -0.385 |
| w29 | 12 | 0.014324 | 7.488 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.066567 | -4.884 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | -0.114616 | -11.158 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 13 | 0.055961 | 5.127 |
| w22 | 10 | 0.072344 | 4.224 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 29 | -0.112547 | -12.147 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | 0.055422 | -7.757 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.152031 | 2.045 |
| w16 | 22 | -0.028913 | 42.143 |
| w17 | 11 | 0.055215 | 6.268 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.004444 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 26 | 0.016391 | 2.321 |
| w25 | 13 | -0.151685 | -11.324 |
| w26 | 1 | -0.038599 | -1.486 |
| w27 | 35 | -0.066692 | -11.04 |
| w28 | 8 | 0.209454 | 8.954 |
| w29 | 3 | -0.014969 | -0.256 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.149406 | -10.959 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.156646 | 2.252 |
| w28 | 12 | -0.073902 | -6.828 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | -0.000251 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.07955 | 2.857 |
| w26 | 17 | 0.035092 | 8.719 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.094898 | -13.444 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 13 | 0.045322 | 3.924 |
| w14 | 6 | -0.037311 | 2.419 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | 0.098813 | 27.789 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | -0.02846 | -26.056 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | 0.093536 | -7.781 |
| w29 | 18 | -0.118412 | 2.723 |
| w30 | 9 | 0.053296 | -5.668 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 17 | 0.116697 | 7.297 |
| w14 | 16 | 0.120713 | 13.968 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 34 | 0.272166 | 28.78 |
| w18 | 0 | 0.008212 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | -0.103537 | -19.032 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | 0.287753 | -4.238 |
| w26 | 6 | 0.23135 | 23.205 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.027737 | 5.838 |
| w30 | 6 | 0.037365 | 8.338 |
| w31 | 27 | 0.109203 | 8.847 |
| w32 | 6 | 0.120473 | 17.833 |


## The regime (common/regime.md, A regime's measures)

23131 coin-days, 1538 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 60 of 376 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.0 % | 165 | 34.0 | 46.3 | 26 | -0.355 % |
| choppy | 25.4 % | 230 | 22.0 | 25.6 | 1489 | 0.162 % |
| falling | 41.5 % | 171 | 49.0 | 56.2 | 23 | -0.121 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 35 of 347 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.4 % | 176 | 64.0 | 61.0 | 0 | - |
| agitated | 34.9 % | 156 | 40.5 | 51.7 | 1522 | 0.151 % |
| unknown | 18.7 % | 205 | 19.0 | 21.1 | 16 | -0.107 % |

**Regime**: false changes 77 of 647 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 93 | 19.0 | 26.8 | 0 | - |
| rising agitated | 16.0 % | 102 | 26.5 | 36.4 | 26 | -0.355 % |
| choppy calm | 12.2 % | 133 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.4 % | 92 | 20.0 | 21.2 | 1473 | 0.165 % |
| falling calm | 23.5 % | 128 | 30.5 | 42.4 | 0 | - |
| falling agitated | 10.4 % | 84 | 27.0 | 28.7 | 23 | -0.121 % |
| unknown | 18.7 % | 205 | 19.0 | 21.1 | 16 | -0.107 % |
