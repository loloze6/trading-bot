# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 122 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 5 | 0.02754 | -0.131 |
| w9 | 6 | -0.034195 | -5.495 |
| w10 | 6 | -0.00437 | -1.423 |
| w11 | 10 | 0.02527 | 1.27 |
| w12 | 9 | 0.131154 | 3.897 |
| w13 | 9 | 0.292261 | 14.954 |
| w14 | 11 | 0.058156 | 2.042 |
| w15 | 9 | 0.1257 | 8.712 |
| w16 | 6 | 0.037597 | 2.216 |
| w17 | 5 | 0.121636 | 5.777 |
| w18 | 9 | -0.0556 | -6.622 |
| w19 | 0 | 0.084449 | 0.0 |
| w20 | 9 | 0.118262 | 4.364 |
| w21 | 8 | 0.164597 | 5.909 |
| w22 | 4 | -0.093152 | -9.09 |
| w23 | 5 | -0.037037 | 1.91 |
| w24 | 4 | -0.111536 | -6.633 |
| w25 | 8 | -0.03914 | -3.892 |
| w26 | 3 | -0.023107 | -0.559 |
| w27 | 11 | 0.117628 | 14.03 |
| w28 | 3 | 0.014565 | -0.234 |
| w29 | 6 | 0.122977 | 4.457 |
| w30 | 2 | 0.106237 | 0.792 |
| w31 | 6 | 0.257043 | 6.372 |
| w32 | 8 | -0.031119 | -1.885 |

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | -0.058394 | -4.743 |
| w20 | 5 | 0.040012 | 0.287 |
| w21 | 8 | -0.110828 | -13.125 |
| w22 | 1 | 0.070519 | 0.92 |
| w23 | 4 | 0.140941 | 4.924 |
| w24 | 5 | 0.118588 | 7.355 |
| w25 | 4 | 0.078945 | 2.398 |
| w26 | 0 | 0.087078 | 0.0 |
| w27 | 5 | 0.001689 | 0.898 |
| w28 | 5 | 0.028295 | 0.608 |
| w29 | 5 | -0.066904 | -3.272 |
| w30 | 3 | 0.126009 | 2.259 |
| w31 | 5 | 0.28054 | 11.409 |
| w32 | 6 | 0.029579 | 2.055 |

- DASHUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 3 | 0.121217 | 4.314 |
| w7 | 8 | -0.00803 | -0.234 |
| w8 | 7 | 0.044617 | -1.127 |
| w9 | 9 | -0.005253 | -5.112 |
| w10 | 7 | 0.129159 | 9.461 |
| w11 | 10 | 0.170815 | 9.31 |
| w12 | 15 | 0.242285 | 12.107 |
| w13 | 3 | 0.165937 | 6.653 |
| w14 | 5 | 0.083958 | 5.43 |
| w15 | 5 | -0.013163 | -0.593 |
| w16 | 11 | 0.046212 | 4.432 |
| w17 | 12 | 0.128146 | 9.288 |
| w18 | 6 | 0.068467 | 1.948 |
| w19 | 4 | 0.150623 | 5.906 |
| w20 | 11 | 0.072968 | 1.657 |
| w21 | 9 | -0.016888 | -3.041 |
| w22 | 7 | 0.037182 | -1.01 |
| w23 | 12 | -0.083604 | -13.588 |
| w24 | 9 | 0.052782 | 2.516 |
| w25 | 8 | -0.017481 | -1.311 |
| w26 | 10 | -0.047034 | -4.706 |
| w27 | 12 | -0.026119 | -2.772 |
| w28 | 7 | 0.258693 | 16.59 |
| w29 | 7 | -0.03519 | -4.588 |
| w30 | 11 | 0.019554 | 14.749 |
| w31 | 6 | -0.038245 | -2.144 |
| w32 | 6 | 0.021073 | -0.557 |

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.139699 | 7.215 |
| w18 | 6 | -0.008624 | -1.608 |
| w19 | 5 | 0.033644 | -0.248 |
| w20 | 10 | 0.061681 | 5.769 |
| w21 | 7 | 0.107422 | 3.388 |
| w22 | 10 | -0.056719 | -4.571 |
| w23 | 12 | 0.054622 | 2.418 |
| w24 | 9 | -0.076232 | -4.191 |
| w25 | 8 | -0.120664 | -5.822 |
| w26 | 5 | 0.016795 | 0.516 |
| w27 | 3 | -0.097535 | -3.227 |
| w28 | 3 | 0.182805 | 6.682 |
| w29 | 7 | -0.04365 | -2.035 |
| w30 | 10 | 0.012678 | 0.938 |
| w31 | 4 | 0.136127 | 4.79 |
| w32 | 8 | -0.033781 | -0.975 |

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 6 | 0.138657 | 13.779 |
| w15 | 3 | 0.220209 | 7.001 |
| w16 | 3 | 0.214987 | 11.757 |
| w17 | 3 | 0.311678 | 5.869 |
| w18 | 7 | -0.032392 | -3.629 |
| w19 | 1 | 0.08892 | 2.672 |
| w20 | 6 | -0.059961 | -6.468 |
| w21 | 8 | 0.184824 | 11.838 |
| w22 | 7 | -0.083019 | -6.141 |
| w23 | 5 | -0.064885 | -2.097 |
| w24 | 4 | -0.084591 | -3.634 |
| w25 | 5 | -0.114199 | -3.742 |
| w26 | 2 | -0.03413 | -1.875 |
| w27 | 7 | -0.044645 | -1.247 |
| w28 | 4 | 0.117296 | 2.057 |
| w29 | 6 | 0.232746 | 15.834 |
| w30 | 2 | 0.045729 | 0.306 |
| w31 | 4 | 0.209532 | 5.528 |
| w32 | 7 | 0.058964 | 1.901 |

- FETUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | 0.144308 | 7.715 |
| w23 | 12 | 0.087147 | 2.787 |
| w24 | 8 | -0.1101 | -3.994 |
| w25 | 3 | 0.010027 | 1.6 |
| w26 | 6 | 0.013173 | -0.436 |
| w27 | 5 | -0.07739 | -4.691 |
| w28 | 7 | 0.040522 | 0.762 |
| w29 | 7 | 0.104013 | 6.491 |
| w30 | 11 | -0.173417 | -24.0 |
| w31 | 6 | 0.16681 | 5.458 |
| w32 | 11 | 0.04678 | 0.735 |

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | 0.09529 | 5.716 |
| w21 | 8 | 0.217933 | 13.509 |
| w22 | 6 | 0.127418 | 7.372 |
| w23 | 9 | -0.044622 | -4.365 |
| w24 | 11 | 0.061795 | 3.681 |
| w25 | 6 | 0.184197 | 18.423 |
| w26 | 2 | -0.049997 | -0.792 |
| w27 | 10 | -0.036913 | 0.169 |
| w28 | 7 | 0.155255 | 5.959 |
| w29 | 8 | 0.051117 | 0.925 |
| w30 | 7 | -0.018214 | -2.222 |
| w31 | 3 | 0.288549 | 7.634 |
| w32 | 8 | -0.105396 | -9.746 |

