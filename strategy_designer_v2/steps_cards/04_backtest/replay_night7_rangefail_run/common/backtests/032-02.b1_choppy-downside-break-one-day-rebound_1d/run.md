# Backtest of 032-02.b1_choppy-downside-break-one-day-rebound_1d

- Plan: `../../../../../03_test_plan/replay_night7_rangefail_run/plans/032-02.b1_choppy-downside-break-one-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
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
| w7 | 1 | 0.159761 | 0.807 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | -0.09874 | -0.839 |
| w13 | 4 | 0.255438 | 10.685 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.213145 | 4.228 |
| w18 | 0 | 0.181686 | 0.0 |
| w19 | 1 | -0.006255 | -0.163 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.10104 | -1.894 |
| w24 | 1 | 0.09751 | 0.618 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.001512 | -0.188 |
| w27 | 0 | -0.002471 | 0.0 |
| w28 | 1 | 0.031521 | 0.276 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.056002 | 0.342 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.094872 | 0.0 |
| w2 | 1 | 0.094498 | 0.61 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | 0.00872 | 0.198 |
| w8 | 2 | 0.113494 | 0.738 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 2 | -0.040508 | -0.344 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.33996 | 7.605 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.096654 | 1.542 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.022638 | -0.148 |
| w18 | 1 | -0.047333 | -0.595 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.053688 | -1.178 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.035557 | 0.49 |
| w26 | 1 | 0.082847 | 0.384 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.068086 | 0.261 |
| w29 | 1 | 0.038238 | 0.285 |
| w30 | 1 | -0.099137 | -0.508 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 1 | 0.108745 | 0.535 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | 0.094847 | 0.322 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.268096 | 9.971 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.319003 | 3.417 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.025607 | 0.255 |
| w18 | 2 | -0.000122 | -0.559 |
| w19 | 0 | 0.01842 | 0.0 |
| w21 | 0 | -0.073549 | 0.0 |
| w22 | 0 | 0.019295 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | 0.043222 | 0.0 |
| w25 | 0 | -0.307497 | 0.0 |
| w26 | 1 | 0.090563 | 0.429 |
| w27 | 1 | 0.016162 | 0.37 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.033845 | 0.168 |
| w30 | 1 | 0.020424 | 0.284 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | 0.077548 | 2.032 |
| w13 | 2 | 0.258528 | 5.488 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.130725 | 2.09 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | -0.014075 | 0.0 |
| w18 | 1 | -0.044262 | -1.114 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.055525 | 0.222 |
| w23 | 0 | 0.139609 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.027246 | 0.793 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.036546 | -0.589 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.014069 | 0.0 |
| w31 | 2 | 0.302523 | 2.945 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | 0.027993 | 0.296 |
| w8 | 1 | 0.203703 | 0.391 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | 0.009321 | 0.129 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.310162 | 7.977 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | 0.065104 | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | -0.131959 | -2.938 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.053364 | -1.159 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.158578 | -5.461 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | 0.01986 | 0.0 |
| w29 | 0 | -0.084234 | 0.0 |
| w30 | 1 | 0.108684 | 1.545 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 1 | 0.27884 | 7.447 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.047441 | 0.306 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | 0.074733 | 0.0 |
| w18 | 1 | 0.033328 | 0.109 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.043313 | 0.0 |
| w23 | 2 | -0.128176 | -4.593 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.113145 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.023743 | 0.081 |
| w29 | 0 | -0.016461 | 0.0 |
| w30 | 1 | -0.063324 | -1.414 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | 0.190234 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.032169 | 0.032 |
| w18 | 0 | -0.004359 | 0.0 |
| w19 | 1 | 0.087362 | 0.585 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.439985 | 4.095 |
| w22 | 1 | -0.002375 | 0.029 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.246363 | -2.867 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.023502 | 0.146 |
| w29 | 0 | -0.050715 | 0.0 |
| w30 | 1 | 0.012585 | -0.285 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.009751 | -0.215 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.003888 | -0.046 |
| w18 | 0 | 0.060678 | 0.0 |
| w19 | 3 | -0.180142 | -2.72 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.366081 | 3.808 |
| w22 | 1 | -0.1246 | -0.692 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.128867 | 0.596 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.052134 | 0.597 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.116708 | -1.235 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.069514 | -0.242 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | 0.066384 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.046258 | 0.005 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.066178 | -0.886 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.091473 | 0.464 |
| w26 | 1 | 0.007347 | 0.005 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.097334 | 0.475 |
| w31 | 1 | 0.113077 | 1.916 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 2 | -0.107565 | -2.116 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.015855 | 0.219 |
| w23 | 1 | -0.024504 | -0.191 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.155451 | 0.0 |
| w26 | 0 | -0.099234 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.020783 | 0.036 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.066035 | -2.515 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | 0.009914 | -0.152 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | -0.072275 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.05932 | 0.704 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.076915 | 1.421 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.026515 | -0.794 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.037229 | 0.153 |
| w29 | 0 | 0.075665 | 0.0 |
| w30 | 1 | -0.054792 | -0.714 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.09519 | 0.723 |
| w29 | 0 | 0.095816 | 0.0 |
| w30 | 2 | -0.039418 | -1.502 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | 0.116354 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 2 | 0.11974 | 1.123 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.086889 | 1.129 |
| w14 | 0 | -0.049074 | 0.0 |
| w15 | 1 | 0.199059 | 2.304 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.053871 | 0.24 |
| w18 | 0 | 0.13587 | 0.0 |
| w19 | 5 | -0.136367 | -2.05 |
| w20 | 1 | 0.038155 | 0.04 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.002776 | -0.097 |
| w26 | 1 | -0.099977 | -0.377 |
| w27 | 0 | -0.04744 | 0.0 |
| w28 | 1 | 0.083118 | 0.99 |
| w29 | 0 | -0.000418 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.154384 | 2.356 |
| w32 | 0 | 0.096832 | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | 0.018822 | 0.014 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | 0.000335 | 0.0 |
| w11 | 1 | -0.015228 | 0.352 |
| w12 | 1 | -0.006875 | 0.367 |
| w13 | 3 | 0.202184 | 5.644 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.490087 | 10.971 |
| w18 | 1 | 0.130773 | 0.005 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.225678 | -4.111 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.14296 | 0.879 |
| w23 | 3 | 0.199343 | 4.131 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.466891 | 24.546 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.028957 | -0.127 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.151326 | 3.293 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.181025 | 3.019 |
| w32 | 2 | 0.187858 | 1.922 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 2 | 0.056286 | 0.396 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.091795 | 0.0 |
| w23 | 4 | 0.126531 | 4.14 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.179822 | -2.341 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.106385 | 0.299 |
| w29 | 0 | 0.038277 | 0.0 |
| w30 | 1 | -0.314429 | -3.425 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.112265 | 1.095 |
| w22 | 0 | -0.001839 | 0.0 |
| w23 | 1 | -0.026503 | 0.061 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.12263 | 0.8 |
| w26 | 0 | 0.023115 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.025674 | -0.383 |
| w29 | 0 | -0.071213 | 0.0 |
| w30 | 1 | 0.038508 | 0.254 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.201785 | -2.813 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.017588 | 0.096 |
| w28 | 1 | 0.077952 | 0.575 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.06478 | -2.61 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.008966 | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.069837 | -0.643 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.039794 | 0.19 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.117627 | -1.651 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.120501 | 1.298 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 1 | -0.074074 | -2.325 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.197925 | 0.0 |
| w23 | 1 | 0.015431 | 0.001 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.03667 | -0.584 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.080246 | -0.992 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | 0.044581 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.050922 | 0.514 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.080512 | 0.533 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | 0.032402 | 0.0 |
| w32 | 2 | -0.064339 | -1.049 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | 0.080379 | 0.0 |
| w18 | 0 | -0.057113 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | 0.075014 | 0.0 |
| w22 | 1 | -0.028353 | -0.038 |
| w23 | 1 | 0.036061 | 1.126 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.00338 | 0.427 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.001613 | -0.273 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.084277 | -1.205 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | -0.037167 | 0.0 |
| w28 | 1 | -0.004063 | 0.148 |
| w29 | 0 | 0.000621 | 0.0 |
| w30 | 2 | 0.025094 | 0.377 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

