# Backtest of 133-02.g2.g1_rising-crowd-burst-rise-continues_1d

- Plan: `../../../../../03_test_plan/n1217_tradesize_run/plans/133-02.g2.g1_rising-crowd-burst-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | -0.044969 | 5.026 |
| w2 | 8 | 0.089347 | 22.491 |
| w3 | 11 | 0.071849 | 91.138 |
| w4 | 17 | 0.106989 | -16.997 |
| w5 | 25 | 0.079738 | 119.638 |
| w6 | 14 | 0.017182 | 79.557 |
| w7 | 3 | -0.17514 | -22.109 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.132015 | -1.463 |
| w11 | 15 | 0.076176 | 27.237 |
| w12 | 1 | -0.022418 | -11.062 |
| w13 | 1 | -0.100525 | -12.713 |
| w14 | 7 | -0.11522 | 14.232 |
| w15 | 17 | -0.029361 | 52.75 |
| w16 | 16 | 0.091907 | 7.818 |
| w17 | 2 | 0.030584 | -7.942 |
| w18 | 6 | -0.114729 | -21.139 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.14334 | -15.52 |
| w23 | 11 | -0.003313 | -6.221 |
| w24 | 6 | 0.188242 | 8.97 |
| w25 | 5 | -0.022329 | 6.072 |
| w26 | 7 | -0.058056 | -8.023 |
| w27 | 5 | -0.005316 | 2.367 |
| w28 | 4 | -0.06144 | -3.589 |
| w29 | 10 | -0.028181 | 1.914 |
| w30 | 9 | 0.052229 | -12.324 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 7 | 0.08802 | -5.585 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | 0.021449 | 4.53 |
| w5 | 9 | -0.016793 | 63.865 |
| w6 | 13 | 0.273469 | 77.248 |
| w7 | 2 | -0.101997 | -4.078 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.052654 | 22.215 |
| w11 | 10 | -0.036787 | -8.431 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.091513 | -6.692 |
| w14 | 0 | None | 0.0 |
| w15 | 12 | 0.082473 | 6.668 |
| w16 | 13 | 0.038808 | -5.924 |
| w17 | 4 | 0.109781 | -17.972 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.059437 | -2.008 |
| w22 | 7 | -0.053395 | 3.862 |
| w23 | 0 | -0.123432 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.119416 | -2.053 |
| w26 | 1 | -0.009028 | -1.827 |
| w27 | 4 | -0.002246 | -2.515 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.080582 | -3.115 |
| w30 | 6 | -0.413945 | -23.618 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 6 | -0.139222 | -10.801 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.012697 | -7.176 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | 0.024113 | -0.815 |
| w15 | 12 | 0.094291 | 79.304 |
| w16 | 8 | -0.017475 | 79.411 |
| w17 | 0 | 0.060277 | 0.0 |
| w18 | 2 | -0.103808 | 2.359 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.049479 | 0.0 |
| w22 | 2 | -0.025011 | -2.761 |
| w23 | 11 | -0.076565 | -5.834 |
| w24 | 4 | -0.192031 | -7.072 |
| w25 | 1 | -0.231377 | -1.091 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.086526 | 14.454 |
| w28 | 5 | -0.139936 | -11.148 |
| w29 | 1 | -0.027111 | -1.601 |
| w30 | 6 | -0.063835 | -16.09 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | 0.037404 | -4.876 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.005158 | -0.333 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.104485 | 4.687 |
| w16 | 16 | 0.016736 | 19.304 |
| w17 | 2 | -0.094503 | -14.096 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.02518 | -9.589 |
| w23 | 3 | -0.078572 | -6.943 |
| w24 | 11 | -0.129785 | -13.187 |
| w25 | 11 | 0.068231 | 20.622 |
| w26 | 1 | -0.03687 | -7.705 |
| w27 | 4 | 0.149915 | 1.397 |
| w28 | 2 | 0.121846 | -1.163 |
| w29 | 7 | -0.072749 | 2.44 |
| w30 | 8 | -0.134162 | -13.089 |
| w31 | 1 | -0.104551 | -5.419 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 8 | 0.110558 | -0.624 |
| w3 | 7 | -0.027382 | -13.484 |
| w4 | 10 | 0.023222 | 91.054 |
| w5 | 17 | 0.013073 | 65.96 |
| w6 | 11 | 0.244517 | 28.303 |
| w7 | 7 | -0.115505 | -4.74 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | -0.089644 | -10.511 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.115929 | -16.186 |
| w14 | 7 | 0.110718 | 22.884 |
| w15 | 17 | 0.026459 | 30.376 |
| w16 | 14 | 0.062887 | 45.186 |
| w17 | 7 | -0.003178 | -7.192 |
| w18 | 13 | -0.031555 | -2.955 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.003878 | -12.776 |
| w23 | 6 | 0.11264 | -5.022 |
| w24 | 6 | 0.037258 | 6.959 |
| w25 | 8 | 0.113305 | 19.321 |
| w26 | 3 | 0.004368 | 1.355 |
| w27 | 4 | 0.013249 | -10.224 |
| w28 | 4 | 0.008881 | -1.747 |
| w29 | 4 | -0.123838 | 1.858 |
| w30 | 3 | -0.166952 | -7.989 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.142888 | 0.0 |
| w14 | 14 | -0.091472 | 6.02 |
| w15 | 7 | -0.037512 | -6.306 |
| w16 | 26 | 0.173044 | 72.463 |
| w17 | 10 | 0.076697 | 47.002 |
| w18 | 6 | -0.011529 | -9.87 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.012001 | -9.466 |
| w24 | 6 | 0.132388 | 47.985 |
| w25 | 10 | 0.099996 | 10.085 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.024077 | -0.598 |
| w28 | 4 | 0.025498 | 1.073 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.018329 | -25.242 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | 0.044517 | -16.038 |
| w14 | 4 | 0.079963 | 13.568 |
| w15 | 16 | -0.086157 | -11.07 |
| w16 | 12 | 0.090034 | 7.225 |
| w17 | 5 | 0.047154 | -13.664 |
| w18 | 9 | -0.031108 | 15.82 |
| w19 | 3 | -0.051269 | -8.522 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.140058 | -5.102 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.205674 | -0.813 |
| w25 | 6 | 0.023157 | 9.915 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 13 | 0.063628 | 50.777 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.085921 | -7.772 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.323945 | 8.061 |
| w25 | 5 | -0.04183 | 17.247 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.040999 | -7.329 |
| w28 | 1 | -0.187242 | -1.977 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 15 | 0.110208 | 83.788 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | 0.030444 | 4.336 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.057152 | -0.201 |
| w23 | 16 | 0.05373 | 8.234 |
| w24 | 17 | -0.052879 | 26.05 |
| w25 | 10 | 0.144821 | 30.839 |
| w26 | 5 | -0.238729 | -19.079 |
| w27 | 16 | 0.341447 | 133.151 |
| w28 | 10 | -0.131994 | -0.672 |
| w29 | 19 | -0.041617 | 31.27 |
| w30 | 5 | -0.078136 | -10.782 |
| w31 | 7 | -0.044702 | 3.712 |
| w32 | 10 | 0.109886 | 19.561 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | 0.167211 | -10.963 |
| w18 | 7 | 0.013986 | -1.05 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.228108 | -6.401 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.111218 | 6.098 |
| w25 | 13 | 0.053483 | 15.261 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.038482 | -4.084 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.027624 | -2.914 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.145409 | 32.029 |
| w25 | 6 | 0.030409 | 17.425 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.072042 | 0.082 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.064323 | 0.902 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.022967 | 0.811 |
| w25 | 19 | -0.057565 | 36.534 |
| w26 | 6 | -0.001736 | 1.14 |
| w27 | 5 | 0.055396 | -3.305 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.05966 | -7.976 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.010972 | 0.444 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 14 | -0.064686 | -3.389 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.08611 | 38.975 |
| w28 | 4 | -0.072301 | -8.859 |
| w29 | 3 | -0.075387 | -9.863 |
| w30 | 3 | -0.050574 | -9.275 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 5 | 0.194203 | 38.14 |
| w7 | 6 | 0.004068 | -8.953 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.083691 | 8.786 |
| w15 | 0 | None | 0.0 |
| w16 | 12 | 0.113601 | 29.851 |
| w17 | 2 | 0.034516 | -3.043 |
| w18 | 2 | 0.003071 | -8.072 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.139897 | 2.225 |
| w27 | 5 | 0.068126 | 42.026 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | 0.055152 | 173.148 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.045932 | 26.187 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 9 | 0.051014 | 56.78 |
| w7 | 6 | -0.102386 | -17.362 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | 0.123679 | -1.198 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 20 | -0.097715 | 17.911 |
| w15 | 18 | -0.114432 | 12.381 |
| w16 | 11 | 0.037772 | 18.205 |
| w17 | 2 | 0.053538 | -14.652 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.023926 | 1.035 |
| w23 | 3 | -0.119137 | -1.645 |
| w24 | 1 | -0.129329 | -0.385 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.028084 | -8.424 |
| w27 | 5 | -0.029008 | -5.17 |
| w28 | 14 | 0.072522 | 18.577 |
| w29 | 10 | 0.086374 | 19.642 |
| w30 | 3 | 0.070937 | 7.004 |
| w31 | 6 | 0.150369 | 12.082 |
| w32 | 3 | 0.137465 | 14.664 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.444745 | -9.087 |
| w18 | 6 | -0.134492 | -13.007 |
| w19 | 2 | 0.117407 | -2.098 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.128889 | 1.39 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.017409 | -6.47 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.058389 | 0.732 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.120389 | -5.003 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.005852 | 0.67 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.064846 | -6.138 |
| w25 | 7 | -0.033394 | 7.904 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.057726 | 41.332 |
| w28 | 2 | -0.032397 | -8.771 |
| w29 | 8 | -0.099306 | -15.019 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.001543 | 30.03 |
| w23 | 9 | 0.025354 | -19.682 |
| w24 | 12 | 0.223866 | 195.778 |
| w25 | 8 | -0.027241 | -8.643 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.000933 | -5.39 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.027834 | -11.13 |
| w30 | 2 | 0.000105 | -0.102 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.064171 | -9.328 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | -0.07364 | -1.4 |
| w23 | 3 | -0.079624 | -10.148 |
| w24 | 3 | 0.037476 | 6.027 |
| w25 | 12 | -0.06938 | -10.556 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.134627 | -5.637 |
| w28 | 2 | -0.151007 | -4.492 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.073385 | -5.08 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 4 | -0.042716 | 6.228 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.037761 | 0.356 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.041189 | 7.441 |
| w25 | 7 | -0.275083 | -14.812 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.021214 | -1.052 |
| w23 | 0 | -0.039796 | 0.0 |
| w24 | 4 | -0.121344 | -1.76 |
| w25 | 14 | 0.154138 | 36.091 |
| w26 | 3 | -0.076723 | -0.096 |
| w27 | 0 | None | 0.0 |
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
| w15 | 2 | 0.01828 | 0.097 |
| w16 | 17 | 0.057249 | 194.833 |
| w17 | 7 | 0.103804 | 9.911 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.073728 | -3.581 |
| w22 | 4 | 0.099237 | 0.39 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.105913 | 6.376 |
| w25 | 10 | 0.101067 | 52.655 |
| w26 | 6 | -0.018235 | -0.111 |
| w27 | 5 | -0.09024 | 2.096 |
| w28 | 3 | 0.033253 | 0.413 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.013283 | -14.203 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 3 | 0.10722 | 24.47 |
| w26 | 8 | 0.059151 | 20.301 |
| w27 | 3 | -0.120975 | -4.582 |
| w28 | 1 | -0.127317 | -9.753 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

