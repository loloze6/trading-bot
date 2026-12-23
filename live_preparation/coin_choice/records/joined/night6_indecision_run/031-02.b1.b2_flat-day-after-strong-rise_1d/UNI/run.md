# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.11652 | -1.94 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.09545 | -5.023 |
| w21 | 3 | 0.04764 | -3.721 |
| w22 | 4 | -0.118862 | -5.926 |
| w23 | 3 | 0.047155 | 26.326 |
| w24 | 4 | 0.046803 | 17.22 |
| w25 | 2 | -0.063906 | 12.799 |
| w26 | 2 | -0.097454 | -7.86 |
| w27 | 7 | -0.015836 | -6.565 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.002218 | -16.434 |
| w30 | 4 | 0.064263 | -7.67 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.094252 | -9.651 |

