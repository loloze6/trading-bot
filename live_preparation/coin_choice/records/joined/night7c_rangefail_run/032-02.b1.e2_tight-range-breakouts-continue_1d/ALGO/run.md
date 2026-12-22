# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 121 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 6 | -0.082006 | 12.02 |
| w17 | 2 | 0.097274 | -0.248 |
| w18 | 2 | 0.035596 | 6.733 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | -0.092383 | 0.0 |
| w22 | 0 | -0.127574 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.029892 | 10.1 |
| w25 | 2 | 0.052194 | 0.016 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.010183 | 3.816 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.046839 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | -0.042001 | 0.0 |
| w32 | 0 | -0.057597 | 0.0 |

