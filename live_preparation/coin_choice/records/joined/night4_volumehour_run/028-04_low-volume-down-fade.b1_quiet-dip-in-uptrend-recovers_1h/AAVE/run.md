# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 136 | -0.012798 | -21.79 |
| w18 | 146 | 0.017674 | -12.18 |
| w19 | 129 | 0.010701 | 7.027 |
| w20 | 123 | 0.018372 | 4.982 |
| w21 | 87 | -0.001713 | -13.968 |
| w22 | 129 | -0.021451 | -7.561 |
| w23 | 68 | -0.000659 | -6.014 |
| w24 | 147 | -0.013434 | -28.854 |
| w25 | 174 | -0.011999 | -17.469 |
| w26 | 158 | -0.008059 | -22.455 |
| w27 | 194 | 0.022075 | 28.094 |
| w28 | 130 | -0.000543 | -3.432 |
| w29 | 231 | 0.02147 | -14.096 |
| w30 | 94 | 0.014251 | -10.912 |
| w31 | 106 | 0.005697 | -21.319 |
| w32 | 138 | 0.004537 | -14.888 |

