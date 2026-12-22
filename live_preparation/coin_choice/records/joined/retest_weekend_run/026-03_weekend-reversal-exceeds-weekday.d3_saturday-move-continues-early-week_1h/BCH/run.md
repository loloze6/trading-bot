# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 23 | 0.005176 | -6.466 |
| w8 | 24 | -0.003805 | 6.152 |
| w9 | 26 | -0.011239 | 6.152 |
| w10 | 23 | 0.03619 | -14.292 |
| w11 | 24 | 0.001549 | 2.648 |
| w12 | 26 | -0.005983 | 20.342 |
| w13 | 28 | 0.025181 | -16.981 |
| w14 | 24 | 0.021102 | 33.095 |
| w15 | 28 | 0.014117 | 23.3 |
| w16 | 24 | -0.00393 | -18.631 |
| w17 | 26 | 0.021464 | 0.055 |
| w18 | 29 | 0.010566 | -18.61 |
| w19 | 25 | 0.014825 | 17.648 |
| w20 | 22 | 0.006452 | 16.643 |
| w21 | 24 | -0.001634 | -3.689 |
| w22 | 23 | 0.023243 | 5.663 |
| w23 | 26 | -0.016047 | -0.192 |
| w24 | 28 | 0.002502 | 8.218 |
| w25 | 32 | 0.014703 | -3.816 |
| w26 | 24 | 0.012409 | 12.832 |
| w27 | 33 | 0.022224 | 16.92 |
| w28 | 26 | 0.05846 | -11.746 |
| w29 | 32 | 0.00541 | -2.887 |
| w30 | 26 | 0.005949 | -2.642 |
| w31 | 23 | 0.007712 | -12.469 |
| w32 | 22 | -0.010063 | 4.571 |

