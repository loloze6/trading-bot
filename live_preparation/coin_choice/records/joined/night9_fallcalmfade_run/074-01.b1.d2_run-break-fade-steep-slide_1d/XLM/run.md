# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 5 | 0.069816 | 3.107 |
| w9 | 7 | 0.061886 | 5.341 |
| w10 | 6 | -0.022306 | -3.13 |
| w11 | 9 | -0.146589 | -12.352 |
| w12 | 8 | 0.050102 | 3.936 |
| w13 | 6 | 0.099278 | 3.211 |
| w14 | 1 | -0.03357 | -1.605 |
| w15 | 6 | 0.052954 | 2.352 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.057385 | 0.859 |
| w18 | 4 | 0.031492 | 1.342 |
| w19 | 10 | 0.02342 | 0.911 |
| w20 | 8 | -0.015483 | -0.27 |
| w21 | 9 | 0.025305 | 0.776 |
| w22 | 1 | 0.013429 | -0.009 |
| w23 | 2 | -0.009747 | -2.846 |
| w24 | 7 | 0.027625 | -1.452 |
| w25 | 1 | -0.006984 | -0.567 |
| w26 | 11 | 0.096505 | 6.139 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | -0.034854 | -2.72 |
| w29 | 4 | -0.032444 | -4.289 |
| w30 | 16 | -0.077081 | -7.987 |
| w31 | 11 | -0.097007 | -8.942 |
| w32 | 4 | -0.01414 | -3.499 |

