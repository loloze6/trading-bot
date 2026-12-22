# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 89 | -0.007356 | -10.433 |
| w18 | 136 | -0.009661 | -2.878 |
| w19 | 105 | -0.00302 | -30.065 |
| w20 | 59 | 0.055617 | 10.154 |
| w21 | 71 | -0.000426 | -16.938 |
| w22 | 171 | 0.001949 | 5.088 |
| w23 | 61 | -0.005473 | -25.914 |
| w24 | 154 | 0.000266 | 4.592 |
| w25 | 148 | 0.018247 | -3.865 |
| w26 | 89 | 0.008453 | -12.111 |
| w27 | 171 | 0.030708 | 28.707 |
| w28 | 96 | 0.004943 | -33.476 |
| w29 | 115 | 0.024616 | -9.494 |
| w30 | 106 | -0.016228 | -22.672 |
| w31 | 117 | -0.029238 | -40.536 |
| w32 | 110 | 0.032326 | -7.172 |

