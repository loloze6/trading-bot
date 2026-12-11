# Backtest of 034-01.b1_agitated-downtrend-rally-fade_1d

- Plan: `../../../../03_test_plan/night20261210_c2c_run/plans/034-01.b1_agitated-downtrend-rally-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA as BTCUSD, NEARUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, AAVEUSD, AVAXUSD, ZECUSD, ATOMUSD, INJUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 14 | -0.01493 | -11.687 |
| w8 | 4 | -0.04347 | -0.047 |
| w9 | 0 | None | 0.0 |
| w10 | 19 | 0.059991 | -12.459 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | 0.004617 | -7.666 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 30 | -0.104422 | -18.868 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 24 | -0.080116 | -15.48 |
| w21 | 6 | -0.058577 | -17.405 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.066633 | -6.52 |
| w28 | 5 | -0.191726 | -10.561 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 35 | -0.000342 | -1.854 |
| w32 | 10 | -0.043014 | -1.197 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 24 | 0.019291 | -5.841 |
| w29 | 16 | -0.044036 | -5.755 |
| w30 | 11 | 0.000524 | 10.597 |
| w31 | 7 | -0.038645 | -0.456 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 14 | 0.077892 | -9.133 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.062869 | -4.455 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.083087 | -19.808 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 26 | -0.0166 | -12.477 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 33 | 0.014885 | -1.439 |
| w26 | 14 | 0.097283 | -10.003 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 18 | -0.062776 | -17.217 |
| w32 | 20 | 0.059721 | -1.986 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 27 | -0.058902 | -28.497 |
| w21 | 4 | 0.052981 | -0.908 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.010123 | -12.975 |
| w26 | 47 | 0.197569 | 27.693 |
| w27 | 20 | 0.14331 | 9.502 |
| w28 | 7 | -0.028066 | -5.768 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 42 | -0.026202 | -11.833 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.09985 | 15.706 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.174519 | 23.416 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 33 | -0.021029 | -17.896 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.159438 | -20.577 |
| w27 | 14 | 0.059111 | -7.175 |
| w28 | 13 | -0.096228 | -7.629 |
| w29 | 2 | 0.006702 | 4.205 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 39 | 0.041214 | -0.897 |
| w21 | 7 | 0.013465 | -2.836 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | 0.010491 | -23.79 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.091641 | 2.082 |
| w29 | 8 | -0.048036 | -17.927 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.01709 | 3.221 |
| w32 | 2 | -0.010713 | -1.116 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | 0.10439 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 29 | 0.122134 | -2.032 |
| w29 | 16 | 0.01137 | 2.086 |
| w30 | 19 | -0.014886 | 12.533 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.03677 | 1.286 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.01431 | -2.645 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 29 | -0.006213 | -17.181 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 17 | -0.087178 | -11.799 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.154969 | -18.458 |
| w26 | 9 | -0.091652 | -10.503 |
| w27 | 0 | None | 0.0 |
| w28 | 32 | -0.018932 | 0.875 |
| w29 | 2 | -0.090871 | -8.056 |
| w30 | 0 | None | 0.0 |
| w31 | 15 | -0.241181 | -34.342 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | -0.105583 | -24.812 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.009092 | -4.59 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | 0.013695 | 26.091 |
| w27 | 0 | None | 0.0 |
| w28 | 32 | 0.043929 | 10.396 |
| w29 | 11 | -0.131342 | -11.263 |
| w30 | 13 | -0.013098 | 18.418 |
| w31 | 4 | -0.178386 | -16.712 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.00854 | 7.246 |
| w27 | 5 | -0.02755 | -5.31 |
| w28 | 33 | 0.104962 | 2.022 |
| w29 | 20 | -0.179262 | -23.565 |
| w30 | 21 | 0.015718 | 38.744 |
| w31 | 3 | -0.117725 | -10.931 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 38 | -0.029363 | -13.959 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.013866 | 17.662 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.046625 | -2.916 |
| w29 | 5 | -0.024159 | -15.06 |
| w30 | 1 | -0.006268 | 4.622 |
| w31 | 3 | -0.175209 | -12.265 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

24723 coin-days, 2085 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 372 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.4 % | 162 | 36.5 | 49.4 | 0 | - |
| choppy | 23.0 % | 231 | 22.0 | 24.6 | 24 | 0.386 % |
| falling | 44.6 % | 182 | 61.0 | 60.6 | 2061 | -0.167 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 371 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 193 | 61.0 | 60.3 | 0 | - |
| agitated | 33.8 % | 158 | 45.0 | 52.9 | 2051 | -0.162 % |
| unknown | 19.1 % | 223 | 19.0 | 21.2 | 34 | -0.062 % |

**Regime**: false changes 76 of 667 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 89 | 18.0 | 27.7 | 0 | - |
| rising agitated | 16.6 % | 99 | 30.0 | 41.5 | 0 | - |
| choppy calm | 11.7 % | 132 | 19.0 | 21.8 | 0 | - |
| choppy agitated | 6.8 % | 92 | 19.0 | 18.2 | 24 | 0.386 % |
| falling calm | 25.5 % | 150 | 28.0 | 42.0 | 0 | - |
| falling agitated | 10.4 % | 85 | 23.0 | 30.3 | 2027 | -0.169 % |
| unknown | 19.1 % | 223 | 19.0 | 21.2 | 34 | -0.062 % |
