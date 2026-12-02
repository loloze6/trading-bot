# Backtest of 033-03.b2_rising-market-range-top-continuation_1d

- Plan: `../../../../../03_test_plan/replay_night7_rangefail_run/plans/033-03.b2_rising-market-range-top-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 68 | -0.098695 | -10.282 |
| w2 | 56 | 0.111488 | 65.46 |
| w3 | 64 | -0.077597 | 46.568 |
| w4 | 44 | 0.009759 | -18.727 |
| w5 | 57 | 0.044803 | 76.547 |
| w6 | 49 | 0.077738 | 90.971 |
| w7 | 18 | 0.0973 | -3.954 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.045589 | -3.88 |
| w11 | 66 | 0.063548 | 37.347 |
| w12 | 14 | 0.133472 | -3.745 |
| w13 | 3 | 0.026722 | -5.322 |
| w14 | 59 | -0.034875 | 2.395 |
| w15 | 57 | 0.128643 | 90.385 |
| w16 | 63 | -0.021997 | 7.482 |
| w17 | 7 | 0.082911 | 5.734 |
| w18 | 25 | 0.0046 | -1.645 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 43 | -0.07845 | -13.422 |
| w23 | 54 | -0.003366 | 13.328 |
| w24 | 26 | -0.155454 | 7.556 |
| w25 | 53 | 0.022518 | 26.455 |
| w26 | 41 | 0.011044 | 5.157 |
| w27 | 27 | 0.054885 | 15.271 |
| w28 | 34 | -0.095604 | -17.39 |
| w29 | 62 | 0.000978 | -12.334 |
| w30 | 31 | -0.027355 | -8.129 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.088008 | 0.0 |
| w2 | 39 | 0.093481 | 25.229 |
| w3 | 0 | None | 0.0 |
| w4 | 10 | -0.005009 | 4.901 |
| w5 | 63 | -0.022276 | 57.199 |
| w6 | 61 | 0.035641 | 37.571 |
| w7 | 43 | -0.015701 | 1.158 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 19 | 0.024066 | 8.631 |
| w11 | 55 | 0.080903 | 22.479 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.050637 | -7.047 |
| w14 | 10 | -0.101851 | -5.989 |
| w15 | 25 | 0.031766 | 5.712 |
| w16 | 62 | -0.024631 | 3.863 |
| w17 | 14 | 0.092131 | -1.611 |
| w18 | 9 | 0.081984 | 8.126 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | 0.017006 | 0.058 |
| w22 | 50 | 0.065452 | 13.468 |
| w23 | 11 | 0.030208 | 4.586 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | -0.124391 | -28.43 |
| w26 | 26 | -0.053245 | -0.697 |
| w27 | 15 | 0.016808 | 3.627 |
| w28 | 41 | -0.094228 | -20.881 |
| w29 | 14 | -0.05628 | -4.609 |
| w30 | 27 | -0.152571 | -33.094 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 20 | -0.045222 | 0.69 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.138733 | 13.665 |
| w14 | 10 | -0.007344 | -1.758 |
| w15 | 55 | 0.159245 | 73.556 |
| w16 | 37 | 0.033844 | 20.924 |
| w17 | 24 | -0.065708 | -10.659 |
| w18 | 22 | 0.040599 | 2.106 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.074526 | 0.0 |
| w22 | 12 | -0.024994 | -8.16 |
| w23 | 61 | -0.025857 | -40.75 |
| w24 | 26 | -0.09625 | -8.617 |
| w25 | 12 | -0.053486 | -6.188 |
| w26 | 2 | -0.002741 | -0.047 |
| w27 | 18 | 0.159496 | 26.573 |
| w28 | 50 | -0.115444 | -15.62 |
| w29 | 32 | -0.152332 | -25.601 |
| w30 | 28 | -0.048912 | -14.819 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 4 | 0.044368 | 1.297 |
| w11 | 60 | 0.003935 | 7.014 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | 0.066525 | 19.547 |
| w14 | 9 | -0.014046 | -6.086 |
| w15 | 17 | 0.010762 | 7.466 |
| w16 | 61 | 0.067641 | 38.166 |
| w17 | 11 | 0.014412 | -3.236 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 34 | -0.004752 | -14.266 |
| w23 | 26 | 0.016423 | -6.73 |
| w24 | 69 | -0.133937 | -34.426 |
| w25 | 47 | 0.084322 | 43.188 |
| w26 | 30 | -0.002223 | 0.928 |
| w27 | 12 | 0.096598 | 11.207 |
| w28 | 17 | -0.089829 | 1.345 |
| w29 | 38 | -0.153074 | -9.637 |
| w30 | 39 | -0.100751 | -22.889 |
| w31 | 18 | 0.01156 | 0.189 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 22 | 0.156078 | 128.439 |
| w5 | 42 | 0.155862 | 127.932 |
| w6 | 57 | 0.027516 | 46.327 |
| w7 | 31 | 0.123389 | 43.357 |
| w8 | 1 | 0.055958 | -0.195 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.01011 | -4.896 |
| w11 | 52 | 0.1378 | 31.343 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | 0.133644 | 7.898 |
| w14 | 62 | -0.014141 | 20.037 |
| w15 | 65 | -0.014801 | -4.771 |
| w16 | 53 | -0.052438 | 41.316 |
| w17 | 36 | -0.0039 | 10.364 |
| w18 | 73 | -0.087803 | -11.251 |
| w19 | 5 | 0.096722 | 14.912 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 42 | -0.088853 | -12.095 |
| w23 | 59 | -0.091641 | -3.089 |
| w24 | 19 | -0.157528 | 1.113 |
| w25 | 65 | 0.033304 | -8.825 |
| w26 | 37 | 0.037566 | -15.299 |
| w27 | 18 | -0.018573 | -2.973 |
| w28 | 20 | -0.140594 | -7.391 |
| w29 | 15 | -0.10322 | 3.399 |
| w30 | 45 | -0.105625 | -10.339 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.050323 | 6.255 |
| w14 | 53 | 0.040988 | 56.154 |
| w15 | 41 | -0.068079 | 0.38 |
| w16 | 56 | 0.045094 | 64.693 |
| w17 | 53 | 0.028726 | 29.523 |
| w18 | 45 | -0.123648 | -19.347 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.088618 | -14.373 |
| w23 | 24 | -0.032238 | -14.122 |
| w24 | 19 | 0.102875 | 42.65 |
| w25 | 60 | 0.082191 | 18.943 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.067824 | 7.599 |
| w28 | 30 | -0.000704 | -10.47 |
| w29 | 3 | 0.029905 | 0.646 |
| w30 | 22 | -0.103062 | -19.604 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 61 | -0.025764 | -5.357 |
| w16 | 60 | 0.009358 | 29.086 |
| w17 | 11 | -0.028416 | -7.041 |
| w18 | 48 | -0.06194 | 10.161 |
| w19 | 10 | 0.02609 | 1.79 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.076967 | -0.597 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.186714 | -7.612 |
| w25 | 61 | 0.042289 | 20.022 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.053691 | 5.734 |
| w28 | 13 | -0.143316 | -7.159 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.089962 | -18.531 |
| w18 | 46 | -0.139485 | -23.982 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.103093 | 24.17 |
| w25 | 50 | 0.119544 | 17.499 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | -0.01531 | -2.486 |
| w28 | 27 | 0.036112 | 10.946 |
| w29 | 5 | -0.03854 | -3.534 |
| w30 | 18 | -0.112291 | 2.327 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 36 | -0.066753 | -21.609 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | 0.18357 | -0.675 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | 0.010813 | 14.033 |
| w23 | 71 | 0.0238 | -4.655 |
| w24 | 66 | -0.144349 | 3.972 |
| w25 | 47 | 0.128761 | 40.505 |
| w26 | 25 | -0.006658 | -17.461 |
| w27 | 66 | 0.083766 | 79.179 |
| w28 | 62 | -0.277302 | -37.332 |
| w29 | 68 | -0.029628 | 11.398 |
| w30 | 40 | -0.028609 | -7.376 |
| w31 | 15 | -0.013105 | 1.916 |
| w32 | 64 | 0.061169 | 0.544 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.036362 | -16.657 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.065588 | 18.589 |
| w25 | 61 | 0.106769 | 18.104 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.039254 | -0.206 |
| w28 | 11 | -0.105205 | -8.597 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | 0.046378 | 5.766 |
| w24 | 11 | 0.158757 | 42.785 |
| w25 | 68 | 0.100774 | 31.183 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.040363 | 7.929 |
| w28 | 23 | -0.041045 | -1.164 |
| w29 | 1 | -0.05855 | -1.594 |
| w30 | 28 | 0.182154 | 27.41 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 17 | 0.063926 | 27.87 |
| w25 | 62 | 0.02633 | 12.532 |
| w26 | 25 | 0.071437 | 15.583 |
| w27 | 10 | 0.083651 | 4.088 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.098439 | -15.885 |
| w31 | 0 | None | 0.0 |
| w32 | 40 | 0.035168 | -14.424 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 43 | -0.118779 | -18.309 |
| w28 | 35 | -0.045475 | -7.021 |
| w29 | 26 | -0.094107 | -7.734 |
| w30 | 19 | -0.027446 | -11.493 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 18 | 0.105723 | 20.417 |
| w12 | 0 | None | 0.0 |
| w13 | 18 | 0.062644 | 17.089 |
| w14 | 52 | -0.090217 | 3.251 |
| w15 | 17 | 0.0426 | -10.522 |
| w16 | 47 | -0.006733 | -9.008 |
| w17 | 12 | 0.051299 | -8.434 |
| w18 | 19 | -0.015491 | -20.709 |
| w19 | 10 | 0.110629 | 7.61 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.144962 | -1.882 |
| w25 | 5 | 0.052324 | -17.022 |
| w26 | 11 | 0.066307 | 7.946 |
| w27 | 39 | -0.023749 | 11.565 |
| w28 | 12 | 0.014214 | 4.138 |
| w29 | 1 | 0.112595 | -3.107 |
| w30 | 49 | 0.117306 | 171.633 |
| w31 | 18 | 0.065301 | 11.607 |
| w32 | 35 | 0.068076 | 35.8 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 52 | -0.046157 | -1.636 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | 0.0881 | 20.04 |
| w14 | 51 | -0.090229 | 4.964 |
| w15 | 64 | -0.075918 | 9.119 |
| w16 | 64 | -0.014191 | 14.007 |
| w17 | 18 | 0.092675 | 12.957 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.070935 | 3.389 |
| w20 | 2 | 0.098493 | -1.861 |
| w21 | 0 | None | 0.0 |
| w22 | 36 | -0.048056 | -14.418 |
| w23 | 19 | -0.060132 | -1.861 |
| w24 | 34 | -0.17536 | -24.409 |
| w25 | 3 | 0.134518 | 14.109 |
| w26 | 49 | -0.059703 | -18.714 |
| w27 | 23 | -0.024816 | 0.566 |
| w28 | 66 | -0.078969 | -6.433 |
| w29 | 38 | 0.147267 | 64.759 |
| w30 | 42 | -0.182868 | -29.617 |
| w31 | 15 | 0.25467 | -0.158 |
| w32 | 3 | 0.12694 | 20.17 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 13 | 0.114914 | 5.387 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 36 | -0.04947 | -12.096 |
| w23 | 7 | -0.026422 | 4.39 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | 0.0619 | 8.954 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.152363 | -6.295 |
| w28 | 15 | 0.050977 | -2.066 |
| w29 | 31 | -0.099585 | -8.592 |
| w30 | 11 | -0.114692 | -13.593 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.011146 | 2.341 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.115291 | -7.202 |
| w23 | 0 | None | 0.0 |
| w24 | 28 | -0.247824 | -24.484 |
| w25 | 47 | 0.020273 | -29.359 |
| w26 | 0 | None | 0.0 |
| w27 | 58 | -0.083666 | -22.525 |
| w28 | 32 | -0.075312 | 0.692 |
| w29 | 36 | -0.037275 | -8.559 |
| w30 | 25 | -0.085663 | -6.316 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 40 | -0.011951 | 23.907 |
| w23 | 63 | -0.02539 | -18.381 |
| w24 | 35 | 0.140306 | 181.529 |
| w25 | 48 | -0.066164 | -13.062 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.046552 | 9.158 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.015889 | 0.743 |
| w30 | 16 | -0.046083 | -10.699 |
| w31 | 0 | None | 0.0 |
| w32 | 41 | -0.050192 | -17.86 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 24 | -0.155137 | -7.546 |
| w25 | 49 | 0.067016 | 0.543 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.056756 | -13.361 |
| w28 | 32 | -0.190487 | -20.435 |
| w29 | 2 | 0.056501 | 2.481 |
| w30 | 20 | -0.186881 | -18.192 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.018542 | -4.047 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | 0.047249 | -6.969 |
| w23 | 4 | 0.032555 | 3.618 |
| w24 | 18 | -0.039036 | -12.197 |
| w25 | 55 | 0.114447 | 16.375 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.122155 | 7.91 |
| w28 | 16 | -0.120748 | -10.473 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 37 | 0.000394 | -0.499 |
| w23 | 20 | -0.017559 | -2.797 |
| w24 | 23 | -0.151657 | -5.412 |
| w25 | 59 | 0.120899 | 28.064 |
| w26 | 19 | 0.008879 | 3.163 |
| w27 | 11 | 0.060407 | 5.393 |
| w28 | 13 | -0.194644 | -16.469 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 51 | 0.055422 | 12.945 |
| w18 | 4 | -0.026645 | -5.453 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.057125 | 4.784 |
| w22 | 23 | -0.012631 | -2.24 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | 0.036702 | 9.632 |
| w25 | 64 | 0.107771 | 62.49 |
| w26 | 24 | -0.052163 | 3.129 |
| w27 | 23 | 0.21796 | 75.978 |
| w28 | 31 | 0.001594 | 2.476 |
| w29 | 3 | 0.001193 | 0.649 |
| w30 | 22 | -0.08449 | -19.621 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 20 | -0.002723 | -5.474 |
| w28 | 11 | -0.03647 | 4.599 |
| w29 | 1 | 0.094935 | 5.449 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

