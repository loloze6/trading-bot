# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV, AAVE, INJ, LDO, ONDO as CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 215 | 0.01032 | 31.937 |
| w17 | 137 | 0.000781 | -5.146 |
| w18 | 210 | 0.020346 | 28.537 |
| w19 | 130 | 0.00019 | -3.571 |
| w20 | 115 | 0.033748 | -19.188 |
| w21 | 100 | 0.012514 | -28.976 |
| w22 | 159 | 0.041527 | 5.718 |
| w23 | 73 | -0.025688 | -27.018 |
| w24 | 153 | 0.015805 | -4.814 |
| w25 | 154 | 0.016962 | -2.231 |
| w26 | 113 | -0.008714 | -18.216 |
| w27 | 213 | 0.040989 | 33.506 |
| w28 | 128 | 0.013322 | -26.632 |
| w29 | 131 | 0.003057 | -21.838 |
| w30 | 111 | 0.002637 | -21.288 |
| w31 | 148 | 0.006453 | -16.135 |
| w32 | 178 | -0.006909 | -12.506 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 136 | -0.012798 | -21.79 |
| w18 | 146 | 0.017674 | -12.18 |
| w19 | 129 | 0.010701 | 7.027 |
| w20 | 146 | 0.007004 | -1.927 |
| w21 | 115 | -0.016459 | -21.983 |
| w22 | 155 | -0.004377 | -1.475 |
| w23 | 75 | -0.000877 | -7.181 |
| w24 | 144 | -0.028575 | -25.188 |
| w25 | 177 | -0.031679 | -26.577 |
| w26 | 137 | -0.003324 | -24.888 |
| w27 | 206 | 0.024638 | 27.076 |
| w28 | 136 | 0.013123 | -2.779 |
| w29 | 232 | 0.025502 | -11.735 |
| w30 | 93 | 0.01428 | -13.161 |
| w31 | 106 | 0.005473 | -18.804 |
| w32 | 153 | 0.005191 | -9.849 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 74 | 0.015999 | -0.004 |
| w20 | 91 | -0.015477 | 4.153 |
| w21 | 86 | 0.021992 | 6.503 |
| w22 | 208 | 0.033532 | 29.95 |
| w23 | 139 | 0.012384 | -14.507 |
| w24 | 234 | 0.008104 | 26.745 |
| w25 | 146 | -0.001468 | -31.072 |
| w26 | 160 | 0.03186 | -20.569 |
| w27 | 181 | 0.005056 | -4.324 |
| w28 | 149 | 0.031381 | -22.922 |
| w29 | 179 | -0.005226 | -13.902 |
| w30 | 112 | -0.002526 | -25.385 |
| w31 | 167 | 0.030789 | -9.39 |
| w32 | 208 | -0.025721 | -0.199 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 80 | -0.00534 | -22.566 |
| w22 | 166 | -0.009195 | -15.787 |
| w23 | 93 | 0.024352 | -18.047 |
| w24 | 135 | -0.026733 | -7.536 |
| w25 | 163 | 0.006253 | -19.285 |
| w26 | 117 | -0.01023 | -2.545 |
| w27 | 158 | 0.030534 | 0.715 |
| w28 | 119 | 0.016126 | -19.192 |
| w29 | 135 | -0.013274 | -1.716 |
| w30 | 127 | 0.001677 | -23.773 |
| w31 | 124 | 0.013089 | -18.505 |
| w32 | 146 | -0.015488 | -14.893 |

- ONDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 198 | -0.008544 | -2.454 |
| w28 | 154 | -0.014852 | -16.074 |
| w29 | 164 | -0.014215 | -2.281 |
| w30 | 119 | 0.003633 | -35.004 |
| w31 | 156 | 0.001417 | -23.187 |
| w32 | 199 | 0.043985 | 8.379 |

