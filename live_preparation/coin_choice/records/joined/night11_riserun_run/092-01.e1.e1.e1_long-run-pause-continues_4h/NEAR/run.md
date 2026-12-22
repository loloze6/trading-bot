# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 18 | 0.017596 | -4.779 |
| w23 | 4 | -0.01194 | -2.891 |
| w24 | 6 | -0.006185 | 45.33 |
| w25 | 21 | 0.003363 | 23.088 |
| w26 | 15 | 0.009936 | -2.177 |
| w27 | 16 | -0.039907 | 4.769 |
| w28 | 17 | -0.020839 | 19.587 |
| w29 | 18 | -0.061515 | -5.014 |
| w30 | 13 | -0.062287 | -10.038 |
| w31 | 12 | -0.028791 | -5.175 |
| w32 | 19 | -0.013943 | 4.448 |

