# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX, NEAR, SUI, ZEC, XMR as AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 31 | 0.013055 | -6.542 |
| w21 | 17 | -0.039711 | -24.952 |
| w22 | 67 | -0.01021 | 25.641 |
| w23 | 27 | 0.030118 | -2.956 |
| w24 | 76 | 0.03171 | 104.2 |
| w25 | 49 | 0.060751 | 12.074 |
| w26 | 28 | -0.013671 | -13.505 |
| w27 | 76 | 0.008116 | 35.861 |
| w28 | 20 | 0.034112 | 2.12 |
| w29 | 73 | 0.022727 | 22.805 |
| w30 | 27 | -0.000299 | -11.489 |
| w31 | 47 | -0.013905 | -18.331 |
| w32 | 38 | 0.012103 | -6.148 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 66 | 0.000564 | 15.379 |
| w23 | 19 | 0.011847 | -7.208 |
| w24 | 51 | 0.021011 | 129.35 |
| w25 | 53 | 0.041237 | 35.49 |
| w26 | 33 | 0.012547 | -21.986 |
| w27 | 69 | 0.017736 | 18.76 |
| w28 | 7 | 0.04236 | -1.988 |
| w29 | 64 | 0.00812 | -7.904 |
| w30 | 39 | -0.007474 | -15.838 |
| w31 | 57 | 0.008314 | -15.103 |
| w32 | 42 | -0.004002 | 47.713 |

- SUIUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 37 | 0.04279 | 66.375 |
| w25 | 77 | 0.034556 | 26.021 |
| w26 | 28 | 0.027209 | -16.124 |
| w27 | 99 | 0.041011 | 116.502 |
| w28 | 17 | -0.000122 | -1.271 |
| w29 | 53 | 0.016024 | 6.658 |
| w30 | 17 | 0.004614 | -30.317 |
| w31 | 45 | -0.005303 | -18.115 |
| w32 | 31 | -0.018113 | -30.973 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 55 | 0.066522 | 18.279 |
| w6 | 61 | 0.030191 | 30.175 |
| w7 | 22 | 0.011724 | 3.249 |
| w8 | 41 | 0.00395 | -11.277 |
| w9 | 12 | -0.031836 | -13.761 |
| w10 | 47 | 0.018202 | 5.322 |
| w11 | 50 | 0.03688 | 1.657 |
| w12 | 17 | 0.006632 | -6.419 |
| w13 | 58 | 0.001332 | 24.007 |
| w14 | 103 | 0.024058 | 31.561 |
| w15 | 52 | -0.020025 | -9.194 |
| w16 | 74 | 0.023204 | 47.304 |
| w17 | 43 | 0.018288 | 3.935 |
| w18 | 44 | -0.004447 | 9.571 |
| w19 | 37 | 0.016537 | 25.269 |
| w20 | 32 | -0.019265 | -14.793 |
| w21 | 14 | -0.014437 | -7.418 |
| w22 | 36 | 0.022764 | 9.781 |
| w23 | 40 | 0.033395 | -22.7 |
| w24 | 66 | 0.004708 | -2.677 |
| w25 | 29 | 0.041016 | 31.346 |
| w26 | 47 | 0.006139 | -14.606 |
| w27 | 76 | 0.013379 | 63.011 |
| w28 | 32 | 0.019081 | -16.642 |
| w29 | 57 | 0.023022 | -11.713 |
| w30 | 83 | 0.019563 | 199.278 |
| w31 | 30 | -0.039408 | -1.989 |
| w32 | 60 | -0.01975 | -12.798 |

- XMRUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 56 | 0.04844 | 80.342 |
| w6 | 61 | 0.050226 | 79.993 |
| w7 | 22 | -0.006055 | 1.738 |
| w8 | 27 | 0.007013 | -0.918 |
| w9 | 34 | 0.007213 | -12.088 |
| w10 | 61 | 0.00133 | 12.757 |
| w11 | 74 | -0.024467 | -10.86 |
| w12 | 19 | 0.011094 | -5.162 |
| w13 | 56 | -0.014371 | -1.028 |
| w14 | 92 | 0.01921 | 55.038 |
| w15 | 70 | 0.03797 | 11.958 |
| w16 | 76 | 0.047669 | 67.55 |
| w17 | 45 | 0.028741 | -11.507 |
| w18 | 30 | -0.074436 | -19.389 |
| w19 | 52 | 0.005228 | -27.974 |
| w20 | 36 | -0.012858 | -14.848 |
| w21 | 41 | -0.02267 | -17.826 |
| w22 | 58 | 0.016723 | 4.918 |
| w23 | 36 | 0.040848 | 1.841 |
| w24 | 82 | 0.030653 | 36.994 |
| w25 | 22 | 0.042916 | -14.208 |
| w26 | 55 | 0.033209 | 6.315 |
| w27 | 71 | 0.001384 | -30.406 |
| w28 | 62 | 0.009809 | 5.149 |
| w29 | 29 | 0.007684 | -19.285 |
| w30 | 70 | 0.000253 | 15.159 |
| w31 | 54 | -0.022022 | -18.291 |
| w32 | 59 | 0.01946 | 34.285 |

