# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | 0.636934 | 3.506 |
| w15 | 0 | -0.088687 | 0.0 |
| w16 | 4 | 0.168488 | 72.663 |
| w17 | 1 | -0.059826 | -0.809 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.155854 | -4.709 |
| w21 | 2 | 0.141125 | 9.239 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.142912 | 0.0 |
| w24 | 5 | -0.227432 | 1.452 |
| w25 | 2 | 0.222688 | 15.144 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.040452 | 8.811 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.126137 | -0.84 |
| w30 | 1 | -0.074603 | -6.347 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.059857 | -0.551 |

