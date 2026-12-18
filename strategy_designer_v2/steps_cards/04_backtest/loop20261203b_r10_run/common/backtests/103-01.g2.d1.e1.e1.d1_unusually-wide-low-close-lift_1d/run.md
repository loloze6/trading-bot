# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../../03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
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
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 8 | 0.048753 | 7.419 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | 0.076178 | 0.311 |
| w13 | 15 | -0.020837 | -9.999 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | 0.05711 | 9.103 |
| w19 | 7 | -0.048368 | -5.198 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.035213 | 9.526 |
| w23 | 5 | -0.1144 | -6.81 |
| w24 | 12 | 0.108908 | 25.926 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | -0.138758 | -18.132 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.247591 | 5.005 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.322681 | 0.0 |
| w2 | 0 | 0.136736 | 0.0 |
| w3 | 0 | -0.011891 | 0.0 |
| w4 | 5 | -0.127814 | -8.089 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.090769 | 2.823 |
| w8 | 11 | -0.05263 | -12.528 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.045465 | -5.378 |
| w14 | 9 | 0.131662 | 17.986 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | -0.007253 | 15.742 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.095736 | -15.017 |
| w22 | 12 | 0.180081 | 27.111 |
| w23 | 14 | 0.123375 | 51.174 |
| w24 | 12 | -0.013276 | -6.604 |
| w25 | 25 | 0.045152 | -4.147 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.012284 | 18.934 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.19515 | 27.34 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.042928 | -6.215 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.021896 | -3.265 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.045733 | 2.697 |
| w14 | 12 | 0.177627 | 27.633 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.109798 | 6.85 |
| w18 | 27 | -0.012659 | -1.65 |
| w19 | 4 | 0.020783 | -1.754 |
| w21 | 0 | -0.286969 | 0.0 |
| w22 | 0 | 0.036742 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.014536 | -1.66 |
| w25 | 17 | 0.08815 | 8.598 |
| w26 | 3 | 0.023235 | 4.711 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.009618 | 5.639 |
| w30 | 9 | 0.073772 | 6.776 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.069131 | 0.754 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | 0.019076 | 0.639 |
| w11 | 1 | -0.078399 | -2.04 |
| w12 | 10 | -0.151009 | -25.028 |
| w13 | 9 | -0.032225 | -3.005 |
| w14 | 12 | 0.116484 | 13.35 |
| w15 | 26 | 0.139173 | 31.737 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | -0.090059 | -17.983 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | 0.131715 | 17.174 |
| w23 | 16 | 0.304033 | 55.465 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.068187 | -15.849 |
| w27 | 13 | 0.084795 | 10.088 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.055453 | 0.03 |
| w30 | 16 | 0.060745 | 4.498 |
| w31 | 3 | 0.089204 | -3.773 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 12 | -0.052142 | 0.364 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | 0.142857 | 6.5 |
| w8 | 14 | 0.096799 | 4.727 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.058273 | -2.674 |
| w11 | 6 | -0.019663 | -2.016 |
| w12 | 10 | -0.04682 | -13.129 |
| w13 | 9 | 0.052226 | 17.515 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 22 | -0.215252 | -26.677 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.015854 | -0.014 |
| w24 | 10 | -0.011355 | 0.916 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.127999 | 22.828 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.017847 | 7.754 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | -0.075375 | -4.999 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 32 | 0.086868 | 20.322 |
| w23 | 18 | -0.135848 | -28.604 |
| w24 | 7 | 0.003797 | 18.135 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.184519 | 10.135 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.101698 | 7.231 |
| w30 | 3 | -0.009899 | 4.458 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.314988 | 21.364 |
| w16 | 3 | -0.117305 | -4.905 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.049551 | -3.804 |
| w19 | 37 | 0.091185 | -3.56 |
| w20 | 0 | None | 0.0 |
| w21 | 23 | 0.068701 | -4.464 |
| w22 | 39 | 0.045737 | -7.582 |
| w23 | 9 | 0.028974 | 2.361 |
| w24 | 12 | -0.029835 | 8.458 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.024974 | 4.113 |
| w30 | 17 | 0.081304 | -1.803 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | -0.093612 | -7.167 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | 0.303628 | 82.114 |
| w19 | 11 | -0.156207 | -16.57 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.12812 | -21.039 |
| w22 | 6 | -0.149273 | -8.505 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.047643 | 15.718 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.177363 | 35.905 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.088749 | 9.704 |
| w30 | 13 | 0.130709 | -0.959 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | -0.069624 | -21.281 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | 0.049156 | 3.494 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | 0.212091 | 5.66 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.046925 | 11.943 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.088891 | 14.914 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.15116 | 7.268 |
| w31 | 22 | -0.068737 | -1.697 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 12 | -0.194495 | -19.061 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 42 | 0.192346 | 16.566 |
| w23 | 11 | 0.029762 | -0.289 |
| w24 | 9 | 0.026498 | 8.673 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.067735 | 6.885 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.050274 | -0.114 |
| w30 | 19 | 0.043142 | -7.833 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 12 | 0.014635 | 1.769 |
| w24 | 2 | 0.139581 | 36.703 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.10572 | 19.513 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.004466 | -0.464 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.002419 | -5.69 |
| w27 | 16 | 0.048874 | 13.711 |
| w28 | 1 | -0.072387 | -5.155 |
| w29 | 19 | 0.039888 | 3.166 |
| w30 | 24 | 0.053879 | 9.62 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | -0.001117 | 11.613 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.065391 | 10.779 |
| w30 | 9 | -0.016756 | -9.712 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.139236 | 1.637 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | 0.125822 | 0.036 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | 0.126864 | -4.796 |
| w16 | 5 | -0.008159 | 8.935 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | 0.028692 | 3.372 |
| w19 | 37 | 0.011451 | -12.639 |
| w20 | 5 | 0.020244 | -7.937 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 26 | 0.250344 | 14.069 |
| w25 | 5 | 0.026607 | 0.509 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | 0.063221 | 8.117 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 1 | -0.019038 | -1.717 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | -0.083561 | -8.323 |
| w11 | 9 | 0.049599 | 15.302 |
| w12 | 9 | -0.116541 | -13.27 |
| w13 | 15 | 0.053757 | 8.822 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | -0.062057 | -8.72 |
| w19 | 16 | -0.199409 | -31.716 |
| w20 | 2 | 0.064869 | 3.296 |
| w21 | 4 | 0.027755 | 1.59 |
| w22 | 26 | 0.054065 | 18.695 |
| w23 | 41 | -0.092993 | -23.02 |
| w24 | 19 | 0.086222 | 9.334 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 22 | 0.074119 | 12.557 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.181607 | 3.781 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.09353 | 6.322 |
| w23 | 19 | 0.101409 | -9.122 |
| w24 | 17 | 0.193846 | 32.125 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.03507 | 13.264 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.038432 | 2.77 |
| w30 | 8 | -0.119394 | -3.983 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.089987 | 52.161 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.011298 | -20.218 |
| w22 | 38 | 0.098281 | 23.285 |
| w23 | 29 | -0.10776 | -19.341 |
| w24 | 19 | -0.001325 | 15.25 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.117425 | -11.683 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.07193 | 14.513 |
| w30 | 8 | 0.022143 | 5.093 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | 0.009045 | 9.087 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.041357 | 16.629 |
| w25 | 2 | 0.184792 | 3.162 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.115432 | 9.515 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.041585 | 0.609 |
| w30 | 8 | 0.013075 | -3.285 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | 0.096419 | 2.859 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.054476 | 21.124 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.09206 | -11.456 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 19 | 0.017877 | -3.797 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 25 | 0.024199 | -18.105 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.145166 | -12.145 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | 0.33843 | 42.883 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.056867 | 12.629 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.089422 | 14.075 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.081778 | -6.278 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.030565 | 0.113 |
| w23 | 20 | -0.101889 | -16.872 |
| w24 | 8 | 0.187532 | 24.442 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.082303 | 16.769 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.020002 | -13.722 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 10 | -0.261187 | -19.734 |
| w32 | 15 | -0.043881 | -7.938 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 15 | 0.012025 | -4.475 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.620212 | 41.84 |
| w22 | 21 | 0.039122 | 5.487 |
| w23 | 11 | -0.179466 | -22.316 |
| w24 | 15 | 0.027396 | -1.433 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.02908 | 12.457 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.020817 | -1.563 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.042615 | -2.436 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 26 | 0.002131 | 10.779 |
| w30 | 22 | 0.034126 | -3.474 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.033839 | -2.441 |

