# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 21 | 0.010351 | 10.335 |
| w7 | 8 | -0.001209 | -5.59 |
| w8 | 21 | -0.001403 | 12.645 |
| w9 | 26 | -0.01042 | -3.122 |
| w10 | 20 | 0.000192 | 22.961 |
| w11 | 25 | 0.012348 | 27.659 |
| w12 | 30 | 0.014455 | 31.933 |
| w13 | 22 | 0.046048 | -4.195 |
| w14 | 30 | 0.03049 | 16.886 |
| w15 | 23 | -0.008827 | 68.149 |
| w16 | 27 | -0.031197 | -17.371 |
| w17 | 27 | -0.014055 | 0.47 |
| w18 | 19 | 0.021896 | -0.262 |
| w19 | 27 | 0.034868 | 5.972 |
| w20 | 20 | -0.004802 | 14.323 |
| w21 | 26 | 0.006643 | 17.906 |
| w22 | 26 | 0.047499 | -6.786 |
| w23 | 23 | 0.003305 | 2.786 |
| w24 | 19 | 0.040656 | 9.499 |
| w25 | 30 | -0.008581 | 2.079 |
| w26 | 20 | -0.008708 | 22.824 |
| w27 | 27 | 0.013791 | 11.379 |
| w28 | 23 | 0.075613 | -0.773 |
| w29 | 24 | -0.00762 | -2.456 |
| w30 | 21 | -0.010023 | 2.182 |
| w31 | 20 | -0.01413 | -0.129 |
| w32 | 21 | 0.004075 | -6.726 |

