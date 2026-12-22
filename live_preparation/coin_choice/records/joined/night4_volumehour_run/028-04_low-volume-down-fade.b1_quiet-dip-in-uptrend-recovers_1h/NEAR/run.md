# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 135 | 0.029286 | -3.287 |
| w23 | 54 | -0.008087 | -12.027 |
| w24 | 120 | 0.00194 | -15.798 |
| w25 | 221 | 0.037118 | 62.023 |
| w26 | 132 | 0.010299 | 3.622 |
| w27 | 148 | 0.010785 | 8.237 |
| w28 | 146 | 0.013964 | -23.379 |
| w29 | 138 | -0.016678 | -2.509 |
| w30 | 136 | -0.030765 | -11.302 |
| w31 | 147 | 0.007406 | -16.331 |
| w32 | 137 | -0.008573 | 1.33 |

