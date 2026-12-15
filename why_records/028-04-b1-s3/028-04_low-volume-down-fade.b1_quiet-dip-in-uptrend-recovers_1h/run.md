# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX, NEAR, SUI, ZEC, XMR as AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 110 | -0.007072 | -6.8 |
| w21 | 116 | 0.005531 | -12.414 |
| w22 | 147 | 0.024467 | 2.322 |
| w23 | 82 | 0.03207 | -11.026 |
| w24 | 207 | 0.015517 | 1.585 |
| w25 | 137 | 0.010469 | 50.94 |
| w26 | 154 | 0.036355 | -24.417 |
| w27 | 192 | 0.014179 | 40.77 |
| w28 | 126 | 0.013902 | -6.911 |
| w29 | 200 | 0.004826 | -11.091 |
| w30 | 136 | 0.022307 | -10.722 |
| w31 | 150 | 0.005696 | -15.042 |
| w32 | 143 | -0.007967 | -25.543 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 143 | 0.01894 | 1.563 |
| w23 | 99 | 0.019875 | 15.62 |
| w24 | 148 | 0.041815 | 35.663 |
| w25 | 235 | 0.032824 | 61.685 |
| w26 | 136 | 0.012868 | -2.11 |
| w27 | 149 | 0.008326 | 4.075 |
| w28 | 155 | 0.022725 | -20.377 |
| w29 | 150 | -0.015706 | -11.132 |
| w30 | 137 | -0.04852 | -20.216 |
| w31 | 139 | 0.011306 | -13.867 |
| w32 | 135 | -0.009019 | -2.386 |

- SUIUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 117 | 0.001574 | 5.856 |
| w25 | 151 | 0.008346 | -15.501 |
| w26 | 92 | -0.005822 | -15.819 |
| w27 | 204 | 0.027505 | 5.983 |
| w28 | 149 | -0.008755 | -6.232 |
| w29 | 147 | -0.005557 | 3.175 |
| w30 | 134 | 0.007722 | -17.753 |
| w31 | 174 | 0.022744 | -10.714 |
| w32 | 146 | 0.030807 | 22.92 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 156 | -0.002057 | -0.718 |
| w6 | 168 | 0.021453 | 20.164 |
| w7 | 96 | 0.005804 | 7.781 |
| w8 | 85 | 0.037155 | 18.817 |
| w9 | 118 | 0.028446 | 3.719 |
| w10 | 94 | 0.003926 | 18.723 |
| w11 | 94 | 0.007353 | 20.718 |
| w12 | 89 | 0.013903 | -17.381 |
| w13 | 127 | -0.002821 | 44.134 |
| w14 | 157 | 0.036472 | 4.867 |
| w15 | 154 | 0.006848 | 8.806 |
| w16 | 223 | 0.022731 | 24.972 |
| w17 | 142 | -0.008358 | 1.29 |
| w18 | 113 | -0.026403 | -20.014 |
| w19 | 129 | 0.002438 | 4.758 |
| w20 | 65 | -0.00649 | 0.419 |
| w21 | 49 | -0.001811 | -9.168 |
| w22 | 104 | 0.004629 | 2.861 |
| w23 | 83 | -0.010717 | 3.718 |
| w24 | 130 | 0.011995 | -16.386 |
| w25 | 98 | 0.024152 | -1.753 |
| w26 | 130 | 0.01351 | 10.057 |
| w27 | 184 | 0.02237 | 28.722 |
| w28 | 95 | 0.027583 | -13.475 |
| w29 | 147 | 0.010717 | -5.339 |
| w30 | 229 | -0.008631 | 35.01 |
| w31 | 137 | 0.004835 | 2.189 |
| w32 | 176 | -0.019359 | 2.91 |

- XMRUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 170 | 0.038922 | 31.956 |
| w6 | 189 | -0.050914 | -7.688 |
| w7 | 92 | 0.009279 | 17.132 |
| w8 | 113 | -0.02469 | -20.161 |
| w9 | 134 | 0.041654 | 5.042 |
| w10 | 153 | -0.025821 | -15.276 |
| w11 | 162 | -0.003376 | 8.717 |
| w12 | 104 | 0.012695 | -14.828 |
| w13 | 157 | -0.013606 | 10.31 |
| w14 | 162 | 0.009239 | -30.12 |
| w15 | 217 | -0.022766 | -42.548 |
| w16 | 242 | 0.018817 | 12.25 |
| w17 | 177 | -0.00628 | 3.416 |
| w18 | 149 | -0.001932 | -28.68 |
| w19 | 171 | 0.00572 | -25.267 |
| w20 | 160 | -0.014775 | -10.043 |
| w21 | 127 | 0.0147 | -13.131 |
| w22 | 158 | 0.028408 | -24.054 |
| w23 | 93 | 0.002853 | -11.345 |
| w24 | 228 | 0.021698 | -22.32 |
| w25 | 162 | 0.013309 | -16.814 |
| w26 | 289 | -0.008744 | -13.262 |
| w27 | 185 | -0.022063 | -39.564 |
| w28 | 235 | 0.024023 | 22.934 |
| w29 | 200 | 0.008652 | -6.125 |
| w30 | 234 | 0.01528 | 5.295 |
| w31 | 200 | 0.015126 | -10.357 |
| w32 | 248 | -0.000551 | -12.699 |

