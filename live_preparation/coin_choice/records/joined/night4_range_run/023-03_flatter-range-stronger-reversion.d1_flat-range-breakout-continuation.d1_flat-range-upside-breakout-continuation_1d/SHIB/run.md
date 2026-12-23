# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 34 | -0.033602 | -10.959 |
| w21 | 17 | 0.017338 | -19.929 |
| w22 | 32 | 0.029478 | 23.23 |
| w23 | 32 | 0.011266 | -4.713 |
| w24 | 32 | 0.094744 | 39.35 |
| w25 | 24 | -0.032677 | 22.398 |
| w26 | 17 | -0.1288 | -24.96 |
| w27 | 39 | 0.115194 | 50.992 |
| w28 | 18 | -0.049984 | -23.3 |
| w29 | 26 | 0.06126 | 4.44 |
| w30 | 9 | 0.001213 | -7.839 |
| w31 | 36 | -0.068203 | -12.696 |
| w32 | 25 | 0.06726 | 15.823 |

