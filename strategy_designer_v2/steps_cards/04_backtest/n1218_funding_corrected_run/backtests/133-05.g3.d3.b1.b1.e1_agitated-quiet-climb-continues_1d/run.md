# Backtest of 133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 29 | 0.178275 | 117.848 |
| w5 | 35 | 0.135012 | 47.756 |
| w6 | 11 | -0.012245 | -11.822 |
| w7 | 6 | -0.041165 | -5.428 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 32 | 0.040425 | 23.7 |
| w11 | 2 | -0.124067 | -5.737 |
| w12 | 0 | None | 0.0 |
| w13 | 12 | -0.002834 | 4.794 |
| w14 | 9 | -0.01526 | -5.316 |
| w15 | 29 | -0.032999 | 27.778 |
| w16 | 35 | 0.051693 | 25.27 |
| w17 | 16 | -0.098052 | -6.28 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | 0.010654 | 4.52 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.01041 | -1.732 |
| w24 | 5 | -0.098386 | 0.614 |
| w25 | 2 | -0.196406 | -12.498 |
| w26 | 12 | 0.013578 | -6.047 |
| w27 | 9 | -0.258968 | -19.638 |
| w28 | 24 | -0.06129 | -11.775 |
| w29 | 9 | -0.088629 | -6.153 |
| w30 | 2 | -0.000164 | -0.722 |
| w31 | 6 | 0.017744 | -1.361 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | -0.074897 | 2.625 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | 0.143877 | 19.927 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.093617 | -2.372 |
| w25 | 26 | -0.020852 | -7.963 |
| w26 | 13 | -0.015249 | -3.65 |
| w27 | 1 | -0.079143 | -11.006 |
| w28 | 13 | -0.027025 | -3.899 |
| w29 | 8 | 0.098267 | -1.892 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.035409 | -0.299 |
| w11 | 2 | -0.081061 | -0.659 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | -0.030281 | 10.117 |
| w14 | 9 | -0.082957 | 0.818 |
| w15 | 11 | -0.096331 | -2.783 |
| w16 | 27 | 0.024452 | 37.815 |
| w17 | 24 | -0.034847 | -12.224 |
| w18 | 2 | -0.000944 | 1.472 |
| w19 | 1 | -0.004387 | -0.694 |
| w20 | 17 | 0.026214 | 6.295 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | 0.019888 | -34.296 |
| w26 | 33 | -0.177796 | 7.179 |
| w27 | 5 | 0.008652 | -2.781 |
| w28 | 24 | -0.018221 | -5.132 |
| w29 | 9 | -0.017065 | -5.026 |
| w30 | 22 | 0.048736 | 5.942 |
| w31 | 22 | 0.048631 | 24.026 |
| w32 | 23 | 0.009998 | 33.213 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.056396 | -17.686 |
| w26 | 15 | -0.011908 | -37.933 |
| w27 | 5 | -0.107325 | 2.658 |
| w28 | 8 | -0.102057 | -6.082 |
| w29 | 2 | 0.006991 | -2.623 |
| w30 | 2 | 0.031459 | -3.64 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | -0.068405 | 10.213 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.09705 | -4.783 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | 0.076805 | 15.327 |
| w26 | 9 | -0.036405 | -7.427 |
| w27 | 0 | None | 0.0 |
| w28 | 19 | 0.001816 | -8.29 |
| w29 | 1 | -0.026367 | -3.496 |
| w30 | 5 | 0.062804 | 8.836 |
| w31 | 7 | -0.016075 | -7.352 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.064398 | -6.018 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | 0.016836 | -0.127 |
| w21 | 6 | -0.069243 | -7.014 |
| w22 | 10 | 0.072739 | 12.939 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.012853 | 9.604 |
| w26 | 8 | 0.006683 | -8.938 |
| w27 | 12 | -0.049729 | -2.564 |
| w28 | 14 | 0.072832 | -3.078 |
| w29 | 5 | -0.072867 | -10.333 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 25 | -0.058398 | 31.049 |
| w26 | 5 | -0.108374 | -1.474 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.119018 | -12.316 |
| w29 | 6 | -0.008149 | 1.017 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.015498 | 3.178 |
| w32 | 8 | -0.062223 | 1.116 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.086263 | 33.61 |
| w25 | 22 | -0.054375 | 7.242 |
| w26 | 12 | -0.047395 | -13.277 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.018344 | -7.52 |
| w29 | 8 | 0.006564 | -6.478 |
| w30 | 2 | -0.086193 | -9.828 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 18 | -0.108721 | 23.429 |
| w15 | 10 | -0.034156 | 3.165 |
| w16 | 31 | -0.042322 | 48.46 |
| w17 | 23 | 0.063515 | 20.859 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 15 | -0.030301 | -5.529 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | 0.016383 | -1.706 |
| w26 | 9 | -0.023311 | -5.522 |
| w27 | 10 | 0.070808 | -1.248 |
| w28 | 19 | -0.049075 | -17.042 |
| w29 | 11 | -0.014945 | -3.204 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.095534 | -1.071 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 18 | -0.141461 | -16.071 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.024956 | -1.063 |
| w23 | 11 | 0.04208 | 3.988 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.200232 | -7.856 |
| w26 | 10 | -0.048371 | -5.368 |
| w27 | 17 | 0.098527 | 61.505 |
| w28 | 31 | -0.109651 | -12.279 |
| w29 | 8 | 0.04538 | 7.609 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 15 | -0.094639 | -8.044 |
| w16 | 18 | -0.164681 | -5.334 |
| w17 | 12 | -0.037527 | 8.206 |
| w18 | 8 | -0.094047 | -8.122 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.049909 | 5.721 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | -0.039664 | -9.114 |
| w26 | 11 | 0.016297 | -8.312 |
| w27 | 8 | 0.004042 | -7.336 |
| w28 | 15 | -0.108024 | -9.364 |
| w29 | 6 | 0.090317 | 6.471 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.181079 | 5.892 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 16 | -0.044458 | 8.412 |
| w14 | 14 | -0.143345 | 1.248 |
| w15 | 19 | 0.041881 | 9.094 |
| w16 | 30 | 0.144745 | 32.371 |
| w17 | 21 | -0.084101 | -0.496 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.018796 | -0.622 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.025409 | -4.551 |
| w26 | 22 | -0.015712 | -1.06 |
| w27 | 11 | -0.158681 | -16.571 |
| w28 | 16 | -0.068362 | -21.119 |
| w29 | 10 | 0.170425 | 13.177 |
| w30 | 18 | 0.013648 | 18.466 |
| w31 | 19 | 0.034814 | -8.728 |
| w32 | 11 | -0.103752 | 0.203 |


## The regime (common/regime.md, A regime's measures)

24963 coin-days, 4802 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 388 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 164 | 34.0 | 45.3 | 2639 | 0.042 % |
| choppy | 24.3 % | 239 | 22.0 | 25.4 | 872 | 0.117 % |
| falling | 45.9 % | 190 | 61.0 | 60.4 | 1291 | 0.047 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 358 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.5 % | 195 | 65.0 | 62.1 | 0 | - |
| agitated | 33.2 % | 157 | 44.0 | 52.7 | 4661 | 0.052 % |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 141 | 0.219 % |

**Regime**: false changes 66 of 661 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.5 % | 83 | 18.0 | 25.5 | 0 | - |
| rising agitated | 15.8 % | 103 | 30.0 | 38.3 | 2592 | 0.047 % |
| choppy calm | 12.2 % | 143 | 19.0 | 21.4 | 0 | - |
| choppy agitated | 7.3 % | 94 | 19.0 | 19.3 | 841 | 0.117 % |
| falling calm | 27.8 % | 150 | 33.0 | 46.3 | 0 | - |
| falling agitated | 10.1 % | 82 | 31.0 | 30.8 | 1228 | 0.018 % |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 141 | 0.219 % |
