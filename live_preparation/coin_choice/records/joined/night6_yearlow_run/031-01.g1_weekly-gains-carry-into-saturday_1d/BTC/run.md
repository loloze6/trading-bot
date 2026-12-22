# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | -0.022211 | -0.853 |
| w2 | 8 | 0.198988 | 25.789 |
| w3 | 12 | -0.063177 | -0.557 |
| w4 | 9 | -0.020381 | -0.317 |
| w5 | 11 | 0.052169 | 9.709 |
| w6 | 11 | -0.01783 | 3.806 |
| w7 | 7 | 0.116119 | 6.013 |
| w8 | 8 | 0.059874 | 2.164 |
| w9 | 4 | 0.109365 | 3.268 |
| w10 | 8 | 0.083468 | 6.764 |
| w11 | 10 | 0.117364 | 22.865 |
| w12 | 6 | 0.055352 | 1.805 |
| w13 | 10 | -0.038219 | -5.601 |
| w14 | 10 | 0.124932 | 12.772 |
| w15 | 11 | -0.004259 | 2.914 |
| w16 | 11 | 0.068236 | 9.981 |
| w17 | 9 | -0.024958 | -2.009 |
| w18 | 8 | -0.014714 | -1.636 |
| w19 | 7 | 0.03552 | 0.968 |
| w20 | 5 | 0.011639 | -0.845 |
| w21 | 9 | 0.026637 | 0.574 |
| w22 | 9 | 0.006555 | 7.258 |
| w23 | 3 | -0.018415 | -0.778 |
| w24 | 9 | -0.042116 | -0.06 |
| w25 | 7 | -0.032649 | -1.196 |
| w26 | 7 | 0.037612 | 3.304 |
| w27 | 9 | -0.079171 | -3.994 |
| w28 | 10 | 0.038956 | 2.308 |
| w29 | 6 | 0.029829 | 1.502 |
| w30 | 5 | 0.015202 | -0.711 |
| w31 | 8 | -0.020729 | -3.444 |
| w32 | 5 | -0.028829 | -2.103 |

