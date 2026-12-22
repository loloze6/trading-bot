# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 25 | -0.023779 | 15.579 |
| w16 | 29 | -0.083533 | 100.853 |
| w17 | 25 | -0.061339 | -43.381 |
| w18 | 27 | 0.007967 | 8.447 |
| w19 | 25 | -0.061271 | -15.975 |
| w20 | 24 | -0.103505 | 16.391 |
| w21 | 31 | 0.079906 | 76.214 |
| w22 | 35 | -0.134339 | -25.431 |
| w23 | 39 | 0.007668 | -29.202 |
| w24 | 36 | -0.00752 | 50.342 |
| w25 | 28 | 0.109279 | 32.114 |
| w26 | 38 | 0.095509 | 52.574 |
| w27 | 23 | 0.209483 | 149.914 |
| w28 | 38 | -0.137198 | -21.686 |
| w29 | 41 | -0.143161 | 12.628 |
| w30 | 34 | -0.021308 | -10.221 |
| w31 | 40 | -0.031517 | -4.443 |
| w32 | 41 | -0.036216 | -3.687 |

