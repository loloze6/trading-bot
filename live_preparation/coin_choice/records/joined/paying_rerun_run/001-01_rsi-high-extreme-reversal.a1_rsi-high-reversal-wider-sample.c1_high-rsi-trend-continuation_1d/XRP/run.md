# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 17 | 0.072908 | 6.078 |
| w8 | 8 | -0.019321 | -2.385 |
| w9 | 26 | 0.029008 | 3.097 |
| w10 | 18 | -0.137373 | -17.95 |
| w11 | 31 | 0.001963 | 1.881 |
| w12 | 27 | -0.084906 | -11.512 |
| w13 | 34 | 0.006355 | 7.861 |
| w14 | 37 | 0.058019 | 33.041 |
| w15 | 31 | 0.207651 | 141.228 |
| w16 | 39 | 0.028067 | 65.04 |
| w17 | 30 | 0.038349 | 14.929 |
| w18 | 31 | -0.111773 | -15.895 |
| w19 | 27 | -0.074642 | -12.591 |
| w20 | 18 | 0.003537 | -4.546 |
| w21 | 26 | -0.015387 | -0.496 |
| w22 | 38 | -0.091446 | -8.2 |
| w23 | 18 | -0.070296 | -6.546 |
| w24 | 28 | 0.013698 | 17.746 |
| w25 | 27 | -0.055372 | -8.721 |
| w26 | 23 | 0.027658 | 10.707 |
| w27 | 26 | 0.347114 | 297.541 |
| w28 | 27 | -0.121724 | -11.745 |
| w29 | 32 | 0.097848 | 36.429 |
| w30 | 15 | -0.05879 | -6.6 |
| w31 | 23 | -0.019571 | -6.117 |
| w32 | 15 | 0.112235 | 15.549 |

