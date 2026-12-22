# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 14 | -0.078667 | -8.4 |
| w18 | 0 | None | 0.0 |
| w19 | 11 | -0.025486 | -1.171 |
| w20 | 9 | -0.20398 | -19.638 |
| w21 | 17 | 0.05694 | 7.403 |
| w22 | 3 | -0.073897 | -2.351 |
| w23 | 7 | 0.227686 | 21.593 |
| w24 | 7 | 0.002858 | -3.246 |
| w25 | 6 | -0.002424 | -2.145 |
| w26 | 15 | 0.143891 | 17.57 |
| w27 | 2 | -0.007562 | -2.425 |
| w28 | 7 | -0.00682 | -1.533 |
| w29 | 4 | -0.011164 | -2.08 |
| w30 | 15 | -0.056805 | -4.805 |
| w31 | 15 | -0.102174 | -7.842 |
| w32 | 4 | -0.069481 | -6.047 |

