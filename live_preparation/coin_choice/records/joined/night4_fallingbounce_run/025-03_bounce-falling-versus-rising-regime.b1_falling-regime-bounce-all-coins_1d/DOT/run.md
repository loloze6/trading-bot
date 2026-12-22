# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 23 | -0.002038 | 42.994 |
| w17 | 33 | 0.046396 | -12.962 |
| w18 | 28 | -0.042511 | -11.754 |
| w19 | 32 | -0.110017 | -3.195 |
| w20 | 26 | 0.144956 | 24.772 |
| w21 | 26 | 0.097408 | 28.339 |
| w22 | 29 | -0.262521 | -44.259 |
| w23 | 30 | 0.051929 | 39.985 |
| w24 | 38 | 0.065396 | -25.636 |
| w25 | 25 | 0.091172 | 18.269 |
| w26 | 25 | 0.131054 | 14.991 |
| w27 | 32 | 0.154373 | -25.291 |
| w28 | 33 | 0.117766 | -15.482 |
| w29 | 32 | 0.024029 | -11.231 |
| w30 | 26 | -0.009992 | -20.987 |
| w31 | 20 | -0.001926 | 34.444 |
| w32 | 30 | -0.216732 | -26.498 |

