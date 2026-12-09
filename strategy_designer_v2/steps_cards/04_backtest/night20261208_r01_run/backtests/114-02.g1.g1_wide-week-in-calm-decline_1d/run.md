# Backtest of 114-02.g1.g1_wide-week-in-calm-decline_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-02.g1.g1_wide-week-in-calm-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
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
| w7 | 0 | None | 0.0 |
| w8 | 32 | 0.048995 | -0.237 |
| w9 | 40 | 0.055436 | 103.292 |
| w10 | 11 | -0.142452 | -37.19 |
| w11 | 0 | None | 0.0 |
| w12 | 14 | -0.288192 | -31.398 |
| w13 | 11 | -0.047118 | -17.87 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 44 | -0.024462 | -6.355 |
| w20 | 9 | 0.134889 | 29.633 |
| w21 | 27 | 0.035624 | 17.045 |
| w22 | 13 | -0.215512 | -40.132 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | 0.034705 | -12.685 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.093704 | -7.122 |
| w31 | 5 | 0.159827 | 60.844 |
| w32 | 28 | -0.109847 | -35.98 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 35 | -0.038578 | 19.302 |
| w20 | 17 | 0.083899 | 27.916 |
| w21 | 41 | 0.00193 | 21.655 |
| w22 | 11 | -0.181148 | -35.152 |
| w23 | 42 | 0.13203 | 17.781 |
| w24 | 32 | 0.04338 | -29.263 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.047002 | 11.462 |
| w27 | 37 | -0.066668 | -35.937 |
| w28 | 0 | None | 0.0 |
| w29 | 34 | -0.023733 | -7.096 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.289014 | -4.336 |
| w32 | 39 | 0.218501 | 31.672 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 38 | -0.181419 | 2.322 |
| w9 | 42 | 0.024701 | 47.308 |
| w10 | 30 | -0.087047 | -11.188 |
| w11 | 8 | -0.109391 | -17.61 |
| w12 | 37 | 0.04025 | 14.15 |
| w13 | 6 | -0.237905 | -57.236 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | -0.11117 | -19.736 |
| w19 | 5 | -0.240049 | -16.645 |
| w20 | 7 | -0.01752 | 4.827 |
| w21 | 34 | -0.016393 | 16.971 |
| w22 | 46 | -0.036065 | -3.64 |
| w23 | 43 | 0.198348 | 31.15 |
| w24 | 27 | -0.040314 | -15.53 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.140975 | -38.361 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.035461 | -14.432 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.048349 | 0.609 |
| w27 | 21 | -0.092945 | -31.606 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.048514 | -11.407 |
| w30 | 0 | None | 0.0 |
| w31 | 33 | 0.125732 | 12.898 |
| w32 | 5 | -0.128859 | -28.775 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.076066 | 24.826 |
| w21 | 36 | 0.117127 | 37.256 |
| w22 | 11 | -0.028658 | -28.038 |
| w23 | 18 | -0.058321 | -5.957 |
| w24 | 30 | -0.05184 | -39.479 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.077229 | 11.959 |
| w27 | 33 | -0.145806 | -36.913 |
| w28 | 2 | -0.122268 | -1.288 |
| w29 | 24 | -0.069634 | -9.056 |
| w30 | 37 | -0.093974 | 16.033 |
| w31 | 36 | 0.061256 | 7.977 |
| w32 | 43 | 0.061429 | 6.163 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 25 | -0.076008 | 5.484 |
| w19 | 44 | 0.066775 | 3.399 |
| w20 | 5 | 0.295354 | 21.607 |
| w21 | 14 | -0.08178 | -61.653 |
| w22 | 3 | -0.049967 | -4.925 |
| w23 | 29 | 0.005154 | -1.081 |
| w24 | 24 | -0.053869 | -23.648 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.091063 | -29.719 |
| w30 | 11 | -0.013136 | 4.472 |
| w31 | 39 | 0.138604 | 11.611 |
| w32 | 45 | -0.062295 | 3.522 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.081471 | -0.984 |
| w19 | 47 | 0.056956 | 23.649 |
| w20 | 5 | 0.124071 | 20.858 |
| w21 | 47 | -0.056735 | 14.28 |
| w22 | 19 | -0.244944 | -42.282 |
| w23 | 21 | -0.070355 | -0.594 |
| w24 | 20 | 0.016152 | -38.617 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.066828 | 10.962 |
| w27 | 14 | -0.021289 | -46.997 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.088546 | -28.441 |
| w30 | 14 | 0.029382 | 23.024 |
| w31 | 18 | 0.088762 | 12.198 |
| w32 | 43 | 0.12845 | 42.064 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 29 | -0.166252 | -18.316 |
| w13 | 9 | -0.157702 | -34.896 |
| w14 | 13 | -0.122496 | -26.007 |
| w15 | 10 | -0.044539 | -7.344 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 26 | -0.19209 | -19.256 |
| w19 | 47 | -0.019925 | 19.37 |
| w20 | 5 | 0.126323 | 23.597 |
| w21 | 11 | 0.056364 | 5.445 |
| w22 | 7 | -0.230779 | -28.381 |
| w23 | 12 | 0.030228 | -35.156 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.033557 | -12.469 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.189112 | 110.951 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.116143 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.074568 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.080036 | -1.751 |
| w8 | 40 | 0.030628 | 29.282 |
| w9 | 38 | 0.084983 | 62.074 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 39 | -0.000844 | 13.598 |
| w13 | 15 | -0.132441 | -35.006 |
| w14 | 13 | -0.153812 | -41.232 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.05031 | -4.926 |
| w19 | 47 | 0.053938 | 28.653 |
| w20 | 11 | 0.1055 | 29.515 |
| w21 | 25 | -0.022376 | -11.826 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 28 | -0.081396 | -16.918 |
| w25 | 8 | 0.001842 | -2.319 |
| w26 | 12 | 0.146333 | 2.378 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.047077 | -31.826 |
| w30 | 0 | None | 0.0 |
| w31 | 28 | 0.111855 | 22.323 |
| w32 | 50 | -0.028577 | 13.196 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 33 | 0.017154 | 15.542 |
| w9 | 43 | 0.064671 | 80.473 |
| w10 | 9 | -0.190778 | -19.43 |
| w11 | 0 | None | 0.0 |
| w12 | 33 | -0.115677 | -6.339 |
| w13 | 6 | -0.105155 | -27.103 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | -0.078487 | -5.099 |
| w19 | 20 | -0.024151 | 1.858 |
| w20 | 0 | None | 0.0 |
| w21 | 21 | 0.061185 | 8.494 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | -0.277231 | -27.413 |
| w24 | 14 | -0.04703 | -11.249 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 36 | 0.08732 | 32.929 |
| w24 | 28 | 0.153957 | -31.446 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.032231 | 5.25 |
| w27 | 35 | 0.014276 | -35.319 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.12822 | -17.04 |
| w30 | 0 | None | 0.0 |
| w31 | 38 | 0.026777 | 18.342 |
| w32 | 44 | 0.122874 | 21.145 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 41 | 0.047037 | 2.792 |
| w20 | 3 | -0.315076 | -3.735 |
| w21 | 48 | 0.059949 | 22.095 |
| w22 | 8 | -0.187007 | -24.946 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | -0.034775 | -2.204 |
| w31 | 27 | -0.104934 | -22.696 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

