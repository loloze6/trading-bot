# Backtest of 074-01.g1_falling-agitated-wide-up-fade_1d

- Plan: `../../../../../03_test_plan/night9_chopdeep_run/plans/074-01.g1_falling-agitated-wide-up-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.035099 | 0.968 |
| w2 | 1 | 0.009835 | 0.045 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | -0.009746 | -0.558 |
| w8 | 0 | None | 0.0 |
| w9 | 7 | 0.188164 | 18.227 |
| w10 | 3 | 0.066918 | 1.679 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | -0.203102 | -7.861 |
| w13 | 8 | 0.107838 | 7.155 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.095518 | 7.777 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | 0.107533 | 13.297 |
| w21 | 8 | 0.090263 | 7.025 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.057306 | -5.546 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.094456 | 4.488 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.074837 | 4.282 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.001189 | 0.658 |
| w31 | 10 | 0.110243 | 12.799 |
| w32 | 4 | -0.091355 | -6.15 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | 0.000373 | 0.119 |
| w8 | 0 | None | 0.0 |
| w9 | 10 | 0.026263 | 4.062 |
| w10 | 3 | -0.028689 | -2.718 |
| w11 | 2 | 0.048648 | 1.979 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.106182 | 5.534 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.059275 | 1.906 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | 0.178088 | 17.63 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.034792 | 1.957 |
| w24 | 2 | -0.077454 | -4.554 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.05726 | 5.523 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.052953 | 3.678 |
| w29 | 1 | 0.031273 | 0.825 |
| w30 | 4 | 0.05072 | 2.024 |
| w31 | 3 | 0.046924 | 2.613 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 3 | 0.066612 | 3.352 |
| w13 | 6 | 0.164421 | 14.525 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 5 | -0.168469 | -20.228 |
| w17 | 3 | 0.08943 | 4.216 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.111109 | 3.985 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.013245 | 0.071 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.039524 | 0.641 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.108576 | 6.029 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.038194 | 2.63 |
| w31 | 4 | 0.100479 | 5.441 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 7 | 0.115174 | 6.54 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.028221 | 0.543 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.051434 | 5.175 |
| w21 | 4 | -0.036499 | -1.978 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.071615 | 3.833 |
| w24 | 5 | -0.047943 | -5.163 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.029461 | -4.375 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.004555 | -0.409 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.201517 | 11.276 |
| w31 | 2 | 0.067169 | 1.656 |
| w32 | 9 | -0.050979 | -2.366 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 18 | 0.116746 | 22.373 |
| w10 | 3 | 0.12573 | 3.105 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | 0.065362 | 1.55 |
| w13 | 6 | 0.077001 | 3.499 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.132919 | 3.071 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.027352 | -1.177 |
| w20 | 12 | 0.03017 | 5.026 |
| w21 | 4 | 0.034573 | 1.782 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.073862 | 4.796 |
| w27 | 6 | 0.051438 | 1.205 |
| w28 | 9 | 0.257032 | 32.576 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.046891 | -1.94 |
| w31 | 7 | 0.090397 | 8.572 |
| w32 | 4 | -0.094988 | -7.038 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.096655 | 10.417 |
| w21 | 1 | 0.075544 | 2.969 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.057514 | -2.651 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.19233 | -8.382 |
| w26 | 9 | 0.091357 | 7.524 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.045207 | 6.29 |
| w29 | 1 | 0.081594 | 1.78 |
| w30 | 6 | -0.023263 | 0.014 |
| w31 | 9 | 0.152396 | 13.058 |
| w32 | 6 | -0.181462 | -16.692 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.070005 | -6.28 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.02994 | -2.471 |
| w21 | 1 | 0.068222 | 2.385 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | None | -0.14 |
| w26 | 10 | 0.041752 | 5.281 |
| w27 | 6 | -0.037693 | -8.517 |
| w28 | 10 | 0.105608 | 8.482 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.078196 | -6.844 |
| w31 | 1 | -0.006395 | -0.449 |
| w32 | 2 | 0.005597 | -0.077 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.272517 | 16.047 |
| w21 | 1 | 0.05556 | 1.224 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.091605 | 6.025 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.181491 | -3.104 |
| w26 | 6 | 0.022253 | 0.595 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | 0.101843 | 10.48 |
| w29 | 1 | -0.054133 | -3.258 |
| w30 | 1 | 0.029002 | 1.35 |
| w31 | 5 | 0.103949 | 6.117 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | -0.014688 | -0.263 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.035685 | -3.005 |
| w26 | 1 | -0.07441 | -1.936 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.074786 | 3.393 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.04287 | -1.393 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.045217 | 0.859 |
| w26 | 11 | -0.131754 | -13.479 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | 0.19362 | 18.091 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.046515 | -2.95 |
| w31 | 6 | -0.015466 | -2.092 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 10 | 0.030813 | 2.826 |
| w27 | 1 | 0.053125 | 1.23 |
| w28 | 12 | 0.153244 | 20.341 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.0445 | 1.838 |
| w31 | 5 | 0.046823 | 3.284 |
| w32 | 3 | 0.092543 | 3.82 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.170429 | 20.75 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.429545 | -30.379 |
| w31 | 6 | 0.076251 | 5.64 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 8 | -0.046232 | -1.734 |
| w31 | 5 | 0.063282 | 4.67 |
| w32 | 2 | -0.04554 | -1.845 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | 0.046663 | 0.498 |
| w11 | 1 | 0.109154 | 4.418 |
| w12 | 7 | 0.155656 | 12.487 |
| w13 | 12 | 0.072661 | -2.737 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | -0.040465 | -2.104 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.069573 | -2.545 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.244539 | 18.241 |
| w21 | 4 | -0.103339 | -5.238 |
| w22 | 1 | 0.139423 | 3.078 |
| w23 | 4 | -0.099717 | -6.821 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.078759 | -9.867 |
| w26 | 3 | -0.110537 | -8.49 |
| w27 | 3 | -0.039526 | -6.71 |
| w28 | 8 | 0.04313 | 2.655 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | -0.110468 | -12.774 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.031772 | 0.214 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.026851 | 0.894 |
| w20 | 4 | -0.072494 | -5.679 |
| w21 | 1 | 0.018145 | 0.253 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.089725 | -6.171 |
| w25 | 8 | 0.01409 | 0.365 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.256566 | -16.547 |
| w30 | 1 | -0.009284 | -0.831 |
| w31 | 4 | -0.001571 | -0.415 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.024161 | -0.577 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.102824 | 2.231 |
| w26 | 13 | 0.065041 | 4.63 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.148136 | 15.366 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.063748 | -3.152 |
| w31 | 3 | 0.042853 | 2.088 |
| w32 | 3 | -0.016304 | -2.093 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.01764 | -5.404 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.176259 | 17.982 |
| w29 | 3 | 0.042698 | 0.795 |
| w30 | 6 | 0.094941 | 9.079 |
| w31 | 7 | 0.111368 | 8.2 |
| w32 | 2 | -0.231926 | -20.97 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 2 | -0.066319 | -3.101 |
| w26 | 5 | 0.016482 | -0.088 |
| w27 | 1 | 0.035617 | 0.915 |
| w28 | 7 | 0.181945 | 18.186 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.043678 | 3.343 |
| w31 | 5 | 0.055762 | 2.356 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.131162 | 6.052 |
| w28 | 4 | 0.17539 | 8.655 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.006378 | 0.306 |
| w31 | 5 | 0.054152 | 3.989 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.022709 | -4.282 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.070206 | 5.188 |
| w27 | 1 | 0.022859 | 0.366 |
| w28 | 5 | 0.124614 | 7.89 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.564713 | -44.087 |
| w31 | 8 | 0.019543 | 2.27 |
| w32 | 2 | -0.094856 | -3.325 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.041498 | 3.5 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.08337 | 5.967 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.030714 | -1.974 |
| w31 | 4 | 0.150869 | 8.471 |
| w32 | 1 | 0.157215 | 7.29 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.04489 | 3.274 |
| w21 | 1 | 0.006136 | 0.033 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.078251 | -8.522 |
| w27 | 1 | 0.012317 | -0.341 |
| w28 | 13 | 0.179301 | 24.178 |
| w29 | 1 | -0.004611 | -0.296 |
| w30 | 3 | 0.009399 | 0.923 |
| w31 | 5 | 0.205997 | 15.238 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 5 | -0.135535 | -7.595 |
| w31 | 2 | 0.054951 | 2.017 |
| w32 | 0 | None | 0.0 |

