# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 8976 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 2 | 0.008692 | -0.431 |
| w3 | 20 | -0.032522 | 11.205 |
| w4 | 3 | 0.012556 | 2.303 |
| w5 | 0 | None | 0.0 |
| w6 | 6 | -0.004568 | -3.239 |
| w7 | 6 | 0.003483 | -1.72 |
| w8 | 17 | -0.002389 | 9.07 |
| w9 | 13 | -0.006943 | 14.409 |
| w10 | 12 | 0.025687 | 21.579 |
| w11 | 3 | -0.003166 | 17.346 |
| w12 | 9 | 0.016804 | 18.435 |
| w13 | 14 | -2.1e-05 | -6.264 |
| w14 | 10 | 0.009987 | 18.445 |
| w15 | 14 | 0.001806 | 6.981 |
| w16 | 4 | -0.017042 | 3.594 |
| w17 | 5 | 0.030305 | 11.37 |
| w18 | 13 | 0.03714 | -7.36 |
| w19 | 13 | 0.02327 | -1.443 |
| w20 | 11 | 0.006965 | 24.686 |
| w21 | 16 | -0.016712 | -12.472 |
| w22 | 14 | 0.00567 | 1.593 |
| w23 | 19 | 0.011709 | 0.804 |
| w24 | 4 | 0.022521 | 31.744 |
| w25 | 2 | 0.018042 | 3.469 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.019119 | 10.742 |
| w28 | 13 | 0.003714 | 2.506 |
| w29 | 21 | 0.018905 | -8.958 |
| w30 | 10 | -0.027868 | -1.261 |
| w31 | 5 | 0.036097 | -2.682 |
| w32 | 9 | -0.000799 | -3.414 |

