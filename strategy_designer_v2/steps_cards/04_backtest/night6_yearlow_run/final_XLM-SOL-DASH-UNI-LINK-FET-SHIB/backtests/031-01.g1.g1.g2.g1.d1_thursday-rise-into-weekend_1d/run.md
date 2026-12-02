# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 122 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | -0.083679 | -1.657 |
| w9 | 13 | 0.018513 | -1.751 |
| w10 | 11 | 0.107442 | 8.273 |
| w11 | 3 | -0.056865 | -3.802 |
| w12 | 5 | -0.194066 | -15.764 |
| w13 | 15 | 0.008435 | 0.458 |
| w14 | 11 | -0.058455 | 0.689 |
| w15 | 12 | 0.067239 | 17.066 |
| w16 | 12 | -0.05053 | 5.754 |
| w17 | 13 | 0.09719 | 12.598 |
| w18 | 7 | -0.082823 | 2.332 |
| w19 | 5 | -0.079394 | -3.239 |
| w20 | 10 | -0.035237 | -4.376 |
| w21 | 4 | -0.00049 | -0.263 |
| w22 | 12 | 0.120493 | 15.531 |
| w23 | 7 | -0.065672 | -0.845 |
| w24 | 11 | 0.024565 | 9.163 |
| w25 | 10 | -0.067692 | -7.213 |
| w26 | 3 | 0.082554 | 1.311 |
| w27 | 19 | 0.216988 | 170.966 |
| w28 | 6 | 0.003279 | 1.114 |
| w29 | 13 | 0.118864 | 27.676 |
| w30 | 4 | -0.32818 | -13.297 |
| w31 | 12 | -0.030095 | -7.7 |
| w32 | 11 | 0.268446 | 13.989 |

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 5 | -0.008674 | -0.271 |
| w20 | 5 | -0.07397 | -0.212 |
| w21 | 6 | 0.102117 | 13.665 |
| w22 | 17 | 0.122787 | 30.165 |
| w23 | 7 | 0.206527 | 16.579 |
| w24 | 23 | 0.161279 | 61.354 |
| w25 | 12 | 0.038095 | 2.32 |
| w26 | 10 | 0.121589 | 12.393 |
| w27 | 16 | 0.003191 | 4.565 |
| w28 | 8 | -0.035304 | -5.855 |
| w29 | 15 | -0.067676 | -4.823 |
| w30 | 7 | -0.203278 | -15.784 |
| w31 | 14 | -0.004757 | -5.164 |
| w32 | 11 | 0.020823 | -2.399 |

- DASHUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 13 | -0.052771 | 7.151 |
| w7 | 5 | 0.028619 | 1.847 |
| w8 | 6 | 0.035945 | 1.053 |
| w9 | 9 | -0.024253 | -4.832 |
| w10 | 14 | 0.109583 | 14.462 |
| w11 | 9 | -0.015917 | 0.284 |
| w12 | 8 | -0.067275 | -11.022 |
| w13 | 10 | -0.062306 | 6.058 |
| w14 | 9 | -0.066858 | 19.39 |
| w15 | 12 | -0.096342 | 21.254 |
| w16 | 11 | 0.073112 | 38.408 |
| w17 | 14 | 0.036883 | -0.049 |
| w18 | 8 | -0.025393 | -0.032 |
| w19 | 8 | -0.132222 | -9.431 |
| w20 | 10 | -0.060375 | -3.494 |
| w21 | 9 | 0.025206 | 3.611 |
| w22 | 18 | 0.043934 | 1.323 |
| w23 | 3 | 0.221385 | 4.224 |
| w24 | 15 | -0.052299 | 12.786 |
| w25 | 11 | 0.028033 | 10.843 |
| w26 | 8 | 0.120724 | 5.536 |
| w27 | 16 | 0.063462 | 47.367 |
| w28 | 6 | -0.031254 | -3.146 |
| w29 | 13 | 0.031074 | 5.232 |
| w30 | 15 | -0.001579 | 6.651 |
| w31 | 9 | 0.184927 | 6.808 |
| w32 | 6 | -0.037033 | 10.245 |

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 12 | 0.08632 | 13.334 |
| w18 | 8 | -0.17452 | -18.877 |
| w19 | 4 | 0.001259 | -0.744 |
| w20 | 9 | -0.097845 | -3.963 |
| w21 | 10 | 0.106326 | 5.266 |
| w22 | 11 | 0.004791 | 3.962 |
| w23 | 12 | 0.175013 | 8.207 |
| w24 | 11 | -0.097669 | -1.415 |
| w25 | 11 | 0.260664 | 46.81 |
| w26 | 6 | -0.006004 | 4.882 |
| w27 | 19 | 0.096759 | 15.975 |
| w28 | 6 | -0.052326 | -3.482 |
| w29 | 16 | 0.007656 | -4.551 |
| w30 | 6 | -0.209295 | -11.732 |
| w31 | 9 | -0.002037 | -2.863 |
| w32 | 17 | -0.117159 | -13.298 |

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 13 | -0.185786 | 1.085 |
| w15 | 9 | 0.047561 | 10.782 |
| w16 | 19 | 0.08847 | 22.102 |
| w17 | 12 | 0.154023 | 13.369 |
| w18 | 15 | 0.017497 | 0.389 |
| w19 | 8 | 0.012073 | -1.841 |
| w20 | 9 | -0.018168 | -11.267 |
| w21 | 9 | 0.152996 | 6.074 |
| w22 | 17 | -0.031721 | -4.398 |
| w23 | 8 | -0.016714 | -0.801 |
| w24 | 19 | 0.103347 | 22.658 |
| w25 | 7 | 0.009328 | 0.164 |
| w26 | 15 | 0.194304 | 13.266 |
| w27 | 19 | 0.180429 | 39.683 |
| w28 | 5 | -0.071046 | -8.029 |
| w29 | 18 | -0.03153 | 3.566 |
| w30 | 4 | -0.353929 | -8.387 |
| w31 | 12 | 0.012818 | -5.014 |
| w32 | 13 | 0.089207 | 4.843 |

- FETUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 17 | 0.172403 | 13.239 |
| w23 | 11 | 0.152077 | 4.072 |
| w24 | 17 | 0.073645 | 25.015 |
| w25 | 10 | 0.074984 | 25.812 |
| w26 | 11 | 0.210511 | 6.866 |
| w27 | 13 | 0.178984 | 18.344 |
| w28 | 8 | 0.072534 | 6.834 |
| w29 | 10 | -0.154363 | -10.264 |
| w30 | 5 | -0.095241 | -7.49 |
| w31 | 16 | 0.055079 | -0.902 |
| w32 | 9 | -0.068343 | -0.117 |

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | -0.09798 | -7.133 |
| w21 | 5 | 0.18844 | 8.91 |
| w22 | 13 | 0.208208 | 25.117 |
| w23 | 13 | 0.20816 | 24.391 |
| w24 | 19 | -0.011611 | 32.83 |
| w25 | 9 | 0.208109 | 87.941 |
| w26 | 8 | 0.03596 | 0.474 |
| w27 | 20 | 0.191602 | 22.61 |
| w28 | 6 | -0.003686 | -3.498 |
| w29 | 11 | -0.025069 | -2.759 |
| w30 | 5 | -0.237529 | -7.904 |
| w31 | 14 | 0.107186 | -0.709 |
| w32 | 11 | 0.019569 | -3.759 |

