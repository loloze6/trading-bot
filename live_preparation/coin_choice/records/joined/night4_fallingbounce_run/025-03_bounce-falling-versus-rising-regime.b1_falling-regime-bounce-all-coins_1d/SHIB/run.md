# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 23 | 0.085631 | -38.004 |
| w21 | 27 | -0.133954 | -38.699 |
| w22 | 38 | -0.05207 | -36.926 |
| w23 | 33 | -0.154242 | -8.061 |
| w24 | 31 | -0.083198 | -29.875 |
| w25 | 30 | 0.231857 | 174.573 |
| w26 | 23 | 0.096706 | 36.705 |
| w27 | 33 | 0.130805 | -23.111 |
| w28 | 29 | 0.129817 | 5.648 |
| w29 | 32 | -0.081163 | 0.234 |
| w30 | 34 | -0.068192 | -8.065 |
| w31 | 27 | 0.014845 | 22.929 |
| w32 | 28 | -0.263896 | -50.692 |

