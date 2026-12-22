# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | -0.01317 | 31.276 |
| w8 | 3 | -0.093868 | -15.938 |
| w9 | 3 | 0.01998 | -10.771 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | -0.045191 | 12.132 |
| w12 | 3 | -0.059721 | -30.94 |
| w13 | 6 | -0.022114 | 42.888 |
| w14 | 2 | 0.020501 | -1.67 |
| w15 | 6 | 0.049016 | 15.757 |
| w16 | 5 | -0.11391 | -14.575 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | -0.034274 | 0.0 |
| w19 | 1 | -0.070011 | -2.685 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.072173 | -21.979 |
| w23 | 2 | -0.001708 | -2.184 |
| w24 | 6 | 0.031003 | -4.457 |
| w25 | 3 | -0.096133 | 50.096 |
| w26 | 3 | 0.07875 | -12.524 |
| w27 | 3 | 0.123542 | -5.423 |
| w28 | 5 | 0.237872 | -2.795 |
| w29 | 4 | -0.039981 | 9.507 |
| w30 | 2 | -0.142975 | 1.354 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

