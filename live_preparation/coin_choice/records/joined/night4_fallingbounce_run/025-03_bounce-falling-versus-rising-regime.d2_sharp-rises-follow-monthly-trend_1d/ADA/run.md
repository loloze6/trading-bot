# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | 0.09862 | 17.221 |
| w11 | 2 | -0.08282 | 3.22 |
| w12 | 5 | 0.074764 | 0.567 |
| w13 | 9 | 0.03227 | 11.97 |
| w14 | 9 | 0.017262 | 15.876 |
| w15 | 11 | 0.101219 | 8.132 |
| w16 | 9 | -0.004901 | 44.679 |
| w17 | 9 | 0.063188 | 32.257 |
| w18 | 4 | 0.063512 | 16.734 |
| w19 | 7 | -0.085699 | -7.742 |
| w20 | 5 | 0.10766 | 13.835 |
| w21 | 3 | -0.014922 | 0.091 |
| w22 | 9 | -0.023409 | -2.732 |
| w23 | 2 | -0.146942 | -5.304 |
| w24 | 7 | -0.007136 | 66.552 |
| w25 | 2 | 0.072017 | 1.901 |
| w26 | 0 | -0.028436 | 0.0 |
| w27 | 7 | 0.306406 | 67.886 |
| w28 | 5 | -0.083233 | -1.478 |
| w29 | 12 | -0.007241 | 23.624 |
| w30 | 4 | -0.034212 | 5.816 |
| w31 | 6 | 0.028947 | 2.405 |
| w32 | 14 | -0.054123 | -18.012 |

