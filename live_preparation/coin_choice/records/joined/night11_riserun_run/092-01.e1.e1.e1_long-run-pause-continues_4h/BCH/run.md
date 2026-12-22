# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 8 | 0.060465 | 19.279 |
| w8 | 14 | -0.009011 | -15.241 |
| w9 | 7 | 0.055577 | -5.322 |
| w10 | 8 | 0.055309 | 5.599 |
| w11 | 11 | 0.022335 | -7.643 |
| w12 | 7 | -0.017256 | -0.001 |
| w13 | 17 | 0.055438 | -2.593 |
| w14 | 14 | 0.030818 | 21.209 |
| w15 | 13 | 0.024858 | 12.651 |
| w16 | 20 | -0.033548 | 29.112 |
| w17 | 9 | 0.042276 | -0.029 |
| w18 | 18 | 0.073334 | -4.967 |
| w19 | 9 | -0.024418 | 2.809 |
| w20 | 14 | -0.016937 | -20.727 |
| w21 | 11 | -0.057903 | 0.744 |
| w22 | 20 | -0.0219 | 21.521 |
| w23 | 12 | 0.091371 | 5.794 |
| w24 | 14 | -0.015029 | -6.528 |
| w25 | 12 | 0.049597 | 21.418 |
| w26 | 17 | -0.016205 | 2.003 |
| w27 | 14 | -0.038228 | -7.501 |
| w28 | 20 | -0.069233 | -5.284 |
| w29 | 18 | -0.014157 | 4.614 |
| w30 | 22 | 0.08949 | 5.418 |
| w31 | 14 | -0.027353 | -3.689 |
| w32 | 10 | 0.021511 | -10.314 |

