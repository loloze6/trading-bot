# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.244712 | 0.734 |
| w2 | 0 | None | 0.0 |
| w3 | 1 | -0.114192 | -0.857 |
| w4 | 0 | -0.070064 | 0.0 |
| w5 | 5 | -0.016126 | -1.714 |
| w6 | 5 | -0.034207 | 8.606 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.096373 | 2.327 |
| w11 | 5 | -0.01835 | -0.772 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.030537 | 0.0 |
| w14 | 2 | -0.05316 | 0.3 |
| w15 | 4 | -0.041525 | 8.088 |
| w16 | 4 | 0.057614 | -4.414 |
| w17 | 4 | -0.064555 | -9.785 |
| w18 | 4 | -0.061271 | -3.626 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | 0.028069 | 0.0 |
| w22 | 5 | -0.140395 | -3.8 |
| w23 | 2 | -0.098727 | -1.075 |
| w24 | 3 | -0.123887 | -7.617 |
| w25 | 4 | -0.076588 | -0.753 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.038964 | 14.468 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.026707 | -2.032 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.131809 | -11.336 |

