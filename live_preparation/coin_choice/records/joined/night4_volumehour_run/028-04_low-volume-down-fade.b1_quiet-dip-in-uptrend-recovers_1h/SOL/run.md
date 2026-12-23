# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 156 | 0.024146 | 14.408 |
| w20 | 145 | 0.007735 | 7.672 |
| w21 | 133 | 0.009038 | -10.448 |
| w22 | 179 | 0.029811 | 24.663 |
| w23 | 183 | 0.017863 | 58.907 |
| w24 | 281 | 0.039611 | 69.249 |
| w25 | 199 | 0.016442 | 34.391 |
| w26 | 189 | 0.016462 | -10.0 |
| w27 | 194 | 0.009586 | 37.13 |
| w28 | 144 | 0.00387 | -11.39 |
| w29 | 215 | -0.013104 | -25.588 |
| w30 | 136 | -0.03777 | -24.104 |
| w31 | 202 | -0.001269 | -23.158 |
| w32 | 177 | 0.004985 | 18.703 |

