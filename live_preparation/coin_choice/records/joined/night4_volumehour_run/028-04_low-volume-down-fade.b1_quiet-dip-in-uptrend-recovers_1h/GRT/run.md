# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 152 | 0.004513 | -6.364 |
| w18 | 156 | 0.03701 | 20.044 |
| w19 | 86 | 0.024432 | -26.384 |
| w20 | 88 | 0.007295 | -9.625 |
| w21 | 44 | 0.042725 | -3.635 |
| w22 | 146 | 0.008515 | -17.435 |
| w23 | 69 | -0.004624 | -9.379 |
| w24 | 123 | -0.029389 | -26.589 |
| w25 | 153 | 0.007976 | 20.506 |
| w26 | 124 | -0.021428 | -28.212 |
| w27 | 182 | 0.020237 | 11.239 |
| w28 | 111 | -0.00982 | -21.808 |
| w29 | 114 | -0.034755 | -34.536 |
| w30 | 72 | -0.003574 | -21.782 |
| w31 | 106 | 0.00268 | -30.261 |
| w32 | 131 | 0.023225 | -8.655 |

