# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 8 | 0.226208 | 22.635 |
| w17 | 9 | -0.070539 | -6.765 |
| w18 | 8 | -0.033435 | -3.524 |
| w19 | 7 | 0.116993 | 3.669 |
| w20 | 6 | 0.002809 | -1.391 |
| w21 | 7 | 0.001262 | -2.675 |
| w22 | 9 | 0.045643 | 7.049 |
| w23 | 3 | -0.08725 | -6.84 |
| w24 | 7 | 0.150888 | 17.204 |
| w25 | 7 | 0.058264 | 1.533 |
| w26 | 7 | 0.027326 | -1.158 |
| w27 | 6 | 0.286285 | 31.935 |
| w28 | 8 | -0.068011 | -4.231 |
| w29 | 7 | 0.212029 | 15.568 |
| w30 | 5 | 0.024457 | -0.585 |
| w31 | 6 | -0.004642 | -2.259 |
| w32 | 4 | -0.057552 | -6.068 |

