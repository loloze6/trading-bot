# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.016156 | -0.43 |
| w2 | 1 | 0.249198 | 25.56 |
| w3 | 11 | 0.022058 | 28.279 |
| w4 | 4 | 0.03141 | 0.148 |
| w5 | 8 | 0.048744 | 15.24 |
| w6 | 4 | 0.081673 | 6.227 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | -0.075916 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.035727 | 0.718 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.022276 | 0.935 |
| w14 | 4 | -0.300606 | -8.07 |
| w15 | 2 | -0.04984 | 8.455 |
| w16 | 2 | -0.06951 | -21.521 |
| w17 | 4 | -0.018956 | 1.851 |
| w18 | 4 | -0.16011 | 0.286 |
| w19 | 2 | 0.035515 | -2.346 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.000559 | 9.087 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.088566 | 1.889 |
| w25 | 7 | -0.064371 | 0.998 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.000547 | 23.416 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.092794 | -1.702 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.054924 | 0.154 |
| w32 | 4 | 0.225121 | 7.305 |

