# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 37 | 0.134652 | 84.017 |
| w7 | 21 | -0.050513 | -9.828 |
| w8 | 37 | -0.146874 | -12.52 |
| w9 | 40 | -0.019579 | -38.006 |
| w10 | 38 | -0.18346 | -19.495 |
| w11 | 38 | -0.003864 | -16.508 |
| w12 | 38 | -0.027395 | 9.351 |
| w13 | 43 | -0.030644 | -5.231 |
| w14 | 28 | 0.039008 | 31.169 |
| w15 | 30 | 0.186537 | 111.584 |
| w16 | 34 | -0.025638 | 22.868 |
| w17 | 24 | 0.050097 | 23.891 |
| w18 | 36 | -0.067374 | -21.816 |
| w19 | 39 | -0.03821 | 10.865 |
| w20 | 34 | 0.065819 | 35.823 |
| w21 | 38 | 8.4e-05 | -37.65 |
| w22 | 41 | -0.106976 | -40.601 |
| w23 | 35 | -0.068405 | -71.483 |
| w24 | 34 | -0.044435 | 0.133 |
| w25 | 43 | 0.016095 | 20.076 |
| w26 | 36 | 0.000915 | -33.233 |
| w27 | 37 | 0.267141 | 139.585 |
| w28 | 24 | -0.232076 | -13.596 |
| w29 | 44 | 0.0171 | -24.812 |
| w30 | 43 | -0.065425 | 2.222 |
| w31 | 35 | -0.055819 | -28.845 |
| w32 | 46 | 0.056369 | -32.374 |

