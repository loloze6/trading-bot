# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | -0.160715 | -5.757 |
| w16 | 13 | -0.032928 | 43.687 |
| w17 | 2 | 0.015041 | 5.575 |
| w18 | 3 | -0.073619 | -2.455 |
| w19 | 2 | 0.052763 | 3.121 |
| w20 | 4 | -0.12824 | -3.496 |
| w21 | 6 | 0.009576 | -15.699 |
| w22 | 5 | -0.073674 | -4.201 |
| w23 | 10 | 0.10843 | -9.12 |
| w24 | 12 | -0.060586 | -11.03 |
| w25 | 8 | -0.06028 | -13.212 |
| w26 | 10 | 0.017929 | 2.248 |
| w27 | 10 | -0.147708 | 0.436 |
| w28 | 6 | -0.03923 | -2.437 |
| w29 | 9 | -0.179435 | -20.704 |
| w30 | 0 | -0.007767 | 0.0 |
| w31 | 12 | -0.13945 | -3.689 |
| w32 | 7 | 0.046209 | -8.073 |

