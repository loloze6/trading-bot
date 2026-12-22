# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 35 | -0.054303 | -16.814 |
| w8 | 27 | -0.061107 | -10.042 |
| w9 | 36 | -0.043507 | -28.414 |
| w10 | 34 | 0.052584 | 51.501 |
| w11 | 35 | -0.054057 | -12.127 |
| w12 | 36 | -0.059331 | -6.243 |
| w13 | 35 | 0.032287 | 24.689 |
| w14 | 29 | -0.056308 | -37.943 |
| w15 | 31 | -0.073969 | 1.547 |
| w16 | 40 | -0.0025 | 24.894 |
| w17 | 34 | 0.028514 | 22.146 |
| w18 | 43 | -0.073753 | 0.24 |
| w19 | 42 | -0.01852 | -10.242 |
| w20 | 44 | 0.034394 | 44.362 |
| w21 | 41 | -0.25236 | -15.517 |
| w22 | 33 | -0.00923 | -18.318 |
| w23 | 25 | 0.107771 | -32.245 |
| w24 | 44 | -0.139923 | -12.525 |
| w25 | 35 | 0.040224 | 52.009 |
| w26 | 37 | -0.126257 | 5.685 |
| w27 | 36 | -0.008778 | 34.911 |
| w28 | 38 | -0.065982 | -20.386 |
| w29 | 49 | -0.127204 | 15.863 |
| w30 | 42 | -0.044852 | 3.189 |
| w31 | 38 | -0.142275 | -19.916 |
| w32 | 33 | 0.114308 | 32.45 |

