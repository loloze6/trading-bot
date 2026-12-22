# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | 0.017071 | 2.929 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.011664 | -11.906 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.057841 | -35.459 |
| w22 | 4 | -0.127532 | -11.136 |
| w23 | 2 | -0.143768 | -3.632 |
| w24 | 7 | -0.082031 | 9.608 |
| w25 | 3 | 0.022292 | 18.119 |
| w26 | 2 | -0.072655 | 0.16 |
| w27 | 2 | 0.218573 | 20.395 |
| w28 | 2 | 0.078954 | -2.582 |
| w29 | 5 | -0.037781 | -13.149 |
| w30 | 2 | -0.132069 | 11.663 |
| w31 | 2 | 0.00593 | 0.777 |
| w32 | 1 | -0.054651 | -1.524 |

