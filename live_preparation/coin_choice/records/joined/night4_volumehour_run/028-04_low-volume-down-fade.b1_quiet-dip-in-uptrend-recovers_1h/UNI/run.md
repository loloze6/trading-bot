# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 158 | 0.005045 | 14.543 |
| w18 | 161 | 0.001612 | -18.466 |
| w19 | 111 | 0.024979 | -10.986 |
| w20 | 132 | -0.011365 | -3.065 |
| w21 | 133 | 0.001603 | -0.326 |
| w22 | 153 | -0.004856 | -17.088 |
| w23 | 111 | 0.042057 | -13.622 |
| w24 | 161 | 0.038383 | -1.757 |
| w25 | 146 | 0.004368 | 8.352 |
| w26 | 98 | -0.006488 | -18.757 |
| w27 | 232 | 0.011809 | 13.383 |
| w28 | 96 | 0.00918 | -4.155 |
| w29 | 160 | -0.024002 | -13.791 |
| w30 | 96 | -0.020663 | -16.22 |
| w31 | 85 | -0.000994 | -14.044 |
| w32 | 209 | 0.009332 | -13.833 |

