# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 37 | -0.165028 | -23.055 |
| w13 | 29 | 0.008115 | 24.303 |
| w14 | 40 | -0.091183 | -25.923 |
| w15 | 35 | -0.25284 | -43.884 |
| w16 | 30 | 0.041419 | 81.439 |
| w17 | 29 | -0.018627 | 26.442 |
| w18 | 48 | 0.003415 | 2.944 |
| w19 | 33 | 0.002637 | 1.644 |
| w20 | 40 | 0.118561 | 60.287 |
| w21 | 40 | -0.131923 | -25.923 |
| w22 | 43 | 0.02644 | 0.91 |
| w23 | 46 | -0.064373 | 30.52 |
| w24 | 44 | -0.056997 | -23.426 |
| w25 | 36 | 0.071565 | 33.753 |
| w26 | 34 | -0.080508 | 33.808 |
| w27 | 37 | 0.085066 | 43.054 |
| w28 | 41 | -0.226744 | -19.289 |
| w29 | 45 | -0.107795 | -34.058 |
| w30 | 32 | -0.025543 | 28.747 |
| w31 | 42 | -0.085711 | -32.274 |
| w32 | 51 | -0.067786 | -33.463 |

