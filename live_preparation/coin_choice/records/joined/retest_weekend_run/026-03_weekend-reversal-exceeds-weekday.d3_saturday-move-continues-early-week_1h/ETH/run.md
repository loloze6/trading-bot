# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 1441 bars asked, 768 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 27 | 0.00025 | 4.275 |
| w3 | 28 | 0.014101 | 13.572 |
| w4 | 29 | -0.016522 | 24.374 |
| w5 | 25 | -0.005965 | -10.673 |
| w6 | 30 | 0.035776 | 36.678 |
| w7 | 12 | 0.013031 | 0.204 |
| w8 | 23 | -0.014103 | 12.44 |
| w9 | 30 | 0.072343 | 1.826 |
| w10 | 22 | 0.038409 | -1.264 |
| w11 | 23 | 0.023506 | 15.752 |
| w12 | 25 | 0.016619 | 30.439 |
| w13 | 25 | 0.025622 | -15.065 |
| w14 | 29 | 0.032721 | 16.421 |
| w15 | 27 | -0.029993 | 4.059 |
| w16 | 26 | -0.005228 | 5.27 |
| w17 | 32 | 0.006771 | 18.988 |
| w18 | 26 | -0.001567 | -3.295 |
| w19 | 18 | 0.024875 | -0.187 |
| w20 | 26 | 0.054926 | 30.774 |
| w21 | 23 | -0.019798 | 1.261 |
| w22 | 25 | 0.050549 | 14.499 |
| w23 | 30 | 0.003392 | 4.697 |
| w24 | 17 | 0.036383 | 23.575 |
| w25 | 25 | 0.058749 | 19.467 |
| w26 | 19 | 0.057793 | 16.095 |
| w27 | 29 | 0.017662 | 9.707 |
| w28 | 28 | 0.052538 | -9.368 |
| w29 | 20 | 0.008542 | 8.304 |
| w30 | 23 | 0.045769 | -1.63 |
| w31 | 17 | -0.019608 | -1.507 |
| w32 | 28 | 0.012968 | -2.625 |

