# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 27 | -0.178925 | -18.154 |
| w19 | 14 | 0.022485 | -3.478 |
| w20 | 30 | 0.007874 | 1.625 |
| w21 | 28 | -0.066882 | -11.524 |
| w22 | 38 | -0.100633 | -14.246 |
| w23 | 33 | -0.067661 | -14.682 |
| w24 | 37 | -0.093592 | 0.267 |
| w25 | 21 | 0.136815 | 51.632 |
| w26 | 21 | -0.060991 | -7.506 |
| w27 | 53 | -0.060017 | 16.015 |
| w28 | 9 | -0.090067 | -3.598 |
| w29 | 49 | -0.081174 | 2.672 |
| w30 | 14 | -0.138191 | -7.769 |
| w31 | 14 | -0.125312 | -5.242 |
| w32 | 45 | -0.005496 | 15.721 |