28614 coin-days, 7778 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 60 of 420 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.7 % | 198 | 36.5 | 50.1 | 0 | - |
| choppy | 22.7 % | 258 | 21.0 | 25.2 | 488 | -0.511 % |
| falling | 42.6 % | 199 | 60.0 | 61.3 | 7290 | -0.008 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 37 of 421 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 223 | 64.0 | 61.6 | 7473 | -0.040 % |
| agitated | 33.5 % | 183 | 44.0 | 52.4 | 0 | - |
| unknown | 18.5 % | 250 | 19.0 | 21.2 | 305 | -0.031 % |

**Regime**: false changes 73 of 755 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.8 % | 114 | 19.5 | 29.5 | 0 | - |
| rising agitated | 16.5 % | 119 | 28.0 | 39.7 | 0 | - |
| choppy calm | 11.2 % | 154 | 19.0 | 20.9 | 443 | -0.481 % |
| choppy agitated | 6.9 % | 102 | 19.0 | 19.4 | 0 | - |
| falling calm | 25.0 % | 159 | 28.0 | 45.0 | 7030 | -0.012 % |
| falling agitated | 10.1 % | 92 | 30.0 | 31.3 | 0 | - |
| unknown | 18.5 % | 250 | 19.0 | 21.2 | 305 | -0.031 % |
