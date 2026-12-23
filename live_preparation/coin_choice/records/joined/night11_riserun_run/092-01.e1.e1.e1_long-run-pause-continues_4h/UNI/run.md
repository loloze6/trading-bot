# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.01943 | 3.674 |
| w18 | 17 | -0.013915 | 7.724 |
| w19 | 17 | -0.034573 | 6.456 |
| w20 | 10 | 0.003665 | 9.318 |
| w21 | 13 | -0.075504 | 4.817 |
| w22 | 11 | -0.002255 | 1.006 |
| w23 | 13 | -0.007569 | -0.503 |
| w24 | 8 | -0.011739 | 10.75 |
| w25 | 19 | 0.049611 | -3.087 |
| w26 | 10 | 0.005407 | 3.423 |
| w27 | 15 | -0.048599 | 4.415 |
| w28 | 12 | 0.001235 | -4.418 |
| w29 | 24 | 0.016514 | 0.049 |
| w30 | 9 | 0.007081 | -20.226 |
| w31 | 16 | -0.005475 | -23.874 |
| w32 | 12 | 0.034473 | 17.688 |

