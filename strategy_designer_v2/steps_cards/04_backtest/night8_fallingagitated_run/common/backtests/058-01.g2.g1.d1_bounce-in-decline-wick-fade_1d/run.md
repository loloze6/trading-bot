# Backtest of 058-01.g2.g1.d1_bounce-in-decline-wick-fade_1d

- Plan: `../../../../../03_test_plan/night8_fallingagitated_run/plans/058-01.g2.g1.d1_bounce-in-decline-wick-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | -0.045879 | -0.686 |
| w2 | 2 | 0.043631 | 0.457 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | 0.148928 | 4.106 |
| w8 | 0 | None | 0.0 |
| w9 | 10 | 0.134502 | 8.88 |
| w10 | 2 | 0.202327 | 0.81 |
| w11 | 1 | None | -0.01 |
| w12 | 2 | 0.110094 | 1.089 |
| w13 | 5 | 0.100061 | 2.541 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | 0.116217 | 6.619 |
| w18 | 2 | 0.050165 | 0.539 |
| w19 | 1 | 0.131334 | 0.767 |
| w20 | 8 | 0.090338 | 8.004 |
| w21 | 5 | 0.016916 | 0.434 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.048728 | -3.013 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.051454 | -1.176 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.076295 | 1.961 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.06809 | 1.203 |
| w31 | 5 | 0.093146 | 2.066 |
| w32 | 2 | 0.01935 | 0.315 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | 0.087823 | 2.083 |
| w8 | 0 | None | 0.0 |
| w9 | 8 | 0.137368 | 11.012 |
| w10 | 0 | 0.12881 | 0.0 |
| w11 | 4 | -0.028988 | -0.66 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.134736 | 1.702 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | -0.009055 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.044814 | -1.595 |
| w18 | 0 | 0.015749 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.151489 | 10.185 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.048393 | -0.87 |
| w24 | 1 | -0.135216 | -2.985 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.085016 | -3.123 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.079217 | 3.298 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.041437 | -0.734 |
| w31 | 3 | -0.053783 | -0.673 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.071799 | 1.516 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 5 | -0.073586 | -2.652 |
| w17 | 7 | -0.004221 | -0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.110467 | 1.706 |
| w21 | 0 | 0.027157 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.040077 | -1.075 |
| w25 | 2 | -0.001528 | -0.354 |
| w26 | 1 | 0.062234 | -0.147 |
| w27 | 0 | 0.112248 | 0.0 |
| w28 | 3 | 0.018321 | 0.224 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.103753 | -1.908 |
| w31 | 3 | 0.089595 | 1.677 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.089865 | 2.678 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | -0.039481 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.019702 | -0.89 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.157404 | 11.04 |
| w21 | 2 | 0.006298 | 0.128 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.048479 | 0.016 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.008097 | -0.973 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.003875 | 0.013 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.087131 | 0.566 |
| w31 | 5 | 0.017328 | 0.057 |
| w32 | 6 | 0.120421 | 6.076 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 13 | 0.020369 | 2.768 |
| w10 | 1 | 0.320134 | 1.622 |
| w11 | 2 | 0.030154 | 0.329 |
| w12 | 3 | 0.046118 | 1.031 |
| w13 | 5 | -0.027092 | -0.898 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.026495 | -0.398 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.015497 | -0.327 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | 0.098065 | 0.0 |
| w20 | 7 | -0.002627 | -0.878 |
| w21 | 5 | 0.035644 | 1.171 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.076569 | 3.081 |
| w27 | 2 | -0.064699 | -1.9 |
| w28 | 13 | 0.018288 | 1.921 |
| w29 | 1 | 0.021772 | 0.014 |
| w30 | 5 | -0.036238 | -0.572 |
| w31 | 5 | -0.01078 | 0.277 |
| w32 | 1 | 0.015654 | 0.056 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.065391 | 0.347 |
| w19 | 3 | 0.099539 | 2.93 |
| w20 | 6 | 0.0783 | 6.988 |
| w21 | 6 | 0.038786 | 1.22 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.02884 | 0.512 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.01281 | 0.149 |
| w26 | 6 | 0.0012 | -0.784 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | -0.016846 | -0.084 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.057646 | -0.537 |
| w31 | 4 | 0.078995 | 1.844 |
| w32 | 6 | -0.028441 | -1.274 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | -0.080928 | 0.0 |
| w19 | 1 | 0.129496 | 1.1 |
| w20 | 4 | -0.023206 | -2.202 |
| w21 | 4 | 0.038333 | 0.781 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.069691 | 0.303 |
| w26 | 10 | 0.030625 | 1.826 |
| w27 | 3 | -0.04833 | -1.162 |
| w28 | 8 | -0.058552 | -2.351 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.149542 | -5.979 |
| w31 | 5 | 0.037604 | 0.388 |
| w32 | 1 | -0.040345 | -0.368 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.211821 | 12.051 |
| w21 | 1 | 0.01948 | 0.237 |
| w22 | 3 | -0.227318 | -2.528 |
| w23 | 5 | -0.169597 | -5.828 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.012765 | -0.823 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | -0.042218 | -2.083 |
| w29 | 1 | 0.002482 | -0.043 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.012156 | -0.146 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | -0.018749 | -0.331 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.037753 | -0.63 |
| w26 | 2 | -0.095539 | -1.67 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.023295 | -0.176 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.077982 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.047182 | 0.0 |
| w26 | 9 | -0.228596 | -11.396 |
| w27 | 0 | 0.070413 | 0.0 |
| w28 | 8 | -0.082944 | -4.064 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.0048 | 0.405 |
| w31 | 9 | -0.03427 | -1.509 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 7 | -0.002251 | -0.753 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | 0.059575 | 3.672 |
| w29 | 1 | 0.040983 | 0.167 |
| w30 | 8 | -0.094936 | -3.288 |
| w31 | 3 | -0.030476 | -0.097 |
| w32 | 0 | 0.058846 | 0.0 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | 0.126555 | 0.0 |
| w28 | 12 | -0.026509 | -1.063 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.043921 | -2.058 |
| w31 | 3 | -0.181486 | -3.9 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | 0.002892 | 0.901 |
| w31 | 4 | -0.06263 | -1.101 |
| w32 | 2 | -0.010181 | -0.347 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 3 | 0.145994 | 1.263 |
| w11 | 3 | 0.103435 | 4.458 |
| w12 | 6 | 0.061355 | 2.433 |
| w13 | 9 | 0.068048 | 1.542 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | 0.051212 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.082693 | 2.679 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.284457 | 15.721 |
| w21 | 3 | -0.124989 | -1.614 |
| w22 | 1 | 0.023462 | 0.16 |
| w23 | 4 | -0.249575 | -7.563 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.017283 | 0.631 |
| w26 | 2 | 0.007378 | -0.306 |
| w27 | 1 | -0.04257 | -2.631 |
| w28 | 11 | -0.033263 | -1.288 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | -0.101941 | -5.335 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 3 | 0.009172 | -0.105 |
| w12 | 2 | 0.057307 | 1.52 |
| w13 | 4 | 0.036068 | 0.456 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.077525 | -0.776 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.117284 | 4.343 |
| w20 | 6 | -0.053123 | -2.601 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.082713 | -1.413 |
| w25 | 6 | 0.013596 | 0.844 |
| w26 | 0 | 0.017314 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.130193 | -3.237 |
| w30 | 3 | 0.000654 | -0.476 |
| w31 | 4 | -0.060361 | -1.268 |
| w32 | 3 | 0.024559 | -0.093 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.044648 | -0.57 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.041343 | 1.0 |
| w26 | 8 | 0.019919 | 4.102 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.055854 | 1.956 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.116353 | -2.655 |
| w31 | 2 | -0.008308 | 0.917 |
| w32 | 2 | 0.075674 | 0.681 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.135998 | -1.445 |
| w26 | 4 | -0.0733 | -4.503 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | 0.049263 | 3.199 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.016761 | -0.155 |
| w31 | 7 | -0.088672 | -3.642 |
| w32 | 1 | -0.078193 | -1.109 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 3 | 0.087999 | 0.881 |
| w26 | 6 | 0.041638 | 1.087 |
| w27 | 1 | 0.134121 | 0.659 |
| w28 | 13 | -0.056788 | -3.74 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.071894 | 3.147 |
| w31 | 2 | 0.038129 | 0.468 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | 0.111624 | 0.747 |
| w28 | 3 | -0.0243 | -0.551 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.038637 | -0.358 |
| w31 | 3 | 0.035498 | 0.257 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.040283 | 0.118 |
| w26 | 5 | 0.065139 | 1.35 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.032212 | -1.039 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.064697 | -2.528 |
| w31 | 6 | 0.069874 | 1.533 |
| w32 | 5 | 0.036366 | 0.729 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.016717 | 0.769 |
| w27 | 0 | 0.12984 | 0.0 |
| w28 | 6 | -0.082444 | -2.338 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.001344 | 0.316 |
| w31 | 4 | -0.051785 | -1.129 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | -0.017988 | -0.506 |
| w21 | 0 | 0.006136 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.072678 | -1.912 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.026723 | 2.186 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.057313 | -0.604 |
| w31 | 4 | -0.009171 | -0.348 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 8 | -0.195328 | -8.687 |
| w31 | 4 | 0.035319 | 0.571 |
| w32 | 0 | None | 0.0 |

