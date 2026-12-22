# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 38 | 0.154066 | 11.959 |
| w18 | 0 | None | 0.0 |
| w19 | 16 | -0.044809 | -6.686 |
| w20 | 47 | 0.034534 | -5.796 |
| w21 | 28 | -0.091976 | -12.865 |
| w22 | 16 | -0.187017 | -17.314 |
| w23 | 7 | 0.014513 | -1.13 |
| w24 | 39 | 0.187206 | 28.697 |
| w25 | 65 | 0.056318 | 25.735 |
| w26 | 83 | -0.011727 | -15.293 |
| w27 | 61 | 0.018186 | 45.341 |
| w28 | 80 | 0.014105 | -18.081 |
| w29 | 45 | -0.021356 | 2.15 |
| w30 | 23 | 0.03778 | -1.176 |
| w31 | 24 | -0.101356 | -8.041 |
| w32 | 0 | None | 0.0 |

