# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 11 | 0.049562 | 1.789 |
| w8 | 8 | 0.111086 | 10.035 |
| w9 | 15 | 0.028573 | 5.455 |
| w10 | 6 | 0.088094 | 1.173 |
| w11 | 5 | 0.095313 | 3.281 |
| w12 | 10 | -0.041934 | -6.884 |
| w13 | 5 | 0.05329 | 0.564 |
| w14 | 2 | -0.017808 | -1.766 |
| w15 | 2 | 0.000237 | -0.451 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.041682 | 1.394 |
| w18 | 8 | -0.068676 | -5.958 |
| w19 | 12 | 0.129817 | 9.953 |
| w20 | 10 | 0.1627 | 16.807 |
| w21 | 10 | -0.036966 | -3.295 |
| w22 | 2 | 0.02669 | 0.021 |
| w23 | 2 | 0.075878 | 4.112 |
| w24 | 4 | 0.044525 | 0.233 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.150358 | 13.658 |
| w27 | 1 | -0.086993 | -2.393 |
| w28 | 7 | -0.105152 | -8.388 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.012535 | -0.708 |
| w31 | 8 | -0.047588 | -6.223 |
| w32 | 12 | 0.147549 | 19.328 |

