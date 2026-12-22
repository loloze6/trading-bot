# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | 0.07284 | 7.927 |
| w20 | 13 | 0.122567 | 17.924 |
| w21 | 5 | 0.062681 | 2.322 |
| w22 | 1 | -0.012289 | -0.82 |
| w23 | 2 | -0.039304 | -1.019 |
| w24 | 5 | 0.038314 | -2.475 |
| w25 | 3 | 0.074147 | 3.08 |
| w26 | 11 | 0.09075 | 5.904 |
| w27 | 3 | 0.046058 | 0.789 |
| w28 | 15 | -0.027796 | -3.589 |
| w29 | 2 | -0.025088 | -0.685 |
| w30 | 16 | 0.035138 | 6.35 |
| w31 | 17 | -0.076912 | -7.346 |
| w32 | 3 | -0.180495 | -14.947 |

