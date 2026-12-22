# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 40 | -0.057466 | -27.809 |
| w16 | 28 | -0.067128 | 91.449 |
| w17 | 25 | 0.015003 | 11.768 |
| w18 | 40 | -0.067127 | -14.056 |
| w19 | 46 | -0.059651 | -1.919 |
| w20 | 40 | -0.101135 | -16.614 |
| w21 | 50 | -0.029517 | -23.722 |
| w22 | 38 | -0.106057 | -4.823 |
| w23 | 50 | -0.098797 | -16.985 |
| w24 | 44 | -0.067386 | 35.072 |
| w25 | 37 | 0.079247 | 32.142 |
| w26 | 53 | -0.060377 | -24.705 |
| w27 | 45 | 0.052836 | 175.722 |
| w28 | 41 | -0.121762 | -23.003 |
| w29 | 47 | -0.009615 | 58.594 |
| w30 | 39 | 0.008113 | 6.301 |
| w31 | 52 | -0.044268 | 3.076 |
| w32 | 44 | -0.045339 | -3.107 |

