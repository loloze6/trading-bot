# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 243 | 0.044815 | 27.745 |
| w17 | 283 | 0.010954 | 17.204 |
| w18 | 197 | -0.009357 | -17.312 |
| w19 | 149 | 0.013765 | -22.022 |
| w20 | 147 | -0.006363 | -28.78 |
| w21 | 107 | -0.03959 | -45.09 |
| w22 | 178 | -0.014149 | -20.576 |
| w23 | 104 | 0.004518 | -22.167 |
| w24 | 224 | 0.003142 | -36.533 |
| w25 | 154 | 0.008697 | -6.397 |
| w26 | 135 | 0.000119 | -24.147 |
| w27 | 182 | 0.019728 | 9.074 |
| w28 | 138 | -0.002728 | -23.879 |
| w29 | 153 | -0.004796 | -24.573 |
| w30 | 115 | -0.003121 | -16.819 |
| w31 | 140 | -0.00908 | -30.816 |
| w32 | 127 | 0.017307 | -24.535 |

