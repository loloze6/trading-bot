# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 1 | 0.089478 | 0.629 |
| w15 | 7 | 0.037444 | 0.87 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.074952 | -5.206 |
| w18 | 4 | -0.002058 | -1.936 |
| w19 | 11 | 0.121049 | 9.471 |
| w20 | 11 | 0.042218 | 3.159 |
| w21 | 10 | -0.005997 | -0.079 |
| w22 | 5 | -0.061321 | -5.628 |
| w23 | 15 | -0.017971 | -1.923 |
| w24 | 5 | -0.017859 | -7.393 |
| w25 | 1 | 0.04819 | 1.201 |
| w26 | 17 | 0.01358 | -1.395 |
| w27 | 3 | 0.045212 | 1.166 |
| w28 | 8 | -0.042749 | -4.272 |
| w29 | 5 | -0.118781 | -9.907 |
| w30 | 16 | -0.081122 | -7.237 |
| w31 | 16 | -0.06336 | -8.683 |
| w32 | 11 | -0.070031 | -7.802 |

