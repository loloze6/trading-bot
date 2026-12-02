# Backtest of 058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation_1d

- Plan: `../../../../../03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 46 | -0.041967 | 80.088 |
| w4 | 3 | 0.037335 | -17.278 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 58 | 0.026041 | 7.464 |
| w9 | 44 | 0.039899 | 41.756 |
| w10 | 19 | 0.096228 | 42.719 |
| w11 | 12 | 0.125472 | 44.384 |
| w12 | 37 | -0.068981 | -34.923 |
| w13 | 31 | 0.096475 | 82.829 |
| w14 | 24 | 0.048223 | 18.753 |
| w15 | 54 | 0.094129 | 147.582 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 57 | 0.039503 | 6.816 |
| w19 | 61 | 0.005104 | -5.243 |
| w20 | 6 | 0.082118 | 26.859 |
| w21 | 34 | -0.089837 | -38.711 |
| w22 | 68 | 0.007955 | 47.719 |
| w23 | 62 | -0.042369 | -7.609 |
| w24 | 46 | -0.016559 | 31.753 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 22 | -0.070943 | -1.057 |
| w28 | 18 | -0.070808 | -9.712 |
| w29 | 44 | 0.015683 | -2.195 |
| w30 | 53 | -0.004818 | 4.89 |
| w31 | 9 | 0.067665 | 11.26 |
| w32 | 24 | 0.123345 | -23.793 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 1 | -0.156142 | -0.11 |
| w4 | 1 | -0.060753 | -15.412 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.06401 | -4.575 |
| w7 | 3 | -0.040681 | -2.36 |
| w8 | 68 | 0.020292 | 29.892 |
| w9 | 51 | -0.023183 | 11.335 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 55 | 0.024373 | 3.638 |
| w13 | 36 | 0.064521 | 58.611 |
| w14 | 30 | -0.038558 | -4.606 |
| w15 | 1 | 0.239765 | -4.937 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 65 | 0.004546 | 6.184 |
| w19 | 64 | -0.050143 | -29.339 |
| w20 | 14 | 0.094327 | 30.583 |
| w21 | 51 | -0.094699 | -15.275 |
| w22 | 53 | 0.033295 | 6.157 |
| w23 | 31 | -0.037715 | -5.318 |
| w24 | 47 | -0.119789 | -45.425 |
| w25 | 44 | -0.012121 | -22.118 |
| w26 | 12 | 0.110931 | 2.986 |
| w27 | 11 | -0.006596 | -13.818 |
| w28 | 0 | None | 0.0 |
| w29 | 31 | -0.013598 | 15.561 |
| w30 | 24 | -0.183606 | -39.209 |
| w31 | 52 | -0.064256 | 1.046 |
| w32 | 71 | 0.107344 | -16.986 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 16 | 0.035071 | 19.35 |
| w14 | 34 | 0.112175 | 27.791 |
| w15 | 28 | 0.14529 | 131.073 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.062108 | -3.364 |
| w18 | 61 | -0.044509 | -0.586 |
| w19 | 62 | 0.006292 | -6.668 |
| w21 | 0 | -0.068725 | 0.0 |
| w22 | 0 | -0.09344 | 0.0 |
| w23 | 0 | -0.002236 | 0.0 |
| w24 | 34 | 0.073324 | 17.027 |
| w25 | 32 | 0.000609 | 12.161 |
| w26 | 11 | 0.177588 | 44.652 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 31 | 0.010513 | 23.016 |
| w30 | 54 | -0.161199 | -30.051 |
| w31 | 4 | 0.349185 | 46.416 |
| w32 | 45 | 0.132054 | 38.102 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 34 | -0.035179 | -18.67 |
| w15 | 47 | 0.031891 | -27.459 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 58 | -0.073497 | -20.432 |
| w19 | 52 | -0.022496 | -33.468 |
| w20 | 4 | 0.091874 | 16.662 |
| w21 | 8 | -0.008568 | 3.381 |
| w22 | 61 | -0.004249 | -16.106 |
| w23 | 28 | 0.178061 | 111.155 |
| w24 | 25 | -0.207044 | -30.102 |
| w25 | 1 | -0.067806 | -9.421 |
| w26 | 25 | 0.061152 | -1.666 |
| w27 | 24 | -0.014266 | -1.66 |
| w28 | 0 | None | 0.0 |
| w29 | 37 | -0.134376 | 3.48 |
| w30 | 62 | -0.222172 | -49.12 |
| w31 | 7 | 0.120719 | 8.572 |
| w32 | 9 | 0.205522 | 106.628 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 56 | 0.009865 | 21.656 |
| w9 | 13 | -0.034506 | -6.196 |
| w10 | 9 | -0.082223 | -10.986 |
| w11 | 68 | 0.110959 | 44.288 |
| w12 | 73 | -0.058332 | 2.949 |
| w13 | 29 | 0.056026 | 53.562 |
| w14 | 23 | 0.087156 | 54.249 |
| w15 | 4 | 0.030762 | -18.696 |
| w16 | 2 | 0.34416 | 52.466 |
| w17 | 0 | None | 0.0 |
| w18 | 60 | -0.068434 | -14.213 |
| w19 | 61 | 0.013574 | 0.121 |
| w20 | 27 | 0.177705 | 67.962 |
| w21 | 3 | -0.160333 | -35.596 |
| w22 | 46 | -0.069993 | -14.365 |
| w23 | 67 | -0.126066 | -11.172 |
| w24 | 54 | 0.031326 | 22.131 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.078043 | -11.7 |
| w31 | 11 | 0.202517 | 43.332 |
| w32 | 52 | 0.131975 | 59.688 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 61 | -0.172963 | -21.175 |
| w19 | 68 | -0.038296 | 4.081 |
| w20 | 6 | 0.071085 | 19.32 |
| w21 | 66 | -0.121576 | -17.212 |
| w22 | 68 | -0.031691 | 2.698 |
| w23 | 55 | 0.013675 | 1.886 |
| w24 | 43 | 0.169162 | 123.38 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | 0.081375 | 17.428 |
| w27 | 14 | 0.194221 | 71.104 |
| w28 | 0 | None | 0.0 |
| w29 | 36 | 0.070264 | 26.071 |
| w30 | 37 | -0.074318 | -15.104 |
| w31 | 30 | -0.057516 | 0.137 |
| w32 | 53 | 0.137129 | 12.43 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 64 | -0.023841 | 12.126 |
| w20 | 41 | 0.079681 | 20.726 |
| w21 | 63 | -0.042047 | -26.99 |
| w22 | 72 | -0.020983 | -6.306 |
| w23 | 63 | -0.086163 | 10.936 |
| w24 | 41 | 0.03158 | -10.4 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | 0.058397 | 6.623 |
| w27 | 15 | 0.053676 | 1.293 |
| w28 | 0 | None | 0.0 |
| w29 | 41 | -0.087147 | -19.09 |
| w30 | 23 | 0.010027 | -1.839 |
| w31 | 59 | 0.00452 | -1.817 |
| w32 | 54 | 0.019099 | -21.262 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 41 | -0.064187 | -49.303 |
| w22 | 26 | 0.032678 | -4.087 |
| w23 | 51 | -0.049985 | -21.152 |
| w24 | 53 | 0.044919 | 72.902 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.114061 | 20.176 |
| w27 | 43 | 0.032791 | 3.199 |
| w28 | 0 | None | 0.0 |
| w29 | 34 | -0.029661 | 4.632 |
| w30 | 66 | -0.210256 | 10.95 |
| w31 | 51 | 0.002847 | -0.223 |
| w32 | 41 | -0.094834 | -41.138 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 40 | -0.036384 | 5.123 |
| w23 | 29 | 0.059398 | 14.317 |
| w24 | 70 | -0.129544 | -12.57 |
| w25 | 21 | -0.044069 | -18.248 |
| w26 | 28 | 0.191346 | 19.819 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 46 | 0.009354 | 14.144 |
| w30 | 74 | -0.115614 | -40.445 |
| w31 | 61 | 0.08912 | 6.96 |
| w32 | 61 | 0.061723 | 1.86 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 66 | -0.05404 | -3.558 |
| w24 | 54 | 0.110912 | 55.644 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.129955 | 5.064 |
| w27 | 48 | 0.024234 | 25.826 |
| w28 | 0 | None | 0.0 |
| w29 | 46 | -0.028389 | -13.535 |
| w30 | 23 | -0.061804 | -15.938 |
| w31 | 2 | -0.480454 | -2.921 |
| w32 | 56 | 0.06785 | 25.165 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 68 | 0.008919 | 3.65 |
| w28 | 0 | None | 0.0 |
| w29 | 36 | -0.025167 | -4.169 |
| w30 | 16 | 0.115131 | 14.75 |
| w31 | 45 | -0.063253 | 6.294 |
| w32 | 63 | 0.033751 | 0.305 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 21 | -0.146728 | -27.231 |
| w30 | 36 | -0.042171 | -22.576 |
| w31 | 32 | -0.036996 | -3.523 |
| w32 | 16 | 0.044785 | 5.286 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 20 | 0.044944 | 21.243 |
| w32 | 67 | 0.181714 | -12.511 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 39 | 0.005875 | -20.577 |
| w13 | 3 | 0.2464 | 74.116 |
| w14 | 25 | 0.003132 | 11.533 |
| w15 | 6 | -0.069264 | -8.531 |
| w16 | 7 | 0.086539 | 20.706 |
| w17 | 0 | None | 0.0 |
| w18 | 40 | 0.043758 | -0.137 |
| w19 | 31 | 0.114001 | 26.762 |
| w20 | 12 | 0.033106 | 10.827 |
| w21 | 64 | -0.139105 | -1.154 |
| w22 | 63 | -0.094648 | -23.984 |
| w23 | 57 | 0.005698 | 13.841 |
| w24 | 59 | -0.033467 | -21.58 |
| w25 | 5 | 0.081317 | 18.026 |
| w26 | 0 | -0.140975 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.077767 | -23.598 |
| w30 | 14 | 0.075684 | 130.219 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | 0.050582 | 39.543 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 49 | 0.017956 | -5.916 |
| w13 | 35 | 0.059838 | -3.024 |
| w14 | 33 | -0.0142 | 20.089 |
| w15 | 14 | -0.172661 | -5.955 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 55 | -0.135644 | -13.534 |
| w19 | 41 | -0.077399 | -31.715 |
| w20 | 2 | -0.067965 | -2.448 |
| w21 | 58 | -0.114638 | -24.116 |
| w22 | 68 | -0.098787 | 1.562 |
| w23 | 66 | 0.048032 | 23.234 |
| w24 | 77 | -0.171826 | -36.307 |
| w25 | 3 | 0.144029 | 12.416 |
| w26 | 0 | None | 0.0 |
| w27 | 44 | 0.09921 | -0.946 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.228301 | 48.303 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.19238 | 7.888 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 53 | 0.017544 | 38.69 |
| w24 | 67 | -0.069162 | -3.252 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | 0.135569 | 99.411 |
| w28 | 0 | None | 0.0 |
| w29 | 42 | 0.110681 | 49.347 |
| w30 | 35 | -0.206912 | -34.89 |
| w31 | 53 | 0.015914 | -10.362 |
| w32 | 52 | 0.055129 | 18.434 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 63 | -0.095894 | -45.546 |
| w25 | 8 | 0.027492 | 25.418 |
| w26 | 3 | -0.045393 | -11.005 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 36 | -0.039746 | -12.979 |
| w30 | 59 | -0.173466 | -29.94 |
| w31 | 32 | -0.00408 | 1.314 |
| w32 | 40 | 0.135552 | -5.197 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 6 | 0.024697 | -2.046 |
| w27 | 48 | -0.030099 | -6.905 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.132377 | -17.979 |
| w30 | 23 | -0.084372 | -14.333 |
| w31 | 52 | 0.022676 | 15.507 |
| w32 | 23 | 0.029702 | 23.852 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 38 | 0.020383 | -19.704 |
| w30 | 21 | -0.175332 | -22.19 |
| w31 | 53 | -0.020311 | -32.206 |
| w32 | 60 | 0.148624 | 26.085 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 71 | -0.021355 | -48.123 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.04705 | 7.182 |
| w27 | 44 | 0.012099 | -12.282 |
| w28 | 0 | None | 0.0 |
| w29 | 49 | -0.029684 | -5.645 |
| w30 | 22 | -0.037127 | -8.128 |
| w31 | 6 | -0.081045 | -1.603 |
| w32 | 41 | -0.023986 | -4.23 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 42 | 0.098748 | 31.423 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.083678 | 9.726 |
| w27 | 52 | 0.027073 | 1.274 |
| w28 | 4 | -0.144055 | -9.321 |
| w29 | 28 | -0.043237 | -2.138 |
| w30 | 45 | -0.09948 | -5.864 |
| w31 | 43 | -0.097583 | -15.31 |
| w32 | 64 | 0.082356 | -4.293 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 19 | 0.344098 | -17.709 |
| w22 | 33 | 0.032262 | 12.533 |
| w23 | 54 | -0.025819 | 15.192 |
| w24 | 63 | 0.036974 | -11.976 |
| w25 | 1 | 0.159444 | 3.179 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.112599 | 15.861 |
| w28 | 0 | None | 0.0 |
| w29 | 41 | -0.020782 | 7.504 |
| w30 | 36 | -0.101539 | -20.006 |
| w31 | 63 | -0.089392 | -22.121 |
| w32 | 69 | 0.108384 | 30.033 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 8 | 0.088682 | 9.291 |
| w32 | 58 | 0.120842 | 36.802 |

