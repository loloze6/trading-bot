# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | -0.096928 | 12.862 |
| w21 | 8 | 0.128906 | 11.279 |
| w22 | 4 | -0.019145 | 0.128 |
| w23 | 10 | 0.031429 | -8.542 |
| w24 | 10 | -0.072674 | -1.218 |
| w25 | 26 | 0.006235 | 173.619 |
| w26 | 13 | -0.050614 | -16.162 |
| w27 | 17 | -0.006622 | -6.251 |
| w28 | 30 | -0.085395 | -11.195 |
| w29 | 23 | 0.07892 | 13.416 |
| w30 | 15 | -0.02032 | -23.256 |
| w31 | 19 | -0.058734 | 20.713 |
| w32 | 11 | -0.022239 | 6.71 |

