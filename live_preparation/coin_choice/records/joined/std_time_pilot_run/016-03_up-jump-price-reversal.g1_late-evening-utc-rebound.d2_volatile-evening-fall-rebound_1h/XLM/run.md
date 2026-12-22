# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 41 | -0.019679 | 9.179 |
| w9 | 49 | 0.014628 | -12.277 |
| w10 | 30 | -0.003126 | 16.342 |
| w11 | 40 | 0.014424 | 3.348 |
| w12 | 41 | -0.014776 | -17.027 |
| w13 | 51 | -0.019693 | 2.127 |
| w14 | 40 | 0.047113 | 1.627 |
| w15 | 40 | 0.060675 | 24.77 |
| w16 | 45 | 0.006684 | 12.038 |
| w17 | 38 | -0.000439 | 2.813 |
| w18 | 48 | 0.000387 | -1.259 |
| w19 | 31 | 0.035308 | -11.999 |
| w20 | 29 | 0.003763 | -1.903 |
| w21 | 61 | 0.031228 | -1.021 |
| w22 | 45 | -0.032096 | 10.999 |
| w23 | 44 | -0.023835 | -2.885 |
| w24 | 39 | 0.04563 | 2.552 |
| w25 | 56 | -0.04002 | 25.32 |
| w26 | 42 | 0.039876 | 35.806 |
| w27 | 30 | 0.013888 | 11.288 |
| w28 | 35 | 0.028624 | 1.005 |
| w29 | 32 | 0.004378 | 9.592 |
| w30 | 55 | -0.043147 | -8.809 |
| w31 | 49 | -0.012342 | -6.467 |
| w32 | 40 | 0.013874 | -0.914 |

