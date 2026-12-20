# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 119 | 0.022988 | -25.154 |
| w22 | 147 | 0.000355 | -1.146 |
| w23 | 63 | 0.00387 | -22.106 |
| w24 | 187 | 0.028796 | 52.645 |
| w25 | 205 | 0.03472 | 13.682 |
| w26 | 107 | 0.022434 | -4.407 |
| w27 | 183 | 0.024007 | 5.86 |
| w28 | 118 | 0.000449 | -28.78 |
| w29 | 172 | 0.040658 | -11.195 |
| w30 | 83 | 0.002996 | -21.482 |
| w31 | 141 | 0.021608 | -26.198 |
| w32 | 159 | 0.010625 | -19.416 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 98 | 0.028176 | -5.042 |
| w21 | 173 | 0.009654 | -16.026 |
| w22 | 199 | 0.009956 | -16.348 |
| w23 | 102 | -0.000341 | -33.816 |
| w24 | 216 | 0.036192 | -8.102 |
| w25 | 164 | 0.015589 | -23.186 |
| w26 | 110 | 0.005297 | -7.792 |
| w27 | 158 | -0.020985 | 1.114 |
| w28 | 197 | 0.009864 | -27.987 |
| w29 | 147 | -0.006061 | -4.011 |
| w30 | 150 | -0.020336 | -29.878 |
| w31 | 153 | -0.014544 | -16.282 |
| w32 | 231 | 0.000603 | -7.182 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 157 | 0.050353 | -19.375 |
| w22 | 150 | -0.006419 | -13.633 |
| w23 | 118 | 0.017083 | -15.625 |
| w24 | 127 | 0.004897 | -2.053 |
| w25 | 137 | -0.001203 | -29.521 |
| w26 | 59 | 0.016925 | -10.21 |
| w27 | 152 | 0.012535 | 10.015 |
| w28 | 128 | -0.016373 | -13.088 |
| w29 | 203 | 0.011314 | -17.681 |
| w30 | 137 | 0.037633 | -14.279 |
| w31 | 178 | 0.015306 | -21.564 |
| w32 | 135 | 0.031245 | -21.866 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 252 | 0.032894 | 39.382 |
| w17 | 202 | 0.031624 | 1.121 |
| w18 | 162 | 0.007634 | 7.666 |
| w19 | 176 | -0.009943 | -6.704 |
| w20 | 173 | -0.009196 | -23.909 |
| w21 | 126 | 0.010812 | -28.682 |
| w22 | 207 | -0.002277 | 4.114 |
| w23 | 158 | 0.01593 | -32.27 |
| w24 | 248 | 0.012515 | -22.791 |
| w25 | 170 | 0.015322 | -32.57 |
| w26 | 190 | 0.011454 | -22.246 |
| w27 | 270 | 0.014867 | 37.292 |
| w28 | 166 | -0.001402 | -28.429 |
| w29 | 229 | -0.007119 | -24.122 |
| w30 | 170 | -0.000233 | -35.319 |
| w31 | 231 | 0.017436 | -30.625 |
| w32 | 139 | 0.009046 | -19.215 |

