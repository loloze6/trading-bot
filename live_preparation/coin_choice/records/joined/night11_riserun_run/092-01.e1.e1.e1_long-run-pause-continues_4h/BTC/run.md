# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 20 | 0.043364 | 9.54 |
| w2 | 16 | 0.025705 | 38.742 |
| w3 | 21 | 0.03653 | 40.876 |
| w4 | 12 | -0.121112 | -31.066 |
| w5 | 24 | 0.027992 | -2.612 |
| w6 | 25 | 0.019697 | 26.605 |
| w7 | 8 | -0.033434 | 1.881 |
| w8 | 11 | 0.049139 | 1.199 |
| w9 | 10 | 0.063599 | -2.947 |
| w10 | 15 | 0.026771 | -8.737 |
| w11 | 19 | -0.016278 | 25.608 |
| w12 | 11 | -0.034791 | -0.061 |
| w13 | 20 | -0.062827 | -8.141 |
| w14 | 12 | 0.027142 | 7.482 |
| w15 | 19 | -0.004046 | 36.789 |
| w16 | 17 | 0.074794 | 30.93 |
| w17 | 9 | 0.010323 | 2.392 |
| w18 | 23 | 0.069801 | -7.236 |
| w19 | 12 | -0.05205 | -7.37 |
| w20 | 12 | -0.04611 | 14.755 |
| w21 | 9 | -0.045746 | 1.784 |
| w22 | 14 | 0.031064 | 16.258 |
| w23 | 9 | 0.022836 | -2.361 |
| w24 | 14 | 0.001115 | -0.521 |
| w25 | 20 | -0.053515 | 9.954 |
| w26 | 21 | -0.038116 | -15.877 |
| w27 | 14 | 0.032186 | 8.495 |
| w28 | 16 | 0.023624 | -3.177 |
| w29 | 18 | 0.015976 | 0.944 |
| w30 | 14 | -0.041386 | 20.661 |
| w31 | 24 | 0.003888 | 13.201 |
| w32 | 11 | 0.057826 | 16.053 |

