# Backtest of 101-02.g1.b1.g1_percent-slip-with-swings_1d

- Plan: `../../../../03_test_plan/v8_risingcalmshort_run/plans/101-02.g1.b1.g1_percent-slip-with-swings_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, XMRUSD, FILUSD, ADAUSD, BTCUSD, TRXUSD, NEARUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.019633 | -2.644 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.053542 | 4.282 |
| w15 | 14 | 0.055686 | -35.222 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.038127 | -3.0 |
| w18 | 12 | 0.124957 | 27.495 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.048288 | 0.0 |
| w22 | 0 | 0.031996 | 0.0 |
| w23 | 0 | -0.075916 | 0.0 |
| w24 | 14 | 0.094692 | 7.94 |
| w25 | 4 | 0.050244 | 1.459 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.028074 | -1.66 |
| w30 | 12 | -0.05318 | -2.844 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.14521 | -9.182 |
| w16 | 5 | -0.039828 | -23.296 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.366413 | -45.936 |
| w19 | 10 | 0.041576 | 6.849 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.021604 | 6.012 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 14 | 0.049761 | -1.107 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 13 | 0.034999 | -19.303 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.405978 | -28.349 |
| w19 | 1 | 0.106486 | 10.037 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.159341 | 2.021 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.009115 | -76.715 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.053653 | 11.976 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 15 | 0.001907 | -8.314 |
| w25 | 2 | -0.106491 | -2.621 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.048923 | 2.851 |
| w30 | 16 | -0.088573 | -4.72 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.030853 | 9.786 |
| w24 | 2 | -0.060524 | -2.685 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.261276 | 4.311 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.006886 | 0.721 |
| w18 | 5 | 0.042195 | 6.274 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.08246 | 10.639 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.055753 | -11.753 |
| w25 | 1 | 0.133362 | 4.543 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.018591 | 0.932 |
| w30 | 17 | -0.077832 | -9.018 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 27 | 0.063051 | 0.115 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.112616 | 22.376 |
| w14 | 12 | -0.123897 | -27.668 |
| w15 | 10 | 0.000852 | -6.767 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.062871 | 4.664 |
| w20 | 2 | 0.098493 | 21.416 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.067042 | 11.313 |
| w23 | 8 | -0.009909 | 2.46 |
| w24 | 21 | -0.042474 | -10.655 |
| w25 | 3 | 0.121868 | 19.644 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.154013 | 15.431 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.068246 | -17.378 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.060569 | -23.64 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.012179 | 19.001 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.059676 | 1.926 |
| w23 | 10 | 0.01378 | 24.282 |
| w24 | 11 | -0.215167 | -54.287 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.031604 | 2.393 |
| w30 | 20 | -0.104879 | -4.891 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | -0.057795 | -4.161 |
| w2 | 17 | 0.022476 | -43.545 |
| w3 | 23 | -0.093981 | -39.648 |
| w4 | 1 | 0.250575 | 27.455 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.008976 | -1.545 |
| w11 | 9 | -0.141018 | -49.971 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.05812 | 16.605 |
| w14 | 10 | -0.013496 | -8.494 |
| w15 | 23 | 0.103719 | -32.604 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 0.120342 | 18.96 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 25 | 0.001959 | -28.334 |
| w23 | 46 | -0.051062 | -1.262 |
| w24 | 13 | -0.104505 | -28.045 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.050138 | 1.643 |
| w28 | 19 | -0.127346 | -11.861 |
| w29 | 24 | 0.056922 | -4.483 |
| w30 | 16 | -0.020185 | -16.989 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 14 | -0.003511 | 3.549 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.111566 | 9.24 |
| w23 | 20 | 0.044861 | 2.935 |
| w24 | 40 | -0.053073 | -52.191 |
| w25 | 15 | 0.152981 | 15.07 |
| w26 | 12 | 0.180705 | 3.936 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | 0.042175 | -23.232 |
| w30 | 29 | -0.057749 | 1.552 |
| w31 | 9 | 0.002519 | -2.894 |
| w32 | 36 | 0.187635 | -5.909 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.171479 | 20.948 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 3.2e-05 | 3.579 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

26180 coin-days, 2994 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 71 of 400 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.8 % | 182 | 35.5 | 48.5 | 2776 | -0.146 % |
| choppy | 23.2 % | 246 | 21.5 | 24.7 | 218 | -0.085 % |
| falling | 43.0 % | 187 | 57.0 | 60.3 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 379 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 206 | 62.5 | 61.0 | 2821 | -0.139 % |
| agitated | 33.6 % | 165 | 45.0 | 53.3 | 0 | - |
| unknown | 18.4 % | 223 | 19.0 | 21.6 | 173 | -0.181 % |

**Regime**: false changes 75 of 696 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.2 % | 96 | 22.0 | 30.6 | 2642 | -0.132 % |
| rising agitated | 16.9 % | 111 | 30.0 | 39.9 | 0 | - |
| choppy calm | 11.4 % | 140 | 19.0 | 21.4 | 179 | -0.242 % |
| choppy agitated | 7.3 % | 105 | 19.0 | 18.3 | 0 | - |
| falling calm | 25.3 % | 156 | 28.0 | 42.5 | 0 | - |
| falling agitated | 9.3 % | 80 | 25.5 | 30.6 | 0 | - |
| unknown | 18.4 % | 223 | 19.0 | 21.6 | 173 | -0.181 % |
