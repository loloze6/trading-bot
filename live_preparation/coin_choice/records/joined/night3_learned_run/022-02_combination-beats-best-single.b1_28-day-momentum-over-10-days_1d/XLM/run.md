# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 38 | -0.129742 | -28.498 |
| w9 | 42 | 0.002386 | -15.048 |
| w10 | 43 | 0.06562 | 15.607 |
| w11 | 47 | -0.012666 | 2.303 |
| w12 | 35 | -0.032837 | 4.418 |
| w13 | 48 | 0.030266 | 28.32 |
| w14 | 31 | -0.098421 | -14.031 |
| w15 | 37 | 0.107625 | 74.573 |
| w16 | 44 | -0.180494 | -10.979 |
| w17 | 36 | -0.004049 | 11.835 |
| w18 | 42 | -0.066835 | -9.969 |
| w19 | 46 | -0.06918 | 1.591 |
| w20 | 46 | -0.084193 | 1.601 |
| w21 | 45 | -0.024365 | 0.568 |
| w22 | 41 | -0.085781 | -21.953 |
| w23 | 30 | 0.080685 | 39.807 |
| w24 | 35 | -0.094299 | -7.346 |
| w25 | 43 | 0.030783 | 14.674 |
| w26 | 50 | -0.070662 | -34.826 |
| w27 | 30 | 0.213685 | 135.596 |
| w28 | 31 | -0.209224 | -3.646 |
| w29 | 43 | 0.046342 | -37.164 |
| w30 | 40 | -0.052154 | 7.587 |
| w31 | 39 | -0.044283 | -9.234 |
| w32 | 35 | -0.056061 | -25.705 |

