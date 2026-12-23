# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 395 days asked); w4 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 8940 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 2 | -0.002507 | 1.653 |
| w6 | 10 | 0.021892 | 5.601 |
| w7 | 0 | -0.010483 | 0.0 |
| w8 | 0 | -0.001678 | 0.0 |
| w9 | 0 | -0.003834 | 0.0 |
| w10 | 10 | 0.020003 | 0.052 |
| w11 | 8 | -0.005234 | 15.787 |
| w12 | 17 | 0.015998 | 19.99 |
| w13 | 6 | 0.013221 | 2.278 |
| w14 | 12 | 0.017692 | 6.85 |
| w15 | 10 | -0.029304 | 6.009 |
| w16 | 2 | -0.009766 | 2.407 |
| w17 | 10 | -0.007605 | 3.836 |
| w18 | 10 | 0.047157 | -0.312 |
| w19 | 10 | 0.045154 | 3.259 |
| w20 | 8 | 0.039057 | 17.955 |
| w21 | 13 | -0.03179 | -1.729 |
| w22 | 13 | 0.034076 | 7.015 |
| w23 | 17 | 0.024352 | -0.449 |
| w24 | 8 | 0.016937 | 11.929 |
| w25 | 4 | 0.006828 | 7.968 |
| w26 | 2 | -0.003082 | 0.543 |
| w27 | 7 | 0.002971 | 3.169 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.006904 | -1.006 |
| w30 | 6 | 0.012192 | -1.87 |
| w31 | 17 | -0.011493 | 0.013 |
| w32 | 16 | 0.008495 | 0.322 |

