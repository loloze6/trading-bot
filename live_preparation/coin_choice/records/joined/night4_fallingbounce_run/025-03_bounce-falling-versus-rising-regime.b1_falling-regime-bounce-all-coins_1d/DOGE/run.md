# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 23 | 0.16651 | 87.409 |
| w15 | 24 | 0.016111 | -48.282 |
| w16 | 19 | 0.061667 | 272.276 |
| w17 | 23 | 0.104181 | -12.315 |
| w18 | 27 | 0.021412 | 31.259 |
| w19 | 26 | -0.262851 | -27.684 |
| w20 | 22 | 0.042549 | 9.479 |
| w21 | 32 | 0.104477 | -71.39 |
| w22 | 27 | -0.026675 | 7.362 |
| w23 | 26 | -0.000347 | 25.123 |
| w24 | 34 | -0.050506 | -28.944 |
| w25 | 29 | 0.025769 | 73.566 |
| w26 | 26 | 0.100303 | 38.635 |
| w27 | 38 | 0.315157 | 72.079 |
| w28 | 29 | 0.130277 | 15.078 |
| w29 | 35 | -0.002222 | 8.975 |
| w30 | 31 | 0.104571 | 2.036 |
| w31 | 30 | 0.027994 | 40.168 |
| w32 | 27 | -0.25575 | -39.409 |

