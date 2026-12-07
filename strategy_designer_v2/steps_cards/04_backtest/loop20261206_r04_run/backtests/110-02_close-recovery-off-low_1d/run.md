# Backtest of 110-02_close-recovery-off-low_1d

- Plan: `../../../../03_test_plan/loop20261206_r04_run/plans/110-02_close-recovery-off-low_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 27 | -0.051346 | 10.283 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 23 | -0.025389 | 2.76 |
| w14 | 29 | -0.120274 | -4.372 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 39 | 0.091725 | 19.147 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 50 | 0.070568 | 0.601 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | -0.030577 | -7.0 |
| w24 | 21 | 0.002275 | 3.951 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.065287 | 2.671 |
| w27 | 28 | -0.040392 | -0.049 |
| w28 | 27 | -0.018206 | -3.778 |
| w29 | 8 | 0.103717 | 8.319 |
| w30 | 28 | 0.030204 | -5.325 |
| w31 | 7 | 0.033379 | -0.846 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.10439 | -2.635 |
| w27 | 0 | None | 0.0 |
| w28 | 54 | -0.047222 | -17.999 |
| w29 | 25 | 0.024687 | 0.09 |
| w30 | 40 | -0.013234 | -14.203 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.045553 | -1.81 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.027652 | 5.189 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 37 | 0.054979 | 12.289 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 31 | 0.063796 | 9.243 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | 0.123563 | 15.394 |
| w26 | 16 | 0.089708 | 15.038 |
| w27 | 0 | None | 0.0 |
| w28 | 43 | 0.109242 | 6.478 |
| w29 | 5 | 0.109388 | 8.893 |
| w30 | 0 | None | 0.0 |
| w31 | 25 | 0.191198 | 29.219 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 83 | -0.015213 | -19.077 |
| w27 | 19 | -0.011187 | 3.754 |
| w28 | 34 | 0.000651 | -6.184 |
| w29 | 2 | 0.006991 | -2.321 |
| w30 | 16 | -0.07379 | -6.092 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 49 | 0.051519 | 1.721 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.007074 | -4.257 |
| w27 | 0 | None | 0.0 |
| w28 | 25 | -0.068961 | -18.412 |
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
| w20 | 57 | 0.075008 | -2.29 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | 0.135833 | 15.271 |
| w27 | 21 | -0.061356 | 0.811 |
| w28 | 36 | 0.037541 | 1.412 |
| w29 | 6 | -0.037746 | -7.101 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 36 | 0.05366 | 4.381 |
| w21 | 24 | -0.02094 | -13.359 |
| w22 | 27 | 0.182864 | 43.994 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 32 | -0.064358 | -16.363 |
| w27 | 0 | None | 0.0 |
| w28 | 28 | -0.034548 | -5.734 |
| w29 | 25 | -0.004351 | -0.545 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 76 | 0.04183 | -6.6 |
| w21 | 10 | -0.036287 | -0.716 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 29 | 0.009079 | 25.252 |
| w27 | 0 | None | 0.0 |
| w28 | 29 | -0.067443 | -11.037 |
| w29 | 10 | 0.079352 | 18.507 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.020823 | -3.453 |
| w32 | 2 | 0.010713 | 0.616 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 62 | 0.102298 | 12.827 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 29 | -0.052531 | -13.433 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | 0.024427 | 1.608 |
| w29 | 8 | 0.146648 | 12.846 |
| w30 | 3 | -0.035092 | -5.755 |
| w31 | 5 | 0.112391 | 9.145 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 36 | 0.10805 | 35.403 |
| w21 | 7 | -0.045917 | -0.699 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.015829 | 9.177 |
| w26 | 87 | -0.126275 | -22.981 |
| w27 | 36 | -0.158859 | -11.157 |
| w28 | 10 | 0.071784 | 5.13 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 23 | -0.005606 | 5.459 |
| w8 | 5 | 0.054726 | 0.517 |
| w9 | 0 | None | 0.0 |
| w10 | 31 | -0.042656 | 5.84 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 18 | 0.0192 | 7.334 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 43 | 0.118749 | 19.37 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 42 | 0.142702 | 11.045 |
| w21 | 8 | 0.104151 | 13.114 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.073272 | 6.607 |
| w28 | 6 | 0.217934 | 6.684 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 55 | 0.076277 | 6.445 |
| w32 | 9 | 0.023254 | 1.331 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 8 | -0.013416 | -2.769 |
| w12 | 0 | None | 0.0 |
| w13 | 29 | -0.032695 | 4.622 |
| w14 | 31 | -0.167328 | -9.216 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.097669 | 13.978 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 29 | -0.065353 | -2.909 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 50 | 0.009525 | -5.419 |
| w32 | 5 | 0.034257 | 1.617 |


## The regime (common/regime.md, A regime's measures)

26667 coin-days, 2757 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 399 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.7 % | 180 | 36.0 | 45.5 | 0 | - |
| choppy | 22.5 % | 239 | 21.0 | 25.2 | 19 | -0.330 % |
| falling | 46.8 % | 199 | 60.0 | 62.7 | 2738 | 0.082 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 380 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 207 | 65.0 | 63.1 | 0 | - |
| agitated | 33.3 % | 165 | 41.0 | 53.8 | 2708 | 0.083 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 49 | -0.129 % |

**Regime**: false changes 70 of 692 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 99 | 19.0 | 26.1 | 0 | - |
| rising agitated | 15.9 % | 106 | 30.0 | 40.0 | 0 | - |
| choppy calm | 11.1 % | 137 | 19.0 | 21.6 | 0 | - |
| choppy agitated | 7.1 % | 91 | 20.0 | 20.9 | 19 | -0.330 % |
| falling calm | 28.2 % | 164 | 31.0 | 45.9 | 0 | - |
| falling agitated | 10.2 % | 87 | 29.0 | 31.4 | 2689 | 0.085 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 49 | -0.129 % |
