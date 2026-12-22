# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.034581 | 7.601 |
| w21 | 14 | 0.019816 | 1.381 |
| w22 | 3 | 0.032827 | 0.428 |
| w23 | 9 | -0.012929 | -0.493 |
| w24 | 5 | 0.035902 | -2.753 |
| w25 | 4 | 0.068125 | 3.295 |
| w26 | 18 | 0.008266 | -1.044 |
| w27 | 2 | -0.096485 | -1.74 |
| w28 | 13 | 0.099622 | 9.829 |
| w29 | 3 | -0.027472 | -1.59 |
| w30 | 15 | -0.042633 | -1.84 |
| w31 | 11 | -0.055715 | -4.042 |
| w32 | 9 | 0.053522 | 3.592 |

