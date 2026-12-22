# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 11 | -0.077196 | -11.491 |
| w13 | 10 | 0.015303 | 2.189 |
| w14 | 14 | 0.035767 | 0.254 |
| w15 | 6 | -0.017744 | 1.085 |
| w16 | 9 | -0.034947 | -0.136 |
| w17 | 13 | 0.0162 | -9.04 |
| w18 | 5 | -0.004808 | -13.096 |
| w19 | 4 | 0.012294 | -1.657 |
| w20 | 8 | -0.016702 | 13.083 |
| w21 | 2 | -0.022592 | 4.348 |
| w22 | 4 | 0.022577 | 11.59 |
| w23 | 4 | -0.010213 | -1.531 |
| w24 | 6 | -0.027871 | -11.857 |
| w25 | 2 | 0.028271 | 1.345 |
| w26 | 5 | 0.065246 | -1.794 |
| w27 | 12 | 0.003701 | 2.376 |
| w28 | 10 | 0.068294 | -4.363 |
| w29 | 5 | -0.020481 | -11.743 |
| w30 | 10 | 0.003694 | 1.584 |
| w31 | 4 | -0.024735 | 0.273 |
| w32 | 10 | -0.029898 | 5.262 |

