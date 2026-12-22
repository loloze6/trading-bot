# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 24 | 0.005963 | 4.492 |
| w9 | 25 | 0.014036 | -9.328 |
| w10 | 24 | 0.009395 | 3.426 |
| w11 | 23 | 0.03024 | 2.762 |
| w12 | 22 | -0.012188 | 43.474 |
| w13 | 30 | 0.014334 | 1.559 |
| w14 | 34 | 0.000961 | -0.982 |
| w15 | 29 | -0.034206 | 77.195 |
| w16 | 29 | -0.009751 | -12.065 |
| w17 | 28 | -0.025677 | -4.174 |
| w18 | 22 | 0.018575 | -8.346 |
| w19 | 29 | 0.009554 | 5.488 |
| w20 | 25 | 0.018233 | 10.723 |
| w21 | 26 | -0.000999 | 3.059 |
| w22 | 27 | 0.034391 | -5.378 |
| w23 | 29 | -0.005393 | 9.467 |
| w24 | 24 | 0.024771 | -4.869 |
| w25 | 28 | 0.02849 | 1.672 |
| w26 | 27 | 0.008901 | -5.731 |
| w27 | 26 | -0.001169 | 18.344 |
| w28 | 26 | 0.079826 | -9.365 |
| w29 | 21 | 0.055344 | -4.652 |
| w30 | 13 | -0.012761 | -3.597 |
| w31 | 28 | -0.052734 | -14.522 |
| w32 | 23 | 0.010737 | 13.517 |

