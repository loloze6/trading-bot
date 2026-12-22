# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 27 | -0.110332 | -26.548 |
| w23 | 26 | 0.065025 | 58.991 |
| w24 | 29 | 0.03952 | -13.874 |
| w25 | 26 | -0.184216 | 41.733 |
| w26 | 32 | 0.025044 | 4.141 |
| w27 | 28 | -0.035004 | 20.441 |
| w28 | 32 | 0.12896 | 29.755 |
| w29 | 35 | -0.17088 | -4.617 |
| w30 | 33 | -0.183099 | -10.191 |
| w31 | 25 | 0.04989 | 11.203 |
| w32 | 26 | 0.133232 | 78.416 |

