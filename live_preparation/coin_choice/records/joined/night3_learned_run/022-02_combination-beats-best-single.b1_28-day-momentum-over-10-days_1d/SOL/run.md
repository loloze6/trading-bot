# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 40 | 0.056286 | 22.017 |
| w20 | 44 | 0.064966 | 41.999 |
| w21 | 31 | -0.049463 | 21.685 |
| w22 | 28 | -0.049428 | 7.832 |
| w23 | 41 | -0.001669 | -7.688 |
| w24 | 36 | 0.089656 | 130.507 |
| w25 | 32 | 0.106876 | 39.476 |
| w26 | 53 | -0.110689 | -32.229 |
| w27 | 39 | 0.000196 | 36.117 |
| w28 | 44 | -0.029597 | -13.839 |
| w29 | 46 | -0.071461 | 2.84 |
| w30 | 42 | 0.022668 | 19.313 |
| w31 | 31 | -0.008264 | -5.18 |
| w32 | 49 | 0.047143 | -20.48 |

