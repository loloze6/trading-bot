# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 171 | 0.044606 | 33.182 |
| w15 | 133 | -0.010114 | -9.945 |
| w16 | 280 | 0.001648 | 42.853 |
| w17 | 188 | 0.011786 | -17.332 |
| w18 | 155 | 0.013722 | -7.429 |
| w19 | 131 | 0.008888 | -24.226 |
| w20 | 103 | -0.000434 | -6.883 |
| w21 | 115 | 0.005435 | 33.885 |
| w22 | 162 | 0.009595 | -28.184 |
| w23 | 66 | 0.009642 | -13.925 |
| w24 | 190 | 0.001183 | -9.389 |
| w25 | 141 | 0.01113 | 11.752 |
| w26 | 121 | 0.031845 | -14.681 |
| w27 | 181 | 0.00468 | 47.788 |
| w28 | 145 | -0.011278 | -17.416 |
| w29 | 142 | 0.021063 | -2.466 |
| w30 | 89 | 0.026139 | -9.406 |
| w31 | 102 | -0.007834 | -12.589 |
| w32 | 140 | 0.01167 | -26.702 |

