# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.077417 | -4.325 |
| w18 | 4 | 0.089039 | 3.081 |
| w19 | 3 | -0.017189 | 6.668 |
| w20 | 5 | -0.048209 | 0.667 |
| w21 | 4 | -0.03125 | 7.963 |
| w22 | 9 | -0.030845 | 24.625 |
| w23 | 3 | -0.090704 | 2.329 |
| w24 | 9 | -0.255984 | 30.613 |
| w25 | 5 | 0.045686 | 46.587 |
| w26 | 8 | 0.087919 | 5.771 |
| w27 | 5 | -0.091758 | 4.203 |
| w28 | 0 | 0.061543 | 0.0 |
| w29 | 4 | 0.00917 | 6.409 |
| w30 | 1 | 0.085782 | 2.324 |
| w31 | 2 | -0.001137 | 1.53 |
| w32 | 8 | -0.087787 | -10.591 |

