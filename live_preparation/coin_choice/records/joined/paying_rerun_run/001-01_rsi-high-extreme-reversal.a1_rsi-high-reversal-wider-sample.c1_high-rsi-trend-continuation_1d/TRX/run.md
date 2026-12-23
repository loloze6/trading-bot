# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 54 | -0.016999 | 60.048 |
| w17 | 23 | 0.062776 | 14.109 |
| w18 | 34 | -0.111454 | -20.37 |
| w19 | 16 | -0.008867 | -5.23 |
| w20 | 43 | -0.110929 | -13.803 |
| w21 | 23 | -0.137091 | -17.245 |
| w22 | 56 | -0.11185 | -8.421 |
| w23 | 38 | -0.043223 | 2.024 |
| w24 | 50 | -0.077236 | 27.047 |
| w25 | 27 | 0.107254 | 32.134 |
| w26 | 45 | 0.051746 | 38.858 |
| w27 | 55 | 0.094812 | 178.877 |
| w28 | 44 | -0.255928 | -28.392 |
| w29 | 63 | -0.034128 | 37.888 |
| w30 | 15 | -0.138505 | -7.468 |
| w31 | 54 | -0.005013 | 17.346 |
| w32 | 38 | 0.074903 | 9.453 |

