# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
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
| w19 | 112 | -0.016949 | -8.82 |
| w20 | 151 | 0.037642 | -7.76 |
| w21 | 78 | 0.016417 | -5.018 |
| w22 | 189 | -0.007208 | -12.274 |
| w23 | 112 | 0.02971 | -18.104 |
| w24 | 160 | 0.026339 | 27.902 |
| w25 | 180 | 0.032219 | -0.8 |
| w26 | 134 | -0.001991 | -13.593 |
| w27 | 130 | 0.002375 | 40.852 |
| w28 | 139 | -0.024003 | -19.629 |
| w29 | 176 | -0.001705 | -2.497 |
| w30 | 112 | -0.004411 | -14.713 |
| w31 | 179 | 0.006232 | -32.608 |
| w32 | 187 | -0.018799 | -19.734 |

