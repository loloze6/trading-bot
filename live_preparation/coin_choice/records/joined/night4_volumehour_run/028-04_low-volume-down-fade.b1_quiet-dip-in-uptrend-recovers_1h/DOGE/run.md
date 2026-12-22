# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 63 | 0.017968 | -3.933 |
| w15 | 116 | 0.009607 | 6.04 |
| w16 | 138 | 0.01905 | 33.064 |
| w17 | 126 | 0.002932 | 0.62 |
| w18 | 139 | -0.007929 | -18.502 |
| w19 | 123 | -0.012305 | -17.454 |
| w20 | 97 | -0.006934 | -10.397 |
| w21 | 93 | 0.040586 | 75.671 |
| w22 | 170 | 0.023241 | -18.465 |
| w23 | 131 | 0.024618 | -21.176 |
| w24 | 142 | 0.00898 | -3.756 |
| w25 | 161 | 0.019934 | 3.558 |
| w26 | 144 | -0.008172 | -5.478 |
| w27 | 193 | 0.01675 | 23.355 |
| w28 | 131 | 0.005354 | -4.912 |
| w29 | 155 | 0.030736 | 7.688 |
| w30 | 131 | -0.016441 | -23.422 |
| w31 | 146 | 0.004514 | -13.733 |
| w32 | 108 | 0.018422 | -15.873 |

