# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 7 | 0.053566 | 2.008 |
| w20 | 5 | 0.050007 | 1.387 |
| w21 | 8 | 0.063245 | 4.098 |
| w22 | 7 | 0.163985 | 16.765 |
| w23 | 6 | 0.013515 | -0.307 |
| w24 | 11 | 0.114431 | 26.006 |
| w25 | 8 | -0.003738 | -0.355 |
| w26 | 7 | 0.072763 | 5.641 |
| w27 | 8 | 0.004735 | 1.541 |
| w28 | 7 | 0.261031 | 24.661 |
| w29 | 8 | 0.087183 | 7.888 |
| w30 | 5 | -0.024708 | -2.321 |
| w31 | 7 | -0.035851 | -3.923 |
| w32 | 4 | 0.020507 | 2.31 |

