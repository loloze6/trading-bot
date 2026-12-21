# Backtest of 140-01.b1.d3_rising-market-heavy-up-momentum_4h

- Plan: `../../../../../03_test_plan/n1217_fast4h_run/plans/140-01.b1.d3_rising-market-heavy-up-momentum_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 43 | -0.029229 | -5.039 |
| w2 | 32 | -0.025676 | 45.463 |
| w3 | 49 | 0.051187 | 26.322 |
| w4 | 41 | 0.02216 | 0.331 |
| w5 | 20 | 0.003425 | 9.802 |
| w6 | 20 | 0.034763 | 21.406 |
| w7 | 5 | 0.006593 | 0.142 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.072891 | -4.547 |
| w11 | 31 | -0.038283 | 2.589 |
| w12 | 4 | 0.022034 | 0.774 |
| w13 | 0 | None | 0.0 |
| w14 | 27 | 0.025605 | -5.046 |
| w15 | 42 | 0.053296 | 53.582 |
| w16 | 26 | -0.011286 | 5.226 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.017968 | -4.533 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | 0.031659 | 18.56 |
| w23 | 26 | 0.114975 | 6.345 |
| w24 | 19 | -0.033712 | 9.409 |
| w25 | 31 | 0.064059 | 43.019 |
| w26 | 21 | 0.019624 | -1.241 |
| w27 | 26 | 0.018308 | -4.681 |
| w28 | 16 | -0.011353 | -13.998 |
| w29 | 29 | 0.030174 | -5.669 |
| w30 | 13 | 0.02411 | 1.987 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | -0.046302 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | 0.038468 | 0.0 |
| w5 | 31 | -0.008685 | 5.512 |
| w6 | 30 | 0.08316 | 46.553 |
| w7 | 2 | -0.049314 | -1.454 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.092817 | 13.809 |
| w11 | 24 | 0.068995 | 1.309 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | 0.039491 | -6.869 |
| w15 | 17 | -0.004214 | 13.95 |
| w16 | 33 | 0.059808 | 5.69 |
| w17 | 4 | -0.018037 | 10.021 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.032679 | 0.346 |
| w22 | 39 | -0.034854 | -10.181 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | 0.034845 | -6.535 |
| w26 | 5 | -0.020556 | -3.33 |
| w27 | 10 | 0.031707 | -5.216 |
| w28 | 17 | 0.03323 | -5.13 |
| w29 | 10 | -0.010195 | -9.543 |
| w30 | 10 | 0.033677 | -5.576 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | -0.01193 | -1.848 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.019642 | -13.403 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.000858 | -4.26 |
| w15 | 30 | 0.053719 | 194.559 |
| w16 | 23 | 0.043344 | 11.468 |
| w17 | 2 | -0.016626 | -1.131 |
| w18 | 5 | 0.037131 | -5.489 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.080351 | -10.114 |
| w23 | 19 | 0.166321 | 14.87 |
| w24 | 10 | -0.039433 | -7.939 |
| w25 | 3 | -0.054744 | -2.902 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.060863 | 21.917 |
| w28 | 21 | 0.044067 | 14.978 |
| w29 | 13 | -0.036159 | 2.286 |
| w30 | 15 | -0.019155 | -0.219 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 38 | -0.010675 | -11.229 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | -0.000246 | -0.335 |
| w14 | 3 | 0.032613 | -2.318 |
| w15 | 10 | 0.038992 | 3.486 |
| w16 | 26 | -0.025677 | 3.785 |
| w17 | 7 | 0.06135 | 3.292 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | -0.059093 | -7.626 |
| w23 | 8 | -0.016993 | -9.085 |
| w24 | 55 | -0.062953 | -15.824 |
| w25 | 24 | -0.046897 | 41.793 |
| w26 | 15 | -0.020514 | -5.249 |
| w27 | 4 | 0.016371 | 2.239 |
| w28 | 18 | 0.002322 | -6.734 |
| w29 | 35 | 0.029947 | -6.521 |
| w30 | 25 | 0.018424 | -7.293 |
| w31 | 4 | -0.043068 | -2.424 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked); w2 (the coin's 4h history is shorter than the plan's warm-up: 1320 bars asked, 1170 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 20 | 0.004063 | -5.892 |
| w4 | 28 | 0.09022 | 159.503 |
| w5 | 33 | 0.025385 | 20.725 |
| w6 | 27 | 0.029158 | 45.781 |
| w7 | 10 | 0.045057 | 10.663 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.013495 | -1.244 |
| w11 | 35 | -0.023638 | -10.532 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 36 | 0.013414 | 29.001 |
| w15 | 34 | 0.030197 | 9.107 |
| w16 | 31 | 0.023319 | 30.021 |
| w17 | 11 | -0.046261 | 1.301 |
| w18 | 29 | 0.014861 | 3.375 |
| w19 | 1 | -0.02112 | -0.277 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.007831 | 9.014 |
| w23 | 30 | 0.013057 | -5.254 |
| w24 | 19 | 0.038872 | 0.824 |
| w25 | 37 | 0.037319 | 33.023 |
| w26 | 8 | 0.068386 | 5.175 |
| w27 | 10 | -0.021713 | -3.617 |
| w28 | 9 | -0.01899 | -5.265 |
| w29 | 8 | 0.021486 | 4.995 |
| w30 | 13 | 0.039793 | -0.188 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.00416 | 0.0 |
| w14 | 40 | 0.133428 | 53.368 |
| w15 | 14 | 0.039685 | -4.373 |
| w16 | 34 | -0.023579 | 33.115 |
| w17 | 23 | -0.048375 | 7.505 |
| w18 | 13 | 0.024838 | -3.315 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.082061 | -0.35 |
| w23 | 4 | -0.018477 | -1.301 |
| w24 | 8 | 0.011204 | 18.855 |
| w25 | 30 | -0.0659 | -7.562 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.054393 | -1.09 |
| w28 | 15 | -0.010635 | 2.435 |
| w29 | 0 | None | 0.0 |
| w30 | 19 | -0.009814 | -3.381 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 21 | 0.060166 | -3.54 |
| w14 | 14 | 0.074715 | 10.332 |
| w15 | 17 | -0.011549 | -6.41 |
| w16 | 24 | -0.066866 | -17.306 |
| w17 | 7 | -0.019751 | -4.665 |
| w18 | 22 | -0.088049 | -11.162 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.030032 | 6.178 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.09962 | -3.466 |
| w25 | 23 | 0.058373 | 8.662 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.036385 | -2.9 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.026616 | -0.548 |
| w16 | 36 | -0.011483 | -13.529 |
| w17 | 4 | -0.070006 | 1.228 |
| w18 | 19 | -0.003169 | -12.358 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.082272 | 13.141 |
| w25 | 39 | -0.028099 | -4.684 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.053401 | 0.0 |
| w28 | 13 | -0.034467 | -0.86 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.028501 | -3.243 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 56 | -0.035868 | 6.188 |
| w17 | 11 | 0.01833 | 0.141 |
| w18 | 17 | 0.003275 | -9.913 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.032478 | 12.024 |
| w23 | 32 | -0.008618 | -11.283 |
| w24 | 38 | -0.06573 | -0.102 |
| w25 | 43 | -0.028125 | -10.145 |
| w26 | 3 | -0.081094 | -6.707 |
| w27 | 35 | 0.28678 | 116.684 |
| w28 | 35 | -0.054025 | -19.208 |
| w29 | 54 | -0.012827 | -15.271 |
| w30 | 11 | 0.038873 | -3.603 |
| w31 | 10 | 0.027798 | 0.447 |
| w32 | 39 | 0.017434 | -0.151 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | 0.028754 | -3.847 |
| w18 | 4 | -0.001447 | 1.289 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.010675 | 1.761 |
| w25 | 29 | -0.017896 | -2.509 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.016092 | 0.0 |
| w28 | 8 | 0.023481 | -2.939 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 14 | 0.036242 | 9.749 |
| w23 | 0 | -0.001458 | 0.0 |
| w24 | 6 | 0.080276 | 8.46 |
| w25 | 34 | 0.017373 | -2.6 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.049311 | -3.875 |
| w28 | 13 | 0.009574 | 2.231 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.041421 | 2.361 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.07503 | 30.427 |
| w25 | 33 | 0.051388 | -3.952 |
| w26 | 11 | 0.002262 | -1.753 |
| w27 | 4 | -0.036802 | 0.709 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.009649 | -5.055 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.016852 | 0.913 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 45 | -0.025598 | 5.549 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.04187 | 12.123 |
| w28 | 7 | 0.012258 | 2.393 |
| w29 | 5 | 0.000799 | -3.763 |
| w30 | 7 | -0.022119 | -2.173 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 13 | -0.049686 | 13.075 |
| w7 | 4 | 0.03741 | 0.157 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 21 | 0.006886 | 7.54 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.007064 | 0.49 |
| w14 | 40 | 0.028985 | 1.731 |
| w15 | 4 | -0.031883 | -12.059 |
| w16 | 44 | -0.000728 | 12.596 |
| w17 | 7 | -0.036899 | 6.753 |
| w18 | 10 | 0.084683 | 3.405 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.030803 | 7.255 |
| w27 | 18 | -0.001206 | -6.853 |
| w28 | 2 | 0.019255 | -0.112 |
| w29 | 0 | None | 0.0 |
| w30 | 25 | -0.001159 | 84.723 |
| w31 | 7 | 0.029961 | -2.767 |
| w32 | 22 | 0.070937 | 20.286 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 39 | 0.036828 | 33.691 |
| w7 | 6 | -0.006429 | -3.273 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 34 | 0.004864 | 9.596 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.007945 | -1.692 |
| w14 | 31 | -0.037545 | -4.506 |
| w15 | 54 | -0.005123 | -18.855 |
| w16 | 40 | -0.036714 | 17.432 |
| w17 | 5 | -0.023917 | -3.569 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.020215 | -5.966 |
| w23 | 4 | -0.034651 | -2.304 |
| w24 | 18 | -0.005056 | -2.772 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.11247 | -10.113 |
| w27 | 9 | 0.002981 | -0.089 |
| w28 | 24 | 0.079142 | 6.503 |
| w29 | 21 | 0.024622 | -1.209 |
| w30 | 9 | -0.10119 | -4.287 |
| w31 | 12 | 0.09206 | 17.607 |
| w32 | 2 | -0.055938 | 2.484 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.034308 | -6.779 |
| w18 | 30 | -0.00125 | 8.028 |
| w19 | 3 | -0.015236 | -3.629 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.062295 | -5.992 |
| w23 | 1 | -0.007112 | -2.263 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.013528 | -0.815 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.005623 | -0.565 |
| w28 | 8 | -0.033929 | -4.924 |
| w29 | 16 | -0.030977 | -18.915 |
| w30 | 9 | -0.001561 | -2.682 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | None | -0.042 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.031555 | -1.567 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.06266 | 7.064 |
| w25 | 31 | -0.02593 | 3.731 |
| w26 | 0 | None | 0.0 |
| w27 | 44 | -0.004898 | 8.346 |
| w28 | 18 | -0.062991 | -6.493 |
| w29 | 24 | -0.018552 | 15.585 |
| w30 | 9 | 0.020946 | -4.294 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 35 | 0.004182 | 17.069 |
| w23 | 29 | -0.003081 | 0.04 |
| w24 | 41 | -0.005828 | 56.642 |
| w25 | 23 | 0.042541 | -13.22 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.058483 | -1.935 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.033836 | 0.932 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.097891 | -14.35 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 38 | -0.013278 | -18.797 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.027978 | -4.147 |
| w25 | 31 | -0.006966 | -16.29 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.006282 | -3.409 |
| w28 | 3 | -0.009175 | -1.257 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.03652 | -12.393 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 12 | -0.022915 | -0.075 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.049545 | 4.932 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.020508 | -5.351 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.064078 | -4.661 |
| w25 | 31 | 0.0174 | -7.579 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.064674 | -0.003 |
| w28 | 12 | -0.024536 | 4.336 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.043387 | -0.439 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.099192 | -3.878 |
| w23 | 8 | -0.005981 | -0.661 |
| w24 | 7 | 0.005752 | 3.0 |
| w25 | 37 | -0.030578 | 22.68 |
| w26 | 9 | 0.067091 | -0.382 |
| w27 | 2 | -0.015347 | -1.246 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | 0.027385 | 33.258 |
| w16 | 45 | 0.246496 | 572.051 |
| w17 | 19 | 0.091286 | 11.648 |
| w18 | 3 | -0.019704 | -0.44 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.008346 | -1.383 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.029465 | -4.49 |
| w25 | 39 | 0.035441 | 30.925 |
| w26 | 17 | 0.01491 | 4.155 |
| w27 | 13 | 0.076236 | 26.667 |
| w28 | 16 | 0.046016 | 4.155 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.012246 | 2.333 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 18 | 0.011485 | -3.593 |
| w26 | 30 | 0.027874 | 10.81 |
| w27 | 8 | -0.048277 | -2.624 |
| w28 | 5 | -0.010624 | -3.644 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

