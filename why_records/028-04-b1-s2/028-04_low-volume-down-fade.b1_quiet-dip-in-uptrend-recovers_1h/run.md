# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA, ATOM, ALGO, TRX, DOT as ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 133 | 0.016363 | 38.363 |
| w11 | 127 | -0.004592 | 1.671 |
| w12 | 144 | 0.032014 | -3.485 |
| w13 | 182 | 0.004428 | 13.31 |
| w14 | 147 | -0.007755 | -0.548 |
| w15 | 170 | 0.005758 | -14.885 |
| w16 | 268 | 0.021787 | 38.863 |
| w17 | 279 | 0.015358 | 1.551 |
| w18 | 100 | -0.013146 | -39.797 |
| w19 | 110 | -0.011457 | -7.29 |
| w20 | 158 | 0.022026 | -11.261 |
| w21 | 82 | 0.009335 | -7.683 |
| w22 | 190 | -0.023163 | -13.205 |
| w23 | 109 | 0.024473 | -20.945 |
| w24 | 150 | 0.025821 | 15.51 |
| w25 | 182 | 0.020544 | 7.484 |
| w26 | 132 | -8.4e-05 | -9.492 |
| w27 | 138 | 0.005482 | 52.743 |
| w28 | 146 | -0.02292 | -17.864 |
| w29 | 183 | -0.008119 | -7.924 |
| w30 | 105 | 0.004629 | -15.054 |
| w31 | 174 | 0.004494 | -31.03 |
| w32 | 189 | -0.022367 | -23.509 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 149 | 0.002072 | 24.793 |
| w13 | 112 | -0.005714 | -18.607 |
| w14 | 154 | 0.012683 | 7.065 |
| w15 | 149 | -0.020839 | -8.527 |
| w16 | 231 | -0.000154 | 19.298 |
| w17 | 209 | -0.007622 | -5.526 |
| w18 | 185 | 0.025654 | -14.946 |
| w19 | 131 | 0.001337 | -23.442 |
| w20 | 126 | -0.001596 | -24.829 |
| w21 | 149 | 0.026669 | -11.683 |
| w22 | 171 | 0.009565 | -18.092 |
| w23 | 76 | 0.002931 | -15.035 |
| w24 | 176 | -0.003375 | -17.903 |
| w25 | 166 | 0.041886 | -0.098 |
| w26 | 110 | -0.0064 | -30.109 |
| w27 | 150 | 0.011816 | 0.796 |
| w28 | 120 | 0.016635 | -18.691 |
| w29 | 159 | 0.034657 | -6.678 |
| w30 | 90 | -0.003652 | -29.763 |
| w31 | 208 | 0.03217 | -4.983 |
| w32 | 144 | -0.033793 | -42.99 |

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 171 | 0.044606 | 33.182 |
| w15 | 133 | -0.010114 | -9.945 |
| w16 | 280 | 0.001648 | 42.853 |
| w17 | 188 | 0.011786 | -17.332 |
| w18 | 155 | 0.013722 | -7.429 |
| w19 | 131 | 0.008888 | -24.226 |
| w20 | 155 | -0.010948 | -20.601 |
| w21 | 148 | 0.024577 | 26.303 |
| w22 | 179 | -0.001663 | -21.015 |
| w23 | 75 | 0.016113 | -14.032 |
| w24 | 201 | 0.00878 | -21.592 |
| w25 | 144 | 0.019844 | 28.033 |
| w26 | 111 | 0.022138 | -8.977 |
| w27 | 191 | 0.002029 | 75.382 |
| w28 | 141 | 3.6e-05 | -12.56 |
| w29 | 131 | 0.023903 | -8.176 |
| w30 | 92 | 0.016049 | -11.888 |
| w31 | 114 | -0.030963 | -17.06 |
| w32 | 138 | 0.005812 | -33.399 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 158 | -0.024056 | -13.911 |
| w16 | 195 | 7.1e-05 | 14.171 |
| w17 | 111 | 0.008563 | -5.197 |
| w18 | 156 | 0.000577 | -26.408 |
| w19 | 133 | -0.005466 | -18.446 |
| w20 | 91 | -0.013197 | -10.526 |
| w21 | 81 | 0.012895 | -8.634 |
| w22 | 117 | -0.003968 | -38.976 |
| w23 | 150 | 0.026741 | -6.866 |
| w24 | 226 | -0.008753 | -37.233 |
| w25 | 152 | -0.028713 | -23.775 |
| w26 | 190 | -0.011289 | -28.76 |
| w27 | 175 | 0.004222 | -1.461 |
| w28 | 132 | -0.037242 | -31.261 |
| w29 | 203 | 0.001869 | -10.645 |
| w30 | 121 | -0.014851 | -25.533 |
| w31 | 232 | -0.027868 | -33.08 |
| w32 | 179 | 0.026592 | -20.194 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 243 | 0.044815 | 27.745 |
| w17 | 283 | 0.010954 | 17.204 |
| w18 | 197 | -0.009357 | -17.312 |
| w19 | 157 | 0.019597 | -20.251 |
| w20 | 142 | -0.006025 | -26.535 |
| w21 | 104 | -0.041053 | -47.065 |
| w22 | 181 | -0.026244 | -23.901 |
| w23 | 110 | 0.011499 | -26.392 |
| w24 | 210 | -0.006723 | -33.744 |
| w25 | 135 | 0.013022 | -4.778 |
| w26 | 127 | 0.002005 | -23.433 |
| w27 | 172 | 0.016271 | 9.196 |
| w28 | 142 | -0.004722 | -24.962 |
| w29 | 156 | -0.00717 | -22.583 |
| w30 | 115 | -0.013115 | -20.881 |
| w31 | 133 | -0.011197 | -27.631 |
| w32 | 122 | 0.01907 | -27.198 |

