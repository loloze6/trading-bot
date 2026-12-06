# Backtest of 096-01_upper-shadow-against-swing-decline_1d

- Plan: `../../../../03_test_plan/night20261203_r02_run/plans/096-01_upper-shadow-against-swing-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM as BTCUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ADAUSD, LTCUSD, GRTUSD, ALGOUSD, DOTUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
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
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 12 | 0.009335 | -4.389 |
| w11 | 0 | None | 0.0 |
| w12 | 21 | -0.020785 | 3.587 |
| w13 | 29 | 0.04811 | 37.899 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 47 | -0.210624 | -28.757 |
| w19 | 13 | 0.066888 | 8.405 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.008934 | -17.057 |
| w23 | 11 | 0.012727 | 6.409 |
| w24 | 29 | -0.076198 | -31.25 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 28 | 0.166477 | 24.205 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.380906 | -21.457 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 27 | 0.082344 | -22.536 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.191102 | -44.905 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | 0.01582 | 0.111 |
| w31 | 34 | 0.241077 | 13.533 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 21 | 0.039916 | 15.605 |
| w13 | 17 | -0.003875 | -11.903 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 43 | 0.150845 | 33.572 |
| w19 | 17 | 0.221424 | 42.357 |
| w20 | 3 | -0.164061 | -3.98 |
| w21 | 12 | 0.006952 | 0.317 |
| w22 | 53 | -0.052661 | -27.925 |
| w23 | 72 | 0.032536 | 4.206 |
| w24 | 27 | -0.016847 | -17.084 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 47 | -0.16755 | -43.116 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.222701 | 25.546 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 22 | -0.184136 | -23.043 |
| w28 | 0 | None | 0.0 |
| w29 | 28 | 0.020978 | -2.584 |
| w30 | 9 | 0.029412 | 7.922 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | -0.14703 | -34.844 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 19 | -0.007799 | -22.973 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.113819 | -31.729 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.069586 | 5.132 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.620212 | -50.499 |
| w22 | 37 | -0.048652 | -22.482 |
| w23 | 34 | 0.159896 | 39.245 |
| w24 | 19 | 0.049831 | -5.853 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.03971 | -4.498 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | 0.034642 | -2.524 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.023598 | 4.013 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | 0.036176 | 14.752 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 56 | 0.067562 | -16.02 |
| w23 | 28 | 0.206204 | 56.599 |
| w24 | 19 | -0.073818 | -34.693 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.24191 | -34.626 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | -0.092245 | -15.113 |
| w30 | 18 | -0.08589 | -4.521 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.054632 | 0.0 |
| w4 | 4 | 0.124046 | 12.028 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 9 | -0.007476 | 1.802 |
| w8 | 20 | 0.036673 | 8.798 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 22 | -0.003091 | 2.452 |
| w14 | 14 | -0.073906 | -19.263 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 52 | -0.106717 | -17.147 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | 0.003181 | -1.776 |
| w22 | 15 | -0.029004 | -23.598 |
| w23 | 34 | -0.143384 | -33.137 |
| w24 | 18 | 0.112704 | 6.794 |
| w25 | 34 | -0.076942 | -28.963 |
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.112017 | -33.031 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.210529 | -32.554 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.072408 | 9.666 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 15 | -0.141574 | -34.587 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | -0.091191 | -16.762 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | 0.052962 | 9.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.149171 | 19.844 |
| w22 | 8 | 0.060135 | -0.408 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.066419 | -15.514 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.175966 | -37.279 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | -0.075711 | -9.922 |
| w30 | 29 | -0.088085 | -0.885 |
| w31 | 0 | None | 0.0 |
| w32 | 30 | 0.059621 | 24.834 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 18 | 0.067271 | 4.41 |
| w24 | 13 | 0.070403 | -12.21 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.028524 | -30.395 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.070242 | 6.446 |
| w30 | 27 | -0.028435 | -0.628 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 60 | 0.073408 | 10.22 |
| w20 | 0 | None | 0.0 |
| w21 | 47 | 0.057742 | 11.557 |
| w22 | 58 | 0.042082 | -13.216 |
| w23 | 14 | 0.007995 | 2.504 |
| w24 | 17 | 0.003233 | -10.888 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.007168 | 1.362 |
| w30 | 31 | -0.034287 | 8.399 |
| w31 | 0 | None | 0.0 |
| w32 | 28 | -0.045425 | 12.898 |


## The regime (common/regime.md, A regime's measures)

21913 coin-days, 2527 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 40 of 306 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 134 | 38.5 | 52.7 | 41 | -0.132 % |
| choppy | 21.9 % | 188 | 22.0 | 25.5 | 2447 | -0.207 % |
| falling | 45.8 % | 164 | 62.5 | 61.2 | 39 | 0.408 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 24 of 301 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 166 | 69.5 | 64.6 | 2503 | -0.188 % |
| agitated | 33.4 % | 140 | 40.5 | 52.3 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 24 | -1.139 % |

**Regime**: false changes 52 of 555 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 78 | 20.5 | 30.3 | 39 | -0.152 % |
| rising agitated | 16.5 % | 83 | 27.0 | 43.5 | 0 | - |
| choppy calm | 11.5 % | 114 | 19.0 | 22.2 | 2426 | -0.198 % |
| choppy agitated | 6.5 % | 72 | 19.0 | 19.7 | 0 | - |
| falling calm | 26.6 % | 136 | 31.5 | 42.9 | 38 | 0.422 % |
| falling agitated | 10.4 % | 77 | 29.0 | 29.7 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 24 | -1.139 % |
