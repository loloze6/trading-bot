# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 29 | 0.00419 | 36.087 |
| w17 | 36 | -0.177973 | -40.573 |
| w18 | 33 | 0.087181 | 50.895 |
| w19 | 31 | -0.156888 | -13.748 |
| w20 | 27 | -0.067251 | 1.271 |
| w21 | 22 | 0.016014 | 22.502 |
| w22 | 28 | -0.182275 | -37.627 |
| w23 | 29 | 0.03464 | 38.356 |
| w24 | 33 | -0.060898 | -47.837 |
| w25 | 30 | -0.046758 | 18.511 |
| w26 | 26 | 0.013134 | -11.176 |
| w27 | 29 | 0.161187 | 80.733 |
| w28 | 27 | 0.003722 | -27.548 |
| w29 | 30 | 0.075995 | -29.07 |
| w30 | 26 | 0.039047 | 11.073 |
| w31 | 29 | 0.00363 | 27.251 |
| w32 | 27 | -0.041901 | -35.429 |

