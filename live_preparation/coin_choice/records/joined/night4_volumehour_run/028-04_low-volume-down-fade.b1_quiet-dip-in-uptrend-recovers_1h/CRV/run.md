# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 215 | 0.01032 | 31.937 |
| w17 | 137 | 0.000781 | -5.146 |
| w18 | 210 | 0.020346 | 28.537 |
| w19 | 130 | 0.00019 | -3.571 |
| w20 | 124 | 0.038783 | -10.06 |
| w21 | 85 | -0.00733 | -28.726 |
| w22 | 143 | 0.010551 | 2.784 |
| w23 | 79 | -0.001382 | -1.606 |
| w24 | 147 | 0.038565 | -11.442 |
| w25 | 139 | -0.002706 | -9.523 |
| w26 | 107 | -0.017105 | -27.947 |
| w27 | 239 | 0.038004 | 31.347 |
| w28 | 127 | 0.015592 | -28.46 |
| w29 | 133 | 0.009529 | -23.174 |
| w30 | 116 | -0.003109 | -21.3 |
| w31 | 159 | -0.020095 | -25.827 |
| w32 | 178 | -0.018277 | -16.817 |

