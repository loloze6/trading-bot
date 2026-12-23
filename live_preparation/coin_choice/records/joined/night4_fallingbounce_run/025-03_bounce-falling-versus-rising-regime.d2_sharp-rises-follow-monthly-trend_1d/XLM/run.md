# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 5 | 0.094067 | -0.172 |
| w9 | 6 | -0.131293 | -8.877 |
| w10 | 6 | -0.042875 | 10.874 |
| w11 | 5 | 0.049458 | 9.233 |
| w12 | 7 | -0.060998 | -10.824 |
| w13 | 10 | 0.069631 | -3.891 |
| w14 | 7 | -0.097887 | -16.268 |
| w15 | 8 | 0.288332 | 56.142 |
| w16 | 9 | -0.008829 | 4.437 |
| w17 | 7 | 0.05632 | 1.057 |
| w18 | 1 | 0.075205 | 0.598 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | 0.138246 | 16.481 |
| w21 | 7 | 0.052584 | 8.699 |
| w22 | 5 | 0.018079 | -2.686 |
| w23 | 4 | -0.183482 | -7.355 |
| w24 | 4 | -0.145513 | -12.559 |
| w25 | 6 | -0.121977 | -2.31 |
| w26 | 6 | 0.21525 | -0.205 |
| w27 | 4 | 0.384181 | 327.451 |
| w28 | 2 | -0.100295 | 0.852 |
| w29 | 13 | 0.020962 | 27.554 |
| w30 | 6 | 0.061762 | 7.738 |
| w31 | 8 | 0.012203 | 2.621 |
| w32 | 7 | 0.013282 | -15.889 |

