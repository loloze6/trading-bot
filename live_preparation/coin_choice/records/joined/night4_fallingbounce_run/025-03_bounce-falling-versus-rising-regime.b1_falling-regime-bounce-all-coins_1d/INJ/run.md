# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 21 | 0.114927 | -7.523 |
| w20 | 28 | -0.007915 | -5.322 |
| w21 | 26 | 0.007693 | 4.116 |
| w22 | 36 | -0.054569 | -19.761 |
| w23 | 27 | 0.054749 | -19.802 |
| w24 | 39 | 0.014773 | 27.372 |
| w25 | 27 | -0.015611 | -8.449 |
| w26 | 27 | 0.033208 | 7.973 |
| w27 | 36 | 0.104678 | 26.58 |
| w28 | 26 | 0.137901 | 13.58 |
| w29 | 42 | 0.047356 | -22.12 |
| w30 | 24 | -0.005974 | 34.051 |
| w31 | 30 | -0.037793 | 16.284 |
| w32 | 24 | -0.100626 | 48.424 |

