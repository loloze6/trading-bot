# Backtest of 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated_1d.md`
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
| w4 | 28 | 0.066277 | 213.747 |
| w5 | 34 | -0.006461 | 56.828 |
| w6 | 10 | -0.040151 | -14.47 |
| w7 | 10 | 0.036578 | -1.281 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 30 | -0.09105 | 38.629 |
| w11 | 2 | -0.146918 | -15.51 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.033355 | -2.111 |
| w14 | 10 | -0.075349 | -7.095 |
| w15 | 23 | 0.124104 | 86.082 |
| w16 | 31 | 0.052516 | 42.178 |
| w17 | 13 | -0.115292 | -3.505 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | -0.053302 | 0.203 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.01041 | -0.272 |
| w24 | 4 | -0.101026 | -1.468 |
| w25 | 2 | -0.196344 | -9.68 |
| w26 | 12 | -0.01216 | -5.285 |
| w27 | 11 | -0.138236 | -22.508 |
| w28 | 20 | -0.036165 | -13.9 |
| w29 | 10 | -0.045594 | -1.601 |
| w30 | 2 | -0.000164 | -0.971 |
| w31 | 3 | 0.014004 | -0.999 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | -0.090558 | 3.783 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.158142 | 54.48 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.093617 | -1.257 |
| w25 | 25 | 0.091187 | -16.477 |
| w26 | 15 | -0.04286 | -9.097 |
| w27 | 3 | -0.116077 | -5.386 |
| w28 | 17 | -0.072608 | -21.503 |
| w29 | 10 | -0.001652 | -6.569 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.027648 | 4.215 |
| w11 | 2 | -0.077726 | -2.059 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | -0.044004 | 7.621 |
| w14 | 14 | -0.085312 | -3.76 |
| w15 | 14 | -0.086643 | -2.876 |
| w16 | 14 | -0.005317 | 75.496 |
| w17 | 25 | 0.037501 | -16.64 |
| w18 | 2 | -0.000944 | 4.112 |
| w19 | 1 | -0.004387 | -1.771 |
| w20 | 11 | 0.034094 | 18.336 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.013058 | -18.271 |
| w26 | 31 | -0.074892 | 16.186 |
| w27 | 6 | -0.014975 | -1.556 |
| w28 | 25 | -0.025288 | -4.165 |
| w29 | 11 | -0.112175 | -12.84 |
| w30 | 20 | -0.02282 | 12.713 |
| w31 | 18 | 0.052927 | 29.828 |
| w32 | 12 | -0.029859 | 60.905 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.027208 | -32.774 |
| w26 | 14 | -0.042686 | -43.858 |
| w27 | 4 | -0.068045 | 9.48 |
| w28 | 7 | -0.026227 | -12.584 |
| w29 | 2 | 0.006991 | -6.08 |
| w30 | 2 | 0.031459 | -7.952 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | -0.0347 | 24.86 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.092497 | -10.334 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | 0.047149 | 13.498 |
| w26 | 12 | -0.024486 | -14.917 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | -0.116478 | -25.653 |
| w29 | 2 | -0.026367 | -8.207 |
| w30 | 8 | 0.373716 | 22.721 |
| w31 | 8 | -0.010595 | -12.082 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | -0.038028 | -3.784 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | 0.010682 | -6.944 |
| w21 | 5 | -0.040205 | -4.935 |
| w22 | 6 | 0.098361 | 23.993 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | -0.039247 | 9.608 |
| w26 | 9 | 0.025574 | -21.026 |
| w27 | 15 | -0.124334 | 6.933 |
| w28 | 9 | -0.001032 | -15.295 |
| w29 | 2 | -0.010647 | -3.763 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 25 | -0.099325 | 50.08 |
| w26 | 5 | -0.121848 | 1.307 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.053041 | -22.529 |
| w29 | 10 | 0.015167 | -0.39 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.002418 | 3.192 |
| w32 | 8 | -0.036079 | 1.453 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.112621 | 45.738 |
| w25 | 15 | -0.030058 | 24.424 |
| w26 | 9 | -0.007519 | -16.134 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | -0.045336 | -21.178 |
| w29 | 8 | -0.021379 | -2.192 |
| w30 | 2 | -0.086109 | -18.697 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 23 | -0.094285 | 53.207 |
| w15 | 13 | 0.014877 | 3.128 |
| w16 | 31 | -0.027489 | 59.763 |
| w17 | 20 | -0.008342 | 67.884 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | -0.117246 | -14.443 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.001882 | -17.852 |
| w26 | 11 | -0.039789 | -15.626 |
| w27 | 7 | 0.002831 | -5.449 |
| w28 | 14 | -0.047512 | -26.675 |
| w29 | 6 | -0.080785 | 1.902 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.079367 | -2.833 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | -0.062196 | -8.232 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.046772 | -0.789 |
| w23 | 5 | 0.011284 | 9.702 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.18331 | -18.863 |
| w26 | 11 | -0.004795 | -12.557 |
| w27 | 13 | 0.180605 | 95.84 |
| w28 | 29 | -0.083748 | -16.491 |
| w29 | 7 | 0.034747 | 15.729 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | -0.006035 | -8.507 |
| w16 | 16 | -0.138161 | 0.186 |
| w17 | 11 | 0.006794 | 22.955 |
| w18 | 7 | -0.179134 | -23.958 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.007022 | 7.253 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | -0.02869 | -0.331 |
| w26 | 8 | 0.026022 | -12.053 |
| w27 | 5 | -0.035515 | -6.912 |
| w28 | 16 | -0.140456 | -29.779 |
| w29 | 12 | 0.138133 | 9.989 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.088696 | 13.106 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 17 | -0.05887 | -7.638 |
| w14 | 11 | -0.151376 | 0.29 |
| w15 | 16 | -0.00258 | 7.608 |
| w16 | 28 | 0.048206 | 45.994 |
| w17 | 12 | -0.131225 | -20.852 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | 0.026545 | -6.952 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.011675 | 0.617 |
| w26 | 23 | 0.06464 | 3.863 |
| w27 | 16 | -0.18368 | -17.942 |
| w28 | 16 | -0.110361 | -35.755 |
| w29 | 11 | 0.252585 | 28.902 |
| w30 | 10 | 0.008536 | 36.584 |
| w31 | 19 | 0.014779 | -12.729 |
| w32 | 5 | -0.053794 | 2.122 |


## The regime (common/regime.md, A regime's measures)

24963 coin-days, 4744 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 388 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 164 | 34.0 | 45.3 | 2609 | 0.111 % |
| choppy | 24.3 % | 239 | 22.0 | 25.4 | 849 | 0.212 % |
| falling | 45.9 % | 190 | 61.0 | 60.4 | 1286 | 0.074 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 358 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.5 % | 195 | 65.0 | 62.1 | 0 | - |
| agitated | 33.2 % | 157 | 44.0 | 52.7 | 4603 | 0.105 % |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 141 | 0.566 % |

**Regime**: false changes 66 of 661 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.5 % | 83 | 18.0 | 25.5 | 0 | - |
| rising agitated | 15.8 % | 103 | 30.0 | 38.3 | 2562 | 0.114 % |
| choppy calm | 12.2 % | 143 | 19.0 | 21.4 | 0 | - |
| choppy agitated | 7.3 % | 94 | 19.0 | 19.3 | 821 | 0.219 % |
| falling calm | 27.8 % | 150 | 33.0 | 46.3 | 0 | - |
| falling agitated | 10.1 % | 82 | 31.0 | 30.8 | 1220 | 0.011 % |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 141 | 0.566 % |
