# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 121 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | 0.017838 | 0.0 |
| w10 | 2 | -0.083755 | -2.122 |
| w11 | 0 | 0.097857 | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.094982 | 3.047 |
| w14 | 2 | 0.192524 | 8.199 |
| w15 | 3 | 0.150661 | 57.781 |
| w16 | 3 | 0.011136 | 9.884 |
| w17 | 0 | 0.086432 | 0.0 |
| w18 | 2 | -0.133383 | -8.371 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.055202 | 3.385 |
| w22 | 3 | -0.180347 | 1.206 |
| w23 | 1 | -0.155368 | -0.404 |
| w24 | 4 | 0.061387 | 14.945 |
| w25 | 0 | -0.127863 | 0.0 |
| w26 | 0 | 0.009746 | 0.0 |
| w27 | 2 | 0.246211 | 12.379 |
| w28 | 2 | 0.050604 | -0.344 |
| w29 | 2 | 0.173566 | 3.416 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | 0.384603 | 0.0 |

