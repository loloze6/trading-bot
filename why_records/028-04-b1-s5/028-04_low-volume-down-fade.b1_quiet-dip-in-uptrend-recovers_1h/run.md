# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL, GRT, TAO, DOGE, PEPE as FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 89 | -0.007356 | -10.433 |
| w18 | 136 | -0.009661 | -2.878 |
| w19 | 105 | -0.014422 | -28.894 |
| w20 | 79 | 0.041 | 8.256 |
| w21 | 86 | -0.025838 | -22.221 |
| w22 | 161 | 0.012072 | 4.994 |
| w23 | 72 | 0.001462 | -24.031 |
| w24 | 194 | 0.019597 | 5.912 |
| w25 | 148 | 0.029335 | -8.065 |
| w26 | 103 | 0.021534 | -6.982 |
| w27 | 162 | 0.018114 | 12.346 |
| w28 | 103 | -0.005294 | -33.821 |
| w29 | 118 | 0.026275 | -14.371 |
| w30 | 100 | -0.014095 | -24.142 |
| w31 | 111 | -0.031303 | -34.422 |
| w32 | 101 | 0.029364 | -9.558 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 152 | 0.004513 | -6.364 |
| w18 | 156 | 0.03701 | 20.044 |
| w19 | 86 | 0.024432 | -26.384 |
| w20 | 88 | 0.007342 | -9.625 |
| w21 | 107 | 0.0143 | -16.996 |
| w22 | 143 | 0.001502 | 0.008 |
| w23 | 89 | -0.011497 | -13.112 |
| w24 | 164 | 0.018632 | -18.499 |
| w25 | 156 | 0.005886 | 8.101 |
| w26 | 135 | -0.001121 | -20.409 |
| w27 | 194 | 0.034448 | 7.586 |
| w28 | 117 | -0.007166 | -22.549 |
| w29 | 125 | -0.045678 | -34.312 |
| w30 | 75 | 0.00054 | -25.625 |
| w31 | 120 | -0.002253 | -29.022 |
| w32 | 134 | 0.004336 | -6.383 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 173 | 0.002277 | -16.614 |
| w29 | 132 | -0.033993 | -17.15 |
| w30 | 159 | -0.023628 | -16.712 |
| w31 | 194 | -0.010012 | -10.329 |
| w32 | 152 | 0.009669 | 6.838 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 63 | 0.017968 | -3.933 |
| w15 | 116 | 0.009607 | 6.04 |
| w16 | 138 | 0.01905 | 33.064 |
| w17 | 126 | 0.002932 | 0.62 |
| w18 | 139 | -0.007929 | -18.502 |
| w19 | 123 | -0.012305 | -17.454 |
| w20 | 117 | -0.011205 | -6.905 |
| w21 | 111 | 0.034943 | 73.909 |
| w22 | 165 | 0.024066 | -12.292 |
| w23 | 135 | 0.01528 | -17.446 |
| w24 | 153 | 0.001764 | -6.117 |
| w25 | 153 | 0.017948 | 4.953 |
| w26 | 146 | -0.014176 | -12.87 |
| w27 | 203 | 0.011852 | 18.338 |
| w28 | 133 | 0.007108 | -4.965 |
| w29 | 146 | 0.030909 | 4.157 |
| w30 | 127 | -0.009198 | -24.257 |
| w31 | 147 | -0.000187 | -14.066 |
| w32 | 114 | 0.018505 | -14.57 |

- PEPEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 142 | 0.022337 | 17.193 |
| w25 | 191 | 0.014918 | 11.685 |
| w26 | 152 | 0.008549 | 0.041 |
| w27 | 157 | -0.03162 | 33.396 |
| w28 | 142 | 0.009353 | -4.142 |
| w29 | 157 | 0.001668 | 2.309 |
| w30 | 110 | 0.0045 | -27.906 |
| w31 | 148 | -0.021936 | -19.39 |
| w32 | 225 | 0.016451 | -10.108 |

