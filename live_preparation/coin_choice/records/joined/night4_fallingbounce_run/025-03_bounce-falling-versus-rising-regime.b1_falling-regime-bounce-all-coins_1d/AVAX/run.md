# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 27 | -0.016748 | 31.33 |
| w21 | 21 | 0.053769 | 26.544 |
| w22 | 35 | -0.300754 | -48.698 |
| w23 | 26 | 0.016526 | 42.902 |
| w24 | 33 | 0.181001 | 74.694 |
| w25 | 29 | 0.032519 | 6.716 |
| w26 | 29 | 0.095058 | 27.316 |
| w27 | 36 | 0.074415 | 12.358 |
| w28 | 31 | 0.17786 | 24.73 |
| w29 | 34 | -0.128012 | -0.737 |
| w30 | 29 | 0.005122 | 25.768 |
| w31 | 26 | 0.064827 | 49.499 |
| w32 | 33 | -0.104407 | -34.163 |

