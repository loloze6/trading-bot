# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.106533 | 54.674 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.039048 | 19.86 |
| w25 | 2 | -0.004723 | -0.287 |
| w26 | 2 | -0.029104 | -6.698 |
| w27 | 3 | 0.008856 | -7.776 |
| w28 | 1 | -0.01637 | -0.16 |
| w29 | 2 | 0.09514 | -6.887 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.080616 | 3.688 |
| w32 | 5 | 0.143222 | -11.254 |

