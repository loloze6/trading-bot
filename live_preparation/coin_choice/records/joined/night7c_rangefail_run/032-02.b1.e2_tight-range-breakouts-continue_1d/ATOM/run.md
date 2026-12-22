# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 4 | -0.070181 | -2.802 |
| w13 | 1 | -0.015609 | -3.483 |
| w14 | 7 | 0.056127 | 4.643 |
| w15 | 1 | None | -0.037 |
| w16 | 3 | -0.070246 | -17.516 |
| w17 | 4 | 0.035814 | -1.092 |
| w18 | 2 | -0.08176 | 1.432 |
| w19 | 0 | 0.011318 | 0.0 |
| w20 | 1 | -0.022031 | -2.739 |
| w21 | 3 | 0.21179 | 1.908 |
| w22 | 0 | 0.044423 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.062457 | 0.0 |
| w25 | 2 | -0.096326 | 0.37 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.035918 | 21.417 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.029132 | -2.256 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

