# Backtest of 114-03.g1.g1_choppy-slide-twenty-day-continuation_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-03.g1.g1_choppy-slide-twenty-day-continuation_1d.md`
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
| w7 | 11 | -0.134404 | -8.009 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | -0.042517 | -0.395 |
| w13 | 13 | 0.00737 | 8.627 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.012635 | -1.484 |
| w18 | 16 | -0.122156 | -15.601 |
| w19 | 7 | 0.002565 | 7.764 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | -0.025614 | -2.484 |
| w24 | 7 | 0.026042 | -0.75 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.123804 | -26.56 |
| w27 | 8 | -0.112864 | -12.611 |
| w28 | 14 | -0.165599 | -24.393 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.136732 | 40.11 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | -0.002124 | 0.968 |
| w18 | 13 | -0.074315 | -8.796 |
| w19 | 6 | 0.099006 | 4.536 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.11755 | -14.169 |
| w23 | 8 | 0.015252 | 6.573 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.061405 | -4.964 |
| w26 | 13 | -0.097138 | 6.698 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.052501 | -2.111 |
| w29 | 4 | -0.047808 | 0.882 |
| w30 | 6 | -0.019683 | 3.963 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 12 | -0.144095 | -20.948 |
| w7 | 12 | -0.001809 | 2.646 |
| w8 | 8 | 0.014104 | 7.519 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 13 | 0.019432 | 6.283 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.050467 | -0.278 |
| w14 | 2 | -0.106194 | -1.026 |
| w15 | 21 | -0.14167 | -23.114 |
| w16 | 5 | -0.08557 | -22.797 |
| w17 | 11 | -0.108229 | -12.865 |
| w18 | 11 | 0.003232 | -4.995 |
| w19 | 18 | 0.122952 | 9.948 |
| w20 | 10 | -0.081559 | -2.72 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.073541 | -6.758 |
| w25 | 18 | 0.035523 | 10.427 |
| w26 | 5 | 0.107897 | 10.152 |
| w27 | 9 | -0.06866 | -16.3 |
| w28 | 10 | -0.029737 | -1.66 |
| w29 | 18 | -0.046209 | -11.108 |
| w30 | 0 | None | 0.0 |
| w31 | 17 | -0.091588 | -22.949 |
| w32 | 8 | -0.097236 | -11.051 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.039442 | -2.579 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.000572 | -8.99 |
| w25 | 10 | -0.023262 | -3.41 |
| w26 | 3 | -0.06213 | -2.432 |
| w27 | 6 | 0.045411 | 2.924 |
| w28 | 13 | -0.025578 | 7.105 |
| w29 | 5 | -0.178819 | -0.134 |
| w30 | 7 | -0.027385 | 14.105 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.148954 | -18.654 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 8 | -0.059538 | -1.951 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.062634 | -3.086 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.002025 | 7.5 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.042822 | 9.406 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.086598 | 14.061 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 9 | 0.023456 | -2.014 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.052396 | -7.209 |
| w18 | 13 | 0.009185 | 9.999 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.042905 | -8.361 |
| w22 | 18 | -0.030097 | -7.723 |
| w23 | 17 | 0.08078 | 13.068 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | 0.006582 | -1.581 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.011351 | 7.911 |
| w29 | 5 | -0.099896 | -1.555 |
| w30 | 13 | -0.055961 | 2.196 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.029496 | 3.365 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | -0.129974 | -26.203 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.041937 | -10.922 |
| w18 | 8 | 0.119269 | 36.527 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.057057 | 0.574 |
| w23 | 7 | 0.029472 | 11.195 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.060323 | -4.37 |
| w26 | 5 | -0.031322 | -4.108 |
| w27 | 0 | None | 0.0 |
| w28 | 17 | -0.068812 | -15.332 |
| w29 | 11 | -0.028621 | -7.482 |
| w30 | 4 | -0.083456 | 0.165 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | -0.084697 | -1.592 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 2 | 0.054127 | 1.786 |
| w12 | 6 | -0.049551 | -3.993 |
| w13 | 8 | -0.059702 | -9.769 |
| w14 | 0 | None | 0.0 |
| w15 | 14 | -0.024722 | -20.588 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.052369 | -3.616 |
| w18 | 18 | 0.16357 | 14.86 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.174061 | -15.637 |
| w23 | 13 | 0.01625 | -0.359 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.001408 | -10.726 |
| w26 | 26 | -0.089425 | -6.693 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.047263 | 14.0 |
| w29 | 4 | -0.069567 | -4.339 |
| w30 | 16 | -0.173121 | -29.037 |
| w31 | 20 | -0.121591 | -7.252 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.064209 | -10.512 |
| w2 | 10 | -0.032825 | -2.147 |
| w3 | 8 | -0.082808 | -6.645 |
| w4 | 18 | 0.05953 | -57.547 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | -0.045277 | -3.123 |
| w8 | 9 | 0.070559 | 1.409 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.066003 | 8.171 |
| w12 | 2 | -0.049922 | -2.906 |
| w13 | 11 | 0.006923 | -0.149 |
| w14 | 0 | None | 0.0 |
| w15 | 13 | 0.073103 | -2.159 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | -0.030943 | -4.013 |
| w18 | 16 | -0.018618 | -5.459 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | -0.393083 | 0.0 |
| w22 | 7 | -0.312993 | -25.339 |
| w23 | 25 | -0.138157 | -26.522 |
| w24 | 3 | 0.017577 | -0.736 |
| w25 | 11 | -0.052212 | -8.651 |
| w26 | 9 | -0.030413 | 4.153 |
| w27 | 4 | -0.106614 | -24.895 |
| w28 | 7 | -0.026317 | -0.053 |
| w29 | 5 | 0.007156 | -0.708 |
| w30 | 13 | -0.028513 | 0.225 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 12 | 0.025165 | -4.038 |
| w8 | 5 | 0.058677 | 6.507 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.009368 | -1.598 |
| w11 | 5 | 0.050099 | -0.644 |
| w12 | 10 | 0.007963 | 8.427 |
| w13 | 7 | -0.035979 | -0.547 |
| w14 | 0 | -0.066795 | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 18 | -0.197663 | -18.249 |
| w18 | 25 | -0.03756 | 12.631 |
| w19 | 6 | 0.112485 | 12.589 |
| w20 | 22 | 0.032874 | 3.264 |
| w21 | 1 | -0.012762 | -0.197 |
| w22 | 12 | -0.112529 | -10.113 |
| w23 | 26 | -0.024975 | 14.697 |
| w24 | 2 | 0.011652 | 1.088 |
| w25 | 14 | -0.123427 | -26.911 |
| w26 | 0 | None | 0.0 |
| w27 | 21 | -0.101676 | -34.898 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.055156 | -13.559 |
| w30 | 6 | -0.031838 | -13.918 |
| w31 | 10 | -0.094655 | -9.89 |
| w32 | 10 | -0.150605 | 6.244 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.058827 | -5.284 |
| w23 | 10 | -0.009612 | 3.564 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | None | -0.047 |
| w26 | 14 | 0.001288 | 6.063 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.005947 | 6.707 |
| w29 | 4 | -0.163843 | -1.453 |
| w30 | 8 | -0.011775 | 6.119 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.149384 | -6.988 |
| w18 | 17 | -0.060692 | 0.015 |
| w19 | 3 | -0.004104 | 10.081 |
| w20 | 20 | -0.050651 | -7.081 |
| w21 | 4 | 0.064653 | -1.113 |
| w22 | 10 | -0.264296 | -22.19 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.070179 | -4.282 |
| w26 | 17 | -0.055763 | -26.525 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.035165 | 1.151 |
| w31 | 12 | 0.120029 | 6.279 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31043 coin-days, 4732 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 68 of 462 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.6 % | 217 | 35.0 | 49.5 | 53 | -0.070 % |
| choppy | 22.8 % | 282 | 21.5 | 25.0 | 4062 | -0.108 % |
| falling | 42.6 % | 218 | 57.5 | 60.7 | 617 | 0.004 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 439 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 229 | 61.0 | 60.6 | 1933 | -0.022 % |
| agitated | 31.5 % | 190 | 43.0 | 51.5 | 1624 | -0.174 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 1175 | -0.098 % |

**Regime**: false changes 76 of 783 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.0 % | 116 | 20.0 | 29.4 | 28 | -0.332 % |
| rising agitated | 15.3 % | 121 | 28.0 | 39.3 | 22 | 0.024 % |
| choppy calm | 10.5 % | 156 | 19.0 | 21.0 | 1673 | -0.036 % |
| choppy agitated | 6.7 % | 109 | 19.0 | 19.1 | 1364 | -0.194 % |
| falling calm | 23.2 % | 163 | 28.0 | 44.2 | 232 | 0.115 % |
| falling agitated | 9.5 % | 98 | 28.5 | 30.2 | 238 | -0.078 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 1175 | -0.098 % |
